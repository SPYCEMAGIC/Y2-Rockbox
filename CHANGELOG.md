# Project changes

## Unreleased · 28 December 2026

Player 155 adds packaged attribution, component restrictions, resource destination checks and an offline migration exercise. The [readiness milestone](docs/open-source-roadmap.md) tracks source governance, independent review and rights. Beta V2 now has a corrected [historical source download](docs/releases.md#beta-v2-historical-source).

The reviewed player now lives at [rockbox/](rockbox). Current guides are in [docs/](docs/README.md). The [legacy tools](tools/legacy/README.md) preserve the earlier build environment for reference. Existing contributors should preserve local changes and use a fresh clone for the new layout.

[Post-V2.5 field observations and engineering tasks](docs/POST_V25.md) now separate the private experiments from public player code. Three issues track FM reception, initial animation and backlight stability. Synthetic checks run in project CI. V2.6 is a planning target only.

The reviewed player snapshot includes database generation staging, folder and pitch viewers, audiobook navigation, a separate development version, disabled app debugging and offline host checks. It adds an unsigned build recipe and stable skin directive ordering. Player 152 normalises archive order and timestamps. Two clean builds using the same pinned environment produced byte-identical unsigned APKs. A [fresh toolchain comparison](docs/build-verification.md) isolated the sole payload difference to the recorded host compiler version. Separate-host and physical qualification remain open.

The project now has a creator guide, private reporting, contribution and conduct policies, and safety checks for public files. The release hold remains in effect. This work does not change installed firmware.

## V2.5 source correction · 28 December 2026

The [updated source archive](docs/releases.md) replaces the original source ZIP for privacy and build portability. The historical player compiles from extracted source with the documented local SDK. The comparison checks Android code, native components, helpers and separately rebuilt historical plugin variants. The generated resources differ from the historical pack. No new firmware, signing, installer or tag change accompanies this correction.

## Historical versions

| Version | Scope |
|---|---|
| V2.5 beta | Stock 3.2FM lineage, clean installation erases internal data |
| Beta V2 | Stock 3.1.7 lineage, guarded five-image update only. Avoid mirrored portable installers. |
| V1 beta | Earlier release with different inputs. Identical filenames across versions do not imply compatibility. |

Read [current support guidance](docs/Y2_SUPPORT.md) before using any historical documentation.
