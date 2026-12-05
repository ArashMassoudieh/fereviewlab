from django.shortcuts import get_object_or_404, redirect, render
from django.utils.text import slugify

from questions.models import DOMAINS

from .models import Lesson


def best_scores(user, quiz_ids):
    """Best percentage on each quiz (by quiz id) for a logged-in student."""
    if not user.is_authenticated or not quiz_ids:
        return {}
    best = {}
    for attempt in user.attempts.filter(template_id__in=quiz_ids, submitted_at__isnull=False, skill=""):
        if attempt.percent is not None and attempt.percent > best.get(attempt.template_id, -1):
            best[attempt.template_id] = attempt.percent
    return best


def subjects(user, include_drafts=False):
    """One entry per FE subject, with its lesson parts (in order), total time, quiz, and best score."""
    lessons = Lesson.objects.select_related("quiz")
    if not include_drafts:
        lessons = lessons.filter(is_published=True)
    parts_by_domain = {}
    for lesson in lessons.order_by("part"):
        parts_by_domain.setdefault(lesson.domain, []).append(lesson)
    quizzes = {next((p.quiz for p in parts if p.quiz), None) for parts in parts_by_domain.values()} - {None}
    best = best_scores(user, [q.pk for q in quizzes])
    out = []
    for code, name in DOMAINS.items():
        parts = parts_by_domain.get(code, [])
        quiz = next((p.quiz for p in parts if p.quiz), None)
        out.append({
            "code": code,
            "name": name,
            "parts": parts,
            "first": parts[0] if parts else None,
            "minutes": sum(p.reading_minutes for p in parts),
            "quiz": quiz,
            "best": best.get(quiz.pk) if quiz else None,
        })
    return out


def index(request):
    """All FE Civil subjects, with their lesson parts (lessons are public)."""
    return render(request, "lessons/index.html", {"subjects": subjects(request.user)})


def study_plan(request):
    """What to study first when time is short, linked to the lessons."""
    from . import study_plan as plan

    lessons = Lesson.objects.all() if request.user.is_staff else Lesson.objects.filter(is_published=True)
    by_slug = {l.slug: l for l in lessons.filter(slug__in=plan.all_slugs())}

    def pick(slugs):
        return [by_slug[s] for s in slugs if s in by_slug]

    steps = []
    for n, step in enumerate(plan.STEPS, 1):
        items = pick(step["lessons"])
        minutes = sum(l.reading_minutes for l in items)
        steps.append({**step, "n": n, "items": items, "hours": round(minutes / 60 + 0.01, 1) if minutes else 0})
    areas = [{"name": DOMAINS[code], "slug": slugify(DOMAINS[code]), "questions": q, "priority": p, "why": why}
             for code, q, p, why in plan.AREAS]
    skim = [{"name": name, "note": note, "items": pick(slugs)} for name, note, slugs in plan.SKIM]
    return render(request, "lessons/study_plan.html", {"areas": areas, "steps": steps, "skim": skim})


def detail(request, slug):
    lessons = Lesson.objects.select_related("quiz")
    if not request.user.is_staff:
        lessons = lessons.filter(is_published=True)
    lesson = lessons.filter(slug=slug).first()
    if lesson is None:
        # A subject's name (e.g. /subjects/fluid-mechanics/) opens its first part.
        domain = next((code for code, name in DOMAINS.items() if slugify(name) == slug), None)
        first = lessons.filter(domain=domain).order_by("part").first() if domain else None
        if first is None:
            return get_object_or_404(Lesson, pk=0)
        return redirect(first)

    parts = list(lessons.filter(domain=lesson.domain).order_by("part"))
    index = next(i for i, p in enumerate(parts) if p.pk == lesson.pk)
    quiz = lesson.quiz or next((p.quiz for p in parts if p.quiz), None)
    attempts = []
    if request.user.is_authenticated and quiz:
        attempts = list(request.user.attempts.filter(template=quiz, submitted_at__isnull=False, skill="")[:5])
    return render(request, "lessons/detail.html", {
        "lesson": lesson,
        "parts": parts,
        "previous": parts[index - 1] if index > 0 else None,
        "next": parts[index + 1] if index + 1 < len(parts) else None,
        "is_last": index == len(parts) - 1,
        "total_minutes": sum(p.reading_minutes for p in parts),
        "videos": lesson.video_embeds(),
        "quiz": quiz,
        "attempts": attempts,
        "quiz_ready": bool(quiz and quiz.is_active and quiz.has_enough_questions()),
    })
