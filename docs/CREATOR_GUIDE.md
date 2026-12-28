# Creator guide

Start here for the Innioasis Y2. The Y2 runs an Android-hosted Rockbox player with physical controls and a 480 × 360 display. Each part of the project has a different build and test boundary. Choose the smallest part that reproduces your problem.

| I want to… | Where to start | Useful first contribution |
|---|---|---|
| Help with the three release blockers | [FM, first-light animation and brightness](POST_V25.md) | Extend one synthetic case and explain the remaining measurement gap |
| Fix a library scan | [Database worker](https://github.com/SPYCEMAGIC/rockbox-y1/blob/development/y2-player/apps/tagcache.c) | A synthetic layout with a missing root, deep path or changed media |
| Improve audiobook controls | [Player map](https://github.com/SPYCEMAGIC/rockbox-y1/blob/development/y2-player/docs/Y2-DEVELOPMENT.md) | A generated chapter fixture with expected seek positions and cancel behaviour |
| Design a theme | [Theme guide](#themes) | A clean-room 480 × 360 example with original assets and licences |
| Improve accessibility or translation | [Language definitions](https://github.com/SPYCEMAGIC/rockbox-y1/blob/development/y2-player/apps/lang/english.lang) | Long labels, focus order or contrast examples using synthetic content |
| Help with an updater issue | [Support](Y2_SUPPORT.md) | Identify the package format, exact installer version and step before a failure. Avoid repeating a write. |
| Improve documentation | [Contribution guide](../CONTRIBUTING.md) | Follow one example in a fresh directory and report the first missing dependency |

## Reproduce the reviewed source

The parent repository contains project guidance, issue templates, historical tooling and a **pinned player submodule**. Its main branch tracks a reviewed development snapshot. A release tag identifies a different snapshot. The player fork now opens on development/y2-player. Use the pinned submodule for reproducible builds.

```sh
git clone --depth 1 --branch main https://github.com/SPYCEMAGIC/Y2-Rockbox.git
cd Y2-Rockbox
git submodule update --init --depth 1 -- rockbox
git submodule status
cd rockbox
git rev-parse HEAD
python3 -B tools/y2-check/run.py
```

Use Python 3.11 or later and either macOS with Apple Clang or Ubuntu 24.04 with Clang. The Ubuntu rehearsal used `clang`, `libclang-rt-dev`, `libc6-dev`, `libstdc++-13-dev`, `python3`, `make`, `openjdk-17-jdk-headless` and `unzip`. The submodule checkout is normally detached. A leading space in submodule status means its revision matches. A plus means it differs and a minus means it has not been initialised. For changes, use a fork of the player and a branch based on development/y2-player as described in [CONTRIBUTING](../CONTRIBUTING.md).

| Check | Command from player root | What it covers |
|---|---|---|
| Smoke | `python3 -B tools/y2-check/run.py` | Profile, roots, short scans, CUE, QuickTime chapter cases and playback callbacks |
| Extended | `python3 -B tools/y2-check/run.py --full` | Two 11,000-track layouts, reopens and injected storage failures |
| Java | `bash tools/y2-check/viewers.sh` with JDK 17 on PATH | First install, corrupt files, upgrades and missing viewers |
| Migration | `bash tools/y2-check/migration.sh` with JDK 17 | Synthetic interrupted updates, retry, retained edits, corrupt resources and marker checks |
| Credits | `python3 -B tools/y2-check/test_notices.py` | Reject missing packaged notices, font terms and theme attribution |
| Android | [Unsigned build guide](https://github.com/SPYCEMAGIC/rockbox-y1/blob/development/y2-player/tools/y2-build/README.md) | Local toolchain, network isolation during compilation and APK contents |

The host harness uses temporary fixtures. Real power loss, Android permissions, USB ownership, hardware volume, Bluetooth reconnect, optical brightness, display continuity and FM intelligibility require separate device evidence. Do not flash a device to contribute.

## Themes

Rockbox and Stock use different formats. Rockbox reads a theme configuration (.cfg) with a playback skin (.wps), optional status and FM skins (.sbs and .fms), bitmaps and fonts. Stock theme JSON cannot substitute for a Rockbox skin. Start from the [skin directory](https://github.com/SPYCEMAGIC/rockbox-y1/tree/development/y2-player/wps). Preserve the original theme and work under a new name.

1. List all files relative to the .rockbox directory, preserving case. Include font sources or documented lawful dependencies.
2. Show library focus, playing, paused, long titles, missing cover art, time over one hour and a low battery indicator. Check clipping and legibility on the target display.
3. Include the original asset source, creator credit, modifications and redistribution terms. Use synthetic names and original sample artwork. Do not package your personal .rockbox folder, configuration, tracks or database.
4. Explain how to revert to a standard theme. Adding a skin must preserve unrelated files.

## What stays outside the repository

Private keys, device captures, internal logs and handoffs, test-unit identifiers, proprietary stock applications, recovery images and personal correspondence are not development dependencies. The public build produces an unsigned player only. The complete production ROM additionally requires authorised vendor inputs, integration, recovery evidence and release approval. The initial Docker bootstrap uses legacy SDK packages whose continued availability is not guaranteed.

## Choosing the right guide

[Support](Y2_SUPPORT.md) covers existing firmware. [Roadmap](Y2_ROADMAP.md) tracks future work. [Release policy](RELEASE_POLICY.md) explains what must pass before publication. Files with historical build numbers, the [archived scripts](../tools/legacy/README.md) and vendor conversion utilities describe earlier environments. Some can write devices or expect old proprietary inputs. Do not run them for current development. Run `python3 -B tools/test_y2_priorities.py` and, after staging intended files, `python3 -B tools/check_public.py` from the project root.
