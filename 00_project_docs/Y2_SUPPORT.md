# Innioasis Y2 support

Updated 28 December 2026. **V2.5 is a prerelease. Its clean installation erases internal data.** The next firmware release is on hold. Development checks below cover source or isolated tests. They do not change the firmware on your player.

## Installation and recovery

### Can I use the manufacturer installer or Updater CE to install Beta V2?

We cannot recommend either generic route for the older five-image Beta V2 package. That package requires a guarded update-only writer for the matching starting firmware. If the installer shows loose files, lacks a Browse button or cannot find a ROM, stop. Do not rename the ZIP, assemble a package from other releases, use a portable mirror to get around the check or select an erase mode. We have no verified manual workaround for the missing file picker in CE 2.0.4. See [#7](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/7), [#9](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/9) and [#11](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/11).

### What if the installer stops at 90% or the player stays on the splash screen?

A progress percentage alone cannot establish whether the write finished. Avoid disconnecting during a write or starting another writer. Preserve the final status. Report the exact starting firmware, player variant, package name, host OS and installer version. Remove serial numbers, account names and personal paths. A successful report on another unit cannot determine the correct recovery image for yours.

### Why is V2.5 visible with nightly builds disabled?

The [Neo catalogue](https://github.com/y1-community/updater-ce-neo/blob/86e42f2f9d4585111505a53d69514b21d8702f8e/src/catalog.py#L2383-L2419) can show Y2 Rockbox prereleases during normal browsing. Check the project tag and installation type before downloading. V2.5 uses a full ROM named `rom_y2.zip` and includes Stock 3.2FM. That filename also occurs in older releases. See the [version guide](../README.md) and [naming history](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/6).

## Music, audiobooks and controls

| Report | What to do on existing firmware |
|---|---|
| [SD tracks missing](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/10) or [zero files without a card](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/13) | Try Files to browse existing music directly. Some users report success with a top-level Music folder. Keep original files and backups. A missing first search path can prevent later locations from being scanned. The folder selector is also absent from the V2.5 app. |
| [Large library crashes](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/12) | Avoid repeatedly rebuilding a working library. Report approximate track count, maximum folder depth, filesystem and whether the failure occurred while scanning, committing or reopening. Public host tests now cover 11,000 tracks. Device verification is pending. |
| [Pitch screen](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/14) | The V2.5 package lacks the pitch viewer. A private build restores it. For books, files ordered by chapter are a practical way to navigate with Previous and Next. Dedicated speed and chapter controls remain in development. |
| [FM Radio](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/17) | If Android refuses the launch, use the Stock radio on supported variants. Please do not change system permissions. [Reception and shutdown](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/20) are separate open problems. Private trials varied from clear reception to static. |
| Startup | [Initial still frames](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/21) and [dimming](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/22) are under investigation. Note the destination and whether the change preceded rotation. See [engineering notes](POST_V25.md). |
| [Bluetooth](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/7) | Report pairing, audio, play/pause, track controls and reconnect separately. Include which player handled pairing. Omit Bluetooth names and addresses. |
| [Clock](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/2) and wake | Distinguish sleep from a cold boot and note whether the clock changes after switching players. Record whether audio was playing or a scan was running. |
| [Both volume buttons](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/3) | This boot route is unsupported. Do not rely on it for recovery. |

The [original Bluetooth test](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/1), [additional unit reports](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/4) and [V1 tracker](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/5) describe earlier builds. Please identify the release on any new report.

## Creator contributions

Thank you for the [updater artwork suggestion](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/15) and [community invitation](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/16). The updater supports a separate `updater.png`. Artwork contributions should include attribution, permission to redistribute and light and dark previews. We welcome focused patches and small reproducible examples on GitHub. Include the base commit, affected build, license and offline test steps. Keep private device backups, paid books, vendor images and personal logs out of reports.

### How can I inspect the exact V2.5 player source?

For the historical player alone, use the public source revision below. For new contributions follow the [current guide](CREATOR_GUIDE.md).

```sh
git clone --depth 1 --branch source/y2-v2.5-573485e https://github.com/SPYCEMAGIC/rockbox-y1.git y2-v25-player
git -C y2-v25-player rev-parse HEAD
```

The expected revision is `573485e9903ee01d0039558c355bb259cb509e1e`. The player checkout does not include vendor firmware or a complete installation package. Verify [licensing](../README.md#licensing) before sharing changes.
