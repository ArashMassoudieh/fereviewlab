from django.urls import path

from . import views

app_name = "classes"

urlpatterns = [
    path("", views.course_list, name="list"),
    path("new/", views.course_create, name="create"),
    path("<int:pk>/", views.course_detail, name="detail"),
    path("<int:pk>/invite/", views.invite, name="invite"),
    path("<int:pk>/progress.csv", views.export_csv, name="export_csv"),
    path("<int:pk>/report/", views.class_report, name="report"),
    path("<int:pk>/students/<int:student_id>/", views.student_detail, name="student"),
    path("<int:pk>/students/<int:enrollment_id>/resend/", views.resend, name="resend"),
    path("<int:pk>/students/<int:enrollment_id>/remove/", views.remove, name="remove"),
    path("joined/", views.joined, name="joined"),
    path("joined/<int:enrollment_id>/leave/", views.leave, name="leave"),
    path("join/<str:token>/", views.join, name="join"),
    path("instructors/", views.instructor_invites, name="instructor_invites"),
    path("instructors/<int:invite_id>/<str:action>/", views.instructor_invite_action, name="instructor_invite_action"),
    path("become-instructor/<str:token>/", views.instructor_join, name="instructor_join"),
]
