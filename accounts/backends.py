from django.contrib.auth.backends import ModelBackend
from django.db.models import Q

from .models import User


class UsernameOrEmailBackend(ModelBackend):
    """Log in with either the username or the email address, ignoring case.

    People remember the address they signed up with more often than the
    username they picked, and Django's default backend only takes the username.
    """

    def authenticate(self, request, username=None, password=None, **kwargs):
        if username is None:
            username = kwargs.get(User.USERNAME_FIELD)
        if not username or password is None:
            return None
        login = username.strip()
        matches = User.objects.filter(Q(username__iexact=login) | Q(email__iexact=login))
        found = False
        # An exact username match wins over a case-insensitive or email match,
        # so two accounts that differ only in case still each work.
        for user in sorted(matches, key=lambda u: u.username != login):
            found = True
            if user.check_password(password) and self.user_can_authenticate(user):
                return user
        if not found:
            # Run the hasher anyway so a missing account takes as long as a wrong password.
            User().set_password(password)
        return None
