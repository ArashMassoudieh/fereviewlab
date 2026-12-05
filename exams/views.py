import json

from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.db import IntegrityError, transaction
from django.views.decorators.http import require_POST

from lessons.views import subjects as lesson_subjects
from questions.models import Question, QuestionReport

from . import catalog
from .models import Attempt, AttemptItem, TestTemplate
from .rewards import progress_for
from .services import (
    AttemptError, breakdown, finalize, open_attempt, save_answer, skill_stats, start_attempt, start_skill_practice,
    start_weak_skills_practice,
)


def _own_attempt(request, attempt_id):
    return get_object_or_404(Attempt.objects.select_related("template"), pk=attempt_id, user=request.user)


def _exam_templates(exam):
    return TestTemplate.objects.filter(
        is_active=True, kind=TestTemplate.Kind.STANDARD, section__in=exam.sections
    )


def _exam_attempts(user, exam):
    return user.attempts.filter(submitted_at__isnull=False, template__section__in=exam.sections).select_related("template")


def home(request):
    """Landing page for visitors; a personal overview for logged-in students."""
    exam = request.exam
    if not request.user.is_authenticated:
        return render(request, "landing.html")
    attempt_in_progress = open_attempt(request.user)  # may grade an expired attempt first
    templates = [t for t in _exam_templates(exam).filter(domain="") if t.has_enough_questions()]
    sections, needs_work = skill_stats(request.user, sections=exam.sections)
    progress = progress_for(request.user, exam)
    for section in sections:
        section["change"] = progress.section_changes.get(section["code"])
    composite = None
    if exam.composite_sections:
        parts = [s["score"] for s in sections if s["code"] in exam.composite_sections]
        if parts and all(p is not None for p in parts):
            composite = round(sum(parts) / len(parts))
    badges = progress.badges()
    recent = _exam_attempts(request.user, exam)[:5]
    return render(request, "exams/home.html", {
        "open_attempt": attempt_in_progress,
        "templates": templates,
        "subjects": [s for s in lesson_subjects(request.user) if s["parts"]],
        "recent": recent,
        "sections": sections,
        "needs_work": needs_work,
        "weak_sections": [(code, name) for code, name in exam.section_choices if any(w["section_code"] == code for w in needs_work)],
        "composite": composite,
        "has_history": any(s["answers"] for s in sections),
        "progress": progress,
        "badges": badges,
        "earned_count": len(progress.earned),
        "calendar": progress.calendar(),
        "scored_tests": sum(t["score"] is not None for t in progress.trend),
    })


@login_required
def dashboard(request):
    templates = list(_exam_templates(request.exam))
    for t in templates:
        t.available = t.has_enough_questions()
    if not request.user.is_staff:
        templates = [t for t in templates if t.available]
    history = _exam_attempts(request.user, request.exam)[:25]
    return render(request, "exams/dashboard.html", {
        "templates": templates,
        "open_attempt": open_attempt(request.user),
        "history": history,
    })


@login_required
@require_POST
def start(request, template_id):
    template = get_object_or_404(TestTemplate, pk=template_id, is_active=True)
    try:
        attempt = start_attempt(request.user, template)
    except AttemptError as exc:
        messages.error(request, str(exc))
        return redirect("exams:dashboard")
    if attempt.template_id != template.id:
        messages.info(request, "Finish or submit the test you already started before beginning another one.")
    return redirect("exams:take", attempt.pk)


@login_required
@require_POST
def practice_skill(request):
    try:
        attempt = start_skill_practice(request.user, request.POST.get("skill", ""))
    except AttemptError as exc:
        messages.error(request, str(exc))
        return redirect("home")
    if attempt.skill != request.POST.get("skill"):
        messages.info(request, "Finish or submit the test you already started before beginning another one.")
    return redirect("exams:take", attempt.pk)


@login_required
@require_POST
def practice_weak_skills(request):
    try:
        section = request.POST.get("section", "")
        if section not in request.exam.sections:
            raise AttemptError("Unknown section.")
        attempt = start_weak_skills_practice(request.user, section)
    except AttemptError as exc:
        messages.error(request, str(exc))
        return redirect("home")
    return redirect("exams:take", attempt.pk)


@login_required
def take(request, attempt_id):
    attempt = _own_attempt(request, attempt_id)
    if not attempt.is_submitted and attempt.is_past_deadline():
        attempt = finalize(attempt, timed_out=True)
    if attempt.is_submitted:
        return redirect("exams:results", attempt.pk)

    items = list(attempt.items.select_related("question").prefetch_related("question__choices"))
    return render(request, "exams/take.html", {
        "attempt": attempt,
        "items": items,
        "seconds_remaining": attempt.seconds_remaining(),
        "state": [{"position": i.position, "response": i.response, "flagged": i.flagged} for i in items],
    })


@login_required
@require_POST
def answer(request, attempt_id):
    attempt = _own_attempt(request, attempt_id)
    try:
        data = json.loads(request.body)
        position = int(data["position"])
    except (ValueError, KeyError, TypeError):
        return JsonResponse({"error": "Bad request."}, status=400)

    try:
        save_answer(attempt, position, response=data.get("response"), flagged=data.get("flagged"))
    except AttemptItem.DoesNotExist:
        return JsonResponse({"error": "No such question."}, status=400)
    except AttemptError as exc:
        attempt.refresh_from_db()
        payload = {"error": str(exc)}
        if attempt.is_submitted:
            payload["redirect"] = reverse("exams:results", args=[attempt.pk])
            return JsonResponse(payload, status=409)
        return JsonResponse(payload, status=400)
    return JsonResponse({"ok": True, "seconds_remaining": attempt.seconds_remaining()})


@login_required
@require_POST
def submit(request, attempt_id):
    attempt = _own_attempt(request, attempt_id)
    # "auto" is sent by the page's timer. It only labels the attempt as timed
    # out; scoring is unaffected, so trusting the client here is harmless.
    timed_out = attempt.is_past_deadline() or request.POST.get("auto") == "1"
    finalize(attempt, timed_out=timed_out)
    return redirect("exams:results", attempt.pk)


@login_required
def results(request, attempt_id):
    attempt = _own_attempt(request, attempt_id)
    if not attempt.is_submitted:
        if not attempt.is_past_deadline():
            return redirect("exams:take", attempt.pk)
        attempt = finalize(attempt, timed_out=True)

    items = list(attempt.items.select_related("question").prefetch_related("question__choices"))
    reported = set(
        QuestionReport.objects.filter(user=request.user, attempt_item__attempt=attempt)
        .values_list("attempt_item__position", flat=True)
    )
    return render(request, "exams/results.html", {
        "attempt": attempt,
        "lesson": attempt.template.lessons.filter(is_published=True).order_by("part").first(),
        "items": items,
        "breakdown": breakdown(items),
        "answered_count": sum(bool(i.response) for i in items),
        "reported": reported,
        "report_categories": QuestionReport.Category.choices,
        "reward": progress_for(request.user, catalog.exam_for_section(attempt.template.section)).per_attempt.get(attempt.pk),
        "score_max": catalog.scale_for_section(attempt.template.section).high,
    })


@login_required
@require_POST
def report(request, attempt_id):
    """Save a student's "report a problem" for one question of a graded attempt."""
    attempt = _own_attempt(request, attempt_id)
    if not attempt.is_submitted:
        return JsonResponse({"error": "You can report problems after the test is submitted."}, status=400)
    try:
        data = json.loads(request.body)
        item = attempt.items.select_related("question").get(position=int(data["position"]))
    except (ValueError, KeyError, TypeError, AttemptItem.DoesNotExist):
        return JsonResponse({"error": "Bad request."}, status=400)

    category = data.get("category")
    if category not in QuestionReport.Category.values:
        return JsonResponse({"error": "Please choose what kind of problem it is."}, status=400)
    message = str(data.get("message", "")).strip()[:1000]
    if category == QuestionReport.Category.OTHER and not message:
        return JsonResponse({"error": "Please describe the problem."}, status=400)

    try:
        with transaction.atomic():  # a duplicate must not break the surrounding transaction
            QuestionReport.objects.create(
                question=item.question, user=request.user, attempt_item=item, category=category, message=message
            )
    except IntegrityError:
        return JsonResponse({"error": "You've already reported this question."}, status=409)
    return JsonResponse({"ok": True})


@staff_member_required
def class_report(request):
    """How students did on each question and subtopic, to see what to review in class."""
    from datetime import date

    from questions.models import DOMAINS

    from .reports import SORTS, question_report

    domain = request.GET.get("subject") or ""
    domain = domain if domain in DOMAINS else ""
    try:
        since = date.fromisoformat(request.GET.get("since", ""))
    except ValueError:
        since = None
    sort = request.GET.get("sort") if request.GET.get("sort") in SORTS else "hardest"
    try:
        min_seen = max(1, int(request.GET.get("min_seen", 1)))
    except ValueError:
        min_seen = 1
    report = question_report(domain or None, since, sort, min_seen)
    subjects = Question.objects.values_list("domain", flat=True).distinct()
    return render(request, "exams/class_report.html", {
        **report,
        "subjects": sorted(((d, DOMAINS[d]) for d in set(subjects) if d in DOMAINS), key=lambda s: s[1]),
        "subject": domain, "since": since, "sort": sort, "min_seen": min_seen,
        "sorts": [("hardest", "Lowest % correct"), ("easiest", "Highest % correct"), ("most_seen", "Most answered"), ("id", "Question ID")],
    })
