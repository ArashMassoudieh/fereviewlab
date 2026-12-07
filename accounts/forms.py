from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .models import User


class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("first_name", "username", "email")
        labels = {"first_name": "First name"}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["first_name"].required = True


class LoginForm(AuthenticationForm):
    """The login form, labelled for the username-or-email backend."""

    error_messages = {
        **AuthenticationForm.error_messages,
        "invalid_login": "That username or email and password don't match. Note that the password is case-sensitive.",
    }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].label = "Username or email"
