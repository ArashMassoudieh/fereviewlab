"""What an instructor sees about each student who joined their class.

Built from the same calculations as the student's own home page
(skill_stats for scores and weak skills, progress_for for tests and streaks),
so instructor and student always see the same numbers. Only call these for
students returned by visible_students().
"""

from dataclasses import dataclass, field
from datetime import timedelta

from django.utils import timezone

from exams.catalog import EXAMS
from exams.rewards import local_date, progress_for
from exams.services import skill_stats

SORTS = {
    "name": ("Name", lambda s: s.name.lower()),
    "readiness": ("Lowest readiness first", lambda s: (s.score is None, s.score or 0, s.name.lower())),
    "inactive": ("Least recently active first", lambda s: (s.last_active is not None, s.last_active or 0, s.name.lower())),
    "tests": ("Fewest tests first", lambda s: (s.tests, s.name.lower())),
}


@dataclass
class StudentSummary:
    enrollment: object
    student: object
    score: int | None = None          # FE readiness now (0-100), None before the first scored test
    change: int | None = None         # change at the latest scored test
    tests: int = 0
    answered: int = 0
    accuracy: int | None = None
    current_streak: int = 0
    last_active: object = None        # date of the latest finished test
    needs_work: list = field(default_factory=list)  # skill dicts from skill_stats, biggest gap first

    @property
    def name(self):
        s = self.student
        return s.get_full_name() or s.first_name or s.username

    @property
    def needs_work_names(self):
        return [w["name"] for w in self.needs_work]

    @property
    def on_track(self):
        exam = EXAMS[self.enrollment.course.exam]
        return self.score is not None and self.score >= exam.score_badges[0][0]


def _overall(sections, exam):
    """One headline score: the section score, or the composite average for multi-section exams."""
    codes = exam.composite_sections or exam.sections
    scores = [s["score"] for s in sections if s["code"] in codes]
    if not scores or any(s is None for s in scores):
        return None
    return round(sum(scores) / len(scores))


def summarize(enrollment):
    exam = EXAMS[enrollment.course.exam]
    student = enrollment.student
    sections, needs_work = skill_stats(student, sections=exam.sections)
    progress = progress_for(student, exam)
    changes = [progress.section_changes.get(c) for c in exam.sections]
    return StudentSummary(
        enrollment=enrollment,
        student=student,
        score=_overall(sections, exam),
        change=changes[0] if len(changes) == 1 else None,
        tests=progress.tests,
        answered=progress.answered,
        accuracy=progress.accuracy,
        current_streak=progress.current_streak,
        last_active=max(progress.active_days) if progress.active_days else None,
        needs_work=needs_work,
    )


def class_summaries(course, sort="name"):
    summaries = [summarize(e) for e in course.active_enrollments()]
    summaries.sort(key=SORTS.get(sort, SORTS["name"])[1])
    return summaries


def class_totals(summaries, today=None):
    today = today or local_date(timezone.now())  # same calendar as the students' streaks
    scored = [s.score for s in summaries if s.score is not None]
    week_ago = today - timedelta(days=7)
    return {
        "joined": len(summaries),
        "average": round(sum(scored) / len(scored)) if scored else None,
        "on_track": sum(s.on_track for s in summaries),
        "active_week": sum(1 for s in summaries if s.last_active and s.last_active > week_ago),
        "no_tests": sum(1 for s in summaries if not s.tests),
    }
