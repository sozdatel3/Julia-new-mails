# Policy Review

The Russian campaign template is `emails/policy-review.html`. Public versions
are `ru/policy-review.html` and `en/policy-review.html` on the existing GitHub Pages site.
The Russian public version is generated from the email template by `prepare`.

- Sender and Reply-To: `julia@juliabarinova.com`, Julia Barinova, MBA.
- Suggested campaign subject: `Юлия Баринова: приглашение на ревью вашего полиса`.
- Test subject has a `[ТЕСТ]` prefix.
- The only allowed test recipient is `kachan333.333@gmail.com`.
- The test uses John as supplied in the copy. No client audience is imported or sent to.
- The five user-supplied PDFs below are attached byte-for-byte, with no changes or
  compression (2,043,191 bytes total). They are not published to GitHub Pages.

## Attachments

Source directory: `/Users/kachan33/Downloads`.

1. Beneficiary Information Workbook.pdf
2. National Life Group Claims FAQ.pdf
3. Your Beneficiary Your Choice Checklist.pdf
4. Changing Beneficiary on the Portal at Nationallife com.pdf
5. Emergency Contact Information.pdf

## Personalization

This template uses UniSender **Go** API substitutions, not Mailchimp `*|FNAME|*`:

- `{{greeting_html}}`: escaped complete greeting, e.g. `Дорогой John,`.
- `{{greeting_plain}}`: the same greeting for the plaintext part.
- `{{english_url}}`: the EN page URL with a URL-encoded `fname` query parameter.

The script prepares these values per recipient. With no name, the Russian greeting
is `Здравствуйте!`; the public English page defaults to `Hello,`.
Browser pages insert names with `textContent` and preserve the name when switching languages.
The browser name is limited to 80 characters, and raw template tags are ignored.

## Preparing and Testing

Use Python with `httpx` and `python-dotenv` (already installed in `../vlvai_back/.venv`).
The script reads only the UniSender key/base URL from `../vlvai_back/.env` at runtime.
It does not change that project or copy credentials into this repository.

```sh
../vlvai_back/.venv/bin/python scripts/policy_review.py prepare
../vlvai_back/.venv/bin/python scripts/policy_review.py preflight
# Publish the public HTML and JS, then verify the preview before sending.
../vlvai_back/.venv/bin/python scripts/policy_review.py send
../vlvai_back/.venv/bin/python scripts/policy_review.py status
```

`prepare` writes the rendered preview, plaintext, PDFs, and a hash manifest to
the git-ignored `.local/policy-review/` directory. `send` verifies that the public
pages match the local files, checks the sender domain, and records an exclusive
send audit before calling the API. An existing audit prevents a second attempt.
Never remove it merely to retry an uncertain send.

UniSender's unsubscribe footer remains enabled. No suppression overrides are used.
An accepted API request is not delivery confirmation: inspect `delivery.json`
for the recipient's final event and SMTP response. It does not prove inbox placement.

API reference: https://godocs.unisender.ru/web-api-ref
