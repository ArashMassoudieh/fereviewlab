import csv

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.db.models import Count, Max, Q
from django.http import HttpResponse
from django.utils import timezone

from .models import User


@admin.register(User)
class SATUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (("FE Review Lab", {"fields": ("is_content_editor", "is_instructor")}),)
    list_display = ("username", "first_name", "email", "date_joined", "last_login", "tests_finished", "is_staff")
    list_filter = ("is_staff", "is_instructor", "is_active", "date_joined", "last_login")
    ordering = ("-date_joined",)
    actions = ["export_csv"]

    def get_queryset(self, request):
        finished = Q(attempts__submitted_at__isnull=False)
        return super().get_queryset(request).annotate(
            _tests=Count("attempts", filter=finished),
            _last_test=Max("attempts__submitted_at"),
        )

    @admin.display(description="Tests finished", ordering="_tests")
    def tests_finished(self, obj):
        return obj._tests

    @admin.action(description="Export selected users to CSV")
    def export_csv(self, request, queryset):
        response = HttpResponse(content_type="text/csv")
        stamp = timezone.localtime().strftime("%Y-%m-%d")
        response["Content-Disposition"] = f'attachment; filename="satpreplab-users-{stamp}.csv"'
        writer = csv.writer(response)
        writer.writerow(["username", "first_name", "last_name", "email", "date_joined", "last_login", "tests_finished", "last_test", "is_staff"])
        fmt = lambda dt: timezone.localtime(dt).strftime("%Y-%m-%d %H:%M") if dt else ""
        for u in queryset.order_by("date_joined"):
            writer.writerow([
                u.username, u.first_name, u.last_name, u.email,
                fmt(u.date_joined), fmt(u.last_login), u._tests, fmt(u._last_test), u.is_staff,
            ])
        return response
