import classes.models
import django.db.models.deletion
import django.utils.timezone
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('accounts', '0002_user_is_instructor'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='Course',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(help_text='For example "CE 401, Spring 2027".', max_length=120)),
                ('exam', models.CharField(choices=[('FE', 'FE Civil')], default='FE', max_length=10)),
                ('join_code', models.CharField(default=classes.models.new_join_code, max_length=6, unique=True)),
                ('is_active', models.BooleanField(default=True, help_text='Archived classes stay readable but take no new students.')),
                ('created_at', models.DateTimeField(default=django.utils.timezone.now)),
                ('instructor', models.ForeignKey(limit_choices_to={'is_instructor': True}, on_delete=django.db.models.deletion.CASCADE, related_name='courses_taught', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'ordering': ('-created_at',),
            },
        ),
        migrations.CreateModel(
            name='Enrollment',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('email', models.EmailField(help_text='The address the invitation went to (stored lowercase).', max_length=254)),
                ('status', models.CharField(choices=[('invited', 'Invited'), ('active', 'Joined'), ('removed', 'Removed')], default='invited', max_length=10)),
                ('token', models.CharField(default=classes.models.new_invite_token, editable=False, max_length=64, unique=True)),
                ('invited_at', models.DateTimeField(default=django.utils.timezone.now)),
                ('accepted_at', models.DateTimeField(blank=True, null=True)),
                ('course', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='enrollments', to='classes.course')),
                ('student', models.ForeignKey(blank=True, help_text='Set when the student accepts.', null=True, on_delete=django.db.models.deletion.CASCADE, related_name='enrollments', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'ordering': ('email',),
                'constraints': [
                    models.UniqueConstraint(fields=('course', 'email'), name='unique_enrollment_email'),
                    models.UniqueConstraint(condition=models.Q(('student__isnull', False)), fields=('course', 'student'), name='unique_enrollment_student'),
                ],
            },
        ),
    ]
