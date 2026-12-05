from datetime import timedelta

from django.conf import settings
from django.db import models
from django.utils import timezone

from questions.models import DOMAINS, Question

# Extra time allowed after the deadline for an answer already in flight.
SUBMIT_GRACE = timedelta(seconds=5)


class TestTemplate(models.Model):
    """A kind of test students can start, e.g. "Math module: 22 questions, 35 minutes"."""

    class Kind(models.TextChoices):
        STANDARD = "standard", "Standard test"
        SKILL = "skill", "Skill practice"

    name = models.CharField(max_length=100)
    kind = models.CharField(
        max_length=10, choices=Kind.choices, default=Kind.STANDARD,
        help_text="Skill practice templates set the length and timing for \"Practice this skill\" quizzes.",
    )
    description = models.CharField(max_length=255, blank=True)
    section = models.CharField(max_length=4, choices=Question.Section.choices)
    domain = models.CharField(
        max_length=4, choices=list(DOMAINS.items()), blank=True,
        help_text="Limit the test to one subject (e.g. the Fluid Mechanics quiz). Blank = whole exam.",
    )
    question_set = models.CharField(
        max_length=4, blank=True,
        help_text="Fixed practice exam: use only the questions of this set (e.g. PX1). Blank = the regular bank.",
    )
    num_questions = models.PositiveSmallIntegerField()
    time_limit_minutes = models.PositiveSmallIntegerField()
    is_active = models.BooleanField(default=True)
    sort_order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "name"]

    def __str__(self):
        return self.name

    def question_pool(self):
        pool = Question.objects.filter(
            section=self.section, status=Question.Status.APPROVED, question_set=self.question_set,
        )
        return pool.filter(domain=self.domain) if self.domain else pool

    def available_question_count(self):
        return self.question_pool().count()

    def has_enough_questions(self):
        return self.available_question_count() >= self.num_questions


class Attempt(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, related_name="attempts", on_delete=models.CASCADE)
    template = models.ForeignKey(TestTemplate, related_name="attempts", on_delete=models.PROTECT)
    started_at = models.DateTimeField(default=timezone.now)
    deadline = models.DateTimeField()
    skill = models.CharField(max_length=120, blank=True, help_text="Set for skill practice quizzes.")
    submitted_at = models.DateTimeField(null=True, blank=True)
    timed_out = models.BooleanField(default=False, help_text="Submitted automatically when time ran out.")
    correct_count = models.PositiveSmallIntegerField(null=True, blank=True)
    total_count = models.PositiveSmallIntegerField(default=0)
    # The student's section proficiency right after this test (see exams/proficiency.py).
    theta_after = models.FloatField(null=True, blank=True)
    score_after = models.PositiveSmallIntegerField(null=True, blank=True, help_text="FE readiness, 0-100.")

    class Meta:
        ordering = ["-started_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["user"],
                condition=models.Q(submitted_at__isnull=True),
                name="one_open_attempt_per_user",
            )
        ]

    def __str__(self):
        return f"{self.user} · {self.template} · {self.started_at:%Y-%m-%d %H:%M}"

    @property
    def title(self):
        return f"Skill practice: {self.skill}" if self.skill else self.template.name

    @property
    def is_submitted(self):
        return self.submitted_at is not None

    def is_past_deadline(self, now=None):
        return (now or timezone.now()) > self.deadline + SUBMIT_GRACE

    def seconds_remaining(self, now=None):
        return max(0, int((self.deadline - (now or timezone.now())).total_seconds()))

    @property
    def minutes_remaining(self):
        return -(-self.seconds_remaining() // 60)  # round up

    @property
    def percent(self):
        if self.correct_count is None or not self.total_count:
            return None
        return round(100 * self.correct_count / self.total_count)


class AttemptItem(models.Model):
    attempt = models.ForeignKey(Attempt, related_name="items", on_delete=models.CASCADE)
    question = models.ForeignKey(Question, related_name="attempt_items", on_delete=models.PROTECT)
    position = models.PositiveSmallIntegerField()  # 1-based order shown to the student
    response = models.CharField(max_length=20, blank=True)
    flagged = models.BooleanField(default=False)
    is_correct = models.BooleanField(null=True, blank=True)  # set when the attempt is graded
    answered_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["position"]
        constraints = [
            models.UniqueConstraint(fields=["attempt", "position"], name="unique_item_position"),
            models.UniqueConstraint(fields=["attempt", "question"], name="unique_item_question"),
        ]

    def __str__(self):
        return f"{self.attempt_id} #{self.position}"
