# Y2 development roadmap

28 December 2026 · Source development is open. The next firmware is on hold. Historical beta instructions apply only to the exact package they describe.

**Goal** — An offline player that preserves libraries and listening position, starts predictably, keeps Stock available and can be recovered without relying on a working Android installation.

## Three primary blockers for V2.6

Work in parallel on [FM reception #20](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/20), [SPYCE motion #21](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/21) and [brightness stability #22](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/22). [Engineering notes and contribution examples](POST_V25.md) cover all three. Each needs evidence on the same candidate. The sequence below describes qualification dependencies.

## Qualification sequence

| Order | Work | Evidence required before moving on |
|---|---|---|
| 1 | Establish one reproducible player revision | Pin source, resource licences, toolchain and input digests. Build twice from clean environments and account for every differing byte. Keep signing separate. |
| 2 | Protect libraries and listening position | Verify a clean scan without a card, a large library, interrupted writes, low space, card removal and USB handoff on the player. Reopen and check metadata, bookmarks and resume. |
| 3 | Verify playback and controls | Exercise pitch, chapter navigation, file fallback, wheel, Bluetooth, clock, sleep, wake, USB return and custom themes. Test clean installs and existing preferences. |
| 4 | Validate boot and radio independently | Check both players, Boot Settings, route persistence and recovery. Require optical evidence for motion and brightness. Verify audible FM, antenna loss, mute and route restoration before enabling it. |
| 5 | Qualify distribution | Use one identified payload. Verify recovery, installation scope, data-loss warning, package size, hashes, source, licences and installer behaviour separately on each supported platform. Inspect the actual updater listing and mirrors. Require explicit release approval. |

## Where to help

See [contribution instructions](../CONTRIBUTING.md) and [support answers](Y2_SUPPORT.md). The first source branch covers database recovery, library selection, pitch controls and audiobook playback. Host tests cover synthetic media and injected storage errors. Device results for that exact revision remain outstanding.

| Reports | Next evidence |
|---|---|
| [#7](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/7) | Pairing, controls, disconnect and reconnect after a cold start |
| [#9](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/9), [#11](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/11) | Separate a stalled install from package discovery and file browsing by installer version |
| [#10](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/10), [#12](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/12), [#13](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/13) | Folder selector, large-library restart, missing card, root selection and wake while scanning |
| [#14](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/14) | Confirm pitch viewer packaging, fresh extraction, launch and exit |
| [#15](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/15), [#16](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/16) | Document artwork rights and review contributions through the official repositories |
| [#17](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/17) | Check permission handling, programme reception and safe shutdown across supported Stock variants |

Firmware candidates stay private through qualification. The project will use the normal stable channel only after the exact release is approved.
