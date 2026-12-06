from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Custom user so we can add profile fields later without a painful migration."""

    email = models.EmailField(unique=True)
    is_content_editor = models.BooleanField(
        default=False,
        help_text="Can add and edit questions in the question bank.",
    )
    is_instructor = models.BooleanField(
        default=False,
        help_text="Can create classes, invite students, and see the progress of students who join.",
    )
