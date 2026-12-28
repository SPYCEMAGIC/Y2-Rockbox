# Firmware reference

> **Historical firmware only.** V2.5 erases internal data. Avoid the mirrored Beta V2 portable installers. Check [current support guidance](Y2_SUPPORT.md) before deciding what to do.

## Choosing a version

All three official historical releases are prereleases. There is currently no stable release. A request for GitHub’s latest stable release can therefore return no result. Never fall back to the oldest beta or select by filename. Third-party catalogues may still show older release information. Use the exact project tag and corresponding checksums.

Source downloads from mirrors can differ from the official archive. Use the V2.5 revision below for historical review. Use the corrected Beta V2 source below. The earliest beta remains under review. Please avoid redistributing old copies or sharing raw diagnostic records.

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

For the original V1 beta only, the ROM checksum appeared in the release notes separately from the checksum file. Its SHA-256 is `40636d86943f6f0a1461b6d8c9285a1a50252253447b3dc7d11743533a88e4de`. This identifies the old archive and conveys no installation recommendation.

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

## Beta V2 historical source

Use [revision 04](https://github.com/SPYCEMAGIC/Y2-Rockbox/releases/download/v0.2.0-beta/Y2-Rockbox-Beta-v0.2.0-Source-r04.zip) and [its checksums](https://github.com/SPYCEMAGIC/Y2-Rockbox/releases/download/v0.2.0-beta/SHA256SUMS.txt). SHA-256 is `22ff6280ca7031982934cfe8a64b6b5c10cd7b1b2ac02e9aef877c36e9641168`. This replaces the previous manual source ZIP. The manifest, DEX, native code, helper and plugin comparisons passed. Fonts, skins and generated metadata differ. Read the archive instructions before comparing. This establishes neither full firmware reproducibility nor redistribution clearance. Historical firmware bytes are unchanged.
