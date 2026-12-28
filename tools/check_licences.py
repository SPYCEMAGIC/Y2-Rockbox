# SPDX-License-Identifier: GPL-2.0-or-later
"""Validate the historical inventory. Distribution review fails closed."""
import argparse
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]


def check(rows, distribution=False):
    seen = set()
    for row in rows:
        key = row['tag'], row['file']
        if key in seen or not re.fullmatch('[a-f0-9]{64}', row['sha256']):
            raise ValueError('Duplicate asset or invalid digest')
        if row['category'] not in {'source','art','installer','firmware','documentation'}:
            raise ValueError('Unknown asset class')
        if row['status'] != 'hold' or distribution:
            raise ValueError('Rights review required before distribution')
        seen.add(key)
    if len(seen) != 31 or {t for t, f in seen} != {'v0.1.0-beta','v0.2.0-beta','v0.2.5-beta'}:
        raise ValueError('Review historical inventory coverage')


def check_player(report):
    expected = '90145987167dcacbefa02d11e042f44eded17052561d5d2d218e51ca45a56e82'
    if report['metadata']['component']['hashes'] != [{'alg':'SHA-256','content':expected}]:
        raise ValueError('Unexpected reference APK')
    names = set()
    for item in report['components']:
        digest, = item['hashes']
        if (item['type'] != 'file' or item['name'] in names or digest['alg'] != 'SHA-256'
                or not re.fullmatch('[a-f0-9]{64}',digest['content'])):
            raise ValueError('Invalid package file')
        names.add(item['name'])
    required = {'lib/armeabi/libmisc.so/.rockbox/' + path for path in
                ['docs/COPYING.txt','docs/LICENSES.txt','docs/Y2-ASSETS.txt',
                 'fonts/COPYING-fonts.txt']}
    if not required <= names or len(names) != 273:
        raise ValueError('Review packaged notices and inventory')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--distribution', action='store_true')
    args = parser.parse_args()
    if (root/'LICENSE').read_bytes() != (root/'LICENSES/GPL-2.0-or-later.txt').read_bytes():
        raise SystemExit('Licence copies differ')
    for file in ['NOTICE.md','THIRD_PARTY_NOTICES.md','REUSE.toml']:
        if not (root/file).read_text().strip():
            raise SystemExit('Missing notice')
    check_player(json.loads((root/'docs/development/player-155.cdx.json').read_text()))
    check(json.loads((root/'docs/historical-assets.json').read_text()),args.distribution)
    print('31 historical assets accounted for. Distribution remains on hold.')
