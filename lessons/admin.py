from django.contrib import admin

from .models import Lesson


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ("title", "domain", "part", "quiz", "sort_order", "is_published", "updated_at")
    list_editable = ("part", "sort_order", "is_published")
    list_filter = ("domain", "is_published")
    prepopulated_fields = {"slug": ("title",)}
