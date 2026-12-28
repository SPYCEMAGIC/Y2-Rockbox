# First contribution from a clean checkout

Use Git, Python 3.11 or newer and Node 22 on Linux or macOS. These project checks use only standard libraries. No SDK, secrets, player or USB connection is required.

```sh
git clone https://github.com/SPYCEMAGIC/Y2-Rockbox.git
cd Y2-Rockbox
git switch -c test/first-contribution
python3 -B tools/check_public.py
python3 -B tools/check_licences.py
python3 -B tools/test_policy.py
python3 -B tools/test_y2_priorities.py
node tools/test_board.js
```

Try adding a dropped-frame case to the [synthetic exercises](../testing/README.md). Hold luminance constant. First expect no fault and observe the failed assertion. Then expect only motion and rerun. Stage only the intended file with `git add tools/test_y2_priorities.py`. Inspect `git diff --cached` and rerun the checks. The privacy guard reads the Git index. Keep test inputs artificial.

For project docs, checks or the board, submit a branch from your fork to Y2-Rockbox main. For player changes initialise the pinned checkout with `git submodule update --init rockbox`, inspect its revision with `git -C rockbox rev-parse HEAD`, then branch in that repository. Target rockbox-y1 branch `development/y2-player`. Use JDK 17 for the viewer and migration tests. The database host harness supports macOS with Apple Clang and Ubuntu 24.04 with Clang. See the [creator guide](../CREATOR_GUIDE.md) and [unsigned build comparison](../build-verification.md) for separate SDK requirements.

Describe one failure, your expected result, changed files, tested versions, limitations and how to revert. Preserve credits. Follow [contribution guidance](../../CONTRIBUTING.md) and [private reporting](../../SECURITY.md). The reviewer should reproduce the failure and fix from a fresh clone and rehearse a revert on a disposable branch. Record the commit, host family, commands and outcome without raw logs. A maintainer self-test cannot close independent review.
