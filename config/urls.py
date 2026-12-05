from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

from accounts.views import BrandedPasswordResetView, signup
from exams.views import home

urlpatterns = [
    path("", home, name="home"),
    path("subjects/", include("lessons.urls")),
    path("tests/", include("exams.urls")),
    path("accounts/signup/", signup, name="signup"),
    path("accounts/password_reset/", BrandedPasswordResetView.as_view(), name="password_reset"),
    path("accounts/", include("django.contrib.auth.urls")),
    path("admin/", admin.site.urls),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
