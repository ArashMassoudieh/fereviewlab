import pytest
from django.urls import reverse

from accounts.models import User

from .models import Course, Enrollment, visible_students


def make_user(name, **extra):
    return User.objects.create_user(name, f"{name}@example.com", "pw-for-tests-123", first_name=name.title(), **extra)


@pytest.fixture
def instructor(db):
    return make_user("prof", is_instructor=True, last_name="Lee")


@pytest.fixture
def course(instructor):
    return Course.objects.create(instructor=instructor, name="CE 401")


@pytest.fixture
def invite(course):
    return Enrollment.objects.create(course=course, email="sam@example.com")


def join_url(enrollment):
    return reverse("classes:join", args=[enrollment.token])


# ---------- Invitation link ----------

def test_logged_out_visitor_sees_what_is_shared(client, invite):
    response = client.get(join_url(invite))
    assert response.status_code == 200
    content = response.content.decode()
    assert "Prof Lee" in content and "CE 401" in content
    assert "Create an account" in content and "Log in" in content
    invite.refresh_from_db()
    assert invite.status == Enrollment.Status.INVITED  # opening the link accepts nothing


def test_opening_the_link_while_logged_in_does_not_join(client, invite):
    sam = make_user("sam")
    client.force_login(sam)
    response = client.get(join_url(invite))
    assert b"Join the class" in response.content
    assert sam not in visible_students(invite.course.instructor)


def test_accepting_shares_progress(client, invite, instructor):
    sam = make_user("sam")
    client.force_login(sam)
    response = client.post(join_url(invite), {"choice": "accept"})
    assert response.url == reverse("classes:joined")
    invite.refresh_from_db()
    assert invite.status == Enrollment.Status.ACTIVE and invite.student == sam
    assert list(visible_students(instructor)) == [sam]


def test_declining_shares_nothing(client, invite, instructor):
    client.force_login(make_user("sam"))
    client.post(join_url(invite), {"choice": "decline"})
    invite.refresh_from_db()
    assert invite.status == Enrollment.Status.DECLINED and invite.student is None
    assert not visible_students(instructor).exists()


def test_link_works_only_once(client, invite):
    client.force_login(make_user("sam"))
    client.post(join_url(invite), {"choice": "accept"})
    client.force_login(make_user("intruder"))
    response = client.post(join_url(invite), {"choice": "accept"})
    assert response.status_code == 404
    invite.refresh_from_db()
    assert invite.student.username == "sam"


def test_the_student_who_joined_is_sent_to_their_classes(client, invite):
    sam = make_user("sam")
    client.force_login(sam)
    client.post(join_url(invite), {"choice": "accept"})
    assert client.get(join_url(invite)).url == reverse("classes:joined")


@pytest.mark.parametrize("change", ["cancelled", "archived", "bogus"])
def test_unavailable_invitations(client, invite, change):
    url = join_url(invite)
    if change == "cancelled":
        invite.remove()
    elif change == "archived":
        invite.course.is_active = False
        invite.course.save()
    else:
        url = reverse("classes:join", args=["not-a-real-token"])
    client.force_login(make_user("sam"))
    response = client.post(url, {"choice": "accept"})
    assert response.status_code == 404
    assert b"isn't available" in response.content
    assert not visible_students(invite.course.instructor).exists()


def test_logged_in_as_another_address_is_noted(client, invite):
    client.force_login(make_user("samuel"))
    assert b"This invitation was sent to sam@example.com" in client.get(join_url(invite)).content


def test_second_invitation_for_a_student_already_in(client, course, invite):
    sam = make_user("sam")
    client.force_login(sam)
    client.post(join_url(invite), {"choice": "accept"})
    second = Enrollment.objects.create(course=course, email="sam.personal@example.com")
    client.post(join_url(second), {"choice": "accept"})
    assert course.enrollments.count() == 1
    assert course.enrollments.get().student == sam


def test_dropped_student_can_accept_a_new_invitation(client, course, invite, instructor):
    sam = make_user("sam")
    client.force_login(sam)
    client.post(join_url(invite), {"choice": "accept"})
    invite.refresh_from_db()
    invite.remove()
    new = Enrollment.objects.create(course=course, email="sam.other@example.com")
    client.post(join_url(new), {"choice": "accept"})
    assert list(visible_students(instructor)) == [sam]


# ---------- Signing up or logging in from an invitation ----------

def test_sign_up_from_invitation_prefills_email_then_asks_to_join(client, invite, instructor):
    client.get(join_url(invite))
    page = client.get(reverse("signup"))
    assert page.context["form"].initial["email"] == "sam@example.com"
    assert b"you can join CE 401" in page.content
    response = client.post(reverse("signup"), {
        "first_name": "Sam", "username": "sam", "email": "sam@example.com",
        "password1": "a-good-password-789", "password2": "a-good-password-789",
    })
    assert response.url == join_url(invite)
    assert not visible_students(instructor).exists()  # still has to confirm
    client.post(join_url(invite), {"choice": "accept"})
    assert visible_students(instructor).get().username == "sam"


def test_plain_sign_up_is_unchanged(client, db):
    response = client.post(reverse("signup"), {
        "first_name": "Ana", "username": "ana", "email": "ana@example.com",
        "password1": "a-good-password-789", "password2": "a-good-password-789",
    })
    assert response.url == reverse("home")


def test_log_in_link_returns_to_invitation(client, invite):
    content = client.get(join_url(invite)).content.decode()
    assert f"/accounts/login/?next=/classes/join/{invite.token}/" in content


# ---------- Class code ----------

def test_join_with_code_asks_before_joining(client, course, instructor):
    sam = make_user("sam")
    client.force_login(sam)
    found = client.post(reverse("classes:joined"), {"code": course.join_code.lower()})
    assert found.context["found"] == course
    assert not visible_students(instructor).exists()
    client.post(reverse("classes:joined"), {"code": course.join_code, "confirm": "1"})
    assert list(visible_students(instructor)) == [sam]
    assert course.enrollments.get().email == "sam@example.com"


def test_wrong_or_archived_code(client, course):
    client.force_login(make_user("sam"))
    assert b"No open class has that code" in client.post(reverse("classes:joined"), {"code": "ZZZZZZ"}).content
    course.is_active = False
    course.save()
    assert b"No open class has that code" in client.post(reverse("classes:joined"), {"code": course.join_code}).content


def test_code_uses_a_pending_invitation_for_the_same_email(client, course, invite):
    client.force_login(make_user("sam"))
    client.post(reverse("classes:joined"), {"code": course.join_code, "confirm": "1"})
    invite.refresh_from_db()
    assert invite.status == Enrollment.Status.ACTIVE and course.enrollments.count() == 1


def test_dropped_student_cannot_rejoin_with_code(client, course, invite, instructor):
    sam = make_user("sam")
    client.force_login(sam)
    client.post(join_url(invite), {"choice": "accept"})
    invite.refresh_from_db()
    invite.remove()
    response = client.post(reverse("classes:joined"), {"code": course.join_code, "confirm": "1"}, follow=True)
    assert b"You were removed from CE 401" in response.content
    assert not visible_students(instructor).exists()


def test_code_page_requires_login(client):
    response = client.get(reverse("classes:joined"))
    assert response.status_code == 302 and "/login/" in response.url


# ---------- Leaving ----------

def test_student_can_leave_and_rejoin(client, course, invite, instructor):
    sam = make_user("sam")
    client.force_login(sam)
    client.post(join_url(invite), {"choice": "accept"})
    assert b"CE 401" in client.get(reverse("classes:joined")).content
    invite.refresh_from_db()
    client.post(reverse("classes:leave", args=[invite.pk]))
    invite.refresh_from_db()
    assert invite.status == Enrollment.Status.LEFT
    assert not visible_students(instructor).exists()
    client.post(reverse("classes:joined"), {"code": course.join_code, "confirm": "1"})
    assert list(visible_students(instructor)) == [sam]


def test_cannot_leave_for_someone_else(client, course, invite):
    client.force_login(make_user("sam"))
    client.post(join_url(invite), {"choice": "accept"})
    invite.refresh_from_db()
    client.force_login(make_user("mallory"))
    assert client.post(reverse("classes:leave", args=[invite.pk])).status_code == 404
    invite.refresh_from_db()
    assert invite.status == Enrollment.Status.ACTIVE


def test_instructor_sees_declined_and_left(client, course, instructor):
    a = Enrollment.objects.create(course=course, email="a@example.com")
    a.decline()
    b = Enrollment.objects.create(course=course, email="b@example.com")
    b.accept(make_user("bee"))
    b.leave()
    client.force_login(instructor)
    content = client.get(reverse("classes:detail", args=[course.pk])).content.decode()
    assert "Declined" in content and "Left" in content
    plan = client.post(reverse("classes:invite", args=[course.pk]), {
        "step": "preview", "emails": "a@example.com, b@example.com"}).context["plan"]
    assert plan.to_reinvite == ["a@example.com", "b@example.com"]
