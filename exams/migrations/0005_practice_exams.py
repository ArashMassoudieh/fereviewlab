from django.db import migrations

# Four fixed practice exams. Each uses only its own question set (PX1-PX4), written for that
# exam and weighted like the real FE Civil; they never appear in subject quizzes or skill practice.
# Timing follows the real exam: about 3 minutes a question.
EXAMS = [
    dict(name="Practice exam 1", question_set="PX1", num_questions=50, time_limit_minutes=150, sort_order=80,
         description="All 14 subjects, weighted like the real exam"),
    dict(name="Practice exam 2", question_set="PX2", num_questions=50, time_limit_minutes=150, sort_order=81,
         description="All 14 subjects, weighted like the real exam"),
    dict(name="Short practice exam A", question_set="PX3", num_questions=20, time_limit_minutes=60, sort_order=82,
         description="All 14 subjects in one hour"),
    dict(name="Short practice exam B", question_set="PX4", num_questions=20, time_limit_minutes=60, sort_order=83,
         description="All 14 subjects in one hour"),
]


def create(apps, schema_editor):
    TestTemplate = apps.get_model("exams", "TestTemplate")
    for t in EXAMS:
        TestTemplate.objects.update_or_create(
            question_set=t["question_set"], defaults={**t, "kind": "standard", "section": "FEC"},
        )


def remove(apps, schema_editor):
    apps.get_model("exams", "TestTemplate").objects.filter(question_set__in=[t["question_set"] for t in EXAMS]).delete()


class Migration(migrations.Migration):
    dependencies = [("exams", "0004_question_set")]
    operations = [migrations.RunPython(create, remove)]
