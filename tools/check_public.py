#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Offline guard for the Y2 project tree. Report locations, never matching text."""
import re
import subprocess
import sys
from pathlib import Path, PurePosixPath
from urllib.parse import unquote

root = Path(__file__).resolve().parents[1]
blocked = re.compile(
    r'(?i)(?:^|/)(?:\.env(?:\..*)?|\.codex|captures|private|signing|local-inputs|'
    r'local-state|records|backups|evidence|secrets|device-dumps|id_rsa|id_ed25519)(?:/|$)'
    r'|\.(?:pem|key|jks|keystore|p12|pfx|eml|msg|log|dmp|dump|apk|zip|7z|rar|tar|gz|'
    r'img|raw|bin|rom|aab|ipa|ovpn|mobileprovision|p8|der|sqlite3?|mp3|m4b|flac|mp4|wav|mov|heic|jpg|jpeg|png|pdf)$')
patterns = {
    'key material': rb'-----BEGIN (?:PRIVATE|RSA PRIVATE|OPENSSH PRIVATE|EC PRIVATE) KEY-----',
    'credential pattern': rb'(?:gh[pousr]_|github_pat_)[a-zA-Z0-9_]{32,}|https?://[^\s/:<>]+:[^\s/@<>]+@',
    'home directory': rb'(?i)(?:/U[s]ers/|/h[o]me/|/V[o]lumes/|/var/fo[l]ders/|[A-Za-z]:[\\/]Users[\\/])[^/\\\s"\x27<>]+[/\\]',
    'device identifier': rb'(?i)(?:serialno|imei|emmc[_ ]?cid|bt_addr)[\] :=\[\t"\x27]+[a-f0-9]{12,}',
}
def checks(path, data):
    if blocked.search(path):
        yield 'private or binary filename'
    if b'\0' in data or len(data) > 1024 * 1024:
        yield 'binary or oversized content'
    for reason, pattern in patterns.items():
        if re.search(pattern, data) or re.search(pattern, path.encode()):
            yield reason

def main():
    files = subprocess.check_output(['git','ls-files','--stage','-z'],cwd=root)
    errors = 0
    count = 0
    player = None
    for row in files.split(b'\0'):
        if not row:
            continue
        info,name = row.split(b'\t',1)
        mode,oid,stage = info.split()
        path = name.decode()
        if mode == b'160000' and path == 'rockbox' and stage == b'0':
            player = oid.decode()
            continue
        if stage != b'0' or mode not in (b'100644', b'100755'):
            print('Unexpected mode or conflict')
            errors += 1
            continue
        data = subprocess.check_output(['git','cat-file','blob',oid],cwd=root)
        count += 1
        for reason in checks(path,data):
            print(ascii(path), reason)
            errors += 1
        if path.endswith('.md'):
            for href in re.findall(r'\]\(([^)\s]+)\)',data.decode()):
                if href.startswith(('https://','http://','mailto:')):
                    continue
                relative, _, fragment = href.partition('#')
                rel = PurePosixPath(path)
                local = rel.parent / unquote(relative) if relative else rel
                target = (root / local).resolve()
                if not target.is_relative_to(root) or not target.exists():
                    print(ascii(path), 'broken or external local link')
                    errors += 1
                elif fragment and target.suffix == '.md':
                    headings = re.findall(r'^#{1,6} +(.+)$', target.read_text(), re.M)
                    anchors = {re.sub(r'[^\w -]', '', h.lower()).replace(' ', '-') for h in headings}
                    if unquote(fragment) not in anchors:
                        print(ascii(path), 'missing section', ascii(fragment))
                        errors += 1
    expected = (b'[submodule "11_rockbox_android/rockbox-y1"]\n'
                b'\tpath = rockbox\n'
                b'\turl = https://github.com/SPYCEMAGIC/rockbox-y1.git\n')
    if subprocess.check_output(['git','show',':.gitmodules'],cwd=root) != expected:
        print('Unexpected player checkout configuration')
        errors += 1
    if not player or player not in (root/'docs/POST_V25.md').read_text():
        print('Review and document the pinned player revision')
        errors += 1
    print(count,'indexed files checked,',errors,'findings')
    return int(errors != 0)

if __name__ == '__main__':
    sys.exit(main())
