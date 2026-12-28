# Project checks

Run the Python checks from the repository root with Python 3.11 or newer.

* `python3 -B tools/check_public.py` reviews the Git index for unexpected content, sensitive file types and broken documentation links.
* `python3 -B tools/check_licences.py` checks the historical register and the player inventory. The optional `--distribution` review must fail while rights remain unresolved.
* `python3 -B tools/test_policy.py` exercises privacy and licence failures.
* `python3 -B tools/test_y2_priorities.py` exercises synthetic FM, animation and brightness scenarios. These examples cannot establish physical performance.

For the player test suite, follow the [creator guide](../docs/CREATOR_GUIDE.md). Keep the [legacy tools](legacy/README.md) separate from development builds.

## Engineering board

Run `node tools/test_board.js` with Node.js 20 or newer. The static board uses public GitHub Issues for milestone 1. It has no write access. Move a card by updating its issue labels, or close the issue when verified. The dated snapshot exists for API outages only.

The maintained files live in `board/`. Publish only that reviewed directory at the root of the separate gh-pages branch. Verify the served files and milestone membership after deployment. Never copy the repository root or local engineering records into the site.
