import json
from pathlib import Path

import pytest
from django.core.management import call_command
from django.urls import reverse

from conftest import FLM_FILE, other_domain_entries
from exams.models import TestTemplate
from exams.services import finalize, start_attempt
from questions.importer import import_questions
from questions.models import Question

from .models import Lesson

ROOT = Path(__file__).resolve().parent.parent
LESSON_FILE = ROOT / "content" / "lessons" / "08-fluid-mechanics.md"

pytestmark = pytest.mark.django_db


@pytest.fixture
def lesson():
    call_command("import_lessons", str(LESSON_FILE), publish=True)
    return Lesson.objects.get(slug="fluid-mechanics")


def test_import_creates_lesson_and_its_quiz(lesson):
    assert lesson.is_published and lesson.domain == "FLM" and lesson.title == "Fluid Mechanics"
    quiz = lesson.quiz
    assert (quiz.section, quiz.domain, quiz.kind) == ("FEC", "FLM", TestTemplate.Kind.STANDARD)
    assert (quiz.num_questions, quiz.time_limit_minutes) == (25, 75)
    # Re-importing updates in place.
    call_command("import_lessons", str(LESSON_FILE))
    assert Lesson.objects.count() == 1 and TestTemplate.objects.filter(name=quiz.name).count() == 1


def test_lesson_quiz_uses_only_its_subject(lesson, bank, student):
    # Questions from another subject must never appear in the Fluid Mechanics quiz.
    import_questions(other_domain_entries("STAT", "Statics", 30, "STAT"), status=Question.Status.APPROVED)
    attempt = start_attempt(student, lesson.quiz)
    domains = set(attempt.items.values_list("question__domain", flat=True))
    assert domains == {"FLM"} and attempt.items.count() == 25


def test_lesson_page_is_public_with_login_prompt(client, lesson, bank):
    page = client.get(reverse("lessons:detail", args=[lesson.slug])).content.decode()
    assert "Fluid Mechanics" in page and "Log in to take the quiz" in page
    assert "Start the quiz" not in page
    # Lesson figures resolve to real static files.
    assert "/static/figures/flm/" in page


def test_logged_in_student_can_start_the_quiz(client, lesson, bank, student):
    client.force_login(student)
    page = client.get(reverse("lessons:detail", args=[lesson.slug])).content.decode()
    assert "Start the quiz" in page and reverse("exams:start", args=[lesson.quiz.pk]) in page


def test_quiz_unavailable_without_approved_questions(client, lesson, student):
    client.force_login(student)
    page = client.get(reverse("lessons:detail", args=[lesson.slug])).content.decode()
    assert "Start the quiz" not in page and "isn't available yet" in page


def test_unpublished_lesson_is_hidden_from_students(client, lesson, student):
    Lesson.objects.filter(pk=lesson.pk).update(is_published=False)
    url = reverse("lessons:detail", args=[lesson.slug])
    assert client.get(url).status_code == 404
    client.force_login(student)
    assert client.get(url).status_code == 404
    from accounts.models import User
    client.force_login(User.objects.create_superuser("boss", "boss@example.com", "admin-pass-123"))
    assert client.get(url).status_code == 200


def test_subject_index_lists_every_area(client, lesson):
    page = client.get(reverse("lessons:index")).content.decode()
    assert lesson.get_absolute_url() in page
    assert "Geotechnical Engineering" in page and "Coming soon" in page


def test_every_figure_exists():
    questions = json.loads(FLM_FILE.read_text(encoding="utf-8"))["questions"]
    figures = [q["figure"] for q in questions if q.get("figure")]
    assert figures
    for figure in figures:
        assert (ROOT / "static" / "figures" / figure).is_file(), figure
    body = LESSON_FILE.read_text(encoding="utf-8")
    for name in __import__("re").findall(r"\(/static/(figures/[^)\s]+)\)", body):
        assert (ROOT / "static" / name).is_file(), name


def test_results_link_back_to_the_lesson(client, lesson, bank, student):
    attempt = finalize(start_attempt(student, lesson.quiz))
    client.force_login(student)
    page = client.get(reverse("exams:results", args=[attempt.pk])).content.decode()
    assert lesson.get_absolute_url() in page and "Back to the Fluid Mechanics lesson" in page


def test_home_lists_lessons_and_best_score(client, lesson, bank, student):
    finalize(start_attempt(student, lesson.quiz))
    client.force_login(student)
    page = client.get("/").content.decode()
    assert "Study by subject" in page and lesson.get_absolute_url() in page and "Best 0%" in page
