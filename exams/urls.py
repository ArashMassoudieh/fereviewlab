from django.urls import path

from . import views

app_name = "exams"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("start/<int:template_id>/", views.start, name="start"),
    path("practice-skill/", views.practice_skill, name="practice_skill"),
    path("practice-weak-skills/", views.practice_weak_skills, name="practice_weak_skills"),
    path("attempt/<int:attempt_id>/", views.take, name="take"),
    path("attempt/<int:attempt_id>/answer/", views.answer, name="answer"),
    path("attempt/<int:attempt_id>/submit/", views.submit, name="submit"),
    path("attempt/<int:attempt_id>/results/", views.results, name="results"),
    path("attempt/<int:attempt_id>/report/", views.report, name="report"),
    path("class-report/", views.class_report, name="class_report"),
]
