"""Read the two member reports with the bundled spreadsheet runtime."""
from collections import Counter, defaultdict
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re

import openpyxl

DOWNLOADS = Path.home() / 'Downloads'
SOURCES = ('1792365594_NEW_MEMBER_REPORT.xlsx', '1792365697_NEW_MEMBER_REPORT.xlsx')


def extract():
    grouped = defaultdict(list)
    sources = []
    for filename in SOURCES:
        path = DOWNLOADS / filename
        workbook = openpyxl.load_workbook(path, read_only=True, data_only=True)
        sheet = workbook['Member Export']
        headers = list(next(sheet.iter_rows(min_row=1, max_row=1, values_only=True)))
        expected = {3: 'User ID', 4: 'Member Name', 5: 'Relation', 6: 'Email'}
        if any(headers[i] != value for i, value in expected.items()):
            raise ValueError('Unexpected workbook columns')
        counts = Counter()
        for index, row in enumerate(sheet.iter_rows(min_row=2, values_only=True), 2):
            if not any(v is not None for v in row):
                continue
            counts['data_rows'] += 1
            email = str(row[6] or '').strip().lower()
            if not email:
                counts['rows_without_email'] += 1
                continue
            if not re.fullmatch(r"[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@[A-Za-z0-9](?:[A-Za-z0-9.-]*[A-Za-z0-9])?\.[A-Za-z]{2,63}", email) or '..' in email:
                raise ValueError('Invalid recipient address in source row ' + str(index))
            name = ' '.join(str(row[4] or '').split())
            if not name:
                raise ValueError('Missing member name')
            grouped[email].append({'file': filename, 'sheet': sheet.title, 'row': index,
                                   'user_id': str(row[3]), 'full_name': name,
                                   'relation': row[5], 'status': row[1]})
        sources.append({'file': filename, 'sha256': hashlib.sha256(path.read_bytes()).hexdigest(), **counts})
        workbook.close()
    recipients = []
    for email, refs in sorted(grouped.items()):
        primary = [r for r in refs if r['relation'] == 'Primary']
        names = list(dict.fromkeys(r['full_name'] for r in (primary or refs)))
        if len({n.casefold() for n in names}) != 1:
            raise ValueError('Conflicting names on shared address; review required')
        first = names[0].split()[0]
        if first.isupper():
            first = first.title()
        if re.search(r'[\x00-\x1f\x7f{}<>*|]', first) or len(first) > 80:
            raise ValueError('Invalid first name')
        recipients.append({'email': email, 'name': first, 'full_name': names[0], 'sources': refs})
    if len(recipients) != 777 or 'kachan333.333@gmail.com' in grouped:
        raise ValueError('Audience count changed or test address appears in client audience')
    return {'created_at': datetime.now(timezone.utc).isoformat(), 'sources': sources,
            'deduplication': 'One message per trimmed, case-insensitive Email across both workbooks; source records preserved.',
            'recipient_count': len(recipients), 'recipients': recipients, 'bulk_send_authorized': False}


if __name__ == '__main__':
    print(json.dumps(extract(), ensure_ascii=False))
