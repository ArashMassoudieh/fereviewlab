import pytest
from django.urls import reverse

from accounts.models import User

from .models import TestTemplate
from .reports import question_report
from .services import finalize, save_answer, start_attempt

pytestmark = pytest.mark.django_db


@pytest.fixture
def quiz(bank):
    return TestTemplate.objects.create(name="Fluid Mechanics quiz", section="FEC", domain="FLM",
                                       num_questions=25, time_limit_minutes=75)


def take(user, quiz, pick):
    """Take the quiz, answering each question with pick(choices) (a label, or "" to skip)."""
    attempt = start_attempt(user, quiz)
    for item in attempt.items.select_related("question").prefetch_related("question__choices"):
        save_answer(attempt, item.position, response=pick(list(item.question.choices.all())))
    return finalize(attempt)


def right(choices):
    return next(c.label for c in choices if c.is_correct)


def first_wrong(choices):
    return next(c.label for c in choices if not c.is_correct)


def last_wrong(choices):
    return [c.label for c in choices if not c.is_correct][-1]


def students(n):
    return [User.objects.create_user(f"s{i}", f"s{i}@example.com", "pw-for-tests-123") for i in range(n)]


def test_report_counts_answers_and_the_most_common_mistake(quiz):
    a, b, c = students(3)
    take(a, quiz, right)
    take(b, quiz, first_wrong)
    take(c, quiz, first_wrong)
    staff = User.objects.create_user("prof", "prof@example.com", "pw-for-tests-123", is_staff=True)
    take(staff, quiz, last_wrong)  # instructors' own tries are left out

    report = question_report("FLM")
    assert report["students"] == 3 and report["attempts"] == 3 and len(report["rows"]) == 25
    row = report["rows"][0]
    assert (row.seen, row.correct, row.percent) == (3, 1, 33)
    picks = {c["choice"].label: c["count"] for c in row.choices}
    assert sum(picks.values()) == 3 and picks[right(row.question.choices.all())] == 1
    worst = row.top_wrong
    assert worst["count"] == 2 and worst["choice"].label == first_wrong(row.question.choices.all())
    assert worst["choice"].rationale  # the named mistake is shown
    assert all(s.seen == s.correct * 3 for s in report["skills"])


def test_report_sorts_and_filters(quiz):
    (a,) = students(1)
    # Right on the first question shown, wrong on the rest.
    attempt = start_attempt(a, quiz)
    items = list(attempt.items.select_related("question").prefetch_related("question__choices"))
    for item in items:
        choices = list(item.question.choices.all())
        save_answer(attempt, item.position, response=right(choices) if item.position == 1 else first_wrong(choices))
    finalize(attempt)
    easy = items[0].question
    assert question_report("FLM", sort="easiest")["rows"][0].question == easy
    assert question_report("FLM", sort="hardest")["rows"][-1].question == easy
    assert question_report("WRE")["rows"] == []
    assert question_report("FLM", min_seen=2)["rows"] == []
    from datetime import timedelta
    from django.utils import timezone
    today = timezone.localdate()
    assert len(question_report("FLM", since=today)["rows"]) == 25
    assert question_report("FLM", since=today + timedelta(days=1))["rows"] == []


def test_blank_answers_are_counted_as_blank(quiz):
    (a,) = students(1)
    take(a, quiz, lambda choices: "")
    row = question_report("FLM")["rows"][0]
    assert row.blank == 1 and row.correct == 0 and row.top_wrong is None


def test_only_staff_can_open_the_report(client, quiz, student):
    url = reverse("exams:class_report")
    assert client.get(url).status_code == 302
    client.force_login(student)
    assert client.get(url).status_code == 302
    take(student, quiz, first_wrong)
    staff = User.objects.create_user("prof", "prof@example.com", "pw-for-tests-123", is_staff=True)
    client.force_login(staff)
    page = client.get(url, {"subject": "FLM", "sort": "hardest", "since": "not-a-date", "min_seen": "x"}).content.decode()
    assert "Class report" in page and "Most common wrong answer" in page and "1</strong> student" in page
    assert client.get("/").content.decode().count(url) == 1  # the menu links to it for staff
