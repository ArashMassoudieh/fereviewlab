"""Starting, answering, and grading test attempts.

The server is the only source of truth for time: every write checks the
attempt's deadline, and an attempt left open past its deadline is graded the
next time anyone touches it.
"""

import math
import random
from collections import OrderedDict
from datetime import timedelta

from django.db import IntegrityError, transaction
from django.db.models import Count, Q
from django.utils import timezone

from questions.grading import is_correct
from questions.models import DOMAIN_SECTION, DOMAINS, SKILLS, Question

from . import catalog, proficiency
from .models import Attempt, AttemptItem, TestTemplate


class AttemptError(Exception):
    """A user-facing problem, e.g. not enough questions or time is up."""


# Questions are grouped by knowledge area, then by skill (lesson order), easy to hard within each.
DOMAIN_ORDER = {code: i for i, code in enumerate(DOMAINS)}
DIFFICULTY_ORDER = {"E": 0, "M": 1, "H": 2}


def _order_key(question):
    skills = SKILLS.get(question.domain, [])
    skill_order = skills.index(question.skill) if question.skill in skills else len(skills)
    return (DOMAIN_ORDER[question.domain], skill_order, DIFFICULTY_ORDER[question.difficulty])


def section_responses(user, section):
    """(difficulty_score, correct) for every graded answer in a section, oldest first.

    Blank answers count as incorrect, as on the FE.
    """
    return [
        (score, bool(correct))
        for score, correct in AttemptItem.objects.filter(
            attempt__user=user, attempt__submitted_at__isnull=False, question__section=section
        )
        .order_by("attempt__submitted_at", "position")
        .values_list("question__difficulty_score", "is_correct")
    ]


def section_estimate(user, section):
    return proficiency.estimate(section_responses(user, section), section=section)


def pick_questions(user, template, rng=random):
    """Choose questions adaptively for the user's level, preferring ones not seen before."""
    pool = list(template.question_pool())
    if len(pool) < template.num_questions:
        raise AttemptError("This test is not available yet: the question bank is still being filled.")

    seen = set(AttemptItem.objects.filter(attempt__user=user).values_list("question_id", flat=True))
    theta = section_estimate(user, template.section).theta
    chosen = proficiency.choose(pool, template.section, template.num_questions, theta, seen, rng)
    return sorted(chosen, key=_order_key)


def open_attempt(user):
    """The user's unsubmitted attempt, grading it first if its time has run out."""
    attempt = Attempt.objects.filter(user=user, submitted_at__isnull=True).first()
    if attempt and attempt.is_past_deadline():
        finalize(attempt, timed_out=True)
        return None
    return attempt


def start_attempt(user, template):
    """Start a new attempt, or return the one already in progress."""
    if existing := open_attempt(user):
        return existing
    if not template.is_active or template.kind != TestTemplate.Kind.STANDARD:
        raise AttemptError("This test is not available.")
    questions = pick_questions(user, template)
    return _create_attempt(user, template, questions, template.time_limit_minutes)


SKILL_PRACTICE_MIN_QUESTIONS = 3
REVIEW_SHARE = 0.4  # up to this share of a practice quiz re-asks questions the student got wrong


def past_mistakes(user, skill):
    """Approved questions in a skill whose latest graded answer was wrong, most recent first."""
    latest = {}
    for question_id, correct in (
        AttemptItem.objects.filter(
            attempt__user=user, attempt__submitted_at__isnull=False,
            question__skill=skill, question__status=Question.Status.APPROVED,
        )
        .order_by("-attempt__submitted_at", "position")
        .values_list("question_id", "is_correct")
    ):
        latest.setdefault(question_id, bool(correct))
    wrong_ids = [qid for qid, correct in latest.items() if not correct]
    by_id = Question.objects.in_bulk(wrong_ids)
    return [by_id[qid] for qid in wrong_ids]


def _skill_theta(user, section, skill):
    """The student's ability in one skill (pulled toward their section level)."""
    sections, _ = skill_stats(user, sections=(section,))
    for k in sections[0]["skills"]:
        if k["name"] == skill:
            return k["theta"]
    return section_estimate(user, section).theta


def _practice_questions(user, section, skill, count, seen):
    """Up to REVIEW_SHARE past mistakes in the skill, the rest new questions at the student's level."""
    review = past_mistakes(user, skill)[: math.ceil(count * REVIEW_SHARE)]
    review_ids = {q.id for q in review}
    pool = [q for q in Question.objects.filter(skill=skill, status=Question.Status.APPROVED, question_set="") if q.id not in review_ids]
    fresh = proficiency.choose(pool, section, count - len(review), _skill_theta(user, section, skill), seen | review_ids)
    return review + fresh


def _skill_template(section):
    template = TestTemplate.objects.filter(kind=TestTemplate.Kind.SKILL, section=section, is_active=True).first()
    if template is None:
        raise AttemptError("Skill practice is not available right now.")
    return template


def _seen_ids(user):
    return set(AttemptItem.objects.filter(attempt__user=user).values_list("question_id", flat=True))


def _start_practice(user, template, questions, label):
    if len(questions) < SKILL_PRACTICE_MIN_QUESTIONS:
        raise AttemptError("There aren't enough questions yet for a practice quiz on this.")
    questions = sorted(questions, key=lambda q: q.difficulty_score or 0)
    minutes = max(1, round(template.time_limit_minutes * len(questions) / template.num_questions))
    return _create_attempt(user, template, questions, minutes, skill=label)


def start_skill_practice(user, skill):
    """A short quiz on one skill: some past mistakes to redo, the rest new questions."""
    if existing := open_attempt(user):
        return existing
    domain = next((d for d, skills in SKILLS.items() if skill in skills), None)
    if domain is None:
        raise AttemptError("Unknown skill.")
    section = DOMAIN_SECTION[domain]
    template = _skill_template(section)
    available = Question.objects.filter(skill=skill, status=Question.Status.APPROVED, question_set="").count()
    count = min(template.num_questions, available)
    if count < SKILL_PRACTICE_MIN_QUESTIONS:
        raise AttemptError(f"There aren't enough {skill} questions yet for a practice quiz.")
    return _start_practice(user, template, _practice_questions(user, section, skill, count, _seen_ids(user)), skill)


WEAK_SKILLS_LABEL = "your weakest {section} skills"


def start_weak_skills_practice(user, section):
    """A mixed quiz across the section's weak skills, with more questions for bigger gaps."""
    if existing := open_attempt(user):
        return existing
    if section not in dict(Question.Section.choices):
        raise AttemptError("Unknown section.")
    _, needs_work = skill_stats(user, sections=(section,))
    weak = [s for s in needs_work if s["section_code"] == section]
    if not weak:
        raise AttemptError("No weak skills to practice in this section right now.")
    template = _skill_template(section)
    available = {
        s["name"]: Question.objects.filter(skill=s["name"], status=Question.Status.APPROVED, question_set="").count() for s in weak
    }
    # Share the quiz across weak skills in proportion to each skill's gap.
    total_gap = sum(s["theta_gap"] for s in weak)
    quotas = {
        s["name"]: min(available[s["name"]], int(template.num_questions * s["theta_gap"] / total_gap)) for s in weak
    }
    for s in sorted(weak, key=lambda s: s["theta_gap"], reverse=True) * template.num_questions:
        if sum(quotas.values()) >= template.num_questions:
            break
        if quotas[s["name"]] < available[s["name"]]:
            quotas[s["name"]] += 1

    seen = _seen_ids(user)
    questions = []
    for skill, quota in quotas.items():
        if quota:
            questions += _practice_questions(user, section, skill, quota, seen | {q.id for q in questions})
    label = WEAK_SKILLS_LABEL.format(section=dict(Question.Section.choices)[section])
    return _start_practice(user, template, questions, label)


def _create_attempt(user, template, questions, minutes, skill=""):
    now = timezone.now()
    try:
        with transaction.atomic():
            attempt = Attempt.objects.create(
                user=user,
                template=template,
                skill=skill,
                started_at=now,
                deadline=now + timedelta(minutes=minutes),
                total_count=len(questions),
            )
            AttemptItem.objects.bulk_create(
                AttemptItem(attempt=attempt, question=q, position=i)
                for i, q in enumerate(questions, start=1)
            )
    except IntegrityError:
        # A second request (e.g. a double click) started an attempt at the same moment.
        return Attempt.objects.get(user=user, submitted_at__isnull=True)
    return attempt


def save_answer(attempt, position, response=None, flagged=None):
    """Record a response and/or flag for one question. Raises AttemptError if not allowed."""
    with transaction.atomic():
        attempt = Attempt.objects.select_for_update().get(pk=attempt.pk)
        if attempt.is_submitted:
            raise AttemptError("This test has already been submitted.")
        expired = attempt.is_past_deadline()
        if not expired:
            item = _write_item(attempt, position, response, flagged)
    if expired:
        # Outside the transaction above, so raising doesn't roll back the grading.
        finalize(attempt, timed_out=True)
        raise AttemptError("Time is up. Your test has been submitted.")
    return item


def _write_item(attempt, position, response, flagged):
    item = attempt.items.select_related("question").get(position=position)
    fields = []
    if response is not None:
        item.response = clean_response(item.question, response)
        item.answered_at = timezone.now()
        fields += ["response", "answered_at"]
    if flagged is not None:
        item.flagged = bool(flagged)
        fields.append("flagged")
    if fields:
        item.save(update_fields=fields)
    return item


def clean_response(question, response):
    response = str(response).strip()
    if question.answer_type == Question.AnswerType.MULTIPLE_CHOICE:
        response = response.upper()
        if response not in ("", "A", "B", "C", "D"):
            raise AttemptError("Invalid answer choice.")
        return response
    # Numeric entry: digits, decimal point, fraction bar, minus sign.
    if len(response) > 12:
        raise AttemptError("Answers can be at most 12 characters.")
    if any(ch not in "0123456789./-" for ch in response):
        raise AttemptError("Answers can only contain digits, a decimal point, a fraction bar, and a minus sign.")
    return response


def finalize(attempt, timed_out=False):
    """Grade and close an attempt. Safe to call more than once."""
    with transaction.atomic():
        attempt = Attempt.objects.select_for_update().get(pk=attempt.pk)
        if attempt.is_submitted:
            return attempt
        items = list(attempt.items.select_related("question").prefetch_related("question__choices"))
        for item in items:
            item.is_correct = is_correct(item.question, item.response)
        AttemptItem.objects.bulk_update(items, ["is_correct"])

        attempt.correct_count = sum(item.is_correct for item in items)
        attempt.total_count = len(items)
        attempt.submitted_at = min(timezone.now(), attempt.deadline) if timed_out else timezone.now()
        attempt.timed_out = timed_out
        attempt.save(update_fields=["correct_count", "total_count", "submitted_at", "timed_out"])

        estimate = section_estimate(attempt.user, attempt.template.section)
        attempt.theta_after, attempt.score_after = estimate.theta, estimate.score
        attempt.save(update_fields=["theta_after", "score_after"])
    return attempt


def breakdown(items):
    """Correct/total per domain and per skill, in knowledge-area order."""
    domains = OrderedDict()
    for item in sorted(items, key=lambda i: DOMAIN_ORDER[i.question.domain]):
        q = item.question
        domain = domains.setdefault(q.domain, {"name": DOMAINS[q.domain], "correct": 0, "total": 0, "skills": OrderedDict()})
        skill = domain["skills"].setdefault(q.skill, {"name": q.skill, "correct": 0, "total": 0})
        for bucket in (domain, skill):
            bucket["total"] += 1
            bucket["correct"] += bool(item.is_correct)
    for domain in domains.values():
        domain["skills"] = list(domain["skills"].values())
    return list(domains.values())


def skill_stats(user, sections=("FEC",)):
    """Section scores and per-skill scores, and the skills that most need work.

    Returns (sections, needs_work) for the given section codes. Each section
    dict has its score and a list of skills (score, theta, answers). needs_work
    lists skills whose ability sits at least NEEDS_WORK_GAP (in logits) below
    the student's section ability, biggest gap first; "gap" is in score points.
    """
    rows = (
        AttemptItem.objects.filter(
            attempt__user=user, attempt__submitted_at__isnull=False, question__section__in=sections
        )
        .order_by("attempt__submitted_at", "position")
        .values_list("question__section", "question__domain", "question__skill", "question__difficulty_score", "is_correct")
    )
    by_section, by_skill, index_by_skill, domain_of = {}, {}, {}, {}
    for section, domain, skill, score, correct in rows:
        index_by_skill.setdefault(section, {}).setdefault(skill, []).append(len(by_section.get(section, [])))
        by_section.setdefault(section, []).append((score, bool(correct)))
        by_skill.setdefault(section, {}).setdefault(skill, []).append((score, bool(correct)))
        domain_of[skill] = domain

    labels = dict(Question.Section.choices)
    result, needs_work = [], []
    for code in sections:
        responses = by_section.get(code, [])
        section_est = proficiency.estimate(responses, section=code)
        scale = catalog.scale_for_section(code)
        # Age of each skill answer counted in section answers, so recency means the same
        # thing for a rarely practiced skill as for the section as a whole.
        ages = {
            skill: [len(responses) - 1 - i for i in indexes]
            for skill, indexes in index_by_skill.get(code, {}).items()
        }
        skills = []
        for skill, est in proficiency.skill_estimates(by_skill.get(code, {}), section_est.theta, ages, code).items():
            answers = by_skill[code][skill]
            entry = {
                "name": skill,
                "domain": DOMAINS[domain_of[skill]],
                "score": est.score,
                "theta": est.theta,
                "answers": len(answers),
                "correct": sum(c for _, c in answers),
                "gap": section_est.score - est.score,
            }
            skills.append(entry)
            if (
                entry["answers"] >= proficiency.NEEDS_WORK_MIN_ANSWERS
                and section_est.theta - est.theta >= proficiency.NEEDS_WORK_GAP
            ):
                needs_work.append({
                    **entry, "section": labels[code], "section_code": code,
                    "gap": max(entry["gap"], scale.points(section_est.theta - est.theta)),
                    "theta_gap": section_est.theta - est.theta,
                })
        skills.sort(key=lambda s: s["theta"])
        result.append({
            "code": code, "name": labels[code], "score": section_est.score if responses else None,
            "max": scale.high, "answers": len(responses), "skills": skills,
        })
    needs_work.sort(key=lambda s: s["theta_gap"], reverse=True)
    return result, needs_work[:4]
