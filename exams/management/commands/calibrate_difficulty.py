"""Re-estimate question difficulty from students' answers.

Percent correct is misleading on adaptive tests (hard questions are mostly
seen by strong students), so each question's difficulty is estimated with the
same Rasch model used for students: given each answering student's ability,
which difficulty best explains who got it right? The expert rating acts as a
prior, so difficulty moves gradually as evidence accumulates.
"""

import math

from django.core.management.base import BaseCommand

from exams import proficiency
from exams.services import section_estimate
from accounts.models import User
from exams.models import AttemptItem
from questions.models import Question

MIN_RESPONSES = 30
RATING_PRIOR_SD = 0.5  # logits; roughly "the expert rating is worth ~15-20 answers"


def calibrated_logit(prior_b, observations):
    """MAP difficulty from (student_theta, correct) pairs, with a prior at the current rating."""
    b = prior_b
    precision = 1 / RATING_PRIOR_SD**2
    for _ in range(50):
        gradient = -(b - prior_b) * precision
        curvature = precision
        for theta, correct in observations:
            p = proficiency.p_correct(theta, b)
            gradient += p - (1.0 if correct else 0.0)  # d/db of the log-likelihood
            curvature += p * (1 - p)
        step = gradient / curvature
        b += step
        if abs(step) < 1e-6:
            break
    return b


def score_for_logit(b):
    raw = b / proficiency.DIFFICULTY_SCALE + proficiency.DEFAULT_DIFFICULTY
    return max(1, min(10, round(raw)))


class Command(BaseCommand):
    help = "Suggest (or with --apply, save) difficulty scores learned from student answers."

    def add_arguments(self, parser):
        parser.add_argument("--apply", action="store_true", help="Save the new scores and recompute student scores.")
        parser.add_argument("--min-responses", type=int, default=MIN_RESPONSES)

    def handle(self, *args, apply, min_responses, **options):
        thetas = {}

        def theta(user_id, section):
            key = (user_id, section)
            if key not in thetas:
                thetas[key] = section_estimate(User(pk=user_id), section).theta
            return thetas[key]

        changes = []
        for q in Question.objects.filter(status=Question.Status.APPROVED):
            answers = list(
                AttemptItem.objects.filter(question=q, attempt__submitted_at__isnull=False)
                .values_list("attempt__user_id", "is_correct")
            )
            if len(answers) < min_responses:
                continue
            prior_b = proficiency.difficulty_logit(q.difficulty_score)
            b = calibrated_logit(prior_b, [(theta(u, q.section), bool(c)) for u, c in answers])
            new_score = score_for_logit(b)
            pct = round(100 * sum(bool(c) for _, c in answers) / len(answers))
            if new_score != q.difficulty_score:
                changes.append((q, new_score))
            self.stdout.write(
                f"{q.external_id:<12} {len(answers):>4} answers {pct:>3}% correct  "
                f"score {q.difficulty_score} -> {new_score}{'  *' if new_score != q.difficulty_score else ''}"
            )

        if not changes:
            self.stdout.write("No difficulty changes suggested.")
            return
        if not apply:
            self.stdout.write(f"{len(changes)} change(s) suggested. Rerun with --apply to save them.")
            return
        for q, new_score in changes:
            q.difficulty_score = new_score
            q.save()  # also updates the Easy/Medium/Hard band
        self.stdout.write(self.style.SUCCESS(f"Updated {len(changes)} question(s)."))
        from django.core.management import call_command
        call_command("recompute_scores", stdout=self.stdout)
