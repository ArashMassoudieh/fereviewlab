import json
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import pytest
from django.urls import reverse

from accounts.models import User
from questions.models import QuestionReport

from .models import Attempt, TestTemplate
from .rewards import level_for, level_threshold, progress_for
from .services import finalize, save_answer, start_attempt

NY = ZoneInfo("America/New_York")


@pytest.fixture
def quiz(db):
    return TestTemplate.objects.create(name="Mixed quiz", section="FEC", num_questions=5, time_limit_minutes=10)


def take(student, template, correct, when):
    """Finish a test with `correct` right answers, submitted at local time `when`."""
    attempt = start_attempt(student, template)
    items = list(attempt.items.select_related("question").prefetch_related("question__choices"))
    for item in items[:correct]:
        q = item.question
        answer = next(c.label for c in q.choices.all() if c.is_correct) if q.answer_type == "MCQ" else q.accepted_answers[0]
        save_answer(attempt, item.position, response=answer)
    attempt = finalize(attempt)
    Attempt.objects.filter(pk=attempt.pk).update(submitted_at=when)
    return attempt


def day(n, hour=15):
    return datetime(2026, 10, 1, hour, tzinfo=NY) + timedelta(days=n)


def test_levels():
    assert [level_threshold(n) for n in (1, 2, 3, 4)] == [0, 100, 300, 600]
    assert level_for(0) == 1 and level_for(99) == 1 and level_for(100) == 2 and level_for(300) == 3


def test_no_history(student):
    p = progress_for(student)
    assert p.points == 0 and p.tests == 0 and p.current_streak == 0 and p.level == 1
    assert not p.earned
    assert len(p.badges()) == len([b for b in p.badges() if not b["earned"]])


def test_points_badges_and_high_scores(bank, student, quiz):
    first = take(student, quiz, correct=2, when=day(0))
    second = take(student, quiz, correct=5, when=day(1))
    first.refresh_from_db(); second.refresh_from_db()
    p = progress_for(student, now=day(1, hour=20))

    r1, r2 = p.per_attempt[first.pk], p.per_attempt[second.pk]
    assert r1.points == 25 + 2 * 10
    assert "first_test" in [b.key for b in r1.new_badges]
    assert r1.score == first.score_after and r1.score_change is None

    # Second test: a perfect score raises the section score to a new high.
    assert second.score_after > first.score_after
    assert r2.score_change == second.score_after - first.score_after
    assert r2.personal_best and r2.previous_best == first.score_after
    assert r2.points == 25 + 50 + 50 + 30
    assert {"perfect", "personal_best"} <= {b.key for b in r2.new_badges}
    assert p.points == r1.points + r2.points
    assert p.section_scores == {"FEC": second.score_after}
    assert [t["score"] for t in p.trend] == [first.score_after, second.score_after]


def test_streaks_follow_local_calendar_days(bank, student, quiz):
    # Late evening in New York is already the next day in UTC; it must count as the same local day.
    take(student, quiz, 1, day(0, hour=23))
    take(student, quiz, 1, day(1, hour=8))
    take(student, quiz, 1, day(2, hour=22))
    p = progress_for(student, now=day(2, hour=23))
    assert p.current_streak == 3 and p.best_streak == 3 and p.practiced_today
    assert "streak_3" in p.earned

    # One missed day later, the current streak is broken but the best is kept.
    later = progress_for(student, now=day(4))
    assert later.current_streak == 0 and later.best_streak == 3 and not later.practiced_today

    # Practicing yesterday still counts as a live streak (you have until tonight).
    next_day = progress_for(student, now=day(3))
    assert next_day.current_streak == 3 and not next_day.practiced_today


def test_two_tests_same_day_count_once(bank, student, quiz):
    take(student, quiz, 1, day(0, hour=9))
    take(student, quiz, 1, day(0, hour=17))
    p = progress_for(student, now=day(0, hour=18))
    assert p.current_streak == 1 and p.tests == 2


def test_calendar_marks_active_days(bank, student, quiz):
    take(student, quiz, 1, day(0))
    p = progress_for(student, now=day(0))
    cells = [c for week in p.calendar(today=day(0).date()) for c in week]
    assert len(cells) == 35
    assert [c["date"] for c in cells if c["active"]] == [day(0).date()]
    assert sum(c["today"] for c in cells) == 1


# ---------- Pages ----------

def test_landing_page_for_visitors(client, db):
    page = client.get("/").content.decode()
    assert "FE Review Lab" in page and "FE Civil" in page and reverse("signup") in page
    assert "NCEES" in page and "College Board" not in page


def test_home_page_for_students(client, bank, student, quiz):
    take(student, quiz, 3, day(0))
    take(student, quiz, 4, day(1))
    client.force_login(student)
    page = client.get("/").content.decode()
    assert "Hi, Sam" in page
    assert "Level" in page and "Badges" in page
    assert 'id="trend-data"' in page  # chart shown once there are 2+ tests
    assert "First Steps" in page


def test_results_page_celebrates(client, bank, student, quiz):
    attempt = take(student, quiz, 5, day(0))
    client.force_login(student)
    page = client.get(reverse("exams:results", args=[attempt.pk])).content.decode()
    assert "Perfect score!" in page and "+125 points" in page and "Flawless" in page


def test_signup_requires_first_name(client, db):
    data = {"username": "newbie", "email": "n@example.com", "password1": "a-strong-pass-123", "password2": "a-strong-pass-123"}
    assert client.post(reverse("signup"), data).status_code == 200  # form re-shown with an error
    assert client.post(reverse("signup"), {**data, "first_name": "Nia"}).status_code == 302
    assert User.objects.get(username="newbie").first_name == "Nia"


# ---------- Report a problem ----------

def report(client, attempt, **data):
    return client.post(reverse("exams:report", args=[attempt.pk]), json.dumps(data), content_type="application/json")


def test_report_a_problem(client, bank, student, quiz):
    attempt = take(student, quiz, 2, day(0))
    client.force_login(student)
    r = report(client, attempt, position=1, category="wrong_answer", message="I think B is right")
    assert r.status_code == 200
    saved = QuestionReport.objects.get()
    assert saved.attempt_item.position == 1 and saved.message == "I think B is right" and saved.status == "open"

    # Reporting the same question again is refused politely; the page then shows it as reported.
    assert report(client, attempt, position=1, category="typo").status_code == 409
    page = client.get(reverse("exams:results", args=[attempt.pk])).content.decode()
    assert "You reported a problem with this question" in page


def test_report_validation(client, bank, student, quiz):
    attempt = take(student, quiz, 2, day(0))
    client.force_login(student)
    assert report(client, attempt, position=1, category="nonsense").status_code == 400
    assert report(client, attempt, position=1, category="other", message="  ").status_code == 400
    assert report(client, attempt, position=99, category="typo").status_code == 400
    assert QuestionReport.objects.count() == 0


def test_cannot_report_before_submitting_or_on_others_tests(client, bank, student, quiz):
    open_attempt = start_attempt(student, quiz)
    client.force_login(student)
    assert report(client, open_attempt, position=1, category="typo").status_code == 400

    other = User.objects.create_user("other", "o@example.com", "pw-for-tests-123")
    client.force_login(other)
    assert report(client, open_attempt, position=1, category="typo").status_code == 404
