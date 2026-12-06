import csv
from functools import wraps

from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db.models import Count, Q
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.text import slugify
from django.views.decorators.http import require_POST

from exams.catalog import EXAMS

from .forms import CourseForm, InstructorInviteForm, InviteForm
from .invites import (
    MAX_EMAILS_PER_BATCH, create_invitations, emails_from_upload, instructor_name, parse_emails, plan_invites,
    send_instructor_invitations, send_invitations,
)
from .models import Course, Enrollment, InstructorInvite, accept_invitation, join_with_code, visible_students
from .progress import SORTS, class_summaries, class_totals, summarize


def instructor_required(view):
    @login_required
    @wraps(view)
    def wrapped(request, *args, **kwargs):
        if not request.user.is_instructor:
            raise PermissionDenied
        return view(request, *args, **kwargs)
    return wrapped


def _own_course(request, pk):
    """The instructor's own class; anyone else's is a plain 404."""
    return get_object_or_404(Course.objects.taught_by(request.user), pk=pk)


@instructor_required
def course_list(request):
    courses = Course.objects.taught_by(request.user).annotate(
        joined=Count("enrollments", filter=Q(enrollments__status=Enrollment.Status.ACTIVE)),
        pending=Count("enrollments", filter=Q(enrollments__status=Enrollment.Status.INVITED)),
    )
    return render(request, "classes/course_list.html", {"courses": courses})


@instructor_required
def course_create(request):
    form = CourseForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        course = form.save(commit=False)
        course.instructor = request.user
        course.exam = request.exam.code
        course.save()
        messages.success(request, f"Created {course.name}. Now invite your students.")
        return redirect("classes:invite", pk=course.pk)
    return render(request, "classes/course_form.html", {"form": form})


@instructor_required
def course_detail(request, pk):
    course = _own_course(request, pk)
    sort = request.GET.get("sort") if request.GET.get("sort") in SORTS else "name"
    summaries = class_summaries(course, sort)
    enrollments = course.enrollments.select_related("student").order_by("status", "email")
    counts = {s: 0 for s in Enrollment.Status.values}
    for e in enrollments:
        counts[e.status] += 1
    return render(request, "classes/course_detail.html", {
        "course": course, "enrollments": enrollments, "counts": counts, "Status": Enrollment.Status,
        "summaries": summaries, "totals": class_totals(summaries), "sort": sort,
        "sorts": [(key, label) for key, (label, _) in SORTS.items()],
    })


@instructor_required
def export_csv(request, pk):
    course = _own_course(request, pk)
    response = HttpResponse(content_type="text/csv")
    filename = f"{slugify(course.name) or 'class'}-progress-{timezone.localdate().isoformat()}.csv"
    response["Content-Disposition"] = f'attachment; filename="{filename}"'
    writer = csv.writer(response)
    writer.writerow([
        "name", "email", "joined", "fe_readiness", "change_at_last_test", "tests_finished",
        "questions_answered", "accuracy_percent", "last_practiced", "current_streak_days", "needs_work",
    ])
    for s in class_summaries(course):
        writer.writerow([
            s.name, s.student.email, s.enrollment.accepted_at.date().isoformat() if s.enrollment.accepted_at else "",
            "" if s.score is None else s.score, "" if s.change is None else s.change, s.tests, s.answered,
            "" if s.accuracy is None else s.accuracy, s.last_active.isoformat() if s.last_active else "",
            s.current_streak, "; ".join(s.needs_work_names),
        ])
    return response


@instructor_required
def class_report(request, pk):
    """The question-by-question report, limited to students who joined this class."""
    from exams.reports import report_view_context

    course = _own_course(request, pk)
    context = report_view_context(request.GET, users=visible_students(request.user, course))
    return render(request, "exams/class_report.html", {**context, "course": course})


@instructor_required
def student_detail(request, pk, student_id):
    """One student's progress, read-only. Only for students who joined this instructor's class."""
    from exams.models import Attempt
    from exams.rewards import progress_for
    from exams.services import skill_stats
    from lessons.views import subjects as lesson_subjects

    course = _own_course(request, pk)
    student = get_object_or_404(visible_students(request.user, course), pk=student_id)
    enrollment = course.enrollments.get(student=student, status=Enrollment.Status.ACTIVE)
    summary = summarize(enrollment)
    exam = EXAMS[course.exam]
    sections, _ = skill_stats(student, sections=exam.sections)
    progress = progress_for(student, exam)
    recent = (Attempt.objects.filter(user=student, submitted_at__isnull=False, template__section__in=exam.sections)
              .select_related("template").order_by("-submitted_at")[:15])
    return render(request, "classes/student_detail.html", {
        "course": course, "student": student, "enrollment": enrollment, "s": summary, "sections": sections,
        "progress": progress, "calendar": progress.calendar(), "recent": recent,
        "subjects": [x for x in lesson_subjects(student) if x["parts"] and x["best"] is not None],
        "scored_tests": sum(t["score"] is not None for t in progress.trend),
    })


@instructor_required
def invite(request, pk):
    """Paste or upload emails → preview what will happen → send. Nothing is sent from the first step."""
    course = _own_course(request, pk)
    if not course.is_active:
        messages.error(request, "This class is archived, so it can't take new students.")
        return redirect("classes:detail", pk=course.pk)

    if request.method == "POST" and request.POST.get("step") == "send":
        parsed = parse_emails(request.POST.get("confirmed", ""))
        plan = plan_invites(course, parsed.emails[:MAX_EMAILS_PER_BATCH], request.user)
        enrollments = create_invitations(course, plan)
        failed = send_invitations(request, enrollments)
        sent = len(enrollments) - len(failed)
        if sent:
            messages.success(request, f"Sent {sent} invitation{'s' if sent != 1 else ''}.")
        if failed:
            messages.error(request, f"Couldn't email {', '.join(failed)}. They're on the list as invited; try Resend later.")
        return redirect("classes:detail", pk=course.pk)

    form = InviteForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        text = form.cleaned_data["emails"]
        if form.cleaned_data["roster"]:
            try:
                text += "\n" + emails_from_upload(form.cleaned_data["roster"])
            except ValueError as error:
                form.add_error("roster", str(error))
        if not form.errors:
            parsed = parse_emails(text)
            too_many = len(parsed.emails) > MAX_EMAILS_PER_BATCH
            plan = plan_invites(course, parsed.emails[:MAX_EMAILS_PER_BATCH], request.user)
            return render(request, "classes/invite_preview.html", {
                "course": course, "parsed": parsed, "plan": plan, "too_many": too_many,
                "max_emails": MAX_EMAILS_PER_BATCH, "confirmed": ",".join(plan.sending),
            })
    return render(request, "classes/invite.html", {"course": course, "form": form})


def _own_enrollment(request, pk, enrollment_id):
    return get_object_or_404(Enrollment, pk=enrollment_id, course=_own_course(request, pk))


@instructor_required
@require_POST
def resend(request, pk, enrollment_id):
    enrollment = _own_enrollment(request, pk, enrollment_id)
    if enrollment.status != Enrollment.Status.INVITED:
        messages.error(request, f"{enrollment.email} isn't waiting on an invitation.")
    elif send_invitations(request, [enrollment]):
        messages.error(request, f"Couldn't email {enrollment.email}. Try again later.")
    else:
        enrollment.invited_at = timezone.now()
        enrollment.save(update_fields=["invited_at"])
        messages.success(request, f"Sent the invitation to {enrollment.email} again.")
    return redirect("classes:detail", pk=pk)


@instructor_required
@require_POST
def remove(request, pk, enrollment_id):
    enrollment = _own_enrollment(request, pk, enrollment_id)
    if enrollment.status in (Enrollment.Status.INVITED, Enrollment.Status.ACTIVE):
        was_invited = enrollment.status == Enrollment.Status.INVITED
        enrollment.remove()
        messages.success(request, f"{'Cancelled the invitation for' if was_invited else 'Removed'} {enrollment.email}.")
    return redirect("classes:detail", pk=pk)


PENDING_INVITE = "class_invite"  # session key: the invitation a logged-out visitor opened
PENDING_INSTRUCTOR_INVITE = "instructor_invite"


def pending_invitation(request):
    """The still-open invitation this visitor opened before logging in or signing up, if any."""
    token = request.session.get(PENDING_INVITE)
    if not token:
        return None
    return Enrollment.objects.filter(
        token=token, status=Enrollment.Status.INVITED, course__is_active=True,
    ).select_related("course", "course__instructor").first()


def _joined_message(request, course):
    messages.success(request, f"You joined {course.name}. {instructor_name(course.instructor)} can now see your progress.")


def join(request, token):
    """The link in an invitation email: explain what's shared, then accept or decline."""
    enrollment = Enrollment.objects.filter(token=token).select_related("course", "course__instructor").first()
    if enrollment and request.user.is_authenticated and enrollment.student_id == request.user.pk \
            and enrollment.status == Enrollment.Status.ACTIVE:
        messages.info(request, f"You're already in {enrollment.course.name}.")
        return redirect("classes:joined")
    if enrollment is None or enrollment.status != Enrollment.Status.INVITED or not enrollment.course.is_active:
        return render(request, "classes/join_invalid.html", status=404)

    course = enrollment.course
    if not request.user.is_authenticated:
        request.session[PENDING_INVITE] = token
        return render(request, "classes/join.html", {"enrollment": enrollment, "course": course,
                                                     "instructor": instructor_name(course.instructor)})

    if request.method == "POST":
        request.session.pop(PENDING_INVITE, None)
        if request.POST.get("choice") == "decline":
            enrollment.decline()
            messages.info(request, f"You declined the invitation to {course.name}. Nothing is shared.")
            return redirect("home")
        if accept_invitation(enrollment, request.user) == "already":
            messages.info(request, f"You're already in {course.name}.")
        else:
            _joined_message(request, course)
        return redirect("classes:joined")

    return render(request, "classes/join.html", {
        "enrollment": enrollment, "course": course, "instructor": instructor_name(course.instructor),
        "other_address": enrollment.email != request.user.email.lower(),
    })


@login_required
def joined(request):
    """A student's classes: who can see their progress, a way to leave, and joining with a class code."""
    error, found = None, None
    code = request.POST.get("code", "").strip().upper().replace(" ", "")
    if request.method == "POST" and code:
        found = Course.objects.filter(join_code=code, is_active=True).select_related("instructor").first()
        if found is None:
            error = "No open class has that code. Check it with your instructor."
        elif request.POST.get("confirm"):
            outcome = join_with_code(found, request.user)
            if outcome == "joined":
                _joined_message(request, found)
            elif outcome == "already":
                messages.info(request, f"You're already in {found.name}.")
            else:
                messages.error(request, f"You were removed from {found.name}. Ask your instructor to invite you again.")
            return redirect("classes:joined")
    elif request.method == "POST":
        error = "Enter the class code from your instructor."
    memberships = request.user.enrollments.filter(status=Enrollment.Status.ACTIVE).select_related(
        "course", "course__instructor").order_by("-accepted_at")
    return render(request, "classes/joined.html", {
        "memberships": memberships, "found": found if not error else None, "code": code, "error": error,
        "instructor": instructor_name(found.instructor) if found else "",
    })


@login_required
@require_POST
def leave(request, enrollment_id):
    enrollment = get_object_or_404(Enrollment, pk=enrollment_id, student=request.user, status=Enrollment.Status.ACTIVE)
    enrollment.leave()
    messages.success(request, f"You left {enrollment.course.name}. Your instructor can no longer see your progress.")
    return redirect("classes:joined")


# ---------- Inviting instructors (staff only) ----------

@staff_member_required
def instructor_invites(request):
    """Staff invite people to become instructors, and see who has accepted."""
    from accounts.models import User

    form = InstructorInviteForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        parsed = parse_emails(form.cleaned_data["emails"])
        already = set(User.objects.filter(is_instructor=True, email__in=parsed.emails).values_list("email", flat=True))
        pending = set(InstructorInvite.objects.filter(
            status=InstructorInvite.Status.PENDING, email__in=parsed.emails).values_list("email", flat=True))
        to_send = [e for e in parsed.emails if e not in already and e not in pending]
        invites = [InstructorInvite.objects.create(email=e, invited_by=request.user) for e in to_send]
        failed = send_instructor_invitations(request, invites)
        sent = len(invites) - len(failed)
        if sent:
            messages.success(request, f"Sent {sent} instructor invitation{'s' if sent != 1 else ''}.")
        if failed:
            messages.error(request, f"Couldn't email {', '.join(failed)}. They're listed as pending; try Resend later.")
        skipped = [f"{e} (already an instructor)" for e in parsed.emails if e in already]
        skipped += [f"{e} (already invited; use Resend)" for e in parsed.emails if e in pending]
        skipped += [f"{e} (not a valid address)" for e in parsed.invalid]
        if skipped:
            messages.info(request, "Skipped: " + "; ".join(skipped))
        if not (sent or failed or skipped):
            messages.error(request, "No email addresses found.")
        return redirect("classes:instructor_invites")
    return render(request, "classes/instructor_invites.html", {
        "form": form,
        "invites": InstructorInvite.objects.select_related("invited_by", "accepted_by"),
        "instructors": User.objects.filter(is_instructor=True).annotate(
            classes=Count("courses_taught", distinct=True),
            students=Count("courses_taught__enrollments", filter=Q(
                courses_taught__enrollments__status=Enrollment.Status.ACTIVE), distinct=True),
        ).order_by("first_name", "username"),
        "Status": InstructorInvite.Status,
    })


@staff_member_required
@require_POST
def instructor_invite_action(request, invite_id, action):
    invite = get_object_or_404(InstructorInvite, pk=invite_id, status=InstructorInvite.Status.PENDING)
    if action == "resend":
        if send_instructor_invitations(request, [invite]):
            messages.error(request, f"Couldn't email {invite.email}. Try again later.")
        else:
            invite.invited_at = timezone.now()
            invite.save(update_fields=["invited_at"])
            messages.success(request, f"Sent the instructor invitation to {invite.email} again.")
    elif action == "revoke":
        invite.status = InstructorInvite.Status.REVOKED
        invite.save(update_fields=["status"])
        messages.success(request, f"Cancelled the instructor invitation for {invite.email}.")
    return redirect("classes:instructor_invites")


def pending_instructor_invite(request):
    token = request.session.get(PENDING_INSTRUCTOR_INVITE)
    if not token:
        return None
    return InstructorInvite.objects.filter(token=token, status=InstructorInvite.Status.PENDING).first()


def instructor_join(request, token):
    """The link in an instructor invitation: sign up or log in, then accept."""
    invite = InstructorInvite.objects.filter(token=token).first()
    if invite and request.user.is_authenticated and invite.accepted_by_id == request.user.pk:
        return redirect("classes:list")
    if invite is None or invite.status != InstructorInvite.Status.PENDING:
        return render(request, "classes/instructor_join_invalid.html", status=404)
    if not request.user.is_authenticated:
        request.session[PENDING_INSTRUCTOR_INVITE] = token
        return render(request, "classes/instructor_join.html", {"invite": invite})
    if request.user.is_instructor:
        request.session.pop(PENDING_INSTRUCTOR_INVITE, None)
        invite.accept(request.user)  # mark it used
        messages.info(request, "Your account is already an instructor account.")
        return redirect("classes:list")
    if request.method == "POST":
        request.session.pop(PENDING_INSTRUCTOR_INVITE, None)
        invite.accept(request.user)
        messages.success(request, "Your instructor account is ready. Create your first class to invite students.")
        return redirect("classes:list")
    return render(request, "classes/instructor_join.html", {
        "invite": invite, "other_address": invite.email != request.user.email.lower(),
    })

