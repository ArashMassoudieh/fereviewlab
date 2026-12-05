from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

# FE Civil knowledge areas (NCEES FE Civil CBT specification) and the skills in each.
# Keys are stored in the database; values are the display names. Areas without
# content yet have a single placeholder skill named after the area.
DOMAINS = {
    "MTH": "Mathematics and Statistics",
    "ETH": "Ethics and Professional Practice",
    "ECON": "Engineering Economics",
    "STAT": "Statics",
    "DYN": "Dynamics",
    "MOM": "Mechanics of Materials",
    "MATL": "Materials",
    "FLM": "Fluid Mechanics",
    "SURV": "Surveying",
    "WRE": "Water Resources and Environmental Engineering",
    "STR": "Structural Engineering",
    "GEO": "Geotechnical Engineering",
    "TRAN": "Transportation Engineering",
    "CONS": "Construction Engineering",
}

# Every FE Civil area belongs to the one FE Civil section.
DOMAIN_SECTION = {code: "FEC" for code in DOMAINS}

# Which exam each section belongs to.
SECTION_EXAM = {"FEC": "FE"}

SKILLS = {code: [name] for code, name in DOMAINS.items()}
SKILLS["FLM"] = [
    "Fluid properties",
    "Fluid statics",
    "Energy, impulse, and momentum of fluids",
    "Flow measurement",
]
SKILLS["MTH"] = [
    "Analytic geometry",
    "Single-variable calculus",
    "Vector operations",
    "Statistics",
]
SKILLS["ETH"] = [
    "Codes of ethics",
    "Professional liability",
    "Licensure",
    "Contracts and contract law",
]
SKILLS["ECON"] = [
    "Time value of money",
    "Cost",
    "Analyses",
    "Uncertainty",
]
SKILLS["STAT"] = [
    "Resultants of force systems",
    "Equivalent force systems",
    "Equilibrium of rigid bodies",
    "Frames and trusses",
    "Centroid of area",
    "Area moments of inertia",
    "Static friction",
]
SKILLS["DYN"] = ["Kinematics", "Mass moments of inertia", "Force acceleration"]
SKILLS["MOM"] = [
    "Shear and moment diagrams",
    "Stresses and strains",
    "Deformations",
    "Combined stresses, principal stresses, and Mohr's circle",
]
SKILLS["MATL"] = [
    "Mix design of concrete and asphalt",
    "Test methods and specifications",
    "Physical and mechanical properties",
]
SKILLS["SURV"] = [
    "Angles, distances, and trigonometry",
    "Area computations",
    "Earthwork and volume computations",
    "Coordinate systems",
    "Leveling",
]
SKILLS["STR"] = [
    "Analysis of determinate structures",
    "Deflection of determinate structures",
    "Column analysis",
    "Determinacy and stability",
    "Indeterminate structures",
    "Loads and load combinations",
    "Steel design",
    "Reinforced concrete design",
]
SKILLS["GEO"] = [
    "Index properties and soil classification",
    "Phase relations",
    "Laboratory and field tests",
    "Effective stress",
    "Retaining structures",
    "Shear strength",
    "Bearing capacity",
    "Foundation types",
    "Consolidation and settlement",
    "Slope stability",
    "Soil stabilization",
]
SKILLS["TRAN"] = [
    "Geometric design",
    "Pavement system design",
    "Traffic capacity and flow theory",
    "Traffic control devices",
    "Transportation planning",
]
SKILLS["CONS"] = [
    "Project administration",
    "Construction operations and methods",
    "Project controls",
    "Construction estimating",
    "Interpretation of engineering drawings",
]
SKILLS["WRE"] = [
    "Basic hydrology",
    "Basic hydraulics",
    "Pumps",
    "Water distribution systems",
    "Flood control",
    "Stormwater collection and drainage",
    "Groundwater",
    "Water quality",
    "Water and wastewater treatment",
]


class Question(models.Model):
    class Section(models.TextChoices):
        FE_CIVIL = "FEC", "FE Civil"

    class Difficulty(models.TextChoices):
        EASY = "E", "Easy"
        MEDIUM = "M", "Medium"
        HARD = "H", "Hard"

    class AnswerType(models.TextChoices):
        MULTIPLE_CHOICE = "MCQ", "Multiple choice"
        STUDENT_RESPONSE = "SPR", "Student-produced response"

    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        APPROVED = "approved", "Approved"
        RETIRED = "retired", "Retired"

    external_id = models.SlugField(
        max_length=40,
        unique=True,
        help_text="Stable ID used by bulk import, e.g. FLM-0001.",
    )
    question_set = models.CharField(
        max_length=4, blank=True, db_index=True,
        help_text="Set for questions written for one fixed practice exam (e.g. PX1). "
                  "They appear only in that exam, never in subject quizzes or skill practice.",
    )
    section = models.CharField(max_length=4, choices=Section.choices)
    domain = models.CharField(max_length=4, choices=list(DOMAINS.items()))
    skill = models.CharField(max_length=120)
    difficulty = models.CharField(
        max_length=1, choices=Difficulty.choices,
        help_text="Set automatically from the difficulty score when there is one.",
    )
    difficulty_score = models.PositiveSmallIntegerField(
        null=True, blank=True,
        validators=[MinValueValidator(1), MaxValueValidator(10)],
        help_text="1 (easiest) to 10 (hardest). 1-3 is Easy, 4-6 Medium, 7-10 Hard.",
    )
    answer_type = models.CharField(max_length=3, choices=AnswerType.choices)

    passage = models.TextField(
        blank=True, help_text="Optional passage, table, or setup text. Use $...$ for math."
    )
    stem = models.TextField(help_text="The question itself. Use $...$ for math.")
    image = models.ImageField(upload_to="questions/", blank=True)
    figure = models.CharField(
        max_length=120, blank=True,
        help_text="Diagram under static/figures/, e.g. flm/FLM-0003.svg. Shown above the question.",
    )
    explanation = models.TextField(help_text="Shown to students after grading.")
    handbook_ref = models.CharField(
        max_length=255, blank=True,
        help_text="Where the needed formula or table is in the FE Reference Handbook, as Chapter › Section › Subsection. "
                  "Two places are separated by '; '. Set from question_bank/handbook/refs.json on import.",
    )

    # For SPR questions: every accepted answer as a string, e.g. ["3/4", ".75"].
    # Numeric answers are compared by value, so "0.75" also matches "3/4".
    accepted_answers = models.JSONField(default=list, blank=True)

    status = models.CharField(max_length=10, choices=Status.choices, default=Status.DRAFT)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["external_id"]
        indexes = [models.Index(fields=["section", "domain", "difficulty", "status"])]

    def __str__(self):
        return self.external_id

    @staticmethod
    def band_for(score):
        """Easy/Medium/Hard band for a 1-10 difficulty score."""
        if score <= 3:
            return Question.Difficulty.EASY
        if score <= 6:
            return Question.Difficulty.MEDIUM
        return Question.Difficulty.HARD

    def save(self, *args, **kwargs):
        if self.difficulty_score:
            self.difficulty = self.band_for(self.difficulty_score)
        super().save(*args, **kwargs)

    def clean(self):
        if DOMAIN_SECTION.get(self.domain) != self.section:
            raise ValidationError({"domain": "Domain does not belong to the chosen section."})
        if self.skill not in SKILLS.get(self.domain, []):
            raise ValidationError({"skill": f"Not a valid skill for domain {self.domain}."})
        if self.answer_type == self.AnswerType.STUDENT_RESPONSE and not self.accepted_answers:
            raise ValidationError({"accepted_answers": "Student-response questions need at least one accepted answer."})


class Choice(models.Model):
    question = models.ForeignKey(Question, related_name="choices", on_delete=models.CASCADE)
    label = models.CharField(max_length=1)  # A, B, C, D
    text = models.TextField()
    is_correct = models.BooleanField(default=False)
    rationale = models.TextField(blank=True, help_text="Why this choice is right or wrong.")

    class Meta:
        ordering = ["label"]
        constraints = [
            models.UniqueConstraint(fields=["question", "label"], name="unique_choice_label")
        ]

    def __str__(self):
        return f"{self.question.external_id} {self.label}"


class QuestionReport(models.Model):
    """A student's report that something is wrong with a question."""

    class Category(models.TextChoices):
        WRONG_ANSWER = "wrong_answer", "The answer key is wrong"
        UNCLEAR = "unclear", "The question is unclear or has more than one right answer"
        TYPO = "typo", "Typo or formatting problem"
        EXPLANATION = "explanation", "The explanation is wrong or confusing"
        OTHER = "other", "Something else"

    class Status(models.TextChoices):
        OPEN = "open", "Open"
        RESOLVED = "resolved", "Resolved"
        DISMISSED = "dismissed", "Dismissed"

    question = models.ForeignKey(Question, related_name="reports", on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, related_name="question_reports", on_delete=models.CASCADE)
    attempt_item = models.ForeignKey(
        "exams.AttemptItem", related_name="reports", null=True, blank=True, on_delete=models.SET_NULL,
        help_text="The test question the student was reviewing (shows their answer).",
    )
    category = models.CharField(max_length=20, choices=Category.choices)
    message = models.TextField(max_length=1000, blank=True)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.OPEN)
    staff_note = models.TextField(blank=True, help_text="Internal note: what was changed, or why it was dismissed.")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(fields=["user", "attempt_item"], name="one_report_per_attempt_item"),
        ]

    def __str__(self):
        return f"{self.question.external_id}: {self.get_category_display()}"
