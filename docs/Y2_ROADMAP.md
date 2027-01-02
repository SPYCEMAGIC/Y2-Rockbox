# Y2 development roadmap

2 January 2027 · Source development is open. The next firmware is on hold. Historical beta instructions apply only to the exact package they describe.

**Goal** — An offline player that preserves libraries and listening position, starts predictably, keeps Stock available and can be recovered without relying on a working Android installation.

[Engineering board](https://spycemagic.github.io/Y2-Rockbox/) · [V2.6 milestone](https://github.com/SPYCEMAGIC/Y2-Rockbox/milestone/1)

The board reads live issues from the milestone. If GitHub is unavailable it labels the dated fallback snapshot. Use the milestone for the authoritative list. No target date is implied.

## Player 156 contribution review

[Review the source changes](https://github.com/SPYCEMAGIC/rockbox-y1/pull/2) · [Exact source](https://github.com/SPYCEMAGIC/rockbox-y1/tree/6fc2513f13133b434cb3a9811c9c3bd7ce8f973d) · [Run the host checks](https://github.com/SPYCEMAGIC/rockbox-y1/blob/6fc2513f13133b434cb3a9811c9c3bd7ce8f973d/tools/y2-check/migration/README.md)

Player 156 identifies a development app. The project checkout still pins an earlier reference. Use the exact source link above to review these changes. No firmware or updater package accompanies this work.

| Topic | Implemented and checked on the host | Evidence still needed |
|---|---|---|
| [LCD settings #52](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/52) | The empty menu now exposes brightness and device-wide Android timeout. Tests cover cancellation, rejected writes and readback. Thanks to adamj02090830 for the report and proposed controls. | Confirm wheel navigation, persistence and sleep behaviour on Y2. Track boot brightness separately in #22. |
| [Library #25](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/25) | Preserve nested and unavailable paths, reject partial saves and recover pending settings. Synthetic scans cover 11,000 tracks and injected storage failures. | Exercise Android cold restarts with and without removable storage. Check a large exFAT library after interruption. |
| [Upgrades #26](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/26) and [migration review #44](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/44) | Stage replacements before recording completion. Check folder and pitch viewers for corruption. Host tests cover abrupt exits, retry and retained edits. | Verify downgrade, storage loss, backup restoration and launch cost on slow media. Confirm both viewers launch and return to playback. |

Contributors can add a failing fixture or a minimal source patch. Include the source revision, test command, expected outcome and actual result. Use synthetic paths and omit personal files, identifiers and raw logs.

## Three primary blockers for V2.6

Work in parallel on [FM reception #20](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/20), [SPYCE motion #21](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/21) and [brightness stability #22](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/22). [Engineering notes and contribution examples](POST_V25.md) cover all three. Each needs evidence on the same candidate. The sequence below describes qualification dependencies.

## Decision and current evidence

Target **V2.6** for the next integrated firmware. Keep V2.5 as the historical beta. Reserve `v0.2.6` until all steps pass on one identified build and SPYCEMAGIC approves distribution. Player and receiver numbers identify individual Android apps. A passing app build alone cannot qualify the firmware.

Two clean builds of [player 152](https://github.com/SPYCEMAGIC/rockbox-y1/tree/10443aa30c1c86208e2a3def7911718223705166) in one pinned environment produced the same unsigned APK SHA-256, `56d49b745ced39846780122c0251482e089cae7c5c63518ecfe74bf8fc6c9784`. The [archive metadata guidance](https://reproducible-builds.org/docs/archives/) explains why order and timestamps matter. A [fresh SDK reconstruction](build-verification.md) on the same host reproduced all payloads except the recorded Ubuntu GCC package revision. Freeze the host packages and verify on a second machine.

## Qualification sequence

| Stage | Work and evidence required to proceed |
|---|---|
| 1 · Rebuild independently | Recreate the toolchain from documented inputs, verify licences and digests, rebuild the pinned player and compare APK and nested resources. Investigate every difference before signing. |
| 2 · Integrate privately | Combine the reviewed player, compatible receiver and boot components. Exercise the three paths below independently. Record component versions, supported hardware and recovery dependencies. Remove diagnostic-only behaviour before nominating a candidate. |
| 3 · Prove recovery before installation | Match hardware and original partitions, verify a separate backup including hidden settings, check app signatures and rehearse recovery without Android. Require a proven restore path for every affected partition and explicit authorisation before any write. |
| 4 · Test one complete candidate | Repeat all three blocker checks on the same image. Verify clean setup and upgrade, no card, large libraries, interrupted writes, low space, card removal, USB return, bookmarks and resume after reboot. Exercise chapters, speed, wheel, Bluetooth, clock, sleep, wake and custom themes. Recheck affected tests after any change. |
| 5 · Qualify delivery | Verify package identity, sizes, checksums, source, rights, rollback and data-loss warnings. Test each advertised installer separately. Check updater selection and mirrors for unintended prerelease exposure. Keep candidates out of public feeds. Release only after owner approval under the [release policy](RELEASE_POLICY.md). |

Use [NIST secure development guidance](https://www.nist.gov/publications/secure-software-development-framework-ssdf-version-11-recommendations-mitigating-risk) to review provenance and protect release inputs. Keep signing keys, raw traces and device backups private.

## What closes the three blockers

* **[#20 FM reception](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/20)** — Compare actual programme audio on multiple known stations with a fixed antenna position, on battery and USB. Verify sustained reception, retuning, headphone removal, interruption, mute, power-down and route restoration without a computer. A signal reading or an active mixer cannot prove speech or music is audible. Track Stock launch permission separately under #17.
* **[#21 SPYCE motion](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/21)** — Identify the panel and trace which image actually reaches it from first light through loader, kernel and Android. Compare fixed-camera footage with original frame timing. Require immediate rotation, no frozen opening, stale icons or black gap, and a brief title on the Rockbox route. [Android boot timing](https://source.android.com/docs/core/perf/boot-times) and [app launch timing](https://developer.android.com/topic/performance/vitals/launch-time) cover different stages.
* **[#22 Brightness](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/22)** — Correlate backlight control with locked-exposure measurements of a constant reference area. Check for unintended steps or flicker through menu reveal at different saved brightness settings. Record measurement uncertainty. A constant requested level alone is insufficient.

Repeat cold starts for Rockbox, Stock and Boot Settings, with and without USB where supported. Verify saved button mappings, time to usable controls and safe fallback. Record failures as well as successful runs. See the [creator guide](CREATOR_GUIDE.md) for ways to help without installing firmware.

## Engineering work by release requirement

| Requirement | Tracked work |
|---|---|
| Build and recovery | [Integrated candidate #23](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/23), [Recovery without Android #24](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/24), [Second-host rebuild #31](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/31) |
| Data integrity | [Interrupted writes #25](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/25), [Resource migration #26](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/26), [USB and removable media #30](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/30) |
| Startup and playback | [Boot matrix #27](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/27), [Audiobooks #28](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/28), [Power and wake #34](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/34) |
| Interface | [Themes #29](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/29), [Accessibility and controls #35](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/35) |
| Distribution | [Stable updater selection #32](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/32), [Source, licensing and privacy #33](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/33) |

The historical beta feedback tracker, updater artwork and community invitation remain outside the firmware milestone. Track them separately below.

## Where to help

See [contribution instructions](../CONTRIBUTING.md) and [support answers](Y2_SUPPORT.md). The player branch covers database recovery, library selection, pitch controls and audiobook playback. Host tests cover synthetic media and injected storage errors. Device results for that exact revision remain outstanding.

| Reports | Next evidence |
|---|---|
| [#7](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/7) | Pairing, controls, disconnect and reconnect after a cold start |
| [#9](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/9), [#11](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/11) | Separate a stalled install from package discovery and file browsing by installer version |
| [#10](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/10), [#12](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/12), [#13](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/13) | Folder selector, large-library restart, missing card, root selection and wake while scanning |
| [#14](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/14) | Confirm pitch viewer packaging, fresh extraction, launch and exit |
| [#15](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/15), [#16](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/16) | Document artwork rights and review contributions through the official repositories |
| [#17](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/17) | Check permission handling, programme reception and safe shutdown across supported Stock variants |

Firmware candidates stay private through qualification. The project will use the normal stable channel only after the exact release is approved.
