# Contributing to Rockbox for the Innioasis Y2

SPYCEMAGIC maintains the official Y2 project, controls its GitHub repositories and decides what ships. Contributions are welcome through forks and pull requests. Contributors retain their copyright and submit changes under the applicable project or component licence. Keep notices and credit intact. See [NOTICE.md](NOTICE.md) and [LICENSE](LICENSE). Use a distinct identity for unofficial distributions so users can identify the maintainer.

## Pick a starting point

* For library, playback and audiobook work, target [development/y2-player](https://github.com/SPYCEMAGIC/rockbox-y1/tree/development/y2-player) on the player fork. The default Y1 branch serves a different purpose.
* For documentation and support, target this repository's main branch. Use [the V2.5 tag](https://github.com/SPYCEMAGIC/Y2-Rockbox/tree/v0.2.5-beta) to inspect that release. The submodule on main describes an earlier baseline.
* For bug reports, include the build, starting firmware, host OS, installer version, exact step, expected behaviour and observed result. A redacted report is enough. Avoid repeating a failed write.

## Test locally

On a Mac with Apple Clang and Python 3.11 or newer, use a fresh directory.

```sh
git clone --single-branch --branch development/y2-player https://github.com/SPYCEMAGIC/rockbox-y1.git y2-player
cd y2-player
python3 -B tools/y2-check/run.py
python3 -B tools/y2-check/run.py --full
```

The full suite uses synthetic media and temporary databases. No player or vendor files are needed. Include the commit ID, steps, outcome and remaining gaps in a pull request. A successful host check is only one part of release qualification.

## Keep submissions safe

Submit one change per review. Exclude binaries, stock images, personal media, logs, signing keys, device identifiers, backups and extracted vendor components. Use synthetic examples. For themes, include original source, attribution, redistribution terms and screenshots made with sample metadata. For a security concern, avoid posting private material or exploit details publicly. Use GitHub private vulnerability reporting when available.

Only SPYCEMAGIC approves official builds, signing and publication. Community updater and mirror maintainers independently control their own services. A source commit, successful test or listing does not approve a download.
