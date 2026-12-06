from functools import wraps

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db.models import Count, Q
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .forms import CourseForm, InviteForm
from .invites import (
    MAX_EMAILS_PER_BATCH, create_invitations, emails_from_upload, parse_emails, plan_invites, send_invitations,
)
from .models import Course, Enrollment


def instructor_required(view):
    @login_required
    @wraps(view)
    def wrapped(request, *args, **kwargs):
        if not request.user.is_instructor:
            raise PermissionDenied
        return view(request, *args, **kwargs)
    return wrapped


def _own_course(request, pk):
    """The instructor's own class; anyone else's is a plain 404."""
    return get_object_or_404(Course.objects.taught_by(request.user), pk=pk)


@instructor_required
def course_list(request):
    courses = Course.objects.taught_by(request.user).annotate(
        joined=Count("enrollments", filter=Q(enrollments__status=Enrollment.Status.ACTIVE)),
        pending=Count("enrollments", filter=Q(enrollments__status=Enrollment.Status.INVITED)),
    )
    return render(request, "classes/course_list.html", {"courses": courses})


@instructor_required
def course_create(request):
    form = CourseForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        course = form.save(commit=False)
        course.instructor = request.user
        course.exam = request.exam.code
        course.save()
        messages.success(request, f"Created {course.name}. Now invite your students.")
        return redirect("classes:invite", pk=course.pk)
    return render(request, "classes/course_form.html", {"form": form})


@instructor_required
def course_detail(request, pk):
    course = _own_course(request, pk)
    enrollments = course.enrollments.select_related("student").order_by("status", "email")
    counts = {s: 0 for s in Enrollment.Status.values}
    for e in enrollments:
        counts[e.status] += 1
    return render(request, "classes/course_detail.html", {
        "course": course, "enrollments": enrollments, "counts": counts, "Status": Enrollment.Status,
    })


@instructor_required
def invite(request, pk):
    """Paste or upload emails → preview what will happen → send. Nothing is sent from the first step."""
    course = _own_course(request, pk)
    if not course.is_active:
        messages.error(request, "This class is archived, so it can't take new students.")
        return redirect("classes:detail", pk=course.pk)

    if request.method == "POST" and request.POST.get("step") == "send":
        parsed = parse_emails(request.POST.get("confirmed", ""))
        plan = plan_invites(course, parsed.emails[:MAX_EMAILS_PER_BATCH], request.user)
        enrollments = create_invitations(course, plan)
        failed = send_invitations(request, enrollments)
        sent = len(enrollments) - len(failed)
        if sent:
            messages.success(request, f"Sent {sent} invitation{'s' if sent != 1 else ''}.")
        if failed:
            messages.error(request, f"Couldn't email {', '.join(failed)}. They're on the list as invited; try Resend later.")
        return redirect("classes:detail", pk=course.pk)

    form = InviteForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        text = form.cleaned_data["emails"]
        if form.cleaned_data["roster"]:
            try:
                text += "\n" + emails_from_upload(form.cleaned_data["roster"])
            except ValueError as error:
                form.add_error("roster", str(error))
        if not form.errors:
            parsed = parse_emails(text)
            too_many = len(parsed.emails) > MAX_EMAILS_PER_BATCH
            plan = plan_invites(course, parsed.emails[:MAX_EMAILS_PER_BATCH], request.user)
            return render(request, "classes/invite_preview.html", {
                "course": course, "parsed": parsed, "plan": plan, "too_many": too_many,
                "max_emails": MAX_EMAILS_PER_BATCH, "confirmed": ",".join(plan.sending),
            })
    return render(request, "classes/invite.html", {"course": course, "form": form})


def _own_enrollment(request, pk, enrollment_id):
    return get_object_or_404(Enrollment, pk=enrollment_id, course=_own_course(request, pk))


@instructor_required
@require_POST
def resend(request, pk, enrollment_id):
    enrollment = _own_enrollment(request, pk, enrollment_id)
    if enrollment.status != Enrollment.Status.INVITED:
        messages.error(request, f"{enrollment.email} isn't waiting on an invitation.")
    elif send_invitations(request, [enrollment]):
        messages.error(request, f"Couldn't email {enrollment.email}. Try again later.")
    else:
        enrollment.invited_at = timezone.now()
        enrollment.save(update_fields=["invited_at"])
        messages.success(request, f"Sent the invitation to {enrollment.email} again.")
    return redirect("classes:detail", pk=pk)


@instructor_required
@require_POST
def remove(request, pk, enrollment_id):
    enrollment = _own_enrollment(request, pk, enrollment_id)
    if enrollment.status != Enrollment.Status.REMOVED:
        was_invited = enrollment.status == Enrollment.Status.INVITED
        enrollment.remove()
        messages.success(request, f"{'Cancelled the invitation for' if was_invited else 'Removed'} {enrollment.email}.")
    return redirect("classes:detail", pk=pk)


def join(request, token):
    # Accepting an invitation comes in phase 3; the route exists so invitation emails can link to it.
    raise Http404


def join_with_code(request):
    # Joining with the class code comes in phase 3.
    raise Http404
