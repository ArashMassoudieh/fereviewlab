from django.core.management.base import BaseCommand

from exams import proficiency
from exams.models import Attempt, AttemptItem


class Command(BaseCommand):
    help = (
        "Recompute every finished test's section score (score_after) by replaying each "
        "student's answers in order. Run after changing question difficulty scores."
    )

    def handle(self, *args, **options):
        updated = 0
        pairs = Attempt.objects.filter(submitted_at__isnull=False).values_list("user_id", "template__section").distinct()
        for user_id, section in pairs:
            attempts = Attempt.objects.filter(
                user_id=user_id, template__section=section, submitted_at__isnull=False
            ).order_by("submitted_at")
            responses = []
            for attempt in attempts:
                responses += [
                    (score, bool(correct))
                    for score, correct in AttemptItem.objects.filter(attempt=attempt)
                    .order_by("position")
                    .values_list("question__difficulty_score", "is_correct")
                ]
                est = proficiency.estimate(responses, section=section)
                attempt.theta_after, attempt.score_after = est.theta, est.score
                attempt.save(update_fields=["theta_after", "score_after"])
                updated += 1
        self.stdout.write(self.style.SUCCESS(f"Recomputed scores for {updated} finished tests."))
