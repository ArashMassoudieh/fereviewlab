#!/usr/bin/env bash
# Deploy the latest code from GitHub. Run on the server:  sudo bash /srv/fereview/app/deploy/deploy.sh
set -euo pipefail
cd /srv/fereview/app
as_app() { sudo -u fereview -H "$@"; }

as_app git pull --ff-only
as_app /srv/fereview/venv/bin/pip install -q -r requirements.txt
as_app /srv/fereview/venv/bin/python manage.py migrate --noinput
as_app /srv/fereview/venv/bin/python manage.py import_questions --approve question_bank/*.json
as_app /srv/fereview/venv/bin/python manage.py import_lessons --publish --prune
as_app /srv/fereview/venv/bin/python manage.py collectstatic --noinput -v 0
systemctl restart fereview
sleep 2
systemctl is-active --quiet fereview && echo "Deployed $(as_app git rev-parse --short HEAD)."
