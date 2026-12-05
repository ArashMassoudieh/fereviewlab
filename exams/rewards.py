"""Points, levels, streaks, badges, and score trends.

Everything is derived from a student's finished attempts, replayed in order,
so rewards can never drift out of sync with the data and apply to past tests
too. Replaying also tells us exactly what each attempt earned, which the
results page uses to celebrate.
"""

from dataclasses import dataclass, field
from datetime import timedelta
from zoneinfo import ZoneInfo

from django.conf import settings
from django.db.models import Count, Q
from django.utils import timezone

from . import catalog
from .models import Attempt

POINTS_PER_CORRECT = 10
POINTS_FOR_FINISHING = 25
POINTS_FOR_PERFECT = 50
POINTS_FOR_PERSONAL_BEST = 30
FULL_LENGTH_MIN_QUESTIONS = 20


@dataclass(frozen=True)
class Badge:
    key: str
    icon: str
    name: str
    description: str


BADGES = [
    Badge("first_test", "🎯", "First Steps", "Finish your first practice test"),
    Badge("tests_5", "📘", "Warming Up", "Finish 5 practice tests"),
    Badge("tests_10", "📚", "Dedicated", "Finish 10 practice tests"),
    Badge("tests_25", "🏛️", "Test Machine", "Finish 25 practice tests"),
    Badge("streak_3", "🔥", "On a Roll", "Practice 3 days in a row"),
    Badge("streak_7", "⚡", "Week Warrior", "Practice 7 days in a row"),
    Badge("streak_30", "🌟", "Unstoppable", "Practice 30 days in a row"),
    Badge("correct_100", "✅", "Century", "Answer 100 questions correctly"),
    Badge("perfect", "💯", "Flawless", "Get every question right on a test"),
    Badge("personal_best", "📈", "New Personal Best", "Reach a new high score in a section"),
    Badge("comeback", "🚀", "Comeback", "Make a big jump in a section score in one test"),
    Badge("both_sections", "⚖️", "Well-Rounded", "Finish a test in every section"),
    Badge("full_length", "⏱️", "Full Length", "Finish a full-length section"),
]
COMEBACK_JUMP = 0.5  # ability units (6 readiness points)


def badges_for(exam):
    """Every badge for an exam: the shared ones plus two score badges on its scale."""
    (low, low_name, low_icon), (high, high_name, high_icon) = exam.score_badges
    return BADGES + [
        Badge("score_tier1", low_icon, low_name, f"Reach a section score of {low}"),
        Badge("score_tier2", high_icon, high_name, f"Reach a section score of {high}"),
    ]

# Points needed to reach each level: 0, 100, 300, 600, 1000, 1500, ...
def level_threshold(level):
    return 50 * (level - 1) * level


def level_for(points):
    level = 1
    while points >= level_threshold(level + 1):
        level += 1
    return level


@dataclass
class AttemptReward:
    """What one finished attempt earned."""

    attempt_id: int
    points: int = 0
    breakdown: list = field(default_factory=list)  # [(label, points)]
    new_badges: list = field(default_factory=list)
    personal_best: bool = False
    previous_best: int | None = None
    section: str = ""
    score: int | None = None          # section score (0-600) after this test
    score_change: int | None = None   # vs. the previous test in the same section
    streak_after: int = 0
    level_before: int = 1
    level_after: int = 1


@dataclass
class Progress:
    points: int = 0
    tests: int = 0
    answered: int = 0
    correct: int = 0
    current_streak: int = 0
    best_streak: int = 0
    practiced_today: bool = False
    earned: dict = field(default_factory=dict)  # badge key -> datetime
    per_attempt: dict = field(default_factory=dict)  # attempt id -> AttemptReward
    trend: list = field(default_factory=list)
    active_days: set = field(default_factory=set)
    exam: object = None
    section_scores: dict = field(default_factory=dict)   # section -> latest score
    section_changes: dict = field(default_factory=dict)  # section -> change at the latest test

    @property
    def level(self):
        return level_for(self.points)

    @property
    def level_floor(self):
        return level_threshold(self.level)

    @property
    def next_level_at(self):
        return level_threshold(self.level + 1)

    @property
    def level_percent(self):
        span = self.next_level_at - self.level_floor
        return round(100 * (self.points - self.level_floor) / span)

    @property
    def points_to_next_level(self):
        return self.next_level_at - self.points

    @property
    def accuracy(self):
        return round(100 * self.correct / self.answered) if self.answered else None

    def badges(self):
        """Every badge, earned ones first (newest first), then locked ones."""
        by_key = {b.key: b for b in badges_for(self.exam)}
        earned = sorted(
            ({"badge": by_key[k], "earned_at": at, "earned": True} for k, at in self.earned.items()),
            key=lambda b: b["earned_at"], reverse=True,
        )
        locked = [{"badge": b, "earned": False} for b in by_key.values() if b.key not in self.earned]
        return earned + locked

    def calendar(self, weeks=5, today=None):
        """Last few weeks as rows of 7 days (Mon-Sun), marking days with practice."""
        today = today or local_date(timezone.now())
        start = today - timedelta(days=today.weekday() + 7 * (weeks - 1))
        return [
            [
                {"date": day, "active": day in self.active_days, "future": day > today, "today": day == today}
                for day in (start + timedelta(days=w * 7 + d) for d in range(7))
            ]
            for w in range(weeks)
        ]


def local_date(dt):
    return dt.astimezone(ZoneInfo(settings.STUDENT_TIME_ZONE)).date()


def progress_for(user, exam=catalog.FE, now=None):
    """Replay a user's finished attempts on one exam and compute all rewards."""
    attempts = (
        Attempt.objects.filter(user=user, submitted_at__isnull=False, template__section__in=exam.sections)
        .select_related("template")
        .annotate(answered=Count("items", filter=~Q(items__response="")))
        .order_by("submitted_at")
    )
    p = Progress(exam=exam)
    badge_by_key = {b.key: b for b in badges_for(exam)}
    (tier1, *_), (tier2, *_) = exam.score_badges
    best_score = {}
    last_score = {}
    last_theta = {}
    sections_done = set()
    streak = 0
    last_day = None

    def earn(key, attempt, reward):
        if key not in p.earned:
            p.earned[key] = attempt.submitted_at
            reward.new_badges.append(badge_by_key[key])

    for a in attempts:
        section = a.template.section
        r = AttemptReward(attempt_id=a.pk, level_before=p.level, section=section, score=a.score_after)
        percent = a.percent or 0

        # Streak (by the student's calendar day).
        day = local_date(a.submitted_at)
        if last_day is None or day - last_day > timedelta(days=1):
            streak = 1
        elif day - last_day == timedelta(days=1):
            streak += 1
        last_day = day
        p.active_days.add(day)
        p.best_streak = max(p.best_streak, streak)
        r.streak_after = streak

        # Points.
        r.breakdown.append(("Finished a test", POINTS_FOR_FINISHING))
        if a.correct_count:
            r.breakdown.append((f"{a.correct_count} correct × {POINTS_PER_CORRECT}", a.correct_count * POINTS_PER_CORRECT))
        if a.total_count and a.correct_count == a.total_count:
            r.breakdown.append(("Perfect score", POINTS_FOR_PERFECT))
            earn("perfect", a, r)
        if a.score_after is not None:
            previous_best, previous = best_score.get(section), last_score.get(section)
            if previous is not None:
                r.score_change = a.score_after - previous
                if a.theta_after is not None and a.theta_after - last_theta.get(section, a.theta_after) >= COMEBACK_JUMP:
                    earn("comeback", a, r)
            if previous_best is not None and a.score_after > previous_best:
                r.personal_best = True
                r.previous_best = previous_best
                r.breakdown.append(("New high score", POINTS_FOR_PERSONAL_BEST))
                earn("personal_best", a, r)
            for threshold, key in ((tier1, "score_tier1"), (tier2, "score_tier2")):
                if a.score_after >= threshold:
                    earn(key, a, r)
            best_score[section] = max(a.score_after, previous_best or 0)
            last_score[section] = a.score_after
            if a.theta_after is not None:
                last_theta[section] = a.theta_after
            p.section_scores[section] = a.score_after
            p.section_changes[section] = r.score_change
        r.points = sum(points for _, points in r.breakdown)

        p.points += r.points
        p.tests += 1
        p.answered += a.answered
        p.correct += a.correct_count or 0

        # Badges.
        for count, key in ((1, "first_test"), (5, "tests_5"), (10, "tests_10"), (25, "tests_25")):
            if p.tests >= count:
                earn(key, a, r)
        for days, key in ((3, "streak_3"), (7, "streak_7"), (30, "streak_30")):
            if streak >= days:
                earn(key, a, r)
        if p.correct >= 100:
            earn("correct_100", a, r)
        sections_done.add(a.template.section)
        if len(sections_done) == len(exam.sections):
            earn("both_sections", a, r)
        if a.total_count >= FULL_LENGTH_MIN_QUESTIONS:
            earn("full_length", a, r)

        r.level_after = p.level
        p.per_attempt[a.pk] = r
        p.trend.append({
            "id": a.pk,
            "date": local_date(a.submitted_at).isoformat(),
            "section": a.template.section,
            "test": a.title,
            "percent": percent,
            "correct": f"{a.correct_count}/{a.total_count}",
            "score": a.score_after,
        })

    # The streak only counts as current if the student practiced today or yesterday.
    today = local_date(now or timezone.now())
    p.practiced_today = last_day == today
    p.current_streak = streak if last_day and today - last_day <= timedelta(days=1) else 0
    return p
