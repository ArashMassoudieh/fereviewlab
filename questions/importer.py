"""Bulk import of questions from JSON files (see question_bank/README.md)."""

import json
from pathlib import Path

from django.core.exceptions import ValidationError
from django.db import transaction

from .grading import parse_number
from .models import Choice, Question

CHOICE_LABELS = ["A", "B", "C", "D"]


def validate_entry(entry):
    """Return a list of problems with one question entry (empty if valid)."""
    errors = []
    qid = entry.get("id", "<missing id>")
    for field in ("id", "section", "domain", "skill", "difficulty", "answer_type", "stem", "explanation"):
        if not entry.get(field):
            errors.append(f"{qid}: missing '{field}'")

    score = entry.get("difficulty_score")
    if score is not None and (not isinstance(score, int) or not 1 <= score <= 10):
        errors.append(f"{qid}: difficulty_score must be a whole number from 1 to 10")

    if entry.get("answer_type") == "MCQ":
        choices = entry.get("choices", [])
        if [c.get("label") for c in choices] != CHOICE_LABELS:
            errors.append(f"{qid}: MCQ needs exactly four choices labeled A-D in order")
        if sum(bool(c.get("correct")) for c in choices) != 1:
            errors.append(f"{qid}: MCQ needs exactly one correct choice")
        texts = [c.get("text", "").strip() for c in choices]
        if len(set(texts)) != len(texts):
            errors.append(f"{qid}: duplicate choice text")
    elif entry.get("answer_type") == "SPR":
        accepted = entry.get("accepted_answers", [])
        if not accepted:
            errors.append(f"{qid}: SPR needs accepted_answers")
        for answer in accepted:
            if parse_number(answer) is None:
                errors.append(f"{qid}: accepted answer {answer!r} is not a number")
            elif len(answer.lstrip("-")) > 5:
                errors.append(f"{qid}: accepted answer {answer!r} does not fit the 5-character answer field")
    return errors


@transaction.atomic
def import_questions(entries, status=Question.Status.DRAFT):
    """Create or update questions by their id. Raises ValidationError on any bad entry.

    Returns (created_count, updated_count).
    """
    errors = [problem for entry in entries for problem in validate_entry(entry)]
    ids = [entry.get("id") for entry in entries]
    duplicates = {i for i in ids if ids.count(i) > 1}
    errors += [f"{i}: id appears more than once in the file" for i in sorted(duplicates)]
    if errors:
        raise ValidationError(errors)

    created = updated = 0
    for entry in entries:
        question, was_created = Question.objects.update_or_create(
            external_id=entry["id"],
            defaults={
                "section": entry["section"],
                "domain": entry["domain"],
                "question_set": entry.get("question_set", ""),
                "skill": entry["skill"],
                "difficulty": entry["difficulty"],
                "difficulty_score": entry.get("difficulty_score"),
                "answer_type": entry["answer_type"],
                "passage": entry.get("passage", ""),
                "figure": entry.get("figure", ""),
                "stem": entry["stem"],
                "explanation": entry["explanation"],
                "handbook_ref": entry.get("handbook", ""),
                "accepted_answers": entry.get("accepted_answers", []),
            },
        )
        if was_created:
            question.status = status
            question.save(update_fields=["status"])
        try:
            question.full_clean()
        except ValidationError as exc:
            raise ValidationError([f"{entry['id']}: {msg}" for msg in exc.messages]) from exc

        question.choices.all().delete()
        Choice.objects.bulk_create(
            Choice(
                question=question,
                label=c["label"],
                text=c["text"],
                is_correct=bool(c.get("correct")),
                rationale=c.get("rationale", ""),
            )
            for c in entry.get("choices", [])
        )
        created += was_created
        updated += not was_created
    return created, updated


def load_file(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    return data["questions"] if isinstance(data, dict) else data


HANDBOOK_REFS = Path(__file__).resolve().parent.parent / "question_bank" / "handbook" / "refs.json"


def handbook_refs(path=HANDBOOK_REFS):
    """{question id: handbook section path}, kept apart from the generated banks so they can be rebuilt freely."""
    if not Path(path).exists():
        return {}
    with open(path, encoding="utf-8") as f:
        return json.load(f)["refs"]


# Stored for a question whose topic the handbook doesn't cover, so students know not to look for it.
NOT_IN_HANDBOOK = "-"


def with_handbook_refs(entries, refs=None):
    refs = handbook_refs() if refs is None else refs
    return [{**e, "handbook": refs[e["id"]] or NOT_IN_HANDBOOK} if e.get("id") in refs and "handbook" not in e else e
            for e in entries]
