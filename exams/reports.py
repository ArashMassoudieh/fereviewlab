"""Class-wide statistics for instructors: how students did on each question and subtopic.

Only submitted attempts by non-staff users count, so instructors trying the quizzes
don't skew the numbers.
"""

from collections import Counter, defaultdict
from dataclasses import dataclass, field

from django.db.models import Count, Q

from questions.models import DOMAINS, Question

from .models import AttemptItem

SORTS = {
    "hardest": lambda r: (r.percent, -r.seen),
    "easiest": lambda r: (-r.percent, -r.seen),
    "most_seen": lambda r: (-r.seen, r.percent),
    "id": lambda r: r.question.external_id,
}


@dataclass
class QuestionRow:
    question: Question
    seen: int
    correct: int
    picks: Counter = field(default_factory=Counter)  # choice label → times chosen; "" = left blank

    @property
    def percent(self):
        return round(100 * self.correct / self.seen)

    @property
    def blank(self):
        return self.picks.get("", 0)

    @property
    def choices(self):
        """Each choice with how many students picked it, for the distractor breakdown."""
        return [{"choice": c, "count": self.picks.get(c.label, 0),
                 "percent": round(100 * self.picks.get(c.label, 0) / self.seen)}
                for c in self.question.choices.all()]

    @property
    def top_wrong(self):
        """The wrong choice picked most often (with its named mistake), if anyone picked one."""
        wrong = [c for c in self.choices if not c["choice"].is_correct and c["count"]]
        return max(wrong, key=lambda c: c["count"]) if wrong else None


@dataclass
class SkillRow:
    domain: str
    skill: str
    seen: int
    correct: int

    @property
    def percent(self):
        return round(100 * self.correct / self.seen)

    @property
    def subject(self):
        return DOMAINS.get(self.domain, self.domain)


def graded_items(domain=None, since=None, users=None):
    """Answers from submitted attempts: by the given users, or by all non-staff users when users is None."""
    items = AttemptItem.objects.filter(attempt__submitted_at__isnull=False)
    items = items.filter(attempt__user__in=users) if users is not None else items.filter(attempt__user__is_staff=False)
    if domain:
        items = items.filter(question__domain=domain)
    if since:
        items = items.filter(attempt__submitted_at__date__gte=since)
    return items


def question_report(domain=None, since=None, sort="hardest", min_seen=1, users=None):
    """Per-question rows (with the answer each student picked) and per-subtopic totals."""
    items = graded_items(domain, since, users)
    totals = {
        row["question_id"]: row
        for row in items.values("question_id").annotate(seen=Count("id"), correct=Count("id", filter=Q(is_correct=True)))
        if row["seen"] >= min_seen
    }
    picks = defaultdict(Counter)
    for row in items.filter(question_id__in=totals).values("question_id", "response").annotate(n=Count("id")):
        picks[row["question_id"]][row["response"].strip().upper()] += row["n"]
    questions = Question.objects.filter(pk__in=totals).prefetch_related("choices")
    rows = [QuestionRow(q, totals[q.pk]["seen"], totals[q.pk]["correct"], picks[q.pk]) for q in questions]
    rows.sort(key=SORTS.get(sort, SORTS["hardest"]))

    skills = [
        SkillRow(r["question__domain"], r["question__skill"], r["seen"], r["correct"])
        for r in items.values("question__domain", "question__skill")
        .annotate(seen=Count("id"), correct=Count("id", filter=Q(is_correct=True)))
    ]
    skills.sort(key=lambda s: (s.percent, s.domain, s.skill))
    students = items.values("attempt__user").distinct().count()
    attempts = items.values("attempt").distinct().count()
    return {"rows": rows, "skills": skills, "students": students, "attempts": attempts}


SORT_CHOICES = [("hardest", "Lowest % correct"), ("easiest", "Highest % correct"), ("most_seen", "Most answered"), ("id", "Question ID")]


def report_view_context(params, users=None):
    """Read the report filters from a GET query and build the page context (shared by staff and instructors)."""
    from datetime import date

    domain = params.get("subject") or ""
    domain = domain if domain in DOMAINS else ""
    try:
        since = date.fromisoformat(params.get("since", ""))
    except ValueError:
        since = None
    sort = params.get("sort") if params.get("sort") in SORTS else "hardest"
    try:
        min_seen = max(1, int(params.get("min_seen", 1)))
    except ValueError:
        min_seen = 1
    report = question_report(domain or None, since, sort, min_seen, users)
    subjects = Question.objects.values_list("domain", flat=True).distinct()
    return {
        **report,
        "subjects": sorted(((d, DOMAINS[d]) for d in set(subjects) if d in DOMAINS), key=lambda s: s[1]),
        "subject": domain, "since": since, "sort": sort, "min_seen": min_seen, "sorts": SORT_CHOICES,
    }
