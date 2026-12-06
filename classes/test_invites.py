import re

import pytest
from django.core import mail
from django.core.files.uploadedfile import SimpleUploadedFile
from django.urls import reverse

from accounts.models import User

from .invites import parse_emails
from .models import Course, Enrollment


def make_user(name, **extra):
    return User.objects.create_user(name, f"{name}@example.com", "pw-for-tests-123", first_name=name.title(), **extra)


@pytest.fixture
def instructor(db):
    return make_user("prof", is_instructor=True, last_name="Lee")


@pytest.fixture
def course(instructor):
    return Course.objects.create(instructor=instructor, name="CE 401")


@pytest.fixture
def prof_client(client, instructor):
    client.force_login(instructor)
    return client


# ---------- Parsing ----------

def test_parses_commas_semicolons_and_lines():
    parsed = parse_emails("a@x.edu, b@x.edu; c@x.edu\nd@x.edu\te@x.edu")
    assert parsed.emails == ["a@x.edu", "b@x.edu", "c@x.edu", "d@x.edu", "e@x.edu"]
    assert parsed.invalid == []


def test_parses_outlook_style_names():
    parsed = parse_emails('Smith, Sam <Sam.Smith@School.edu>; "Ana Ruiz" <ana@school.edu>')
    assert parsed.emails == ["sam.smith@school.edu", "ana@school.edu"]
    assert parsed.invalid == []  # "Smith" has no @, so it's ignored, not an error


def test_reports_typos_and_counts_repeats():
    parsed = parse_emails("good@x.edu\nbad@xedu\nGOOD@x.edu\nno-at-sign\nsam@@x.edu")
    assert parsed.emails == ["good@x.edu"]
    assert parsed.invalid == ["bad@xedu", "sam@@x.edu"]
    assert parsed.repeats == 1


# ---------- Access ----------

def test_students_cannot_open_class_pages(client, course):
    client.force_login(make_user("sam"))
    assert client.get(reverse("classes:list")).status_code == 403
    assert client.get(reverse("classes:invite", args=[course.pk])).status_code == 403


def test_logged_out_visitors_are_sent_to_log_in(client, course):
    response = client.get(reverse("classes:detail", args=[course.pk]))
    assert response.status_code == 302 and "/login/" in response.url


def test_instructor_cannot_open_another_instructors_class(client, course):
    client.force_login(make_user("otherprof", is_instructor=True))
    assert client.get(reverse("classes:detail", args=[course.pk])).status_code == 404
    response = client.post(reverse("classes:invite", args=[course.pk]), {"step": "send", "confirmed": "x@y.edu"})
    assert response.status_code == 404
    assert not Enrollment.objects.exists() and not mail.outbox


# ---------- Creating a class ----------

def test_create_class(prof_client, instructor):
    response = prof_client.post(reverse("classes:create"), {"name": "CE 401, Spring 2027"})
    course = Course.objects.get()
    assert course.instructor == instructor and course.exam == "FE"
    assert response.url == reverse("classes:invite", args=[course.pk])
    assert b"CE 401, Spring 2027" in prof_client.get(reverse("classes:list")).content


# ---------- Inviting ----------

def test_preview_sends_nothing(prof_client, course):
    response = prof_client.post(reverse("classes:invite", args=[course.pk]), {
        "step": "preview", "emails": "new@school.edu, bad@school, prof@example.com, new@school.edu",
    })
    assert response.status_code == 200
    assert response.context["plan"].to_invite == ["new@school.edu"]
    assert response.context["plan"].yourself
    assert response.context["parsed"].invalid == ["bad@school"]
    assert not Enrollment.objects.exists() and not mail.outbox


def test_preview_sorts_existing_students(prof_client, course):
    Enrollment.objects.create(course=course, email="waiting@school.edu")
    Enrollment.objects.create(course=course, email="joined@school.edu").accept(make_user("joined"))
    gone = Enrollment.objects.create(course=course, email="gone@school.edu")
    gone.remove()
    plan = prof_client.post(reverse("classes:invite", args=[course.pk]), {
        "step": "preview", "emails": "waiting@school.edu\njoined@school.edu\ngone@school.edu\nfresh@school.edu",
    }).context["plan"]
    assert plan.to_invite == ["fresh@school.edu"]
    assert plan.to_reinvite == ["gone@school.edu"]
    assert plan.already_invited == ["waiting@school.edu"]
    assert plan.already_joined == ["joined@school.edu"]


def test_empty_form_shows_an_error(prof_client, course):
    response = prof_client.post(reverse("classes:invite", args=[course.pk]), {"step": "preview", "emails": "  "})
    assert b"Paste some email addresses" in response.content


def test_csv_roster_upload(prof_client, course):
    roster = SimpleUploadedFile("roster.csv", b"\xef\xbb\xbfName,Email,Section\nSam Smith,sam@school.edu,01\nAna Ruiz,ANA@school.edu,02\n", content_type="text/csv")
    response = prof_client.post(reverse("classes:invite", args=[course.pk]), {"step": "preview", "emails": "", "roster": roster})
    assert response.context["plan"].to_invite == ["sam@school.edu", "ana@school.edu"]
    assert response.context["parsed"].invalid == []


def test_send_creates_invitations_and_emails_each_student(prof_client, course):
    response = prof_client.post(reverse("classes:invite", args=[course.pk]), {
        "step": "send", "confirmed": "sam@school.edu,ana@school.edu",
    })
    assert response.url == reverse("classes:detail", args=[course.pk])
    assert set(Enrollment.objects.values_list("email", "status")) == {
        ("sam@school.edu", "invited"), ("ana@school.edu", "invited"),
    }
    assert len(mail.outbox) == 2
    message = next(m for m in mail.outbox if m.to == ["sam@school.edu"])
    assert message.subject == "Prof Lee invited you to CE 401 on FE Review Lab"
    assert message.reply_to == ["Prof Lee <prof@example.com>"]
    token = Enrollment.objects.get(email="sam@school.edu").token
    assert re.search(rf"https?://\S+/classes/join/{token}/", message.body)
    assert course.join_code in message.body


def test_sending_twice_does_not_duplicate(prof_client, course):
    url = reverse("classes:invite", args=[course.pk])
    prof_client.post(url, {"step": "send", "confirmed": "sam@school.edu"})
    prof_client.post(url, {"step": "send", "confirmed": "sam@school.edu"})
    assert Enrollment.objects.count() == 1 and len(mail.outbox) == 1


def test_reinvite_after_removal_gets_a_fresh_link(prof_client, course):
    student = make_user("sam")
    e = Enrollment.objects.create(course=course, email="sam@school.edu")
    old_token = e.token
    e.accept(student)
    e.remove()
    prof_client.post(reverse("classes:invite", args=[course.pk]), {"step": "send", "confirmed": "sam@school.edu"})
    e.refresh_from_db()
    assert e.status == Enrollment.Status.INVITED and e.student is None and e.token != old_token
    assert len(mail.outbox) == 1


def test_archived_class_takes_no_invitations(prof_client, course):
    course.is_active = False
    course.save()
    response = prof_client.post(reverse("classes:invite", args=[course.pk]), {"step": "send", "confirmed": "sam@school.edu"})
    assert response.status_code == 302
    assert not Enrollment.objects.exists() and not mail.outbox


# ---------- Managing the list ----------

def test_resend_and_cancel(prof_client, course):
    e = Enrollment.objects.create(course=course, email="sam@school.edu")
    prof_client.post(reverse("classes:resend", args=[course.pk, e.pk]))
    assert len(mail.outbox) == 1 and mail.outbox[0].to == ["sam@school.edu"]
    prof_client.post(reverse("classes:remove", args=[course.pk, e.pk]))
    e.refresh_from_db()
    assert e.status == Enrollment.Status.REMOVED


def test_cannot_manage_enrollments_in_someone_elses_class(client, course):
    e = Enrollment.objects.create(course=course, email="sam@school.edu")
    client.force_login(make_user("otherprof", is_instructor=True))
    assert client.post(reverse("classes:remove", args=[course.pk, e.pk])).status_code == 404
    assert client.post(reverse("classes:resend", args=[course.pk, e.pk])).status_code == 404
    e.refresh_from_db()
    assert e.status == Enrollment.Status.INVITED and not mail.outbox


def test_class_page_lists_students(prof_client, course):
    Enrollment.objects.create(course=course, email="waiting@school.edu")
    Enrollment.objects.create(course=course, email="joined@school.edu").accept(make_user("joined"))
    content = prof_client.get(reverse("classes:detail", args=[course.pk])).content.decode()
    assert "waiting@school.edu" in content and "joined@school.edu" in content
    assert course.join_code in content


def test_nav_shows_my_classes_only_to_instructors(client, instructor):
    client.force_login(instructor)
    assert b"My classes" in client.get(reverse("about")).content
    client.force_login(make_user("sam"))
    assert b"My classes" not in client.get(reverse("about")).content
