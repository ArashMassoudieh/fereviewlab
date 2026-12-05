# Email with Amazon SES

The site sends email (password resets) through Amazon SES in **us-west-2**,
the same region as the EC2 server. The server authenticates with an IAM role
attached to the instance, so no AWS keys are stored on it.

## 1. Verify the domain in SES

SES console (region **US West (Oregon)**) → **Identities** → **Create identity**:

- Identity type: **Domain**, `satpreplab.com`
- **Use a custom MAIL FROM domain**: on, subdomain `mail`, behavior on MX failure: *Use default MAIL FROM domain*
- Advanced DKIM settings: **Easy DKIM**, **RSA_2048_BIT**, DKIM signatures enabled

SES then lists DNS records. Add them in Namecheap → **Advanced DNS**. Namecheap
appends the domain to the Host automatically, so drop the trailing `.satpreplab.com`:

| Type | Host | Value |
|---|---|---|
| CNAME | `xxxx._domainkey` (×3, from SES) | `xxxx.dkim.amazonses.com` |
| MX* | `mail` | `feedback-smtp.us-west-2.amazonses.com`, priority 10 |
| TXT | `mail` | `v=spf1 include:amazonses.com ~all` |
| TXT | `_dmarc` | `v=DMARC1; p=none;` |

\* In Namecheap, MX records live under **Mail Settings → Custom MX** on the same page.
Switching to Custom MX turns off Namecheap email forwarding for the whole domain, so
**satpreplab.com skips this record** and keeps forwarding. Mail is still DKIM-signed as
satpreplab.com; SES just shows the custom MAIL FROM as failed, which is harmless.

Verification usually completes within an hour; the identity then shows **Verified**.

## 2. Leave the sandbox

New SES accounts are in the *sandbox*: they can only send to addresses you
have verified yourself, at most 200 emails a day. To test before approval,
verify your own address (Identities → Create identity → Email address).

To send to students: SES → **Account dashboard** → **Request production access**:

- Mail type: **Transactional**
- Website URL: `https://satpreplab.com`
- Use case description:

  > SAT Prep Lab (satpreplab.com) is an SAT practice-test website. We send only
  > transactional email to users who have created an account: password reset
  > links today, and account notices such as email confirmation later. We do not
  > send marketing email or email to purchased or third-party lists. Expected
  > volume is under 1,000 emails per month. Bounces and complaints are handled
  > through SES notifications; addresses that bounce or complain are not emailed
  > again.

AWS usually answers within a day.

## 3. Let the server send

IAM console → **Roles** → **Create role**:

- Trusted entity: **AWS service**, use case **EC2**
- Skip the managed policies, name it `satprep-ec2`, create it
- Open the role → **Add permissions** → **Create inline policy** → JSON:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": ["ses:SendEmail", "ses:SendRawEmail"],
      "Resource": "*",
      "Condition": {"StringEquals": {"ses:FromAddress": "noreply@satpreplab.com"}}
    }
  ]
}
```

  Name the policy `send-email-as-noreply`.

EC2 console → select the instance → **Actions → Security → Modify IAM role** →
choose `satprep-ec2` → **Update IAM role**. No restart is needed.

## 4. Turn it on

In `/srv/satprep/app/.env` on the server:

```
DJANGO_EMAIL_BACKEND=django_ses.SESBackend
AWS_SES_REGION=us-west-2
DJANGO_DEFAULT_FROM_EMAIL=SAT Prep Lab <noreply@satpreplab.com>
```

The role only allows sending, so `config/settings.py` sets
`AWS_SES_AUTO_THROTTLE = None` (otherwise django-ses also calls `ses:GetSendQuota`).

Then `sudo systemctl restart satprep` and send a test:

```
cd /srv/satprep/app && sudo -u satprep -H /srv/satprep/venv/bin/python manage.py sendtestemail you@example.com
```

Status (2026-10-07): domain and arashmassoudieh@gmail.com verified, role
`satprep-ec2` attached to i-062fa1ecc0b6dd014, test email delivered.
Production access (step 2) still to be requested.
