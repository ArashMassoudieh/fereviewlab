import pytest
from django.urls import reverse

from conftest import flm_entries, other_domain_entries
from accounts.models import User
from questions.importer import import_questions
from questions.models import Question

from .models import TestTemplate
from .services import AttemptError, finalize, start_skill_practice

@pytest.fixture
def bank(db):
    """The Fluid Mechanics bank (skills of 4, 5, 8 and 8 questions) plus 12 Statics questions."""
    entries = flm_entries() + other_domain_entries("STAT", "Static friction", 12, "STAT")
    import_questions(entries, status=Question.Status.APPROVED)


def skill_with_at_least(n, section="FEC"):
    counts = {}
    for skill in Question.objects.filter(section=section).values_list("skill", flat=True):
        counts[skill] = counts.get(skill, 0) + 1
    return next(s for s, c in sorted(counts.items(), key=lambda kv: -kv[1]) if c >= n)


def test_skill_practice_uses_only_that_skill(bank, student):
    skill = skill_with_at_least(10)  # the FE skill-practice template asks 10 questions
    attempt = start_skill_practice(student, skill)
    skills = set(attempt.items.values_list("question__skill", flat=True))
    assert skills == {skill}
    assert attempt.items.count() == attempt.template.num_questions == 10 and attempt.skill == skill
    assert attempt.title == f"Skill practice: {skill}"
    assert attempt.template.kind == TestTemplate.Kind.SKILL


def test_small_skill_gets_shorter_quiz_and_time(bank, student):
    counts = {}
    for skill in Question.objects.values_list("skill", flat=True):
        counts[skill] = counts.get(skill, 0) + 1
    skill = next(s for s, c in counts.items() if 3 <= c < 8)
    attempt = start_skill_practice(student, skill)
    n = counts[skill]
    template = attempt.template
    assert attempt.items.count() == n
    minutes = (attempt.deadline - attempt.started_at).total_seconds() / 60
    assert minutes == max(1, round(template.time_limit_minutes * n / template.num_questions))


def test_skill_practice_errors(bank, student):
    with pytest.raises(AttemptError, match="Unknown skill"):
        start_skill_practice(student, "Juggling")
    small = "Flow measurement"
    Question.objects.filter(skill=small).exclude(pk__in=Question.objects.filter(skill=small)[:2]).update(status="draft")
    with pytest.raises(AttemptError, match="enough"):
        start_skill_practice(student, small)


def test_skill_practice_counts_toward_scores(bank, student):
    attempt = finalize(start_skill_practice(student, skill_with_at_least(8)))
    assert attempt.score_after is not None


def test_practice_button_flow(client, bank, student):
    client.force_login(student)
    skill = skill_with_at_least(8)
    r = client.post(reverse("exams:practice_skill"), {"skill": skill})
    assert r.status_code == 302 and "/tests/attempt/" in r.url
    page = client.get(r.url).content.decode()
    assert f"Skill practice: {skill}" in page


def test_skill_templates_are_not_listed_or_startable_directly(client, bank, student):
    client.force_login(student)
    skill_template = TestTemplate.objects.filter(kind=TestTemplate.Kind.SKILL).first()
    assert skill_template.name not in client.get(reverse("exams:dashboard")).content.decode()
    assert skill_template.name not in client.get("/").content.decode()
    r = client.post(reverse("exams:start", args=[skill_template.pk]), follow=True)
    assert b"not available" in r.content


def answer_all(attempt, correct):
    """Answer every question in an attempt right or wrong, then grade it."""
    from .services import save_answer
    for item in attempt.items.select_related("question").prefetch_related("question__choices"):
        q = item.question
        if q.answer_type == "MCQ":
            right = next(c.label for c in q.choices.all() if c.is_correct)
            wrong = next(c.label for c in q.choices.all() if not c.is_correct)
            save_answer(attempt, item.position, response=right if correct else wrong)
        else:
            save_answer(attempt, item.position, response=q.accepted_answers[0] if correct else "99999")
    return finalize(attempt)


def test_practice_reuses_past_mistakes_up_to_the_review_share(bank, student):
    import math
    from .services import REVIEW_SHARE
    skill = skill_with_at_least(9)
    pool_size = Question.objects.filter(skill=skill, status="approved").count()
    first = answer_all(start_skill_practice(student, skill), correct=False)
    missed = set(first.items.values_list("question_id", flat=True))
    second = start_skill_practice(student, skill)
    ids = list(second.items.values_list("question_id", flat=True))
    review_slots = math.ceil(len(ids) * REVIEW_SHARE)
    new_ids = set(ids) - missed
    # New questions fill the non-review slots as far as the skill's pool allows...
    assert len(new_ids) == min(len(ids) - review_slots, pool_size - len(missed))
    # ...and the rest are the student's own past mistakes.
    assert len(ids) - len(new_ids) >= review_slots


def test_weak_skills_quiz_targets_the_weak_skills(bank, student):
    from .services import skill_stats, start_weak_skills_practice
    weak = skill_with_at_least(8)
    # Missing everything in one skill opens a gap below the section score.
    answer_all(start_skill_practice(student, weak), correct=False)
    _, needs_work = skill_stats(student)
    assert weak in [s["name"] for s in needs_work if s["section_code"] == "FEC"]
    quiz = start_weak_skills_practice(student, "FEC")
    skills = set(quiz.items.values_list("question__skill", flat=True))
    assert skills <= {s["name"] for s in needs_work if s["section_code"] == "FEC"}
    assert quiz.skill == "your weakest FE Civil skills"


def test_weak_skills_quiz_needs_weak_skills(bank, student):
    from .services import start_weak_skills_practice
    with pytest.raises(AttemptError, match="No weak skills"):
        start_weak_skills_practice(student, "FEC")
