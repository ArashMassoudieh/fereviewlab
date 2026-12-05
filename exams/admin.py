from django.contrib import admin

from .models import Attempt, AttemptItem, TestTemplate


@admin.register(TestTemplate)
class TestTemplateAdmin(admin.ModelAdmin):
    list_display = ("name", "section", "domain", "num_questions", "time_limit_minutes", "is_active", "approved_questions")
    list_editable = ("is_active",)
    list_filter = ("section", "domain", "is_active")

    @admin.display(description="Approved questions in bank")
    def approved_questions(self, obj):
        return obj.available_question_count()


class AttemptItemInline(admin.TabularInline):
    model = AttemptItem
    extra = 0
    can_delete = False
    fields = ("position", "question", "response", "flagged", "is_correct", "answered_at")
    readonly_fields = fields


@admin.register(Attempt)
class AttemptAdmin(admin.ModelAdmin):
    inlines = [AttemptItemInline]
    list_display = ("user", "template", "started_at", "submitted_at", "timed_out", "correct_count", "total_count")
    list_filter = ("template", "timed_out")
    search_fields = ("user__username", "user__email")
    readonly_fields = ("user", "template", "started_at", "deadline", "submitted_at", "timed_out", "correct_count", "total_count")

    def has_add_permission(self, request):
        return False
