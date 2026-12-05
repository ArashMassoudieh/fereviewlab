# Lessons

One Markdown file per lesson part (e.g. `08-1-...md` to `08-6-...md` for Fluid Mechanics), imported with
`python manage.py import_lessons --publish --prune` (run automatically by `deploy/deploy.sh`;
`--prune` deletes lessons whose file was removed). Parts of a subject share its `domain`,
are ordered by `part`, and should all name the same quiz. See `lessons/management/commands/import_lessons.py`
for the JSON header format. The header also defines the subject's quiz (number of questions
and time limit). Files here are the source of truth: edits made in the admin are overwritten
on the next deploy.

Videos go in the header's `videos` list, e.g.
`{"title": "Manometers in 10 minutes", "url": "https://www.youtube.com/watch?v=...", "minutes": 10}`.
YouTube links are embedded on the lesson page.

"Check yourself" problems use a collapsible answer:

```markdown
**Check yourself 1.1.** Question...

<details class="check" markdown="1">
<summary>Show answer</summary>

Answer, with math as usual.
</details>
```
