import csv
import io

import pytest
from django.urls import reverse

from accounts.models import User
from exams.models import TestTemplate
from exams.services import finalize, save_answer, start_attempt

from .models import Course, Enrollment
from .progress import class_summaries, class_totals

pytestmark = pytest.mark.django_db


def make_user(name, **extra):
    return User.objects.create_user(name, f"{name}@example.com", "pw-for-tests-123", first_name=name.title(), **extra)


def right(choices):
    return next(c.label for c in choices if c.is_correct)


def wrong(choices):
    return next(c.label for c in choices if not c.is_correct)


def take(user, quiz, pick):
    attempt = start_attempt(user, quiz)
    for item in attempt.items.select_related("question").prefetch_related("question__choices"):
        save_answer(attempt, item.position, response=pick(list(item.question.choices.all())))
    return finalize(attempt)


@pytest.fixture
def quiz(bank):
    return TestTemplate.objects.create(name="Fluid Mechanics quiz", section="FEC", domain="FLM",
                                       num_questions=10, time_limit_minutes=30)


@pytest.fixture
def instructor():
    return make_user("prof", is_instructor=True)


@pytest.fixture
def course(instructor):
    return Course.objects.create(instructor=instructor, name="CE 401")


def join(course, user):
    e = Enrollment.objects.create(course=course, email=user.email)
    e.accept(user)
    return e


@pytest.fixture
def roster(course, quiz):
    """Ace (strong, 2 tests), Bea (weak, 1 test), Cal (joined, no tests), plus an invited-only and an outsider."""
    ace, bea, cal = make_user("ace"), make_user("bea"), make_user("cal")
    for u in (ace, bea, cal):
        join(course, u)
    take(ace, quiz, right)
    take(ace, quiz, right)
    take(bea, quiz, wrong)
    pending = make_user("pending")
    Enrollment.objects.create(course=course, email=pending.email)
    take(pending, quiz, right)
    outsider = make_user("outsider")
    take(outsider, quiz, right)
    return {"ace": ace, "bea": bea, "cal": cal, "pending": pending, "outsider": outsider}


def test_summaries_match_each_students_own_numbers(course, roster):
    by_name = {s.student.username: s for s in class_summaries(course)}
    assert set(by_name) == {"ace", "bea", "cal"}  # never the invited-only student or an outsider
    ace, bea, cal = by_name["ace"], by_name["bea"], by_name["cal"]
    assert (ace.tests, ace.accuracy) == (2, 100)
    assert (bea.tests, bea.accuracy) == (1, 0)
    assert (cal.tests, cal.accuracy, cal.score, cal.last_active) == (0, None, None, None)
    assert ace.score is not None and bea.score is not None and ace.score > bea.score
    assert ace.last_active is not None


def test_sorting(course, roster):
    names = lambda sort: [s.student.username for s in class_summaries(course, sort)]
    assert names("name") == ["ace", "bea", "cal"]
    assert names("readiness") == ["bea", "ace", "cal"]  # no score last
    assert names("inactive")[0] == "cal"                # never practiced first
    assert names("tests") == ["cal", "bea", "ace"]


def test_class_totals(course, roster):
    totals = class_totals(class_summaries(course))
    assert totals["joined"] == 3 and totals["no_tests"] == 1 and totals["active_week"] == 2
    assert totals["average"] is not None


def test_class_page_shows_progress_only_for_joined_students(client, instructor, course, roster):
    client.force_login(instructor)
    content = client.get(reverse("classes:detail", args=[course.pk])).content.decode()
    for name in ("ace", "bea", "cal"):
        assert reverse("classes:student", args=[course.pk, roster[name].pk]) in content
    assert reverse("classes:student", args=[course.pk, roster["pending"].pk]) not in content
    assert "outsider" not in content


def test_student_page(client, instructor, course, roster):
    client.force_login(instructor)
    response = client.get(reverse("classes:student", args=[course.pk, roster["ace"].pk]))
    assert response.status_code == 200
    content = response.content.decode()
    assert "Ace" in content and "Fluid Mechanics quiz" in content and "Readiness over time" in content


@pytest.mark.parametrize("who", ["pending", "outsider"])
def test_student_page_is_closed_for_students_who_did_not_join(client, instructor, course, roster, who):
    client.force_login(instructor)
    assert client.get(reverse("classes:student", args=[course.pk, roster[who].pk])).status_code == 404


def test_student_page_closes_after_the_student_leaves(client, instructor, course, roster):
    course.enrollments.get(student=roster["ace"]).leave()
    client.force_login(instructor)
    assert client.get(reverse("classes:student", args=[course.pk, roster["ace"].pk])).status_code == 404


def test_another_instructor_sees_nothing(client, course, roster):
    other = make_user("otherprof", is_instructor=True)
    Course.objects.create(instructor=other, name="CE 402")
    client.force_login(other)
    assert client.get(reverse("classes:student", args=[course.pk, roster["ace"].pk])).status_code == 404
    assert client.get(reverse("classes:export_csv", args=[course.pk])).status_code == 404
    assert client.get(reverse("classes:detail", args=[course.pk])).status_code == 404


def test_student_in_two_classes_is_visible_only_through_the_right_class(client, instructor, course, roster):
    """The student page is reached only through a class the student actually joined."""
    second = Course.objects.create(instructor=instructor, name="CE 401 lab")
    client.force_login(instructor)
    assert client.get(reverse("classes:student", args=[second.pk, roster["ace"].pk])).status_code == 404


def test_students_cannot_see_class_progress(client, course, roster):
    client.force_login(roster["ace"])
    assert client.get(reverse("classes:student", args=[course.pk, roster["bea"].pk])).status_code == 403
    assert client.get(reverse("classes:export_csv", args=[course.pk])).status_code == 403


def test_csv_export(client, instructor, course, roster):
    client.force_login(instructor)
    response = client.get(reverse("classes:export_csv", args=[course.pk]))
    assert response["Content-Type"] == "text/csv"
    assert 'filename="ce-401-progress-' in response["Content-Disposition"]
    rows = list(csv.DictReader(io.StringIO(response.content.decode())))
    assert [r["email"] for r in rows] == ["ace@example.com", "bea@example.com", "cal@example.com"]
    ace = rows[0]
    assert ace["tests_finished"] == "2" and ace["accuracy_percent"] == "100" and ace["fe_readiness"]
    assert rows[2]["fe_readiness"] == "" and rows[2]["last_practiced"] == ""


def test_empty_class_page(client, instructor, course):
    client.force_login(instructor)
    content = client.get(reverse("classes:detail", args=[course.pk])).content.decode()
    assert "No one has joined yet" in content
