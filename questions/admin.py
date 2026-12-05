from django.contrib import admin
from django.db.models import Count, Q
from django.urls import reverse
from django.utils.html import format_html

from .models import Choice, Question, QuestionReport


class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 0
    max_num = 4


class ReportInline(admin.TabularInline):
    model = QuestionReport
    extra = 0
    can_delete = False
    fields = ("created_at", "user", "category", "message", "status")
    readonly_fields = ("created_at", "user", "category", "message")
    show_change_link = True

    def has_add_permission(self, request, obj=None):
        return False


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    inlines = [ChoiceInline, ReportInline]
    list_display = (
        "external_id", "section", "domain", "skill", "difficulty_score", "observed", "answer_type", "status", "open_reports",
    )
    list_filter = ("status", "section", "domain", "difficulty", "difficulty_score", "answer_type")
    search_fields = ("external_id", "stem", "passage", "skill")
    actions = ["approve", "retire"]
    fieldsets = (
        (None, {"fields": ("external_id", "status")}),
        ("Classification", {"fields": ("section", "domain", "skill", "difficulty_score", "difficulty", "answer_type")}),
        ("Content", {"fields": ("passage", "figure", "stem", "image", "explanation")}),
        ("Student-produced response", {"fields": ("accepted_answers",)}),
    )

    def get_queryset(self, request):
        graded = Q(attempt_items__attempt__submitted_at__isnull=False)
        return super().get_queryset(request).annotate(
            _open_reports=Count("reports", filter=Q(reports__status=QuestionReport.Status.OPEN), distinct=True),
            _seen=Count("attempt_items", filter=graded, distinct=True),
            _correct=Count("attempt_items", filter=graded & Q(attempt_items__is_correct=True), distinct=True),
        )

    @admin.display(description="Students correct", ordering="_seen")
    def observed(self, obj):
        """How students actually did, to check the difficulty score against."""
        if not obj._seen:
            return "–"
        return f"{round(100 * obj._correct / obj._seen)}% of {obj._seen}"

    @admin.display(description="Open reports", ordering="_open_reports")
    def open_reports(self, obj):
        if not obj._open_reports:
            return "–"
        url = reverse("admin:questions_questionreport_changelist") + f"?question__id__exact={obj.pk}&status__exact=open"
        return format_html('<a href="{}" style="color:#b42318;font-weight:600">{}</a>', url, obj._open_reports)

    def save_model(self, request, obj, form, change):
        if not obj.created_by_id:
            obj.created_by = request.user
        super().save_model(request, obj, form, change)

    @admin.action(description="Approve selected questions")
    def approve(self, request, queryset):
        queryset.update(status=Question.Status.APPROVED)

    @admin.action(description="Retire selected questions")
    def retire(self, request, queryset):
        queryset.update(status=Question.Status.RETIRED)


@admin.register(QuestionReport)
class QuestionReportAdmin(admin.ModelAdmin):
    list_display = ("created_at", "question_link", "category", "short_message", "user", "status")
    list_filter = ("status", "category")
    search_fields = ("question__external_id", "message", "user__username", "user__email")
    list_select_related = ("question", "user")
    actions = ["mark_resolved", "mark_dismissed"]
    fields = ("question_link", "user", "category", "message", "student_answer", "status", "staff_note", "created_at")
    readonly_fields = ("question_link", "user", "category", "message", "student_answer", "created_at")

    def has_add_permission(self, request):
        return False

    @admin.display(description="Question", ordering="question__external_id")
    def question_link(self, obj):
        url = reverse("admin:questions_question_change", args=[obj.question_id])
        return format_html('<a href="{}">{}</a>', url, obj.question.external_id)

    @admin.display(description="Message")
    def short_message(self, obj):
        return (obj.message[:80] + "…") if len(obj.message) > 80 else obj.message

    @admin.display(description="Student's answer")
    def student_answer(self, obj):
        if not obj.attempt_item:
            return "–"
        item = obj.attempt_item
        verdict = "correct" if item.is_correct else "incorrect"
        return f"{item.response or '(blank)'} — graded {verdict}"

    @admin.action(description="Mark selected reports resolved")
    def mark_resolved(self, request, queryset):
        queryset.update(status=QuestionReport.Status.RESOLVED)

    @admin.action(description="Mark selected reports dismissed")
    def mark_dismissed(self, request, queryset):
        queryset.update(status=QuestionReport.Status.DISMISSED)
