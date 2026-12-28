# Contributing to Rockbox for the Innioasis Y2

SPYCEMAGIC maintains the official Y2 project, controls its GitHub repositories and decides what ships. Contributions are welcome through forks and pull requests. Contributors retain their copyright and submit changes under the applicable project or component licence. Keep notices and credit intact. See [NOTICE.md](NOTICE.md) and [LICENSE](LICENSE). Use a distinct identity for unofficial distributions so users can identify the maintainer.

## Pick a starting point

* For library, playback and audiobook work, target [development/y2-player](https://github.com/SPYCEMAGIC/rockbox-y1/tree/development/y2-player) on the player fork. This is the default branch. The historical y1 branch is preserved for Y1.
* For documentation and support, target this repository's main branch. Main pins reviewed development source. Use [support](docs/Y2_SUPPORT.md) for the historical V2.5 player.
* For bug reports, include the build, starting firmware, host OS, installer version, exact step, expected behaviour and observed result. A redacted report is enough. Avoid repeating a failed write.

## Before your first commit

1. Read the [conduct policy](CODE_OF_CONDUCT.md) and [creator guide](docs/CREATOR_GUIDE.md). Search existing issues. You may start a small documentation or test improvement without waiting for permission.
2. Fork the relevant repository, clone your own fork and make a topic branch. Select the player base explicitly when needed. The parent submodule is a pinned reference. Send player changes to the player repository first.
3. Review your Git identity locally with `git var GIT_AUTHOR_IDENT`. Use the [GitHub email privacy instructions](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address) if you want your personal email kept out of commit history. Never paste the output into an issue.
4. Stage only intended paths. Review `git diff --cached --stat`, `git diff --cached` and `git diff --cached --check`. In the parent, also run `python3 -B tools/check_public.py`. It inspects tracked and staged blobs and checks relative document links. It cannot prove the absence of secrets. Check new files, metadata and screenshots by hand.
5. Push your topic branch to your fork. Open a pull request against SPYCEMAGIC/Y2-Rockbox main or SPYCEMAGIC/rockbox-y1 development/y2-player. Include a test case, results, limitations and any migration or rollback needs. [Review policy](docs/RELEASE_POLICY.md) explains who decides.

## Test locally

Use Python 3.11 or newer on macOS with Apple Clang or Ubuntu 24.04 with Clang and its sanitizer runtime. Follow the [creator guide](docs/CREATOR_GUIDE.md) for dependencies and use a fresh directory.

```sh
git clone --single-branch --branch development/y2-player https://github.com/SPYCEMAGIC/rockbox-y1.git y2-player
cd y2-player
python3 -B tools/y2-check/run.py
python3 -B tools/y2-check/run.py --full
```

The full suite uses synthetic media and temporary databases. No player or vendor files are needed. Include the commit ID, steps, outcome and remaining gaps in a pull request. A successful host check is only one part of release qualification.

## Keep submissions safe

Submit one change per review. Exclude binaries, stock images, personal media, logs, signing keys, device identifiers, backups and extracted vendor components. Use synthetic examples. For themes, include original source, attribution and redistribution terms. Attach any preview made with synthetic metadata to the review only. Keep binary previews out of the parent Git tree. For a security concern, avoid posting private material or exploit details publicly. Use [private vulnerability reporting](SECURITY.md).

Only SPYCEMAGIC approves official builds, signing and publication. Community updater and mirror maintainers independently control their own services. A source commit, successful test or listing does not approve a download.
