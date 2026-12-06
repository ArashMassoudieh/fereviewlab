from django.contrib import admin
from django.db.models import Count, Q

from .models import Course, Enrollment, InstructorInvite


class EnrollmentInline(admin.TabularInline):
    model = Enrollment
    extra = 0
    fields = ("email", "student", "status", "invited_at", "accepted_at")
    readonly_fields = ("invited_at", "accepted_at")
    raw_id_fields = ("student",)


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("name", "instructor", "exam", "join_code", "joined", "invited", "is_active", "created_at")
    list_filter = ("is_active", "exam")
    search_fields = ("name", "instructor__username", "instructor__email", "join_code")
    readonly_fields = ("join_code",)
    inlines = [EnrollmentInline]

    def get_queryset(self, request):
        return super().get_queryset(request).select_related("instructor").annotate(
            _joined=Count("enrollments", filter=Q(enrollments__status=Enrollment.Status.ACTIVE)),
            _invited=Count("enrollments", filter=Q(enrollments__status=Enrollment.Status.INVITED)),
        )

    @admin.display(description="Joined", ordering="_joined")
    def joined(self, obj):
        return obj._joined

    @admin.display(description="Invited (pending)", ordering="_invited")
    def invited(self, obj):
        return obj._invited


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ("email", "course", "student", "status", "invited_at", "accepted_at")
    list_filter = ("status", "course")
    search_fields = ("email", "student__username", "course__name")
    raw_id_fields = ("student",)
    readonly_fields = ("invited_at", "accepted_at")


@admin.register(InstructorInvite)
class InstructorInviteAdmin(admin.ModelAdmin):
    list_display = ("email", "status", "invited_by", "invited_at", "accepted_by", "accepted_at")
    list_filter = ("status",)
    search_fields = ("email",)
    readonly_fields = ("invited_at", "accepted_by", "accepted_at")
