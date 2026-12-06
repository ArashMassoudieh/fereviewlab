"""Instructor classes: a course, the students invited to it, and who has joined.

Privacy rule: an instructor sees a student's progress only after the student
accepts an invitation (or joins with the class code). Matching an email alone
never links a student to a class, so typing someone's address can't expose
their scores. Every instructor-facing query goes through visible_students().
"""

import secrets

from django.conf import settings
from django.db import models, transaction
from django.utils import timezone

from exams.catalog import EXAMS

# No 0/O or 1/I/L, so codes read cleanly off a slide.
JOIN_CODE_ALPHABET = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"
JOIN_CODE_LENGTH = 6


def new_join_code():
    return "".join(secrets.choice(JOIN_CODE_ALPHABET) for _ in range(JOIN_CODE_LENGTH))


def new_invite_token():
    return secrets.token_urlsafe(24)


class CourseQuerySet(models.QuerySet):
    def taught_by(self, user):
        if not (user.is_authenticated and user.is_instructor):
            return self.none()
        return self.filter(instructor=user)


class Course(models.Model):
    instructor = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="courses_taught", on_delete=models.CASCADE,
        limit_choices_to={"is_instructor": True},
    )
    name = models.CharField(max_length=120, help_text='For example "CE 401, Spring 2027".')
    exam = models.CharField(max_length=10, choices=[(code, e.test_name) for code, e in EXAMS.items()], default="FE")
    join_code = models.CharField(max_length=JOIN_CODE_LENGTH, unique=True, default=new_join_code)
    is_active = models.BooleanField(default=True, help_text="Archived classes stay readable but take no new students.")
    created_at = models.DateTimeField(default=timezone.now)

    objects = CourseQuerySet.as_manager()

    class Meta:
        ordering = ("-created_at",)

    def __str__(self):
        return self.name

    def active_enrollments(self):
        return self.enrollments.filter(status=Enrollment.Status.ACTIVE).select_related("student")


class Enrollment(models.Model):
    class Status(models.TextChoices):
        INVITED = "invited", "Invited"
        ACTIVE = "active", "Joined"
        REMOVED = "removed", "Removed"     # by the instructor (cancelled invite, or dropped after joining)
        DECLINED = "declined", "Declined"  # the student said no to the invitation
        LEFT = "left", "Left"              # the student left after joining

    course = models.ForeignKey(Course, related_name="enrollments", on_delete=models.CASCADE)
    email = models.EmailField(help_text="The address the invitation went to (stored lowercase).")
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="enrollments", on_delete=models.CASCADE,
        null=True, blank=True, help_text="Set when the student accepts.",
    )
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.INVITED)
    token = models.CharField(max_length=64, unique=True, default=new_invite_token, editable=False)
    invited_at = models.DateTimeField(default=timezone.now)
    accepted_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ("email",)
        constraints = [
            models.UniqueConstraint(fields=["course", "email"], name="unique_enrollment_email"),
            models.UniqueConstraint(
                fields=["course", "student"], condition=models.Q(student__isnull=False),
                name="unique_enrollment_student",
            ),
        ]

    def __str__(self):
        return f"{self.email} in {self.course}"

    def save(self, *args, **kwargs):
        self.email = self.email.strip().lower()
        super().save(*args, **kwargs)

    def accept(self, user):
        """Link the student who opened the invitation and let the instructor see their progress."""
        if self.status != self.Status.INVITED:
            raise ValueError("This invitation is no longer open.")
        self.student = user
        self.status = self.Status.ACTIVE
        self.accepted_at = timezone.now()
        self.save(update_fields=["student", "status", "accepted_at"])

    def reopen(self):
        """Invite again after a removal: a fresh link, and the old student link cleared until they accept."""
        self.student = None
        self.status = self.Status.INVITED
        self.token = new_invite_token()
        self.invited_at = timezone.now()
        self.accepted_at = None
        self.save(update_fields=["student", "status", "token", "invited_at", "accepted_at"])

    def remove(self):
        """The instructor drops the student or cancels the invitation.

        Keeps the student link, so a dropped student can't rejoin with the
        class code; the instructor can still invite them again.
        """
        self.status = self.Status.REMOVED
        self.save(update_fields=["status"])

    def decline(self):
        self.student = None
        self.status = self.Status.DECLINED
        self.save(update_fields=["student", "status"])

    def leave(self):
        """The student stops sharing. They can rejoin later with the class code or a new invitation."""
        self.student = None
        self.status = self.Status.LEFT
        self.save(update_fields=["student", "status"])


def accept_invitation(enrollment, user):
    """Accept an emailed invitation. Returns "joined" or "already" (they were in the class already)."""
    course = enrollment.course
    earlier = course.enrollments.filter(student=user).exclude(pk=enrollment.pk).first()
    if earlier and earlier.status == Enrollment.Status.ACTIVE:
        enrollment.delete()  # a second invitation (e.g. to another address) for someone already in
        return "already"
    with transaction.atomic():
        if earlier:  # dropped before; the instructor chose to invite them again
            earlier.student = None
            earlier.save(update_fields=["student"])
        enrollment.accept(user)
    return "joined"


def join_with_code(course, user):
    """Join a class with its code. Returns "joined", "already", or "blocked" (the instructor removed them)."""
    mine = course.enrollments.filter(student=user).first()
    if mine:
        return "already" if mine.status == Enrollment.Status.ACTIVE else "blocked"
    email = user.email.strip().lower()
    enrollment = course.enrollments.filter(email=email).first()
    if enrollment is None:
        enrollment = Enrollment(course=course, email=email)
    enrollment.student = user
    enrollment.status = Enrollment.Status.ACTIVE
    enrollment.accepted_at = timezone.now()
    enrollment.save()
    return "joined"


def visible_students(instructor, course=None):
    """The students whose progress this instructor may see: joined, not removed, in a class they teach."""
    from accounts.models import User

    courses = Course.objects.taught_by(instructor)
    if course is not None:
        courses = courses.filter(pk=course.pk)
    return User.objects.filter(
        enrollments__course__in=courses, enrollments__status=Enrollment.Status.ACTIVE,
    ).distinct()


class InstructorInvite(models.Model):
    """Staff invite someone to become an instructor; accepting the emailed link turns it on for their account."""

    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        ACCEPTED = "accepted", "Accepted"
        REVOKED = "revoked", "Revoked"

    email = models.EmailField(help_text="Where the invitation went (stored lowercase).")
    invited_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="instructor_invites_sent", on_delete=models.SET_NULL, null=True,
    )
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)
    token = models.CharField(max_length=64, unique=True, default=new_invite_token, editable=False)
    invited_at = models.DateTimeField(default=timezone.now)
    accepted_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name="instructor_invite_accepted", on_delete=models.SET_NULL,
        null=True, blank=True,
    )
    accepted_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ("-invited_at",)

    def __str__(self):
        return f"Instructor invitation for {self.email}"

    def save(self, *args, **kwargs):
        self.email = self.email.strip().lower()
        super().save(*args, **kwargs)

    def accept(self, user):
        if self.status != self.Status.PENDING:
            raise ValueError("This invitation is no longer open.")
        with transaction.atomic():
            user.is_instructor = True
            user.save(update_fields=["is_instructor"])
            self.status = self.Status.ACCEPTED
            self.accepted_by = user
            self.accepted_at = timezone.now()
            self.save(update_fields=["status", "accepted_by", "accepted_at"])
