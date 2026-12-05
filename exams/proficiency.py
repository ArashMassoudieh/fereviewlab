"""Student proficiency (0-600 per section) and adaptive question selection.

Proficiency uses a Rasch (one-parameter item response) model: a student with
ability theta answers a question of difficulty b correctly with probability

    P = 1 / (1 + exp(-(theta - b)))

Question difficulty comes from its 1-10 difficulty_score. Theta is the
maximum a posteriori estimate over all of the student's graded answers in a
section, with a normal prior (so new students start in the middle and move
cautiously) and more weight on recent answers (so the score follows a student
who is improving). The displayed score depends on the exam: FE readiness uses
60 + 12 * theta on 0-100 (see catalog.py).

Question selection mixes three kinds of draws so tests adapt without becoming
monotonous: mostly questions the student has about a 70% chance of getting
right, some easy ones, and some at random, with topic quotas that follow the
FE Civil exam's content balance.
"""

import math
import random
from dataclasses import dataclass

# ---------- Model parameters ----------

DIFFICULTY_SCALE = 0.55      # logits per difficulty-score step: 1 -> -2.5, 10 -> +2.5
DEFAULT_DIFFICULTY = 5.5     # for questions without a score yet
PRIOR_SD = 1.2               # how far from average we expect students to be
RECENCY_HALF_LIFE = 100      # an answer's weight halves every 100 newer answers in the section
THETA_LIMIT = 3.5


# ---------- Selection parameters ----------

TARGET_SUCCESS = 0.70        # aim "at level" questions at a 70% chance of success
AT_LEVEL_SPREAD = 0.7        # logits: how tightly "at level" draws cluster
MIX_AT_LEVEL, MIX_EASY, MIX_ANY = 0.65, 0.15, 0.20
EASY_MAX_SCORE = 3

# Share of questions per knowledge area, following the midpoints of the
# NCEES FE Civil specification's question ranges.
DOMAIN_WEIGHTS = {
    "FEC": {
        "MTH": 10, "ETH": 5, "ECON": 6.5, "STAT": 10, "DYN": 5, "MOM": 9, "MATL": 6.5,
        "FLM": 7.5, "SURV": 7.5, "WRE": 12.5, "STR": 12.5, "GEO": 12.5, "TRAN": 11.5, "CONS": 10,
    },
}


def difficulty_logit(score):
    return ((score or DEFAULT_DIFFICULTY) - DEFAULT_DIFFICULTY) * DIFFICULTY_SCALE


def p_correct(theta, b):
    return 1 / (1 + math.exp(-(theta - b)))


@dataclass(frozen=True)
class Estimate:
    theta: float
    standard_error: float
    answers: int
    section: str = "FEC"

    @property
    def score(self):
        """The score on this section's exam scale (FE readiness 0-100)."""
        from .catalog import scale_for_section
        return scale_for_section(self.section).score(self.theta)


SKILL_PRIOR_SD = 0.7          # how far a single skill may sit from the section level
NEEDS_WORK_GAP = 0.3          # logits below the section level -> needs work (about 4 readiness points)
NEEDS_WORK_MIN_ANSWERS = 3


def estimate(responses, prior_mean=0.0, prior_sd=PRIOR_SD, ages=None, section="FEC"):
    """MAP ability estimate from (difficulty_score, correct) pairs, oldest first.

    `ages` gives each answer's age in section answers (0 = most recent); by
    default the responses are treated as one consecutive sequence. Passing
    section-wide ages lets a skill's estimate weight its answers by how long
    ago they were given in the student's overall history.

    For a section the prior is centered on an average student; for a single
    skill it is centered on the student's section ability, so a skill only
    moves away from it when the answers show a real difference.
    """
    n = len(responses)
    if ages is None:
        ages = [n - 1 - i for i in range(n)]
    weighted = [
        (difficulty_logit(score), 1.0 if correct else 0.0, 0.5 ** (age / RECENCY_HALF_LIFE))
        for (score, correct), age in zip(responses, ages)
    ]
    prior_precision = 1 / prior_sd**2
    theta = prior_mean
    for _ in range(50):  # Newton's method on the log posterior (concave, converges fast)
        gradient = -(theta - prior_mean) * prior_precision
        curvature = prior_precision
        for b, y, w in weighted:
            p = p_correct(theta, b)
            gradient += w * (y - p)
            curvature += w * p * (1 - p)
        step = gradient / curvature
        theta = max(-THETA_LIMIT, min(THETA_LIMIT, theta + step))
        if abs(step) < 1e-6:
            break
    information = prior_precision + sum(w * p_correct(theta, b) * (1 - p_correct(theta, b)) for b, _, w in weighted)
    return Estimate(theta=theta, standard_error=1 / math.sqrt(information), answers=n, section=section)


# ---------- Adaptive selection ----------

def domain_quotas(section, count, available):
    """Split `count` questions across domains by exam weights (largest remainder),
    never asking a domain for more questions than it has."""
    weights = {d: w for d, w in DOMAIN_WEIGHTS[section].items() if available.get(d)}
    total = sum(weights.values())
    raw = {d: count * w / total for d, w in weights.items()}
    quotas = {d: min(int(r), available[d]) for d, r in raw.items()}
    # Hand out the remaining slots by largest remainder, skipping full domains.
    order = sorted(raw, key=lambda d: raw[d] - int(raw[d]), reverse=True)
    while sum(quotas.values()) < count:
        open_domains = [d for d in order if quotas[d] < available[d]]
        if not open_domains:
            break
        for d in open_domains:
            if sum(quotas.values()) == count:
                break
            quotas[d] += 1
    return quotas


def selection_weights(scores, theta):
    """Mixture weights for a pool of questions (given their difficulty scores).

    Each share is normalized over the pool, so on average 65% of draws are
    "at level", 15% easy, and 20% uniform. Pools with no easy questions give
    the easy share to the uniform part.
    """
    n = len(scores)
    target = theta - math.log(TARGET_SUCCESS / (1 - TARGET_SUCCESS))
    density = [math.exp(-((difficulty_logit(s) - target) ** 2) / (2 * AT_LEVEL_SPREAD**2)) for s in scores]
    density_total = sum(density) or 1.0
    is_easy = [(s or DEFAULT_DIFFICULTY) <= EASY_MAX_SCORE for s in scores]
    easy_count = sum(is_easy)
    mix_easy = MIX_EASY if easy_count else 0.0
    mix_any = MIX_ANY + (MIX_EASY - mix_easy)
    return [
        MIX_AT_LEVEL * d / density_total + (mix_easy / easy_count if e else 0.0) + mix_any / n
        for d, e in zip(density, is_easy)
    ]


def weighted_sample(items, weights, k, rng):
    """k items without replacement, with probability proportional to weight."""
    keyed = sorted(zip(items, weights), key=lambda iw: rng.random() ** (1 / max(iw[1], 1e-12)), reverse=True)
    return [item for item, _ in keyed[:k]]


def choose(questions, section, count, theta, seen_ids, rng=random):
    """Pick `count` questions adaptively.

    Unseen questions always come first: topic quotas are filled from unseen
    questions (shifting slots to topics that still have some), and seen ones
    are used only when the unseen pool runs out.
    """
    unseen = [q for q in questions if q.id not in seen_ids]
    seen = [q for q in questions if q.id in seen_ids]
    chosen = _choose_from(unseen, section, min(count, len(unseen)), theta, rng)
    if len(chosen) < count:
        chosen += _choose_from(seen, section, count - len(chosen), theta, rng)
    return chosen


def _choose_from(questions, section, count, theta, rng):
    by_domain = {}
    for q in questions:
        by_domain.setdefault(q.domain, []).append(q)
    quotas = domain_quotas(section, count, {d: len(qs) for d, qs in by_domain.items()})
    chosen = []
    for domain, quota in quotas.items():
        pool = by_domain[domain]
        weights = selection_weights([q.difficulty_score for q in pool], theta)
        chosen += weighted_sample(pool, weights, quota, rng)
    return chosen


def skill_estimates(responses_by_skill, section_theta, ages_by_skill=None, section="FEC"):
    """Per-skill estimates, each pulled toward the student's section ability.

    With `ages_by_skill` (section-wide answer ages), older answers in a skill
    count less, just as they do for the section score.
    """
    ages_by_skill = ages_by_skill or {}
    return {
        skill: estimate(
            responses, prior_mean=section_theta, prior_sd=SKILL_PRIOR_SD, ages=ages_by_skill.get(skill), section=section,
        )
        for skill, responses in responses_by_skill.items()
    }
