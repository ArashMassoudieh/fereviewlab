import re

import pytest
from django.core import mail
from django.urls import reverse

from accounts.models import User

from .models import InstructorInvite

pytestmark = pytest.mark.django_db


def make_user(name, **extra):
    return User.objects.create_user(name, f"{name}@example.com", "pw-for-tests-123", first_name=name.title(), **extra)


@pytest.fixture
def staff(client):
    boss = make_user("boss", is_staff=True, last_name="Admin")
    client.force_login(boss)
    return boss


def invite_url(invite):
    return reverse("classes:instructor_join", args=[invite.token])


def test_only_staff_can_open_the_page(client):
    client.force_login(make_user("prof", is_instructor=True))
    response = client.get(reverse("classes:instructor_invites"))
    assert response.status_code == 302 and "/admin/login/" in response.url
    client.force_login(make_user("sam"))
    assert client.post(reverse("classes:instructor_invites"), {"emails": "x@y.edu"}).status_code == 302
    assert not InstructorInvite.objects.exists() and not mail.outbox


def test_staff_invite_sends_one_email_each(client, staff):
    make_user("already", is_instructor=True)
    response = client.post(reverse("classes:instructor_invites"), {
        "emails": "New.Prof@School.edu, other@school.edu\nalready@example.com\nbad@school",
    }, follow=True)
    assert set(InstructorInvite.objects.values_list("email", flat=True)) == {"new.prof@school.edu", "other@school.edu"}
    assert len(mail.outbox) == 2
    message = next(m for m in mail.outbox if m.to == ["new.prof@school.edu"])
    assert message.subject == "Boss Admin invited you to be an instructor on FE Review Lab"
    assert message.reply_to == ["Boss Admin <boss@example.com>"]
    token = InstructorInvite.objects.get(email="new.prof@school.edu").token
    assert re.search(rf"https?://\S+/classes/become-instructor/{token}/", message.body)
    content = response.content.decode()
    assert "already@example.com (already an instructor)" in content
    assert "bad@school (not a valid address)" in content


def test_inviting_twice_does_not_duplicate(client, staff):
    for _ in range(2):
        client.post(reverse("classes:instructor_invites"), {"emails": "new@school.edu"})
    assert InstructorInvite.objects.count() == 1 and len(mail.outbox) == 1


def test_resend_and_cancel(client, staff):
    invite = InstructorInvite.objects.create(email="new@school.edu", invited_by=staff)
    client.post(reverse("classes:instructor_invite_action", args=[invite.pk, "resend"]))
    assert len(mail.outbox) == 1
    client.post(reverse("classes:instructor_invite_action", args=[invite.pk, "revoke"]))
    invite.refresh_from_db()
    assert invite.status == InstructorInvite.Status.REVOKED
    assert client.get(invite_url(invite)).status_code == 404


def test_page_lists_invites_and_instructors(client, staff):
    InstructorInvite.objects.create(email="pending@school.edu", invited_by=staff)
    make_user("prof", is_instructor=True)
    content = client.get(reverse("classes:instructor_invites")).content.decode()
    assert "pending@school.edu" in content and "prof@example.com" in content


def test_logged_in_user_accepts_and_becomes_instructor(client):
    invite = InstructorInvite.objects.create(email="prof@example.com")
    prof = make_user("prof")
    client.force_login(prof)
    page = client.get(invite_url(invite))
    assert b"Accept and set up my classes" in page.content
    prof.refresh_from_db()
    assert not prof.is_instructor  # opening the link changes nothing
    response = client.post(invite_url(invite))
    assert response.url == reverse("classes:list")
    prof.refresh_from_db()
    invite.refresh_from_db()
    assert prof.is_instructor and invite.status == InstructorInvite.Status.ACCEPTED and invite.accepted_by == prof


def test_link_works_once(client):
    invite = InstructorInvite.objects.create(email="prof@example.com")
    client.force_login(make_user("prof"))
    client.post(invite_url(invite))
    intruder = make_user("intruder")
    client.force_login(intruder)
    assert client.post(invite_url(invite)).status_code == 404
    intruder.refresh_from_db()
    assert not intruder.is_instructor


def test_new_visitor_signs_up_then_accepts(client):
    invite = InstructorInvite.objects.create(email="newprof@school.edu")
    page = client.get(invite_url(invite))
    assert b"Create an account" in page.content
    signup = client.get(reverse("signup"))
    assert signup.context["form"].initial["email"] == "newprof@school.edu"
    assert b"instructor account" in signup.content
    response = client.post(reverse("signup"), {
        "first_name": "Nia", "username": "nia", "email": "newprof@school.edu",
        "password1": "a-good-password-789", "password2": "a-good-password-789",
    })
    assert response.url == invite_url(invite)
    assert not User.objects.get(username="nia").is_instructor  # still has to accept
    client.post(invite_url(invite))
    assert User.objects.get(username="nia").is_instructor


def test_existing_instructor_opening_link_just_uses_it(client):
    invite = InstructorInvite.objects.create(email="prof@example.com")
    client.force_login(make_user("prof", is_instructor=True))
    assert client.get(invite_url(invite)).url == reverse("classes:list")
    invite.refresh_from_db()
    assert invite.status == InstructorInvite.Status.ACCEPTED


def test_nav_link_for_staff_only(client, staff):
    assert b"Instructors</a>" in client.get(reverse("about")).content
    client.force_login(make_user("sam"))
    assert b"Instructors</a>" not in client.get(reverse("about")).content
