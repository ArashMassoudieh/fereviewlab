from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import include, path
from django.views.generic import TemplateView

from accounts.forms import LoginForm
from accounts.views import BrandedPasswordResetView, signup
from exams.views import home
from lessons.views import study_plan

urlpatterns = [
    path("", home, name="home"),
    path("about/", TemplateView.as_view(template_name="about.html"), name="about"),
    path("study-plan/", study_plan, name="study_plan"),
    path("subjects/", include("lessons.urls")),
    path("tests/", include("exams.urls")),
    path("classes/", include("classes.urls")),
    path("accounts/login/", auth_views.LoginView.as_view(authentication_form=LoginForm), name="login"),
    path("accounts/signup/", signup, name="signup"),
    path("accounts/password_reset/", BrandedPasswordResetView.as_view(), name="password_reset"),
    path("accounts/", include("django.contrib.auth.urls")),
    path("admin/", admin.site.urls),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
