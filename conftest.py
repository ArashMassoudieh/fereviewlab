"""Shared test data: the FE Fluid Mechanics bank, plus helpers that clone its
entries into other FE domains or into numeric-entry (SPR) questions."""

import copy
from pathlib import Path

import pytest

from questions.importer import import_questions, load_file
from questions.models import Question

BANK = Path(__file__).resolve().parent / "question_bank"
FLM_FILE = BANK / "flm_batch1.json"


def flm_entries():
    return load_file(FLM_FILE)


def clone(entry, new_id, domain=None, skill=None, **changes):
    """A copy of a bank entry with a new id (and optionally another domain/skill)."""
    e = copy.deepcopy(entry)
    e["id"] = new_id
    if domain:
        e["domain"] = domain
        e["skill"] = skill
    e.update(changes)
    return e


def spr_entry(new_id, answer="12.5", domain="FLM", skill="Fluid statics"):
    """A numeric-entry question built from the first bank entry."""
    e = clone(flm_entries()[0], new_id, domain=domain, skill=skill)
    e.update(answer_type="SPR", accepted_answers=[answer])
    e.pop("choices", None)
    return e


def other_domain_entries(domain, skill, n, prefix):
    base = flm_entries()
    return [clone(base[i % len(base)], f"{prefix}-{i + 1:04d}", domain=domain, skill=skill) for i in range(n)]


@pytest.fixture
def bank(db):
    import_questions(flm_entries(), status=Question.Status.APPROVED)


@pytest.fixture
def student(db):
    from accounts.models import User
    return User.objects.create_user("student", "student@example.com", "pw-for-tests-123", first_name="Sam")
