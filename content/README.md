# Lessons

One Markdown file per FE subject, imported with `python manage.py import_lessons --publish`
(run automatically by `deploy/deploy.sh`). See `lessons/management/commands/import_lessons.py`
for the JSON header format. The header also defines the subject's quiz (number of questions
and time limit). Files here are the source of truth: edits made in the admin are overwritten
on the next deploy.

Videos go in the header's `videos` list, e.g.
`{"title": "Manometers in 10 minutes", "url": "https://www.youtube.com/watch?v=...", "minutes": 10}`.
YouTube links are embedded on the lesson page.
