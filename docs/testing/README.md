# Hardware-free experiments

Run from the project root with Python 3.11 or newer. Each test is a separate contribution target. All thresholds are examples.

| Issue | Run | Expected behaviour |
|---|---|---|
| #20 FM | `python3 -B tools/test_y2_priorities.py PriorityExamples.test_fm_session PriorityExamples.test_fm` | Tune muted, require wired indirect output and stable reception before listening. A route change, loss of signal or removal enters stopping. A missing idle acknowledgement cannot count as release. |
| #21 Motion | `python3 -B tools/test_y2_priorities.py PriorityExamples.test_motion` | A 300 ms hold, stale identity or skipped frame at 50 ms cadence fails independently of light level. |
| #22 Brightness | `python3 -B tools/test_y2_priorities.py PriorityExamples.test_backlight` | A fall and recovery above the example noise floor fails even when frame timing passes. Negative readings are invalid. |

FM tuples contain an event name, wired status, route and stability flag. The synthetic idle event stands for confirmed mute, restored volume and zero streams. Signal strength alone cannot identify a station or prove clear audio. Keep privileged audio controls and recordings outside this kit.

Display tuples contain milliseconds since first light, a zero-based frame index and normalised optical level. Run the full file to check wraparound, overlapping failures and incomplete traces. An invariant area and calibrated exposure are needed to separate content from backlight output. See [hardware boundaries](../hardware/README.md).

For #44 run `bash tools/y2-check/migration.sh` from the updated player checkout. Interrupted writes must not commit a completed marker. Custom edits must survive retry. See the player migration README for the APK variant.
