#!/usr/bin/env bash
# Set up (or re-check) FE Review Lab on the server. Safe to run more than once.
# The server also hosts other sites (SAT/ACT Prep Lab, course pages), so this
# script only adds what FE Review Lab needs and never upgrades or removes packages.
#
#   sudo bash server_setup.sh            (DOMAINS defaults to "fereviewlab.org")
#
# Steps: system packages, swap, firewall, app user, GitHub deploy key, code,
# Python environment, Postgres, .env, Gunicorn, Nginx, backups, and HTTPS
# (HTTPS only once the domain's DNS points at this server).
set -euo pipefail

DOMAINS=${DOMAINS:-"fereviewlab.org"}
DOMAIN=${DOMAINS%% *}                                 # primary domain (email sender, key comment)
ALL_NAMES=$(for d in $DOMAINS; do printf "%s www.%s " "$d" "$d"; done)
REPO=${REPO:-git@github.com:ArashMassoudieh/fereviewlab.git}
APP_USER=fereview
APP_HOME=/srv/fereview
SRC=$APP_HOME/app
VENV=$APP_HOME/venv
as_app() { sudo -u "$APP_USER" -H "$@"; }
step() { echo; echo "==> $*"; }

[[ $EUID -eq 0 ]] || { echo "Run with sudo."; exit 1; }

step "System packages"
export DEBIAN_FRONTEND=noninteractive
apt-get update -q
apt-get install -yq python3-venv python3-dev build-essential libpq-dev \
  postgresql nginx certbot python3-certbot-nginx git ufw

step "Swap (1 GB safety margin for a 2 GB machine)"
if ! swapon --show | grep -q /swapfile; then
  fallocate -l 1G /swapfile && chmod 600 /swapfile && mkswap /swapfile && swapon /swapfile
  grep -q /swapfile /etc/fstab || echo "/swapfile none swap sw 0 0" >> /etc/fstab
fi

step "Firewall (SSH, HTTP, HTTPS only)"
ufw allow OpenSSH >/dev/null
ufw allow "Nginx Full" >/dev/null
ufw --force enable >/dev/null
ufw status | head -8

step "App user and directories"
id "$APP_USER" &>/dev/null || useradd --system --create-home --home-dir "$APP_HOME" --shell /bin/bash "$APP_USER"
chmod 755 "$APP_HOME"   # nginx must be able to reach static files
as_app mkdir -p "$APP_HOME/backups" "$APP_HOME/.ssh"
chmod 700 "$APP_HOME/backups" "$APP_HOME/.ssh"

step "GitHub deploy key"
if [[ ! -f $APP_HOME/.ssh/id_ed25519 ]]; then
  as_app ssh-keygen -q -t ed25519 -N "" -C "fereview@$DOMAIN" -f "$APP_HOME/.ssh/id_ed25519"
fi
as_app ssh-keyscan -t ed25519 github.com 2>/dev/null | as_app tee "$APP_HOME/.ssh/known_hosts" >/dev/null
if ! as_app git ls-remote "$REPO" &>/dev/null; then
  echo "This server can't read $REPO yet. Add this read-only deploy key to the repo, then rerun:"
  echo
  cat "$APP_HOME/.ssh/id_ed25519.pub"
  exit 2
fi

step "Code"
if [[ -d $SRC/.git ]]; then
  as_app git -C "$SRC" pull --ff-only
else
  as_app git clone "$REPO" "$SRC"
fi

step "Python environment"
[[ -d $VENV ]] || as_app python3 -m venv "$VENV"
as_app "$VENV/bin/pip" install -q --upgrade pip
as_app "$VENV/bin/pip" install -q -r "$SRC/requirements.txt"

step "Postgres (local socket, peer authentication: no password to manage)"
sudo -u postgres psql -tAc "SELECT 1 FROM pg_roles WHERE rolname='$APP_USER'" | grep -q 1 \
  || sudo -u postgres createuser "$APP_USER"
sudo -u postgres psql -tAc "SELECT 1 FROM pg_database WHERE datname='$APP_USER'" | grep -q 1 \
  || sudo -u postgres createdb -O "$APP_USER" "$APP_USER"

step "Environment file"
if [[ ! -f $SRC/.env ]]; then
  SECRET=$(python3 -c "import secrets; print(secrets.token_urlsafe(50))")
  as_app tee "$SRC/.env" >/dev/null <<EOF
DJANGO_SECRET_KEY=$SECRET
DJANGO_DEBUG=false
DJANGO_ALLOWED_HOSTS=$(echo $ALL_NAMES | tr ' ' ',')
DJANGO_CSRF_TRUSTED_ORIGINS=$(for n in $ALL_NAMES; do printf "https://%s," "$n"; done | sed 's/,$//')
# Nginx redirects HTTP to HTTPS, so Django doesn't need to.
DJANGO_SECURE_SSL_REDIRECT=false
# Raise to 31536000 (1 year) once HTTPS has been working for a while.
DJANGO_HSTS_SECONDS=3600
# Sent from fereviewlab.com (already verified in SES) until fereviewlab.org is verified.
DJANGO_DEFAULT_FROM_EMAIL=FE Review Lab <noreply@fereviewlab.com>
# Amazon SES via the instance's IAM role (see deploy/SES.md).
DJANGO_EMAIL_BACKEND=django_ses.SESBackend
AWS_SES_REGION=us-west-2
POSTGRES_DB=$APP_USER
POSTGRES_USER=$APP_USER
POSTGRES_HOST=
EOF
  chmod 600 "$SRC/.env"
fi

step "Database migrations, content, and static files"
cd "$SRC"
as_app "$VENV/bin/python" manage.py migrate --noinput
as_app "$VENV/bin/python" manage.py import_questions --approve question_bank/*.json
as_app "$VENV/bin/python" manage.py import_lessons --publish
as_app "$VENV/bin/python" manage.py collectstatic --noinput -v 0
as_app "$VENV/bin/python" manage.py check --deploy --fail-level ERROR

step "Gunicorn service"
install -m 644 "$SRC/deploy/fereview.service" /etc/systemd/system/fereview.service
systemctl daemon-reload
systemctl enable --now fereview
systemctl restart fereview

step "Nginx"
if [[ ! -f /etc/nginx/sites-available/fereview ]]; then
  # Only installed the first time: certbot edits this file to add HTTPS.
  sed "s/__SERVER_NAMES__/$ALL_NAMES/" "$SRC/deploy/nginx.conf" > /etc/nginx/sites-available/fereview
fi
ln -sf /etc/nginx/sites-available/fereview /etc/nginx/sites-enabled/fereview
rm -f /etc/nginx/sites-enabled/default
nginx -t
systemctl reload nginx

step "Nightly database backup"
install -m 644 "$SRC/deploy/fereview-backup.cron" /etc/cron.d/fereview-backup

step "HTTPS certificate"
MY_IP=$(curl -s -m 5 https://checkip.amazonaws.com)
dns_ok() { [[ "$(getent ahostsv4 "$1" | awk '{print $1}' | sort -u | tr '\n' ' ')" == "$MY_IP " ]]; }
if [[ -d /etc/letsencrypt/live/$DOMAIN ]]; then
  echo "Certificate already installed; renewal is automatic (certbot.timer)."
elif [[ ${AGREE_LETSENCRYPT_TOS:-} != yes ]]; then
  echo "Skipped: rerun with AGREE_LETSENCRYPT_TOS=yes to accept the Let's Encrypt terms"
  echo "(https://letsencrypt.org/repository/) and request a certificate."
else
  for n in $ALL_NAMES; do
    dns_ok "$n" || { echo "Skipped: $n must resolve only to $MY_IP. Rerun this script once it does."; exit 0; }
  done
  certbot --nginx --non-interactive --agree-tos --register-unsafely-without-email \
    --redirect --cert-name "$DOMAIN" $(for n in $ALL_NAMES; do printf -- "-d %s " "$n"; done)
fi

step "Done"
systemctl --no-pager --lines=0 status fereview nginx | grep -E "●|Active"
