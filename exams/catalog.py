"""The exam this site serves (FE Civil) and how it is presented.

The structure allows more than one exam (e.g. FE Environmental later); every
host currently maps to FE.
"""

import os
from dataclasses import dataclass, field

from questions.models import SECTION_EXAM, Question


@dataclass(frozen=True)
class ScoreScale:
    center: int        # score of an average student (ability 0)
    per_logit: float   # points per unit of ability
    low: int
    high: int

    def score(self, theta):
        return max(self.low, min(self.high, round(self.center + self.per_logit * theta)))

    def points(self, logits):
        """A gap in ability, expressed in score points (at least 1)."""
        return max(1, round(abs(logits) * self.per_logit))


@dataclass(frozen=True)
class Exam:
    code: str
    site_name: str
    test_name: str
    sections: tuple
    scale: ScoreScale
    trademark: str
    score_badges: tuple            # ((score, badge name, icon), ...) for the two score badges
    composite_sections: tuple = () # sections averaged into a composite score, if any
    tagline: str = ""
    section_names: dict = field(default_factory=dict)
    authors: tuple = ()            # names credited on the About page and in the footer

    @property
    def credit(self):
        """The authors as one phrase: "A", "A and B", "A, B, and C"."""
        names = list(self.authors)
        if len(names) <= 2:
            return " and ".join(names)
        return ", ".join(names[:-1]) + ", and " + names[-1]

    def section_name(self, code):
        return dict(Question.Section.choices)[code]

    @property
    def section_choices(self):
        return [(code, self.section_name(code)) for code in self.sections]


FE = Exam(
    code="FE",
    site_name="FE Review Lab",
    test_name="FE Civil",
    sections=("FEC",),
    # Readiness on 0-100: about 60 for an average student, 70+ is on track to pass.
    scale=ScoreScale(center=60, per_logit=12, low=0, high=100),
    trademark="FE® and NCEES® are registered trademarks of the National Council of Examiners for Engineering and Surveying, which is not affiliated with and does not endorse this site.",
    score_badges=((70, "On Track", "🥉"), (85, "Exam Ready", "🏆")),
    tagline="Learn it, then prove it: FE Civil review, one subject at a time.",
    authors=("Arash Massoudieh", "Bruno Guidio"),
)

EXAMS = {FE.code: FE}

# Sender address per exam (needs the domain verified in SES); empty uses DEFAULT_FROM_EMAIL.
FROM_ADDRESSES = {
    FE.code: os.environ.get("FE_FROM_ADDRESS", ""),
}


def exam_for_host(host):
    return FE


def exam_for_section(section):
    return EXAMS[SECTION_EXAM[section]]


def scale_for_section(section):
    return exam_for_section(section).scale
