"""Answer checking for single questions. Test-level scoring builds on this."""

from fractions import Fraction

from .models import Question


def parse_number(text):
    """Parse an SAT-style typed answer ("3/4", ".75", "-2", "1.5") into a Fraction.

    Returns None if the text is not a number. Mixed numbers like "1 1/2" are
    not allowed on the SAT, so they are rejected here too.
    """
    text = text.strip().replace(" ", "")
    if not text:
        return None
    try:
        if "/" in text:
            num, den = text.split("/")
            return Fraction(Fraction(num), Fraction(den))
        return Fraction(text)
    except (ValueError, ZeroDivisionError):
        return None


# The SAT answer field holds 5 characters for a positive answer and 6 for a
# negative one (the minus sign gets its own space).
FIELD_WIDTH = 5


def _truncated(value, places):
    scale = 10**places
    return Fraction(int(value * scale), scale)  # int() truncates toward zero


def _rounded(value, places):
    return Fraction(round(value * 10**places), 10**places)


def spr_matches(response, accepted):
    """True if a student-produced response matches one accepted answer.

    Numeric answers compare by value, so "3/4", "0.75" and ".75" are equal.
    When the exact value has no short decimal form (e.g. 2/3), the SAT accepts
    a decimal that fills the whole answer field, truncated or rounded:
    ".6666", ".6667", "0.666", "0.667" are correct, ".66" and "0.67" are not.
    """
    response_value = parse_number(response)
    if response_value is None:
        return response.strip().lower() == accepted.strip().lower()

    accepted_value = parse_number(accepted)
    if accepted_value is None:
        return False
    if response_value == accepted_value:
        return True

    compact = response.strip().replace(" ", "")
    if "." not in compact or "/" in compact:
        return False
    if len(compact.lstrip("-")) < FIELD_WIDTH:
        return False
    places = len(compact.split(".")[1])
    return response_value in (
        _truncated(accepted_value, places),
        _rounded(accepted_value, places),
    )


def is_correct(question, response):
    """Check a response: a choice label ("B") for MCQ, typed text for SPR."""
    if response is None or str(response).strip() == "":
        return False
    if question.answer_type == Question.AnswerType.MULTIPLE_CHOICE:
        label = str(response).strip().upper()
        # Iterate .all() so a prefetch_related("choices") cache is used when present.
        return any(c.label == label and c.is_correct for c in question.choices.all())
    return any(spr_matches(str(response), accepted) for accepted in question.accepted_answers)
