"""Prepare the deduplicated CoreEnroll audience and send only the authorized test."""
import argparse
import csv
from datetime import datetime, timedelta
from email import policy
from email.parser import BytesParser
import html
import io
import json
import os
from pathlib import Path
import re
import subprocess
import time
from urllib.parse import urlencode
import uuid

import httpx

import corenroll_content as content
import policy_review as service

ROOT = Path(__file__).resolve().parents[1]
LOCAL = ROOT / '.local/corenroll-year-end-20261020'
DOWNLOADS = Path.home() / 'Downloads'
EMAIL_SOURCE = 'Important End Of The Year Updates about your Corenroll Benefits from Julia Barinova.eml'
RECIPIENT = 'kachan333.333@gmail.com'
SENDER = 'julia@juliabarinova.com'
SUBJECT = 'Important End Of The Year Updates about your Corenroll Benefits from Julia Barinova'


def save(name, value):
    path = LOCAL / name
    temporary = path.with_suffix('.tmp')
    with temporary.open('w', encoding='utf-8') as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.flush()
        os.fsync(stream.fileno())
    temporary.replace(path)


def read(name):
    return json.loads((LOCAL / name).read_text(encoding='utf-8'))


def announce(value):
    print(json.dumps(value, ensure_ascii=False), flush=True)


def substitutions(name):
    if re.search(r'[\x00-\x1f\x7f{}<>*|]', name) or len(name) > 80 or not name.strip():
        raise ValueError('Invalid greeting name')
    return {'greeting_html': html.escape('Dear ' + name + ','), 'greeting_plain': 'Dear ' + name + ',',
            'language_url': content.BASE + '/ru/' + content.SLUG + '.html?' + urlencode({'fname': name})}


def message(name):
    template = content.render('en')
    parser = service.PlainText()
    parser.feed(template.replace('{{greeting_html}}', '{{greeting_plain}}'))
    plain = parser.text()
    rendered = template
    values = substitutions(name)
    for key, value in values.items():
        rendered = rendered.replace('{{' + key + '}}', value)
    if '{{' in rendered or '<script' in rendered or '*|FNAME|*' in rendered:
        raise ValueError('Unresolved email content')
    return template, plain, rendered, values


def audience():
    runtime = Path.home() / '.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3'
    result = subprocess.run([str(runtime), str(ROOT / 'scripts/corenroll_audience.py')],
                            capture_output=True, text=True, check=True)
    result = json.loads(result.stdout)
    for recipient in result['recipients']:
        recipient['substitutions'] = substitutions(recipient['name'])
    return result


def prepare():
    LOCAL.mkdir(parents=True, exist_ok=True)
    if (LOCAL / 'send.json').exists() or (LOCAL / 'audience.json').exists():
        raise RuntimeError('Prepared campaign already exists; preserve its audience and test audit')
    source = BytesParser(policy=policy.default).parsebytes((DOWNLOADS / EMAIL_SOURCE).read_bytes())
    if str(source['subject']) != SUBJECT or any(source.iter_attachments()):
        raise ValueError('Unexpected source subject or attachments')
    prepared = audience()
    save('audience.json', prepared)
    with (LOCAL / 'recipients.csv').open('w', encoding='utf-8-sig', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(['Email', 'First Name', 'Member Name', 'User IDs', 'Source Files'])
        for recipient in prepared['recipients']:
            writer.writerow([recipient['email'], recipient['name'], recipient['full_name'],
                             '; '.join(sorted({r['user_id'] for r in recipient['sources']})),
                             '; '.join(sorted({r['file'] for r in recipient['sources']}))])
    render_files()


def render_files():
    if (LOCAL / 'send.json').exists():
        raise RuntimeError('The tested content is frozen; create a new revision to send another test')
    prepared = read('audience.json')
    for language in ('en', 'ru'):
        target = 'ru' if language == 'en' else 'en'
        email_name = content.SLUG + ('-ru' if language == 'ru' else '') + '.html'
        (ROOT / 'emails' / email_name).write_text(content.render(language), encoding='utf-8')
        greeting = 'Dear CoreEnroll Clients,' if language == 'en' else 'Дорогие клиенты CoreEnroll!'
        public = content.render(language, greeting, content.BASE + '/' + target + '/' + content.SLUG + '.html', public=True)
        (ROOT / language / (content.SLUG + '.html')).write_text(public, encoding='utf-8')
    template, plain, rendered, values = message('John')
    for key, value in values.items():
        plain = plain.replace('{{' + key + '}}', value)
    (LOCAL / 'preview.html').write_text(rendered, encoding='utf-8')
    (LOCAL / 'preview.txt').write_text(plain, encoding='utf-8')
    save('manifest.json', {'created_at': service.now().isoformat(), 'subject': '[TEST] ' + SUBJECT,
                           'from': SENDER, 'to': RECIPIENT, 'test_name': 'John', 'attachments': [],
                           'source_eml_sha256': service.digest((DOWNLOADS / EMAIL_SOURCE).read_bytes()),
                           'audience_sha256': service.digest((LOCAL / 'audience.json').read_bytes()),
                           'template_sha256': service.digest(template.encode()),
                           'test_html_sha256': service.digest(rendered.encode()),
                           'public_files': {relative: service.digest((ROOT / relative).read_bytes()) for relative in (
                               'en/' + content.SLUG + '.html', 'ru/' + content.SLUG + '.html', 'assets/corenroll-name.js')}})
    announce({'prepared_unique_recipients': len(prepared['recipients']), 'bulk_send_authorized': False,
              'test_to': RECIPIENT, 'test_subject': '[TEST] ' + SUBJECT, 'html_bytes': len(rendered.encode())})


def verify(client):
    manifest = read('manifest.json')
    template, plain, rendered, values = message(manifest['test_name'])
    assert manifest['to'] == RECIPIENT and manifest['from'] == SENDER
    assert manifest['subject'] == '[TEST] ' + SUBJECT
    assert manifest['attachments'] == []
    assert service.digest(rendered.encode()) == manifest['test_html_sha256']
    assert service.digest(template.encode()) == manifest['template_sha256']
    assert service.digest((LOCAL / 'audience.json').read_bytes()) == manifest['audience_sha256']
    service.preflight(client)
    for relative, expected in manifest['public_files'].items():
        response = client.get(content.BASE + '/' + relative, params={'v': expected[:12]})
        response.raise_for_status()
        if service.digest(response.content) != expected:
            raise RuntimeError('Published version differs: ' + relative)
    response = client.get(content.SIGNATURE)
    response.raise_for_status()
    if not response.headers.get('content-type', '').startswith('image/') or len(response.content) < 1000:
        raise ValueError('Signature image unavailable')
    return manifest, template, plain, values


def send_test(client):
    audit_path = LOCAL / 'send.json'
    if audit_path.exists():
        raise RuntimeError('A test attempt already exists. Use status; do not automatically resend.')
    manifest, template, plain, values = verify(client)
    key = str(uuid.uuid4())
    payload = {'message': {'recipients': [{'email': RECIPIENT, 'substitutions': values}],
                          'subject': manifest['subject'], 'from_email': SENDER, 'from_name': 'Julia Barinova, MBA',
                          'reply_to': SENDER, 'reply_to_name': 'Julia Barinova, MBA',
                          'body': {'html': template, 'plaintext': plain}, 'template_engine': 'simple',
                          'global_language': 'en', 'skip_unsubscribe': 0,
                          'tags': ['julia-corenroll-year-end-test'], 'idempotence_key': key}}
    assert len(payload['message']['recipients']) == 1
    audit = {**manifest, 'started_at': service.now().isoformat(), 'idempotence_key': key, 'status': 'in_flight'}
    with audit_path.open('x', encoding='utf-8') as stream:
        json.dump(audit, stream, ensure_ascii=False, indent=2)
        stream.flush()
        os.fsync(stream.fileno())
    try:
        result = service.api(client, 'email/send', payload)
        audit['result'] = result
        if not result.get('job_id') or result.get('failed_emails') or result.get('emails') != [RECIPIENT]:
            raise RuntimeError('Test acceptance not confirmed')
        audit['status'] = 'provider_accepted'
    except Exception as exc:
        audit.update(status='requires_review', error=str(exc))
        raise
    finally:
        save('send.json', audit)
    announce({'status': audit['status'], 'to': RECIPIENT, 'result': result, 'bulk_sent': 0})


def status(client):
    audit = read('send.json')
    job = audit.get('result', {}).get('job_id')
    if not job:
        raise RuntimeError('No accepted test job')
    created = service.api(client, 'event-dump/create', {
        'start_time': (datetime.fromisoformat(audit['started_at']) - timedelta(seconds=5)).strftime('%Y-%m-%d %H:%M:%S'),
        'end_time': service.now().strftime('%Y-%m-%d %H:%M:%S'),
        'filter': {'job_id': job, 'email': RECIPIENT}, 'limit': 100,
        'dump_fields': ['event_time', 'job_id', 'from_email', 'email', 'status', 'delivery_status', 'destination_response'],
        'delimiter': ';', 'format': 'csv'})
    try:
        for _ in range(20):
            report = service.api(client, 'event-dump/get', {'dump_id': created['dump_id']})['event_dump']
            if report['dump_status'] == 'ready':
                break
            time.sleep(2)
        else:
            raise RuntimeError('Test delivery report is processing')
        rows = []
        for file in report.get('files', []):
            response = client.get(file['url'])
            response.raise_for_status()
            rows.extend(r for r in csv.DictReader(io.StringIO(response.text.lstrip('\ufeff')), delimiter=';')
                        if r['job_id'] == job and r['email'] == RECIPIENT)
        result = {'checked_at': service.now().isoformat(), 'job_id': job, 'events': rows}
        save('delivery.json', result)
        announce(result)
    finally:
        service.api(client, 'event-dump/delete', {'dump_id': created['dump_id']})


if __name__ == '__main__':
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=('prepare', 'render', 'verify', 'send-test', 'status'))
    args = parser.parse_args()
    if args.command == 'prepare':
        prepare()
    elif args.command == 'render':
        render_files()
    else:
        with httpx.Client(timeout=45, follow_redirects=True) as client:
            if args.command == 'verify':
                verify(client)
                announce({'verified': True})
            elif args.command == 'send-test':
                send_test(client)
            else:
                status(client)
