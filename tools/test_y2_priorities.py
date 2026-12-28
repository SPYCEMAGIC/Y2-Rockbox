# SPDX-License-Identifier: GPL-2.0-or-later
"""Synthetic examples for #20–22. No device I/O or certification thresholds."""
import math
import unittest


def reception(centres, neighbours, programme, safe_stop):
    """Separate relative signal, listening evidence and shutdown evidence."""
    if not safe_stop:
        return "cleanup failed"
    if not centres or not neighbours or not all(
            math.isfinite(x) for x in [*centres, *neighbours]):
        return "missing measurements"
    if min(centres) <= max(neighbours):
        return "check neighbours"
    return "programme reported" if programme is True else "programme unconfirmed"


def display(samples, period, tolerance, noise, cycle):
    """Samples are (elapsed ms from first light, frame index, optical level).

    Each row is a visible frame change. The last row ends the preceding interval.
    Brightness uses an invariant surface after content normalization.
    """
    if (len(samples) < 2 or samples[0][0] != 0 or cycle < 2
            or period <= 0 or tolerance < 0 or noise < 0
            or not all(math.isfinite(v) for v in (period, tolerance, noise))):
        raise ValueError("incomplete timing reference")
    faults = set()
    for t, frame, light in samples:
        if not math.isfinite(t) or not math.isfinite(light) or light < 0 or type(frame) is not int or not 0 <= frame < cycle:
            raise ValueError("invalid frame sample")
    for (a, i, _), (b, j, _) in zip(samples, samples[1:]):
        if b <= a:
            raise ValueError("unordered samples")
        if abs((b - a) - period) > tolerance or j != (i + 1) % cycle:
            faults.add("motion")
    levels = [row[2] for row in samples]
    if max(levels) - min(levels) > noise:
        faults.add("brightness")
    return faults


def fm_session(events):
    """Synthetic state transitions. Each step carries independent observations."""
    phase = "idle"
    for event, wired, route, stable in events:
        if event == "stop" and phase in {"muted", "playing", "stopping"}:
            phase = "stopping"
        elif event == "idle" and phase == "stopping" and route == "automatic":
            phase = "released"
        elif phase in {"stopping", "released"}:
            raise ValueError("invalid shutdown sequence")
        elif not wired or route != "indirect":
            phase = "stopping"
        elif event == "tune" and phase == "idle":
            phase = "muted"
        elif event == "listen" and phase == "muted" and stable:
            phase = "playing"
        elif event == "sample" and phase == "playing":
            if not stable:
                phase = "stopping"
        else:
            raise ValueError("unsafe transition")
    return phase


class PriorityExamples(unittest.TestCase):
    def test_fm_session(self):
        tune = ("tune", True, "indirect", False)
        listen = ("listen", True, "indirect", True)
        stopped = ("idle", False, "automatic", False)
        for fault in [("sample", False, "indirect", True),
                      ("sample", True, "speaker", True),
                      ("sample", True, "indirect", False),
                      ("stop", True, "indirect", True)]:
            interrupted = [tune, listen, fault]
            self.assertEqual(fm_session(interrupted), "stopping")
            self.assertEqual(fm_session(interrupted+[stopped]), "released")
            with self.assertRaises(ValueError):
                fm_session(interrupted+[listen])
        with self.assertRaises(ValueError):
            fm_session([tune, ("listen", True, "indirect", False)])

    def test_motion(self):
        for t, i in [(300, 1), (50, 2), (50, 0)]:
            self.assertEqual(display([(0,0,100),(t,i,100)],50,3,2,3), {"motion"})

    def test_backlight(self):
        self.assertEqual(display([(0,0,100),(50,1,93),(100,2,100)],50,3,2,3),
                         {"brightness"})
        with self.assertRaises(ValueError):
            display([(0,0,100),(50,1,-1)],50,3,2,3)

    def test_fm(self):
        self.assertEqual(reception([-90], [-95], False, True), "programme unconfirmed")
        self.assertEqual(reception([-90], [-89], True, True), "check neighbours")
        self.assertEqual(reception([-90], [-95], True, False), "cleanup failed")
        self.assertEqual(reception([], [-95], True, True), "missing measurements")
        self.assertEqual(reception([-90], [-95], True, True), "programme reported")

    def test_first_light(self):
        def check(rows):
            return display(rows, period=50, tolerance=3, noise=2, cycle=3)
        self.assertEqual(check([(0, 2, 100), (50, 0, 99), (100, 1, 100)]), set())
        self.assertEqual(check([(0, 0, 100), (2000, 1, 100)]), {"motion"})
        self.assertEqual(check([(0, 0, 100), (50, 0, 100)]), {"motion"})
        self.assertEqual(check([(0, 0, 100), (50, 1, 85)]), {"brightness"})
        self.assertEqual(check([(0, 0, 100), (500, 2, 80)]), {"motion", "brightness"})
        for rows in ([], [(10, 0, 100), (60, 1, 100)],
                     [(0, 0, 100), (0, 1, 99)], [(0, 0, 100), (50, 1, math.nan)]):
            with self.assertRaises(ValueError):
                check(rows)


if __name__ == "__main__":
    unittest.main()
