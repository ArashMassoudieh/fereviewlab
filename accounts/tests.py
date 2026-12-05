import re

import pytest
from django.core import mail
from django.urls import reverse

from .models import User


@pytest.mark.django_db
def test_password_reset_email_link_works(client):
    User.objects.create_user("student", "student@example.com", "old-password-123")
    response = client.post(reverse("password_reset"), {"email": "student@example.com"})
    assert response.status_code == 302

    assert len(mail.outbox) == 1
    message = mail.outbox[0]
    assert message.subject == "Reset your FE Review Lab password"
    link = re.search(r"https?://\S+", message.body).group(0)

    page = client.get(link, follow=True)
    assert b"Choose a new password" in page.content
    done = client.post(page.redirect_chain[-1][0], {
        "new_password1": "a-much-better-password-456",
        "new_password2": "a-much-better-password-456",
    })
    assert done.status_code == 302
    assert User.objects.get(username="student").check_password("a-much-better-password-456")


@pytest.mark.django_db
def test_password_reset_does_not_reveal_unknown_emails(client):
    response = client.post(reverse("password_reset"), {"email": "nobody@example.com"}, follow=True)
    assert b"If an account uses that address" in response.content
    assert len(mail.outbox) == 0


@pytest.mark.django_db
def test_admin_can_export_users_csv(client):
    admin = User.objects.create_superuser("boss", "boss@example.com", "admin-pass-123")
    User.objects.create_user("stu", "stu@example.com", "pw-for-tests-123", first_name="Stu")
    client.force_login(admin)
    ids = list(User.objects.values_list("pk", flat=True))
    r = client.post("/admin/accounts/user/", {"action": "export_csv", "_selected_action": ids})
    assert r.status_code == 200 and r["Content-Type"] == "text/csv"
    lines = r.content.decode().splitlines()
    assert lines[0].startswith("username,first_name,last_name,email")
    assert any(line.startswith("stu,Stu,,stu@example.com") for line in lines)


@pytest.mark.django_db
def test_students_cannot_reach_user_admin(client):
    User.objects.create_user("stu", "stu@example.com", "pw-for-tests-123")
    client.login(username="stu", password="pw-for-tests-123")
    r = client.get("/admin/accounts/user/")
    assert r.status_code == 302 and "/admin/login/" in r.url



SIGNUP = {"first_name": "Nia", "username": "nia", "email": "nia@example.com",
          "password1": "a-strong-pass-123", "password2": "a-strong-pass-123"}


@pytest.mark.django_db
def test_owner_is_emailed_about_new_signups(client, settings):
    settings.SIGNUP_NOTIFY_EMAILS = ["owner@example.com"]
    settings.ALLOWED_HOSTS = ["fereviewlab.org"]
    assert client.post(reverse("signup"), SIGNUP, HTTP_HOST="fereviewlab.org").status_code == 302
    assert len(mail.outbox) == 1
    msg = mail.outbox[0]
    assert msg.to == ["owner@example.com"]
    assert msg.subject == "New sign-up on FE Review Lab: Nia"
    assert "nia@example.com" in msg.body and "Total accounts" in msg.body and ": 1" in msg.body


@pytest.mark.django_db
def test_signup_still_works_if_notification_fails(client, settings, monkeypatch):
    settings.SIGNUP_NOTIFY_EMAILS = ["owner@example.com"]
    def broken(*args, **kwargs):
        raise ConnectionError("SES is down")
    monkeypatch.setattr("accounts.views.send_mail", broken)
    assert client.post(reverse("signup"), SIGNUP).status_code == 302
    assert User.objects.filter(username="nia").exists()


@pytest.mark.django_db
def test_no_notification_when_not_configured(client, settings):
    settings.SIGNUP_NOTIFY_EMAILS = []
    client.post(reverse("signup"), SIGNUP)
    assert len(mail.outbox) == 0
