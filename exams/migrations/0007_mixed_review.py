from django.db import migrations

OLD = ("Short practice exam C", "20 questions from every subject you've studied")
NEW = ("Mixed review quiz", "A new mix of 20 quiz questions each time, favoring ones you haven't seen")


def rename(apps, schema_editor):
    apps.get_model("exams", "TestTemplate").objects.filter(name=OLD[0]).update(name=NEW[0], description=NEW[1])


def undo(apps, schema_editor):
    apps.get_model("exams", "TestTemplate").objects.filter(name=NEW[0]).update(name=OLD[0], description=OLD[1])


class Migration(migrations.Migration):
    dependencies = [("exams", "0006_rename_quick_mixed")]
    operations = [migrations.RunPython(rename, undo)]
