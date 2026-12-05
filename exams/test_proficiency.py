import random
from types import SimpleNamespace

import pytest

from . import proficiency as pf
from .management.commands.calibrate_difficulty import calibrated_logit, score_for_logit


def test_new_student_starts_in_the_middle():
    assert pf.estimate([]).score == 60  # FE readiness scale: 60 + 12 * theta


def test_scores_rise_with_harder_correct_answers():
    easy_right = pf.estimate([(3, True)] * 10).score
    hard_right = pf.estimate([(8, True)] * 10).score
    hard_wrong = pf.estimate([(8, False)] * 10).score
    assert hard_right > easy_right > 60 > hard_wrong


def test_few_answers_move_the_score_cautiously():
    one = pf.estimate([(5, True)]).score
    many = pf.estimate([(5, True)] * 30).score
    assert 60 < one < 67 < many  # one answer moves theta by less than 0.6


def test_recent_answers_count_more():
    improving = pf.estimate([(5, False)] * 150 + [(5, True)] * 150).score
    declining = pf.estimate([(5, True)] * 150 + [(5, False)] * 150).score
    assert improving > 60 > declining


def test_scores_stay_in_range():
    assert pf.estimate([(10, True)] * 500).score == 100
    # Theta is clamped at -3.5 logits, so the FE floor is 60 - 12 * 3.5 = 18 (never below 0).
    assert pf.estimate([(1, False)] * 500).score == 18


def test_skill_estimate_stays_near_section_without_evidence():
    section = pf.estimate([(5, True)] * 20 + [(5, False)] * 10)
    skills = pf.skill_estimates({"one miss": [(5, False)], "many misses": [(4, False)] * 6}, section.theta)
    assert section.score - skills["one miss"].score < 4  # under 0.3 logits
    assert section.theta - skills["many misses"].theta >= pf.NEEDS_WORK_GAP


def test_domain_quotas_follow_fe_balance_and_availability():
    full = {d: 50 for d in pf.DOMAIN_WEIGHTS["FEC"]}
    quotas = pf.domain_quotas("FEC", 110, full)
    assert sum(quotas.values()) == 110
    assert quotas == {
        "MTH": 9, "ETH": 4, "ECON": 6, "STAT": 9, "DYN": 4, "MOM": 8, "MATL": 6,
        "FLM": 6, "SURV": 6, "WRE": 11, "STR": 11, "GEO": 11, "TRAN": 10, "CONS": 9,
    }
    # A small domain gives its slots to the others.
    quotas = pf.domain_quotas("FEC", 110, {**full, "WRE": 1})
    assert quotas["WRE"] == 1 and sum(quotas.values()) == 110
    # A subject quiz draws only from the one domain it has.
    assert pf.domain_quotas("FEC", 25, {"FLM": 25}) == {"FLM": 25}


def bank(n_per_level=12):
    """Fake questions: every difficulty 1-10 in several FE Civil domains."""
    qs, i = [], 0
    for domain in ("MTH", "STAT", "FLM", "WRE"):
        for score in range(1, 11):
            for _ in range(n_per_level):
                i += 1
                qs.append(SimpleNamespace(id=i, domain=domain, difficulty_score=score))
    return qs


def mean_difficulty(theta, rng):
    picks = [q for _ in range(40) for q in pf.choose(bank(), "FEC", 22, theta, set(), rng)]
    return sum(q.difficulty_score for q in picks) / len(picks), picks


def test_stronger_students_get_harder_tests_but_still_some_easy_ones():
    rng = random.Random(1)
    weak, weak_picks = mean_difficulty(-1.5, rng)
    strong, strong_picks = mean_difficulty(2.0, rng)
    assert strong - weak > 3
    easy_share = sum(q.difficulty_score <= 3 for q in strong_picks) / len(strong_picks)
    assert 0.12 < easy_share < 0.35  # excellent students still see easy questions
    hard_share = sum(q.difficulty_score >= 8 for q in weak_picks) / len(weak_picks)
    assert hard_share > 0.03  # and struggling students still see some hard ones


def test_unseen_questions_come_first():
    qs = bank(n_per_level=1)
    seen = {q.id for q in qs[:30]}
    picks = pf.choose(qs, "FEC", 10, 0.0, seen, random.Random(2))
    assert len(picks) == 10
    assert not {q.id for q in picks} & seen


def test_calibration_moves_difficulty_toward_the_evidence():
    prior = pf.difficulty_logit(5)
    # Average students (theta 0) mostly getting a "5" wrong: it is harder than rated.
    harder = calibrated_logit(prior, [(0.0, False)] * 40 + [(0.0, True)] * 10)
    # Strong students mostly getting it right is expected, so little change.
    as_expected = calibrated_logit(prior, [(2.0, True)] * 44 + [(2.0, False)] * 6)
    assert score_for_logit(harder) >= 7
    assert abs(score_for_logit(as_expected) - 5) <= 1


@pytest.mark.parametrize("score", range(1, 11))
def test_difficulty_scale_round_trips(score):
    assert score_for_logit(pf.difficulty_logit(score)) == score


def test_old_skill_answers_count_less():
    section_theta = 0.0
    misses = [(5, False)] * 5
    recent = pf.skill_estimates({"s": misses}, section_theta, {"s": [0, 1, 2, 3, 4]})["s"].score
    old = pf.skill_estimates({"s": misses}, section_theta, {"s": [400, 401, 402, 403, 404]})["s"].score
    assert recent < old < 60
