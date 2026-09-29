"""Prepare the Policy Review campaign and send one explicitly authorized test."""
import argparse
import base64
import csv
import hashlib
import html
from html.parser import HTMLParser
import io
import json
import os
from pathlib import Path
import re
import time
from datetime import datetime, timedelta, timezone
from urllib.parse import urlencode, urlsplit
import uuid

import httpx
from dotenv import dotenv_values

ROOT = Path(__file__).resolve().parents[1]
LOCAL = ROOT / '.local' / 'policy-review-en-20260929'
BASE = 'https://sozdatel3.github.io/Julia-new-mails'
SENDER = 'julia@juliabarinova.com'
RECIPIENT = 'kachan333.333@gmail.com'
SUBJECT = '[TEST] Julia Barinova: Your Policy Review'
ATTACHMENTS = (
    'Beneficiary Information Workbook.pdf',
    'National Life Group Claims FAQ.pdf',
    'Your Beneficiary Your Choice Checklist.pdf',
    'Changing Beneficiary on the Portal at Nationallife com.pdf',
    'Emergency Contact Information.pdf',
)


def now():
    return datetime.now(timezone.utc)


def save(path, value):
    temporary = path.with_suffix('.tmp')
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding='utf-8')
    temporary.replace(path)


def digest(data):
    return hashlib.sha256(data).hexdigest()


class PlainText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.hidden = 0
        self.link = ''

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ('head', 'script', 'style', 'div'):
            self.hidden += 1
        if self.hidden:
            return
        if tag in ('p', 'h1', 'tr', 'br', 'li'):
            self.parts.append('\n')
        if tag == 'li':
            self.parts.append('- ')
        if tag == 'a':
            self.link = attrs.get('href', '')

    def handle_endtag(self, tag):
        if tag in ('head', 'script', 'style', 'div'):
            self.hidden -= 1
        elif not self.hidden:
            if tag == 'a' and self.link:
                self.parts.append(' (' + self.link + ')')
                self.link = ''
            if tag in ('p', 'h1', 'tr', 'li'):
                self.parts.append('\n')

    def handle_data(self, data):
        if not self.hidden:
            self.parts.append(re.sub(r'\s+', ' ', data))

    def text(self):
        return '\n\n'.join(line.strip() for line in ''.join(self.parts).splitlines() if line.strip())


def content(name):
    name = re.sub(r'[\x00-\x1f\x7f]', '', name).strip()[:80]
    if any(c in name for c in '{}<>*|'):
        raise ValueError('Invalid recipient name')
    greeting = 'Dear ' + name + ',' if name else 'Hello,'
    russian_url = BASE + '/ru/policy-review.html'
    if name:
        russian_url += '?' + urlencode({'fname': name})
    substitutions = {
        'greeting_html': html.escape(greeting),
        'greeting_plain': greeting,
        'russian_url': russian_url,
    }
    template = (ROOT / 'emails/policy-review.html').read_text(encoding='utf-8')
    parser = PlainText()
    parser.feed(template.replace('{{greeting_html}}', '{{greeting_plain}}'))
    plaintext = parser.text()
    rendered = template
    for key, value in substitutions.items():
        rendered = rendered.replace('{{' + key + '}}', value)
    if '{{' in rendered or '*|FNAME|*' in rendered or '<script' in rendered:
        raise ValueError('Unresolved substitutions or script in email')
    return template, plaintext, rendered, substitutions


def prepare(client, name):
    LOCAL.mkdir(parents=True, exist_ok=True)
    template, plaintext, rendered, substitutions = content(name)
    (LOCAL / 'preview.html').write_text(rendered, encoding='utf-8')
    for key, value in substitutions.items():
        plaintext = plaintext.replace('{{' + key + '}}', value)
    (LOCAL / 'preview.txt').write_text(plaintext, encoding='utf-8')
    english = template.replace('{{greeting_html}}', 'Hello,').replace(
        '{{russian_url}}', BASE + '/ru/policy-review.html')
    english = english.replace(
        'I am also attaching several helpful materials on insurance and financial planning.',
        'The email also includes several helpful materials on insurance and financial planning as attachments.')
    english = english.replace('</body>', '  <script src="../assets/policy-review-name.js"></script>\n</body>')
    (ROOT / 'en/policy-review.html').write_text(english, encoding='utf-8')
    russian_template = (ROOT / 'emails/policy-review-ru.html').read_text(encoding='utf-8')
    public = russian_template.replace('{{greeting_html}}', 'Здравствуйте!').replace(
        '{{english_url}}', BASE + '/en/policy-review.html')
    public = public.replace(
        'Я также прикладываю несколько полезных материалов по страхованию и финансовому планированию.',
        'К письму также приложены полезные материалы по страхованию и финансовому планированию.')
    public = public.replace('</body>', '  <script src="../assets/policy-review-name.js"></script>\n</body>')
    (ROOT / 'ru/policy-review.html').write_text(public, encoding='utf-8')
    files = []
    for filename in ATTACHMENTS:
        path = LOCAL / filename
        data = (Path.home() / 'Downloads' / filename).read_bytes()
        if not data.startswith(b'%PDF-'):
            raise ValueError('Invalid attachment PDF: ' + filename)
        path.write_bytes(data)
        files.append({'name': filename, 'bytes': len(data), 'sha256': digest(data)})
    manifest = {'from': SENDER, 'to': RECIPIENT, 'subject': SUBJECT,
                'name': name, 'html_sha256': digest(rendered.encode()), 'attachments': files}
    save(LOCAL / 'manifest.json', manifest)
    print(json.dumps(manifest, ensure_ascii=False))


def api_settings():
    values = dotenv_values(ROOT.parent / 'vlvai_back/.env')
    key = values.get('UNISENDER_API_KEY')
    base = (values.get('UNISENDER_BASE_URL') or '').rstrip('/').removesuffix('/email/send.json')
    if not key or urlsplit(base).hostname not in ('go1.unisender.ru', 'go2.unisender.ru', 'goapi.unisender.ru'):
        raise ValueError('Missing key or unexpected UniSender API host')
    return base, key


def api(client, endpoint, payload):
    base, key = api_settings()
    response = client.post(base + '/' + endpoint + '.json', json=payload,
                           headers={'X-API-KEY': key, 'Accept': 'application/json'}, follow_redirects=False)
    data = response.json()
    if response.status_code != 200 or data.get('status') != 'success':
        raise RuntimeError(json.dumps({'http_status': response.status_code, 'code': data.get('code'),
                                       'message': data.get('message')}, ensure_ascii=False))
    return data


def preflight(client):
    domains = api(client, 'domain/list', {'domain': 'juliabarinova.com'})['domains']
    domain = next(d for d in domains if d['domain'] == 'juliabarinova.com')
    states = {k: domain[k]['status'] for k in ('verification-record', 'dkim')}
    if states != {'verification-record': 'confirmed', 'dkim': 'active'}:
        raise RuntimeError('Sender domain is not ready: ' + json.dumps(states))
    suppression = api(client, 'suppression/get', {'email': RECIPIENT})
    if suppression.get('suppressions'):
        raise RuntimeError('Test recipient is suppressed; no override will be used')
    print(json.dumps({'sender': SENDER, 'domain': states, 'suppression': suppression}, ensure_ascii=False))


def send(client, name):
    audit_path = LOCAL / 'send.json'
    if audit_path.exists():
        raise RuntimeError('An attempt is already recorded. Use status; do not automatically resend.')
    manifest = json.loads((LOCAL / 'manifest.json').read_text(encoding='utf-8'))
    if [item['name'] for item in manifest['attachments']] != list(ATTACHMENTS):
        raise RuntimeError('Attachments do not match the five approved PDFs')
    template, plaintext, rendered, substitutions = content(name)
    if digest(rendered.encode()) != manifest['html_sha256'] or name != manifest['name']:
        raise RuntimeError('Prepared content has changed')
    preflight(client)
    for relative in ('en/policy-review.html', 'ru/policy-review.html', 'assets/policy-review-name.js'):
        response = client.get(BASE + '/' + relative, params={'v': digest((ROOT / relative).read_bytes())[:12]})
        response.raise_for_status()
        if digest(response.content) != digest((ROOT / relative).read_bytes()):
            raise RuntimeError('Published content does not match: ' + relative)
    attachments = []
    for item in manifest['attachments']:
        data = (LOCAL / item['name']).read_bytes()
        if digest(data) != item['sha256']:
            raise RuntimeError('Attachment has changed')
        attachments.append({'name': item['name'], 'type': 'application/pdf',
                            'content': base64.b64encode(data).decode('ascii')})
    idempotence_key = str(uuid.uuid4())
    payload = {'message': {
        'recipients': [{'email': RECIPIENT, 'substitutions': substitutions}],
        'subject': SUBJECT, 'from_email': SENDER, 'from_name': 'Julia Barinova, MBA',
        'reply_to': SENDER, 'reply_to_name': 'Julia Barinova, MBA',
        'body': {'html': template, 'plaintext': plaintext}, 'attachments': attachments,
        'template_engine': 'simple', 'global_language': 'en', 'skip_unsubscribe': 0,
        'tags': ['julia-policy-review-en-test'], 'idempotence_key': idempotence_key,
    }}
    if len(json.dumps(payload).encode()) >= 10_000_000:
        raise RuntimeError('Payload exceeds UniSender size limit')
    audit = {**manifest, 'started_at': now().isoformat(), 'status': 'in_flight',
             'idempotence_key': idempotence_key}
    # An exclusive file prevents a second send even outside the provider's deduplication window.
    with audit_path.open('x', encoding='utf-8') as stream:
        json.dump(audit, stream, ensure_ascii=False, indent=2)
        stream.flush()
        os.fsync(stream.fileno())
    try:
        result = api(client, 'email/send', payload)
        audit['result'] = result
        if not result.get('job_id') or result.get('failed_emails') or result.get('emails') != [RECIPIENT]:
            raise RuntimeError('Recipient acceptance not confirmed')
        audit['status'] = 'provider_accepted'
    except Exception as exc:
        audit.update(status='requires_review', error=str(exc))
        raise
    finally:
        save(audit_path, audit)
    print(json.dumps({'status': audit['status'], 'from': SENDER, 'to': RECIPIENT,
                      'result': result}, ensure_ascii=False))


def status(client):
    audit = json.loads((LOCAL / 'send.json').read_text(encoding='utf-8'))
    job = audit.get('result', {}).get('job_id')
    if not job:
        raise RuntimeError('No accepted job exists; inspect the local send audit')
    created = api(client, 'event-dump/create', {
        'start_time': (datetime.fromisoformat(audit['started_at']) - timedelta(seconds=5)).strftime('%Y-%m-%d %H:%M:%S'),
        'end_time': now().strftime('%Y-%m-%d %H:%M:%S'),
        'filter': {'job_id': job, 'email': RECIPIENT}, 'limit': 100,
        'dump_fields': ['event_time', 'job_id', 'from_email', 'email', 'status', 'delivery_status', 'destination_response'],
        'delimiter': ';', 'format': 'csv',
    })
    dump_id = created['dump_id']
    try:
        for _ in range(15):
            report = api(client, 'event-dump/get', {'dump_id': dump_id})['event_dump']
            if report['dump_status'] == 'ready':
                break
            time.sleep(2)
        else:
            raise RuntimeError('Delivery report is still being prepared')
        rows = []
        for file in report.get('files', []):
            response = client.get(file['url'])
            response.raise_for_status()
            rows.extend(r for r in csv.DictReader(io.StringIO(response.text.lstrip('\ufeff')), delimiter=';')
                        if r['job_id'] == job and r['email'] == RECIPIENT)
        result = {'checked_at': now().isoformat(), 'job_id': job, 'events': rows}
        save(LOCAL / 'delivery.json', result)
        print(json.dumps(result, ensure_ascii=False))
    finally:
        api(client, 'event-dump/delete', {'dump_id': dump_id})


if __name__ == '__main__':
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['prepare', 'preflight', 'send', 'status'])
    parser.add_argument('--name', default='John')
    args = parser.parse_args()
    try:
        with httpx.Client(timeout=30, follow_redirects=True) as client:
            if args.command in ('prepare', 'send'):
                globals()[args.command](client, args.name)
            else:
                globals()[args.command](client)
    except Exception as exc:
        print(json.dumps({'stopped': True, 'error': str(exc)}, ensure_ascii=False))
        raise SystemExit(1)
