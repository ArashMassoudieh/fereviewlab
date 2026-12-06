import logging
from email.utils import formataddr, parseaddr
from zoneinfo import ZoneInfo

from django.conf import settings
from django.contrib.auth import login
from django.contrib.auth.views import PasswordResetView
from django.core.mail import send_mail
from django.shortcuts import redirect, render
from django.utils import timezone

from exams.catalog import FROM_ADDRESSES

from .forms import SignUpForm
from .models import User


logger = logging.getLogger(__name__)


def notify_new_signup(request, user):
    """Email the site owner about a new account. Never blocks or breaks sign-up."""
    recipients = settings.SIGNUP_NOTIFY_EMAILS
    if not recipients:
        return
    exam = request.exam
    joined = timezone.localtime(user.date_joined, ZoneInfo(settings.STUDENT_TIME_ZONE))
    body = "\n".join([
        f"A new student signed up on {exam.site_name} ({request.get_host()}).",
        "",
        f"Name:      {user.first_name}",
        f"Username:  {user.username}",
        f"Email:     {user.email}",
        f"Joined:    {joined:%b} {joined.day}, {joined.year} at {joined.hour % 12 or 12}:{joined:%M %p %Z}",
        "",
        f"Total accounts: {User.objects.count()}",
        f"See all users: https://{request.get_host()}/admin/accounts/user/",
    ])
    address = FROM_ADDRESSES.get(exam.code) or parseaddr(settings.DEFAULT_FROM_EMAIL)[1]
    try:
        send_mail(
            f"New sign-up on {exam.site_name}: {user.first_name or user.username}",
            body, formataddr((exam.site_name, address)), recipients,
        )
    except Exception:
        logger.exception("Could not send the new sign-up notification for user %s", user.pk)


def signup(request):
    from classes.views import pending_instructor_invite, pending_invitation

    invitation = pending_invitation(request)  # opened a class invitation before signing up
    instructor_invite = pending_instructor_invite(request)  # or an instructor invitation
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            notify_new_signup(request, user)
            if instructor_invite:
                return redirect("classes:instructor_join", token=instructor_invite.token)
            if invitation:
                return redirect("classes:join", token=invitation.token)
            return redirect("home")
    else:
        invited = instructor_invite or invitation
        form = SignUpForm(initial={"email": invited.email} if invited else None)
    return render(request, "registration/signup.html", {
        "form": form, "invitation": invitation, "instructor_invite": instructor_invite,
    })


class BrandedPasswordResetView(PasswordResetView):
    """Password reset emails carry the brand (FE Review Lab) of the site used."""

    def form_valid(self, form):
        brand = self.request.exam.site_name
        address = FROM_ADDRESSES.get(self.request.exam.code) or parseaddr(settings.DEFAULT_FROM_EMAIL)[1]
        self.extra_email_context = {"brand": brand}
        self.from_email = formataddr((brand, address))
        return super().form_valid(form)
