import json
from datetime import timedelta

import pytest
from django.urls import reverse
from django.utils import timezone

from accounts.models import User
from conftest import clone, flm_entries, spr_entry
from questions.importer import import_questions
from questions.models import SKILLS, Question

from .models import Attempt, TestTemplate
from .services import AttemptError, finalize, save_answer, start_attempt
from .templatetags.content import render

@pytest.fixture
def math_quiz(db):
    """A short FE Civil quiz (the fixture name is kept from the SAT version)."""
    return TestTemplate.objects.create(name="Math quiz", section="FEC", num_questions=5, time_limit_minutes=10)


def answer_key(attempt):
    """Correct response for every item, to simulate a perfect student."""
    key = {}
    for item in attempt.items.select_related("question").prefetch_related("question__choices"):
        q = item.question
        key[item.position] = (
            next(c.label for c in q.choices.all() if c.is_correct) if q.answer_type == "MCQ" else q.accepted_answers[0]
        )
    return key


def expire(attempt):
    Attempt.objects.filter(pk=attempt.pk).update(deadline=timezone.now() - timedelta(minutes=1))


# ---------- Starting ----------

def test_start_picks_requested_number_from_section(bank, student, math_quiz):
    attempt = start_attempt(student, math_quiz)
    items = list(attempt.items.select_related("question"))
    assert len(items) == 5
    assert all(i.question.section == "FEC" for i in items)
    assert [i.position for i in items] == [1, 2, 3, 4, 5]
    # Grouped by skill in lesson order, easy to hard within each skill.
    skills = SKILLS["FLM"]
    keys = [(skills.index(i.question.skill), "EMH".index(i.question.difficulty)) for i in items]
    assert keys == sorted(keys)


def test_start_returns_existing_open_attempt(bank, student, math_quiz):
    first = start_attempt(student, math_quiz)
    assert start_attempt(student, math_quiz).pk == first.pk


def test_start_prefers_unseen_questions(bank, student, math_quiz):
    first = start_attempt(student, math_quiz)
    finalize(first)
    second = start_attempt(student, math_quiz)
    first_ids = set(first.items.values_list("question_id", flat=True))
    second_ids = set(second.items.values_list("question_id", flat=True))
    assert not first_ids & second_ids  # 25 questions, 5 per test: no repeats needed


def test_start_fails_without_enough_approved_questions(student, math_quiz):
    with pytest.raises(AttemptError):
        start_attempt(student, math_quiz)


def test_draft_questions_are_never_used(student, math_quiz):
    import_questions(flm_entries())  # imported as draft
    with pytest.raises(AttemptError):
        start_attempt(student, math_quiz)


# ---------- Answering and the deadline ----------

def test_perfect_attempt_scores_full_marks(bank, student, math_quiz):
    attempt = start_attempt(student, math_quiz)
    for position, response in answer_key(attempt).items():
        save_answer(attempt, position, response=response)
    attempt = finalize(attempt)
    assert (attempt.correct_count, attempt.total_count) == (5, 5)
    assert not attempt.timed_out


def test_blank_and_wrong_answers_score_zero(bank, student, math_quiz):
    attempt = start_attempt(student, math_quiz)
    save_answer(attempt, 1, response="99" if attempt.items.get(position=1).question.answer_type == "SPR" else "A")
    attempt = finalize(attempt)
    assert attempt.correct_count <= 1
    assert attempt.items.filter(response="", is_correct=False).count() >= 4


def test_answers_rejected_after_deadline_and_attempt_graded(bank, student, math_quiz):
    attempt = start_attempt(student, math_quiz)
    key = answer_key(attempt)
    save_answer(attempt, 1, response=key[1])
    expire(attempt)
    with pytest.raises(AttemptError, match="Time is up"):
        save_answer(attempt, 2, response=key[2])
    attempt.refresh_from_db()
    assert attempt.is_submitted and attempt.timed_out
    assert attempt.correct_count == 1  # the late answer did not count
    assert attempt.items.get(position=2).response == ""


def test_answers_rejected_after_submit(bank, student, math_quiz):
    attempt = finalize(start_attempt(student, math_quiz))
    with pytest.raises(AttemptError, match="already been submitted"):
        save_answer(attempt, 1, response="A")


def test_finalize_is_idempotent(bank, student, math_quiz):
    attempt = start_attempt(student, math_quiz)
    first = finalize(attempt)
    second = finalize(attempt)
    assert first.submitted_at == second.submitted_at


# FE numeric entry allows up to 12 characters of digits, ".", "/" and "-".
@pytest.mark.parametrize("bad", ["E", "1234567890123", "$5", "1,000", "12 m"])
def test_invalid_responses_rejected(bank, student, bad):
    import_questions([spr_entry("FLM-9001")], status=Question.Status.APPROVED)
    template = TestTemplate.objects.create(name="t", section="FEC", num_questions=26, time_limit_minutes=10)
    attempt = start_attempt(student, template)
    position = next(i.position for i in attempt.items.select_related("question")
                    if (i.question.answer_type == "MCQ") == (bad == "E"))
    with pytest.raises(AttemptError):
        save_answer(attempt, position, response=bad)


def test_flag_does_not_touch_response(bank, student, math_quiz):
    attempt = start_attempt(student, math_quiz)
    save_answer(attempt, 1, response=answer_key(attempt)[1])
    save_answer(attempt, 1, flagged=True)
    item = attempt.items.get(position=1)
    assert item.flagged and item.response


# ---------- Views ----------

def test_full_flow_through_views(client, bank, student, math_quiz):
    client.force_login(student)
    response = client.post(reverse("exams:start", args=[math_quiz.pk]))
    attempt = Attempt.objects.get(user=student)
    assert response.url == reverse("exams:take", args=[attempt.pk])

    page = client.get(response.url).content.decode()
    assert page.count('class="question') == 5
    # The page must not leak answers.
    for item in attempt.items.select_related("question").prefetch_related("question__choices"):
        assert item.question.explanation not in page
        for c in item.question.choices.all():
            assert not c.rationale or c.rationale not in page

    url = reverse("exams:answer", args=[attempt.pk])
    for position, value in answer_key(attempt).items():
        r = client.post(url, json.dumps({"position": position, "response": value}), content_type="application/json")
        assert r.status_code == 200 and r.json()["ok"]

    r = client.post(reverse("exams:submit", args=[attempt.pk]))
    assert r.url == reverse("exams:results", args=[attempt.pk])
    results = client.get(r.url).content.decode()
    assert "5<span" in results and "100% correct" in results


def test_answer_after_deadline_returns_409_with_redirect(client, bank, student, math_quiz):
    client.force_login(student)
    attempt = start_attempt(student, math_quiz)
    expire(attempt)
    r = client.post(reverse("exams:answer", args=[attempt.pk]),
                    json.dumps({"position": 1, "response": "A"}), content_type="application/json")
    assert r.status_code == 409
    assert r.json()["redirect"] == reverse("exams:results", args=[attempt.pk])


def test_opening_expired_attempt_shows_results(client, bank, student, math_quiz):
    client.force_login(student)
    attempt = start_attempt(student, math_quiz)
    expire(attempt)
    r = client.get(reverse("exams:take", args=[attempt.pk]))
    assert r.url == reverse("exams:results", args=[attempt.pk])
    attempt.refresh_from_db()
    assert attempt.timed_out


def test_other_users_cannot_see_or_answer_attempt(client, bank, student, math_quiz):
    attempt = start_attempt(student, math_quiz)
    other = User.objects.create_user("other", "other@example.com", "pw-for-tests-123")
    client.force_login(other)
    assert client.get(reverse("exams:take", args=[attempt.pk])).status_code == 404
    assert client.get(reverse("exams:results", args=[attempt.pk])).status_code == 404
    r = client.post(reverse("exams:answer", args=[attempt.pk]),
                    json.dumps({"position": 1, "response": "A"}), content_type="application/json")
    assert r.status_code == 404


def test_login_required(client, math_quiz):
    r = client.get(reverse("exams:dashboard"))
    assert r.status_code == 302 and reverse("login") in r.url


def test_dashboard_hides_unavailable_tests_from_students(client, student, math_quiz):
    client.force_login(student)
    assert "Math quiz" not in client.get(reverse("exams:dashboard")).content.decode()


# ---------- Content rendering ----------

def test_render_keeps_math_delimiters_and_tables():
    html = render("**Text 1**\n\nSolve \\(x^2 < 4\\).\n\n| a | b |\n|---|---|\n| 1 | 2 |")
    assert "<strong>Text 1</strong>" in html
    assert "\\(x^2 &lt; 4\\)" in html
    assert "<table>" in html


def test_render_inline_strips_paragraph():
    assert render("\\(\\frac{1}{2}\\)", inline=True) == "\\(\\frac{1}{2}\\)"


def test_auto_submit_is_labeled_timed_out(client, bank, student, math_quiz):
    client.force_login(student)
    attempt = start_attempt(student, math_quiz)
    client.post(reverse("exams:submit", args=[attempt.pk]), {"auto": "1"})
    attempt.refresh_from_db()
    assert attempt.is_submitted and attempt.timed_out


# ---------- Fixed practice exams ----------

def test_practice_exam_uses_only_its_own_question_set(bank, student):
    """A PX exam gets exactly its set; subject quizzes and the general bank never see PX questions."""
    px = [clone(e, f"PX9-{i + 1:04d}", question_set="PX9") for i, e in enumerate(flm_entries()[:6])]
    import_questions(px, status=Question.Status.APPROVED)
    exam = TestTemplate.objects.create(name="PX9", section="FEC", question_set="PX9", num_questions=6, time_limit_minutes=18)
    quiz = TestTemplate.objects.create(name="Fluids", section="FEC", domain="FLM", num_questions=5, time_limit_minutes=10)
    assert {q.external_id for q in exam.question_pool()} == {e["id"] for e in px}
    assert not quiz.question_pool().filter(question_set="PX9").exists()
    attempt = start_attempt(student, exam)
    assert sorted(i.question.external_id for i in attempt.items.all()) == sorted(e["id"] for e in px)


def test_skill_practice_leaves_out_practice_exam_questions(bank, student):
    from .services import start_skill_practice
    TestTemplate.objects.create(name="Skill", kind="skill", section="FEC", num_questions=40, time_limit_minutes=30)
    skill = flm_entries()[0]["skill"]
    px = [clone(e, f"PX9-{i + 1:04d}", question_set="PX9") for i, e in enumerate(flm_entries()) if e["skill"] == skill]
    import_questions(px, status=Question.Status.APPROVED)
    attempt = start_skill_practice(student, skill)
    assert not attempt.items.filter(question__question_set="PX9").exists()


@pytest.mark.django_db
def test_the_four_practice_exams_exist():
    exams = {t.question_set: (t.num_questions, t.time_limit_minutes) for t in TestTemplate.objects.exclude(question_set="")}
    assert exams == {"PX1": (50, 150), "PX2": (50, 150), "PX3": (20, 60), "PX4": (20, 60)}
