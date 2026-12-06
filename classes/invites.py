"""Turning what an instructor pastes or uploads into a list of emails, and sending invitations.

Pasted text can be anything an email client or spreadsheet produces:
"a@x.edu, b@y.edu", one per line, or Outlook's "Smith, Sam <sam@x.edu>; ...".
Pieces without an @ (names, column headers) are ignored; pieces with an @
that aren't a valid address are reported so the instructor can fix typos.
"""

import csv
import io
import logging
import re
from dataclasses import dataclass, field
from email.utils import formataddr, parseaddr

from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.mail import EmailMessage, get_connection
from django.core.validators import validate_email
from django.db import transaction
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils import timezone

from exams.catalog import FROM_ADDRESSES

from .models import Enrollment

logger = logging.getLogger(__name__)

MAX_EMAILS_PER_BATCH = 500
MAX_UPLOAD_BYTES = 1024 * 1024

SEPARATORS = re.compile(r"[,;\n\r\t]+")
EMAIL_IN_TEXT = re.compile(r"[A-Za-z0-9._%+'-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")


@dataclass
class Parsed:
    emails: list = field(default_factory=list)    # valid, lowercase, first-seen order, no repeats
    invalid: list = field(default_factory=list)   # pieces with an @ that aren't addresses
    repeats: int = 0                              # addresses given more than once


def _valid(address):
    try:
        validate_email(address)
    except ValidationError:
        return False
    return len(address) <= 254


def parse_emails(text):
    parsed, seen = Parsed(), set()
    for piece in SEPARATORS.split(text or ""):
        piece = piece.strip()
        if "@" not in piece:
            continue
        match = EMAIL_IN_TEXT.search(piece)
        address = (match.group() if match else piece).strip("<>()[]\"' ").lower()
        if not _valid(address):
            parsed.invalid.append(piece)
        elif address in seen:
            parsed.repeats += 1
        else:
            seen.add(address)
            parsed.emails.append(address)
    return parsed


def emails_from_upload(upload):
    """Every cell of a CSV (or plain text) file, joined so parse_emails can read it.

    Scanning all cells instead of guessing the email column copes with any
    roster export layout; the preview shows exactly what was found.
    """
    raw = upload.read(MAX_UPLOAD_BYTES + 1)
    if len(raw) > MAX_UPLOAD_BYTES:
        raise ValueError("That file is larger than 1 MB. Upload just the roster, or paste the emails instead.")
    for encoding in ("utf-8-sig", "cp1252"):
        try:
            text = raw.decode(encoding)
            break
        except UnicodeDecodeError:
            continue
    else:
        raise ValueError("Couldn't read that file. Save it as CSV (UTF-8) and try again.")
    try:
        rows = list(csv.reader(io.StringIO(text)))
    except csv.Error:
        return text
    return "\n".join(cell for row in rows for cell in row)


@dataclass
class Plan:
    """What sending would do, shown to the instructor before anything goes out."""

    to_invite: list = field(default_factory=list)       # brand-new to this class
    to_reinvite: list = field(default_factory=list)     # removed, declined, or left earlier; invited again
    already_invited: list = field(default_factory=list)
    already_joined: list = field(default_factory=list)
    yourself: bool = False

    @property
    def sending(self):
        return self.to_invite + self.to_reinvite


def plan_invites(course, emails, instructor):
    plan = Plan()
    existing = {e.email: e for e in course.enrollments.all()}
    own = instructor.email.lower()
    for address in emails:
        if address == own:
            plan.yourself = True
            continue
        enrollment = existing.get(address)
        if enrollment is None:
            plan.to_invite.append(address)
        elif enrollment.status in (Enrollment.Status.REMOVED, Enrollment.Status.DECLINED, Enrollment.Status.LEFT):
            plan.to_reinvite.append(address)
        elif enrollment.status == Enrollment.Status.ACTIVE:
            plan.already_joined.append(address)
        else:
            plan.already_invited.append(address)
    return plan


def create_invitations(course, plan):
    """Save one open invitation per address in the plan; returns them."""
    now = timezone.now()
    with transaction.atomic():
        created = [Enrollment.objects.create(course=course, email=a, invited_at=now) for a in plan.to_invite]
        reopened = list(course.enrollments.filter(email__in=plan.to_reinvite).exclude(
            status__in=(Enrollment.Status.INVITED, Enrollment.Status.ACTIVE)))
        for e in reopened:
            e.reopen()
    return created + reopened


def _sender(request):
    exam = request.exam
    address = FROM_ADDRESSES.get(exam.code) or parseaddr(settings.DEFAULT_FROM_EMAIL)[1]
    return formataddr((exam.site_name, address))


def instructor_name(user):
    return user.get_full_name() or user.first_name or user.username


def invitation_message(request, enrollment):
    course, instructor = enrollment.course, enrollment.course.instructor
    context = {
        "course": course,
        "instructor": instructor_name(instructor),
        "site_name": request.exam.site_name,
        "test_name": request.exam.test_name,
        "link": request.build_absolute_uri(reverse("classes:join", args=[enrollment.token])),
        "join_page": request.build_absolute_uri(reverse("classes:joined")),
    }
    subject = render_to_string("classes/email/invite_subject.txt", context).strip()
    body = render_to_string("classes/email/invite_body.txt", context)
    return EmailMessage(
        subject, body, _sender(request), [enrollment.email],
        reply_to=[formataddr((context["instructor"], instructor.email))],
    )


def send_invitations(request, enrollments):
    """Email each invitation separately (no one sees the class list). Returns the addresses that failed."""
    failed = []
    connection = get_connection()
    for enrollment in enrollments:
        try:
            connection.send_messages([invitation_message(request, enrollment)])
        except Exception:
            logger.exception("Could not send class invitation %s", enrollment.pk)
            failed.append(enrollment.email)
    return failed


def instructor_invitation_message(request, invite):
    inviter = invite.invited_by
    context = {
        "inviter": instructor_name(inviter) if inviter else request.exam.site_name,
        "site_name": request.exam.site_name,
        "test_name": request.exam.test_name,
        "link": request.build_absolute_uri(reverse("classes:instructor_join", args=[invite.token])),
    }
    subject = render_to_string("classes/email/instructor_invite_subject.txt", context).strip()
    body = render_to_string("classes/email/instructor_invite_body.txt", context)
    reply_to = [formataddr((context["inviter"], inviter.email))] if inviter and inviter.email else None
    return EmailMessage(subject, body, _sender(request), [invite.email], reply_to=reply_to)


def send_instructor_invitations(request, invites):
    """Email each instructor invitation. Returns the addresses that failed."""
    failed = []
    connection = get_connection()
    for invite in invites:
        try:
            connection.send_messages([instructor_invitation_message(request, invite)])
        except Exception:
            logger.exception("Could not send instructor invitation %s", invite.pk)
            failed.append(invite.email)
    return failed
