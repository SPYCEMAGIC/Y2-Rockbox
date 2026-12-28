# Rockbox for the Innioasis Y2

Rockbox runs on the Y2’s Android firmware alongside the original Stock player. The project maintains the 480 × 360 interface, physical controls, music library and dual-boot integration.

[Engineering board](https://spycemagic.github.io/Y2-Rockbox/) · [V2.6 milestone](https://github.com/SPYCEMAGIC/Y2-Rockbox/milestone/1) · [Player source](rockbox) · [Developer guide](docs/CREATOR_GUIDE.md) · [Support](docs/Y2_SUPPORT.md) · [Roadmap](docs/Y2_ROADMAP.md) · [Changes](CHANGELOG.md)

> **V2.6 is in development. Firmware distribution is on hold.** The historical [V2.5 beta](docs/releases.md) erases internal data. Avoid mirrored Beta V2 portable installers. They can leave an erased player unable to boot.

[Open source readiness](docs/open-source-roadmap.md) · [First contribution](docs/development/README.md) · [Governance](GOVERNANCE.md) · [Rights register](THIRD_PARTY_NOTICES.md)

## Source tree

| Directory | Contents |
| --- | --- |
| [rockbox/](rockbox) | Reviewed player source, pinned to one commit. Start in `apps/` for playback and UI, `android/` for the host app, `firmware/` for platform code and `wps/` for skins. |
| [docs/](docs/README.md) | Build instructions, support, qualification criteria and version-specific guidance. |
| [tools/](tools/README.md) | Project checks and synthetic tests. Historical build utilities are isolated under `tools/legacy/`. |

## Get started

With Git and Python 3.11 or newer, run the project checks without connecting a player.

```sh
git clone --recurse-submodules https://github.com/SPYCEMAGIC/Y2-Rockbox.git
cd Y2-Rockbox
python3 -B tools/check_public.py
python3 -B tools/test_y2_priorities.py
```

For a smaller checkout, follow the [shallow clone instructions](docs/CREATOR_GUIDE.md#reproduce-the-reviewed-source). The [Y2 development branch](https://github.com/SPYCEMAGIC/rockbox-y1/tree/development/y2-player) accepts player changes. Its [Android build guide](https://github.com/SPYCEMAGIC/rockbox-y1/blob/development/y2-player/tools/y2-build/README.md) produces an unsigned app for inspection. Keep development outputs off your player.

## Current work

The [engineering notes](docs/POST_V25.md) explain the evidence behind the three release blockers.

* [FM reception #20](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/20) — reliable programme audio and safe shutdown.
* [SPYCE animation #21](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/21) — motion from first light through the player handoff.
* [Backlight #22](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/22) — consistent brightness through startup.

## Recovery and troubleshooting

Read the [firmware reference](docs/releases.md) for release checksums, USB precautions and recovery. Back up music, playlists, settings and the hidden `.rockbox` folder. Verify the backup and exact Stock recovery package before any installation. V2.5 requests USB debugging, so use a trusted computer or a charge-only cable.

[Report a problem](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/new/choose) with the release tag, installer version and last visible step. Keep personal data and device identifiers private. Use [private reporting](SECURITY.md) for security concerns.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) and the [code of conduct](CODE_OF_CONDUCT.md). SPYCEMAGIC maintains the official repositories and controls [release approval](docs/RELEASE_POLICY.md).

## Licensing

Original parent-project code and documentation are licensed under
GPL-2.0-or-later; see [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md). The
modified Rockbox submodule retains its upstream licenses. Each new binary distribution requires a matching source package and applicable notices.
