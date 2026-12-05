from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError

from questions.importer import import_questions, load_file, with_handbook_refs
from questions.models import Question


class Command(BaseCommand):
    help = "Import questions from one or more JSON files. Existing questions are updated by id."

    def add_arguments(self, parser):
        parser.add_argument("paths", nargs="+")
        parser.add_argument(
            "--approve",
            action="store_true",
            help="Mark newly created questions as approved instead of draft.",
        )

    def handle(self, *args, paths, approve, **options):
        status = Question.Status.APPROVED if approve else Question.Status.DRAFT
        for path in paths:
            try:
                created, updated = import_questions(with_handbook_refs(load_file(path)), status=status)
            except ValidationError as exc:
                raise CommandError(f"{path}:\n  " + "\n  ".join(exc.messages)) from exc
            self.stdout.write(self.style.SUCCESS(f"{path}: {created} created, {updated} updated"))
