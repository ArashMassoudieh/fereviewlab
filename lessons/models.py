import re

from django.db import models
from django.templatetags.static import static
from django.urls import reverse

from questions.models import DOMAINS

STATIC_LINK = re.compile(r"\(/static/([^)\s]+)\)")
YOUTUBE_ID = re.compile(r"(?:youtube\.com/(?:watch\?v=|embed/|shorts/)|youtu\.be/)([\w-]{11})")


class Lesson(models.Model):
    """Reading and video material for one FE subject, followed by that subject's quiz."""

    domain = models.CharField(max_length=4, choices=list(DOMAINS.items()))
    slug = models.SlugField(max_length=80, unique=True)
    title = models.CharField(max_length=120)
    summary = models.CharField(max_length=300, blank=True, help_text="One or two sentences shown on the subject list.")
    body = models.TextField(help_text="Markdown. Math in \\( ... \\) or \\[ ... \\]. Figures: ![caption](/static/figures/...).")
    videos = models.JSONField(
        default=list, blank=True,
        help_text='List of {"title": ..., "url": ..., "minutes": ...}. YouTube links are embedded.',
    )
    reading_minutes = models.PositiveSmallIntegerField(default=0)
    quiz = models.ForeignKey(
        "exams.TestTemplate", null=True, blank=True, on_delete=models.SET_NULL, related_name="lessons",
        help_text="The test students take after the lesson.",
    )
    part = models.PositiveSmallIntegerField(default=1, help_text="Order of this lesson within its subject.")
    sort_order = models.PositiveSmallIntegerField(default=0)
    is_published = models.BooleanField(default=False)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["sort_order", "part", "title"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("lessons:detail", args=[self.slug])

    @property
    def domain_name(self):
        return DOMAINS[self.domain]

    def body_with_static_urls(self):
        """Body with /static/... links pointed at the fingerprinted files, so edited figures aren't cached."""
        return STATIC_LINK.sub(lambda m: f"({static(m.group(1))})", self.body)

    def video_embeds(self):
        """Videos with an embed URL when the link is a YouTube video."""
        out = []
        for v in self.videos or []:
            match = YOUTUBE_ID.search(v.get("url", ""))
            out.append({**v, "embed": f"https://www.youtube-nocookie.com/embed/{match.group(1)}" if match else ""})
        return out
