import pytest
from django.core.exceptions import ValidationError

from conftest import FLM_FILE, flm_entries, spr_entry

from .grading import is_correct, spr_matches
from .importer import import_questions, load_file
from .models import Question

BANK = FLM_FILE.parent


@pytest.mark.parametrize(
    "response, accepted, expected",
    [
        ("8", "8", True),
        ("8.0", "8", True),
        ("16/2", "8", True),
        ("3/4", "3/4", True),
        (".75", "3/4", True),
        ("0.75", "3/4", True),
        ("-3/4", "3/4", False),
        # 2/3 has no exact decimal: fill the field, truncated or rounded.
        (".6666", "2/3", True),
        (".6667", "2/3", True),
        ("0.666", "2/3", True),
        ("0.667", "2/3", True),
        (".66", "2/3", False),
        (".67", "2/3", False),
        ("0.67", "2/3", False),
        ("-.6666", "-2/3", True),
        ("abc", "8", False),
        ("1/0", "8", False),
    ],
)
def test_spr_matches(response, accepted, expected):
    assert spr_matches(response, accepted) is expected


@pytest.mark.django_db
def test_fluid_mechanics_bank_imports_cleanly():
    created, updated = import_questions(flm_entries())
    assert (created, updated) == (25, 0)
    assert Question.objects.filter(status=Question.Status.DRAFT, section="FEC", domain="FLM").count() == 25


@pytest.mark.django_db
def test_every_question_bank_file_imports_cleanly():
    files = sorted(BANK.glob("*.json"))
    total = 0
    for path in files:
        created, _ = import_questions(load_file(path))
        total += created
    assert total == Question.objects.count()  # no duplicate ids across files


@pytest.mark.django_db
def test_reimport_updates_instead_of_duplicating():
    entries = flm_entries()
    import_questions(entries)
    created, updated = import_questions(entries)
    assert (created, updated) == (0, 25)
    assert Question.objects.count() == 25


@pytest.mark.django_db
def test_is_correct_for_both_answer_types():
    import_questions(flm_entries() + [spr_entry("FLM-9001", answer="5/12")])
    mcq = Question.objects.get(external_id="FLM-0009")  # vertical gate: 147 kN is C
    assert is_correct(mcq, "C")
    assert is_correct(mcq, "c")
    assert not is_correct(mcq, "B")
    assert not is_correct(mcq, "")

    spr = Question.objects.get(external_id="FLM-9001")
    assert is_correct(spr, "5/12")
    assert is_correct(spr, ".4166")
    assert is_correct(spr, ".4167")
    assert not is_correct(spr, ".42")


@pytest.mark.django_db
def test_import_rejects_bad_entries():
    entry = flm_entries()[0]
    two_correct = {**entry, "choices": [{**c, "correct": True} for c in entry["choices"]]}
    with pytest.raises(ValidationError, match="exactly one correct"):
        import_questions([two_correct])

    wrong_skill = {**entry, "skill": "Static friction"}  # a real skill, but not a Fluid Mechanics one
    with pytest.raises(ValidationError, match="Not a valid skill"):
        import_questions([wrong_skill])
    assert Question.objects.count() == 0


@pytest.mark.parametrize("score, band", [(1, "E"), (3, "E"), (4, "M"), (6, "M"), (7, "H"), (10, "H")])
@pytest.mark.django_db
def test_difficulty_score_sets_band(score, band):
    entry = {**flm_entries()[0], "difficulty": "M", "difficulty_score": score}
    import_questions([entry])
    q = Question.objects.get()
    assert (q.difficulty_score, q.difficulty) == (score, band)


@pytest.mark.parametrize("bad", [0, 11, 5.5, "7"])
@pytest.mark.django_db
def test_import_rejects_bad_difficulty_score(bad):
    entry = {**flm_entries()[0], "difficulty_score": bad}
    with pytest.raises(ValidationError, match="difficulty_score"):
        import_questions([entry])


@pytest.mark.parametrize("domain, filename, count", [
    ("FLM", "flm_batch1.json", 25), ("WRE", "wre_batch1.json", 25), ("MTH", "mth_batch1.json", 25), ("ETH", "eth_batch1.json", 20),
    ("ECON", "econ_batch1.json", 20), ("STAT", "stat_batch1.json", 25), ("DYN", "dyn_batch1.json", 20),
    ("MOM", "mom_batch1.json", 25),
    ("MATL", "matl_batch1.json", 20),
    ("SURV", "surv_batch1.json", 25),
    ("STR", "str_batch1.json", 25),
    ("GEO", "geo_batch1.json", 25),
    ("TRAN", "tran_batch1.json", 25),
    ("CONS", "cons_batch1.json", 20),
])
@pytest.mark.django_db
def test_subject_bank_matches_the_fe_taxonomy(domain, filename, count):
    """Each subject's questions are four-choice MCQs with one right answer, covering every
    skill of the subject, with a rationale per choice, a worked solution, and real figures."""
    from django.conf import settings

    from .models import SKILLS
    entries = load_file(BANK / filename)
    assert len({e["id"] for e in entries}) == count
    assert {e["domain"] for e in entries} == {domain}
    assert {e["skill"] for e in entries} == set(SKILLS[domain])
    for e in entries:
        assert e["answer_type"] == "MCQ" and len(e["choices"]) == 4, e["id"]
        assert sum(c["correct"] for c in e["choices"]) == 1, e["id"]
        assert all(c["rationale"] for c in e["choices"]), e["id"]
        assert e["explanation"].strip(), e["id"]
        if e.get("figure"):
            assert (settings.BASE_DIR / "static" / "figures" / e["figure"]).exists(), e["id"]
    # Answers are spread over the four positions, not bunched on one letter.
    letters = [next(c["label"] for c in e["choices"] if c["correct"]) for e in entries]
    assert max(letters.count(x) for x in "ABCD") <= count // 2


# Questions per subject in each fixed practice exam: the NCEES FE Civil ranges, scaled to the exam length.
PX_SPLIT = {
    50: {"MTH": 4, "ETH": 2, "ECON": 3, "STAT": 4, "DYN": 2, "MOM": 3, "MATL": 2, "FLM": 3, "SURV": 3,
         "WRE": 5, "STR": 5, "GEO": 5, "TRAN": 5, "CONS": 4},
    20: {"MTH": 2, "ETH": 1, "ECON": 1, "STAT": 2, "DYN": 1, "MOM": 1, "MATL": 1, "FLM": 1, "SURV": 1,
         "WRE": 2, "STR": 2, "GEO": 2, "TRAN": 2, "CONS": 1},
}


@pytest.mark.parametrize("qset, files, count", [
    ("PX1", ["px1_batch1.json", "px1_batch2.json"], 50), ("PX2", ["px2_batch1.json", "px2_batch2.json"], 50),
    ("PX3", ["px3_batch1.json"], 20), ("PX4", ["px4_batch1.json"], 20),
])
def test_practice_exam_bank(qset, files, count):
    """Each practice exam has its own IDs and set, the exam's subject weights, valid skills,
    one right answer with a rationale per choice, and answers spread over A-D."""
    from collections import Counter

    from django.conf import settings

    from .models import SKILLS
    entries = [e for f in files for e in load_file(BANK / f)]
    assert len({e["id"] for e in entries}) == count
    assert all(e["id"].startswith(f"{qset}-") and e["question_set"] == qset for e in entries)
    assert Counter(e["domain"] for e in entries) == PX_SPLIT[count]
    for e in entries:
        assert e["skill"] in SKILLS[e["domain"]], e["id"]
        assert e["answer_type"] == "MCQ" and len(e["choices"]) == 4, e["id"]
        assert sum(c["correct"] for c in e["choices"]) == 1, e["id"]
        assert all(c["rationale"] for c in e["choices"]), e["id"]
        assert e["explanation"].strip(), e["id"]
        if e.get("figure"):
            assert (settings.BASE_DIR / "static" / "figures" / e["figure"]).exists(), e["id"]
    letters = Counter(next(c["label"] for c in e["choices"] if c["correct"]) for e in entries)
    assert max(letters.values()) - min(letters.values()) <= 2


def test_handbook_refs_are_merged_on_import(db, tmp_path):
    """A question's handbook section comes from the separate refs file, so the generated banks can be rebuilt."""
    import json

    from .importer import with_handbook_refs
    entries = flm_entries()[:2]
    refs = tmp_path / "refs.json"
    refs.write_text(json.dumps({"refs": {entries[0]["id"]: "Fluid Mechanics › Fluid Statics", entries[1]["id"]: ""}}),
                    encoding="utf-8")
    from .importer import handbook_refs
    import_questions(with_handbook_refs(entries, handbook_refs(refs)))
    got = dict(Question.objects.values_list("external_id", "handbook_ref"))
    assert got == {entries[0]["id"]: "Fluid Mechanics › Fluid Statics", entries[1]["id"]: "-"}


def test_every_question_has_a_handbook_ref():
    """Once the refs file exists, every bank question is mapped to a handbook section."""
    from .importer import HANDBOOK_REFS, handbook_refs
    if not HANDBOOK_REFS.exists():
        pytest.skip("no handbook refs yet")
    refs = handbook_refs()
    ids = {e["id"] for f in BANK.glob("*.json") for e in load_file(f)}
    assert ids <= set(refs), sorted(ids - set(refs))[:10]
