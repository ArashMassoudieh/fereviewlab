from django.db import migrations

OLD, NEW = "Quick mixed practice", "Short practice exam C"


def rename(apps, schema_editor):
    apps.get_model("exams", "TestTemplate").objects.filter(name=OLD).update(name=NEW)


def undo(apps, schema_editor):
    apps.get_model("exams", "TestTemplate").objects.filter(name=NEW).update(name=OLD)


class Migration(migrations.Migration):
    dependencies = [("exams", "0005_practice_exams")]
    operations = [migrations.RunPython(rename, undo)]
