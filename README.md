# Rockbox for the Innioasis Y2

**Source development is open. The next firmware is on hold.** This project brings Rockbox to the Innioasis Y2 while keeping the original Stock player accessible.

[Start creating](00_project_docs/CREATOR_GUIDE.md) · [Get support](00_project_docs/Y2_SUPPORT.md) · [Contribute](CONTRIBUTING.md) · [Changes](CHANGELOG.md) · [Security](SECURITY.md)

**Three release blockers** — [FM reception #20](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/20), [SPYCE motion #21](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/21) and [brightness stability #22](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/22). [Post-V2.5 engineering notes and offline examples](00_project_docs/POST_V25.md) cover what has been tried, what remains unresolved and how to help. The [V2.6 roadmap](00_project_docs/Y2_ROADMAP.md) sets the requirements for the next firmware.

> **V2.5 erases internal data.** Back up music, playlists, settings and the hidden `.rockbox` folder to a separate computer. Check that the backup opens before you proceed. Stop if you cannot identify your player, package, installer or recovery route.

On the Innioasis Y2, you can choose Rockbox or the original Stock player at boot. Choose the exact version before using a guide. A filename alone cannot identify the firmware.

> **Avoid the mirrored Beta V2 portable installers.** They are under safety review. A full erase with a five-image update can leave your player unable to boot.

Use a trusted computer for USB connections. The V2.5 boot image requests Android debugging alongside USB storage. Use a charge-only cable or charger when you only need power.

See [support answers and known limitations](00_project_docs/Y2_SUPPORT.md) for installation questions, library scanning, playback and the verified source checkout.

## Open development

[Browse the reviewed Y2 player](11_rockbox_android/rockbox-y1) or [follow the development branch](https://github.com/SPYCEMAGIC/rockbox-y1/tree/development/y2-player). Main pins a reviewed source snapshot. The player fork also hosts historical Y1 code. Use the Y2 branch when contributing.

| Goal | Start here |
|---|---|
| Run synthetic tests on a Mac without hardware | [Creator quick start](00_project_docs/CREATOR_GUIDE.md#reproduce-the-reviewed-source) |
| Build the unsigned Android player | [Isolated build instructions](https://github.com/SPYCEMAGIC/rockbox-y1/blob/development/y2-player/tools/y2-build/README.md) |
| Design a 480 × 360 skin or test a translation | [Themes and creator tasks](00_project_docs/CREATOR_GUIDE.md#themes) |
| Understand planned work or official approval | [Roadmap](00_project_docs/Y2_ROADMAP.md) and [release policy](00_project_docs/RELEASE_POLICY.md) |
| Report an issue | [Public support](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/new/choose) or [private security reporting](SECURITY.md) |

The player build is separate from a complete firmware package. The historical 00_tools scripts, full-ROM instructions and vendor utilities are outside the contributor workflow. Follow the [code of conduct](CODE_OF_CONDUCT.md). SPYCEMAGIC retains release authority.

## V2.5 prerelease · v0.2.5-beta

**For source review**, use the [V2.5 source revision 07](https://github.com/SPYCEMAGIC/Y2-Rockbox/releases/download/v0.2.5-beta/Y2-Rockbox-V2.5-Source-r07.zip) and [release checksums](https://github.com/SPYCEMAGIC/Y2-Rockbox/releases/download/v0.2.5-beta/SHA256SUMS.txt). This replacement removes machine-specific records and includes the populated player, clean unsigned build and component checks. GitHub’s automatic tag snapshots omit the player submodule and may retain historical metadata. Avoid redistributing them or the retired ZIP.

The source ZIP SHA-256 is `8f188575c5f0813d9a4c9439367db3a21752b1164266b15ef7bcb50552e6abee`. See the included README for prerequisites and differences in bundled fonts, themes and plugin layouts. Do not install development outputs. The firmware bytes and prerelease status are unchanged.

This clean install includes the Stock 3.2FM base. It resets internal user data and cache. The September 2026 tests started from restored Stock 3.2FM. Those tests covered the macOS handoff to the Innioasis Y2 Install Tool and the Windows route with Updater CE 2.0.4. Other starting states, newer installers, portable bundles and Linux need separate verification.

The project firmware archive is `rom_y2.zip` (361,644,736 bytes). Its SHA-256 is

```
bbdd139a9a52f90570ef04dec4aeb143a361a1d28a90f7be6d37d44c554bee9a
```

Read the [V2.5 release notes](https://github.com/SPYCEMAGIC/Y2-Rockbox/releases/tag/v0.2.5-beta) and [matching installation guide](https://github.com/SPYCEMAGIC/Y2-Rockbox/blob/v0.2.5-beta/00_project_docs/Y2_ROCKBOX_V2_5_PUBLIC_INSTALL_GUIDE.md). If the updater offers a different version, stop. A portable bundle has its own checksum.

## Older releases

- **Beta V2 · v0.2.0-beta** requires the Stock 3.1.7 lineage and a guarded five-partition update-only installer. The Windows legacy bundle includes only five firmware images and cannot restore an erased player. Never rename an update-only archive to `rom_y2.zip`, feed it to a full installer or combine it with Stock files. The proposed catalogue integration in [PR #45](https://github.com/y1-community/Innioasis-Updater/pull/45) was closed. [PR #48](https://github.com/y1-community/Innioasis-Updater/pull/48) changed catalogue routing.
- **V1 · v0.1.0-beta** also has a file named `rom_y2.zip`. Its firmware and instructions are different. Check the tag even if the updater calls a release stable.

## Recovery and troubleshooting

Before installing, confirm the exact official recovery package and restore procedure for your unit. Use only the official Stock recovery package matched to your unit for recovery. Never mix Y1 and Y2 files, substitute a preloader or use another player's device-specific backup.

If an installation appears stuck, preserve the log. A Windows completion message can be misleading. Avoid interrupting an active write or starting a second one. Ask for help with the release tag, starting firmware, host OS, updater version, package name and last visible status. Remove personal paths, identifiers and private data from any report.

## Historical Beta V2 controls and routes

Start from a fully powered-off Y2. Hold a route button before pressing Power
and keep it held until the normal haptic release cue.

| Input | Destination |
|---|---|
| No Volume button | Saved normal player; Rockbox by default |
| Volume Up | Opposite player; Stock by default |
| Volume Down | Boot Settings |

Boot Settings changes the no-button route. Volume Up automatically remains the
opposite player. Simultaneously holding both Volume buttons is unsupported and
is not a Beta V2 feature.

### Controls and storage

- Centre confirms selections and wakes the display.
- On Now Playing, short Centre toggles play/pause and long Centre opens the
  standard context menu.
- Previous/Next navigate; holding them seeks within a track.
- Short Back returns from the database to Now Playing; long Back from Now
  Playing returns to the database context.
- Play/Pause controls playback; the wheel navigates lists and adjusts volume.

For USB Storage, safely eject every mounted Y2 volume on the computer before
turning USB storage off or unplugging. Rockbox does not automatically resume a
paused track after USB; this is normal.

Use complete 480x360 Rockbox themes. Merge a theme's complete `.rockbox`
subtree into the existing directory; never replace or delete the whole tree.

## Licensing

Original parent-project code and documentation are licensed under
GPL-2.0-or-later; see [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md). The
modified Rockbox submodule retains its upstream licenses. Each new binary distribution requires a matching source package and applicable notices.
