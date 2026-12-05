"""Create or update lessons (and their quizzes) from Markdown files in content/lessons/.

Each file starts with a JSON header between two lines of three dashes:

    ---
    {"slug": "fluid-mechanics", "domain": "FLM", "title": "Fluid Mechanics",
     "summary": "...", "sort_order": 8, "reading_minutes": 35,
     "videos": [{"title": "...", "url": "https://www.youtube.com/watch?v=...", "minutes": 12}],
     "quiz": {"name": "Fluid Mechanics quiz", "num_questions": 25, "time_limit_minutes": 75}}
    ---
    Lesson body in Markdown...

Re-running updates lessons in place, matched by slug.
"""

import json
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from exams.models import TestTemplate
from lessons.models import Lesson
from questions.models import DOMAINS, DOMAIN_SECTION


def parse(path):
    text = Path(path).read_text(encoding="utf-8")
    parts = text.split("\n---\n", 1) if text.startswith("---\n") else None
    if not parts:
        raise CommandError(f"{path}: must start with a '---' JSON header")
    header = json.loads(parts[0][4:])
    return header, parts[1].strip() + "\n"


class Command(BaseCommand):
    help = "Import lessons from Markdown files (default: content/lessons/*.md)."

    def add_arguments(self, parser):
        parser.add_argument("files", nargs="*")
        parser.add_argument("--publish", action="store_true", help="Mark imported lessons as published.")
        parser.add_argument("--prune", action="store_true", help="Delete lessons whose slug is in none of the files.")

    @transaction.atomic
    def handle(self, *args, files=(), publish=False, prune=False, **options):
        paths = files or sorted(Path("content/lessons").glob("*.md"))
        slugs = []
        for path in paths:
            header, body = parse(path)
            domain = header["domain"]
            if domain not in DOMAINS:
                raise CommandError(f"{path}: unknown domain {domain!r}")
            limit = Lesson._meta.get_field("summary").max_length
            if len(header.get("summary", "")) > limit:
                raise CommandError(f"{path}: summary is longer than {limit} characters")

            quiz = None
            if q := header.get("quiz"):
                quiz, _ = TestTemplate.objects.update_or_create(
                    name=q["name"],
                    defaults={
                        "section": DOMAIN_SECTION[domain],
                        "domain": domain,
                        "kind": TestTemplate.Kind.STANDARD,
                        "description": q.get("description", f"{q['num_questions']} questions on {DOMAINS[domain]}"),
                        "num_questions": q["num_questions"],
                        "time_limit_minutes": q["time_limit_minutes"],
                        "sort_order": header.get("sort_order", 0),
                    },
                )

            lesson, created = Lesson.objects.update_or_create(
                slug=header["slug"],
                defaults={
                    "domain": domain,
                    "title": header["title"],
                    "summary": header.get("summary", ""),
                    "body": body,
                    "videos": header.get("videos", []),
                    "reading_minutes": header.get("reading_minutes", 0),
                    "part": header.get("part", 1),
                    "sort_order": header.get("sort_order", 0),
                    "quiz": quiz,
                },
            )
            if publish and not lesson.is_published:
                lesson.is_published = True
                lesson.save(update_fields=["is_published"])
            slugs.append(lesson.slug)
            self.stdout.write(f"{'Created' if created else 'Updated'} {lesson.slug}")
        if prune:
            for lesson in Lesson.objects.exclude(slug__in=slugs):
                self.stdout.write(f"Deleted {lesson.slug}")
                lesson.delete()
