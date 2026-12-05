from django.shortcuts import get_object_or_404, render

from questions.models import DOMAINS

from .models import Lesson


def _best_scores(user, lessons):
    """Best quiz percentage per lesson for a logged-in student."""
    if not user.is_authenticated:
        return {}
    best = {}
    quiz_ids = {lesson.quiz_id: lesson.pk for lesson in lessons if lesson.quiz_id}
    for attempt in user.attempts.filter(template_id__in=quiz_ids, submitted_at__isnull=False, skill=""):
        lesson_id = quiz_ids[attempt.template_id]
        if attempt.percent is not None and attempt.percent > best.get(lesson_id, -1):
            best[lesson_id] = attempt.percent
    return best


def index(request):
    """All FE Civil subjects, with a lesson where one is published (lessons are public)."""
    lessons = list(Lesson.objects.filter(is_published=True).select_related("quiz"))
    best = _best_scores(request.user, lessons)
    by_domain = {lesson.domain: lesson for lesson in lessons}
    subjects = []
    for code, name in DOMAINS.items():
        lesson = by_domain.get(code)
        subjects.append({"code": code, "name": name, "lesson": lesson, "best": best.get(lesson.pk) if lesson else None})
    return render(request, "lessons/index.html", {"subjects": subjects})


def detail(request, slug):
    lessons = Lesson.objects.select_related("quiz")
    if not request.user.is_staff:
        lessons = lessons.filter(is_published=True)
    lesson = get_object_or_404(lessons, slug=slug)
    attempts = []
    if request.user.is_authenticated and lesson.quiz_id:
        attempts = list(
            request.user.attempts.filter(template=lesson.quiz, submitted_at__isnull=False, skill="")[:5]
        )
    return render(request, "lessons/detail.html", {
        "lesson": lesson,
        "videos": lesson.video_embeds(),
        "attempts": attempts,
        "quiz_ready": bool(lesson.quiz and lesson.quiz.is_active and lesson.quiz.has_enough_questions()),
    })
