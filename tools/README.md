# Project checks

Run both commands from the repository root with Python 3.11 or newer.

* `python3 -B tools/check_public.py` reviews the Git index for unexpected content, sensitive file types and broken documentation links.
* `python3 -B tools/test_y2_priorities.py` exercises synthetic FM, animation and brightness scenarios. These examples cannot establish physical performance.

For the player test suite, follow the [creator guide](../docs/CREATOR_GUIDE.md). Keep the [legacy tools](legacy/README.md) separate from development builds.
