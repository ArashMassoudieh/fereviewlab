from django.db import migrations

# Mixed tests across every FE Civil area. They appear to students once the bank
# has enough approved questions; subject quizzes are created by import_lessons.
TEMPLATES = [
    # The real FE: about 110 questions in 5 h 20 min of exam time (~2.9 min each).
    dict(name="Full FE Civil practice exam", kind="standard", section="FEC", num_questions=110,
         time_limit_minutes=320, sort_order=100, description="Every knowledge area, weighted like the real exam"),
    dict(name="Quick mixed practice", kind="standard", section="FEC", num_questions=20,
         time_limit_minutes=60, sort_order=90, description="20 questions from every subject you've studied"),
    dict(name="Skill practice (FE Civil)", kind="skill", section="FEC", num_questions=10,
         time_limit_minutes=30, sort_order=0, description="Length and timing for skill practice quizzes"),
]


def create(apps, schema_editor):
    TestTemplate = apps.get_model("exams", "TestTemplate")
    for t in TEMPLATES:
        TestTemplate.objects.get_or_create(name=t["name"], defaults=t)


class Migration(migrations.Migration):
    dependencies = [("exams", "0002_initial")]
    operations = [migrations.RunPython(create, migrations.RunPython.noop)]
