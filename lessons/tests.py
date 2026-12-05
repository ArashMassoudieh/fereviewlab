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
LESSON_FILES = sorted((ROOT / "content" / "lessons").glob("08-*.md"))

pytestmark = pytest.mark.django_db


@pytest.fixture
def lesson():
    call_command("import_lessons", *map(str, LESSON_FILES), publish=True)
    return Lesson.objects.get(domain="FLM", part=1)


def test_import_creates_lesson_and_its_quiz(lesson):
    assert lesson.is_published and lesson.domain == "FLM" and lesson.title == "Fluid Properties and Units"
    parts = Lesson.objects.filter(domain="FLM").order_by("part")
    assert [p.part for p in parts] == [1, 2, 3, 4, 5, 6]
    # Every part points at the same single quiz, and the module is about two hours long.
    assert {p.quiz_id for p in parts} == {lesson.quiz_id}
    assert 110 <= sum(p.reading_minutes for p in parts) <= 135
    quiz = lesson.quiz
    assert (quiz.section, quiz.domain, quiz.kind) == ("FEC", "FLM", TestTemplate.Kind.STANDARD)
    assert (quiz.num_questions, quiz.time_limit_minutes) == (25, 75)
    # Re-importing updates in place.
    call_command("import_lessons", *map(str, LESSON_FILES))
    assert Lesson.objects.count() == 6 and TestTemplate.objects.filter(name=quiz.name).count() == 1


def test_prune_removes_lessons_no_longer_in_the_files(lesson):
    Lesson.objects.create(domain="FLM", slug="fluid-mechanics", title="Old single page", body="x", is_published=True)
    call_command("import_lessons", *map(str, LESSON_FILES), prune=True)
    assert not Lesson.objects.filter(slug="fluid-mechanics").exists() and Lesson.objects.count() == 6


def test_subject_url_opens_the_first_part(client, lesson):
    r = client.get("/subjects/fluid-mechanics/")
    assert r.status_code == 302 and r.url == lesson.get_absolute_url()
    assert client.get("/subjects/no-such-subject/").status_code == 404


def test_parts_link_to_each_other_and_answers_are_collapsible(client, lesson, bank):
    part2 = Lesson.objects.get(domain="FLM", part=2)
    page = client.get(part2.get_absolute_url()).content.decode()
    assert lesson.get_absolute_url() in page and Lesson.objects.get(domain="FLM", part=3).get_absolute_url() in page
    assert "Part 2 of 6" in page
    # "Check yourself" answers render as closed <details> blocks with their Markdown processed.
    assert '<details class="check">' in page and "<summary>Show answer</summary>" in page
    assert 'markdown="1"' not in page


def test_last_part_offers_the_quiz(client, lesson, bank, student):
    client.force_login(student)
    last = Lesson.objects.get(domain="FLM", part=6)
    page = client.get(last.get_absolute_url()).content.decode()
    assert "Take the Fluid Mechanics quiz" in page


def test_lesson_quiz_uses_only_its_subject(lesson, bank, student):
    # Questions from another subject must never appear in the Fluid Mechanics quiz.
    import_questions(other_domain_entries("STAT", "Static friction", 30, "STAT"), status=Question.Status.APPROVED)
    attempt = start_attempt(student, lesson.quiz)
    domains = set(attempt.items.values_list("question__domain", flat=True))
    assert domains == {"FLM"} and attempt.items.count() == 25


def test_lesson_page_is_public_with_login_prompt(client, lesson, bank):
    page = client.get(reverse("lessons:detail", args=[lesson.slug])).content.decode()
    assert "Fluid Mechanics" in page and "Log in to take the quiz" in page
    assert "Start the quiz" not in page
    # Lesson figures resolve to real static files.
    part2 = Lesson.objects.get(domain="FLM", part=2)
    assert "/static/figures/flm/" in client.get(part2.get_absolute_url()).content.decode()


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
    body = "".join(f.read_text(encoding="utf-8") for f in LESSON_FILES)
    for name in __import__("re").findall(r"\(/static/(figures/[^)\s]+)\)", body):
        assert (ROOT / "static" / name).is_file(), name


def test_results_link_back_to_the_lesson(client, lesson, bank, student):
    attempt = finalize(start_attempt(student, lesson.quiz))
    client.force_login(student)
    page = client.get(reverse("exams:results", args=[attempt.pk])).content.decode()
    assert lesson.get_absolute_url() in page and "Back to Fluid Mechanics" in page


def test_home_lists_lessons_and_best_score(client, lesson, bank, student):
    finalize(start_attempt(student, lesson.quiz))
    client.force_login(student)
    page = client.get("/").content.decode()
    assert "Study by subject" in page and lesson.get_absolute_url() in page and "Best 0%" in page


def test_every_subject_module_is_consistent():
    """For each subject: parts numbered 1..n, unique slugs, one shared quiz whose size matches the
    question bank, a reading time in proportion to the subject's exam weight, and real figures."""
    import json
    import re
    from collections import defaultdict

    from django.conf import settings

    from questions.models import DOMAINS
    modules = defaultdict(list)
    for path in sorted((ROOT / "content" / "lessons").glob("*.md")):
        text = path.read_text(encoding="utf-8")
        header = json.loads(text.split("---")[1])
        assert header["domain"] in DOMAINS, path.name
        modules[header["domain"]].append((header, text))
    assert {"MTH", "ETH", "ECON", "STAT", "DYN", "MOM", "MATL", "FLM", "SURV", "WRE", "STR", "GEO", "TRAN", "CONS"} <= set(modules)
    # Minutes of reading: about two hours for heavily tested subjects, about one hour for Ethics, in between for Economics.
    expected = {"ETH": (50, 80), "ECON": (70, 100), "DYN": (65, 95), "MATL": (70, 100), "CONS": (65, 95)}
    for domain, parts in modules.items():
        headers = [h for h, _ in parts]
        assert sorted(h["part"] for h in headers) == list(range(1, len(parts) + 1)), domain
        assert len({h["slug"] for h in headers}) == len(parts), domain
        assert len({json.dumps(h["quiz"], sort_keys=True) for h in headers}) == 1, domain
        low, high = expected.get(domain, (110, 140))
        assert low <= sum(h["reading_minutes"] for h in headers) <= high, domain
        bank = settings.BASE_DIR / "question_bank" / f"{domain.lower()}_batch1.json"
        assert headers[0]["quiz"]["num_questions"] == len(json.loads(bank.read_text(encoding="utf-8"))["questions"]), domain
        for h in headers:
            for v in h["videos"]:
                assert v["title"] and v["minutes"] > 0, h["slug"]
                assert re.match(r"https://www\.youtube\.com/watch\?v=[\w-]{11}$", v["url"]), v["url"]
        for _, text in parts:
            for name in re.findall(r"/static/(figures/[\w/.-]+\.svg)", text):
                assert (settings.BASE_DIR / "static" / name).exists(), name


def test_video_frames_send_the_origin_youtube_requires(client, lesson):
    """YouTube refuses embedded playback (error 153) without a referrer; the site's
    same-origin policy would strip it, so the iframe opts in to sending just the origin."""
    lesson.videos = [{"title": "Demo", "url": "https://www.youtube.com/watch?v=XLJxeNvjyhI", "minutes": 6}]
    lesson.save()
    page = client.get(lesson.get_absolute_url()).content.decode()
    assert 'src="https://www.youtube-nocookie.com/embed/XLJxeNvjyhI"' in page
    assert 'referrerpolicy="strict-origin-when-cross-origin"' in page


def test_study_plan_places_every_lesson_once():
    import re
    from .study_plan import AREAS, all_slugs
    files = (ROOT / "content" / "lessons").glob("*.md")
    have = {re.search(r'"slug": "([^"]+)"', f.read_text(encoding="utf-8")).group(1) for f in files}
    slugs = all_slugs()
    assert len(slugs) == len(set(slugs))
    assert set(slugs) == have
    assert len(AREAS) == 14


def test_study_plan_page_is_public_and_links_lessons(client, lesson):
    page = client.get(reverse("study_plan")).content.decode()
    assert "Study in this order" in page and "Skim or skip" in page
    assert lesson.get_absolute_url() in page
    assert reverse("study_plan") in client.get(reverse("lessons:index")).content.decode()
