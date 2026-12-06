import pytest
from django.db import IntegrityError, transaction
from django.urls import reverse

from accounts.models import User

from .models import JOIN_CODE_ALPHABET, Course, Enrollment, visible_students


def make_user(name, **extra):
    return User.objects.create_user(name, f"{name}@example.com", "pw-for-tests-123", first_name=name.title(), **extra)


@pytest.fixture
def instructor(db):
    return make_user("prof", is_instructor=True)


@pytest.fixture
def course(instructor):
    return Course.objects.create(instructor=instructor, name="CE 401")


def test_course_gets_a_readable_join_code(course):
    assert len(course.join_code) == 6
    assert set(course.join_code) <= set(JOIN_CODE_ALPHABET)


def test_invited_email_is_stored_lowercase_and_unique_per_course(course):
    Enrollment.objects.create(course=course, email="  Sam@Example.COM ")
    assert Enrollment.objects.get().email == "sam@example.com"
    with pytest.raises(IntegrityError), transaction.atomic():
        Enrollment.objects.create(course=course, email="sam@example.com")


def test_each_invitation_has_its_own_token(course):
    a = Enrollment.objects.create(course=course, email="a@example.com")
    b = Enrollment.objects.create(course=course, email="b@example.com")
    assert a.token and b.token and a.token != b.token


def test_accept_links_the_student_once(course):
    student = make_user("sam")
    invite = Enrollment.objects.create(course=course, email="sam@example.com")
    invite.accept(student)
    invite.refresh_from_db()
    assert invite.student == student
    assert invite.status == Enrollment.Status.ACTIVE
    assert invite.accepted_at is not None
    with pytest.raises(ValueError):
        invite.accept(make_user("intruder"))


def test_instructor_sees_only_students_who_joined_their_class(instructor, course):
    joined = make_user("joined")
    Enrollment.objects.create(course=course, email="joined@example.com").accept(joined)
    # Invited but not accepted: an email match alone must not expose this student.
    pending = make_user("pending")
    Enrollment.objects.create(course=course, email="pending@example.com")
    # Joined, then left.
    left = make_user("left")
    gone = Enrollment.objects.create(course=course, email="left@example.com")
    gone.accept(left)
    gone.remove()
    # Joined someone else's class.
    other_prof = make_user("otherprof", is_instructor=True)
    other_course = Course.objects.create(instructor=other_prof, name="CE 402")
    stranger = make_user("stranger")
    Enrollment.objects.create(course=other_course, email="stranger@example.com").accept(stranger)

    assert list(visible_students(instructor)) == [joined]
    assert list(visible_students(other_prof)) == [stranger]
    assert pending not in visible_students(instructor)


def test_visible_students_can_be_limited_to_one_course(instructor, course):
    second = Course.objects.create(instructor=instructor, name="CE 401 lab")
    a, b = make_user("alpha"), make_user("bravo")
    Enrollment.objects.create(course=course, email="alpha@example.com").accept(a)
    Enrollment.objects.create(course=second, email="bravo@example.com").accept(b)
    Enrollment.objects.create(course=second, email="alpha@example.com").accept(a)

    assert set(visible_students(instructor)) == {a, b}  # no duplicates for alpha
    assert visible_students(instructor).count() == 2
    assert list(visible_students(instructor, course)) == [a]


def test_someone_elses_course_shows_nobody(instructor):
    other_prof = make_user("otherprof", is_instructor=True)
    theirs = Course.objects.create(instructor=other_prof, name="CE 402")
    student = make_user("sam")
    Enrollment.objects.create(course=theirs, email="sam@example.com").accept(student)
    assert not visible_students(instructor, theirs).exists()


def test_losing_instructor_status_hides_students(instructor, course):
    student = make_user("sam")
    Enrollment.objects.create(course=course, email="sam@example.com").accept(student)
    instructor.is_instructor = False
    instructor.save()
    assert not visible_students(instructor).exists()
    assert not Course.objects.taught_by(instructor).exists()


def test_a_student_can_be_in_two_classes(instructor, course):
    other_prof = make_user("otherprof", is_instructor=True)
    other_course = Course.objects.create(instructor=other_prof, name="CE 402")
    student = make_user("sam")
    Enrollment.objects.create(course=course, email="sam@example.com").accept(student)
    Enrollment.objects.create(course=other_course, email="sam@example.com").accept(student)
    assert student in visible_students(instructor)
    assert student in visible_students(other_prof)


def test_admin_course_page_lists_counts(client, course):
    admin = User.objects.create_superuser("boss", "boss@example.com", "admin-pass-123")
    client.force_login(admin)
    Enrollment.objects.create(course=course, email="a@example.com")
    response = client.get(reverse("admin:classes_course_changelist"))
    assert response.status_code == 200
    assert b"CE 401" in response.content
