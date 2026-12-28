# SPDX-License-Identifier: GPL-2.0-or-later
"""Only artificial strings. Do not add examples from real incident reports."""
import json
import unittest
from check_public import checks, root
from check_licences import check, check_player


class Policy(unittest.TestCase):
    def test_privacy(self):
        for path in ['test.img', 'signing/a', 'captures/a', 'backup.jks', 'a.zip', 'device.mobileprovision', 'private.p8', 'imei='+'2'*15]:
            self.assertTrue(list(checks(path, b'')))
        for data in [b'/U'+b'sers/example/source', b'/ho'+b'me/example/log',
                     b'/Vo'+b'lumes/unit/share', b'/var/fol'+b'ders/abc/temp', b'imei='+b'1'*15,
                     b'github_' + b'pat_' + b'A'*40, bytes(1)]:
            self.assertTrue(list(checks('readme.md',data)))
        self.assertFalse(list(checks('guide.md', b'Use synthetic media')))

    def test_credits(self):
        report = json.loads((root/'docs/development/player-155.cdx.json').read_text())
        check_player(report)
        asset = next(c for c in report['components'] if c['name'].endswith('Y2-ASSETS.txt'))
        asset['name'] = 'unrelated.txt'
        with self.assertRaises(ValueError):
            check_player(report)

    def test_hold(self):
        rows = json.loads((root/'docs/historical-assets.json').read_text())
        check(rows)
        with self.assertRaises(ValueError):
            check(rows, distribution=True)
        for bad in [rows[:-1], rows+[rows[0]], [dict(rows[0],status='approved')]+rows[1:],
                    [dict(rows[0],sha256='')]+rows[1:]]:
            with self.assertRaises(ValueError):
                check(bad)


if __name__ == '__main__':
    unittest.main()
