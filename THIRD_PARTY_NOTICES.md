# Rights and provenance register

The [parent notice](NOTICE.md) covers original parent contributions. [Historical assets](docs/historical-assets.json) records the exact published files by tag and SHA-256 on 28 December 2026. The hold indicates unresolved review for further distribution. It does not change existing licence grants.

| Scope | Evidence and responsibility | Remaining review |
|---|---|---|
| Parent and player | Parent GPL-2.0-or-later. Follow each player file, docs/COPYING and docs/LICENSES at the [pinned revision](rockbox). Preserve upstream authors and changes. | Check the actual payload against each release, including codecs, plugins, scripts and local modifications. |
| Fonts | Terminus Bold by Dimitar Toshkov Zhekov, SIL OFL 1.1, reserved name Terminus Font. See player fonts/COPYING. | Check converted files and reserved names. Inventory every other shipped font by digest. |
| Skins | MacClassic by Billy Blair and its dark adaptation declare CC BY-SA 3.0 in player wps headers. The build list credits P Poorten for the 320 × 240 conversion and rockbox-y1 for 480 × 360. The generated configurations and asset notice carry the conversion credits. Preserve sources, changes and share-alike notices. | Check underlying graphics and provenance of each derivative separately. |
| Kernel and vendor images | Kernel source and build configuration require a separate correspondence review. Manufacturer software, apps and device-specific images have separate owners. | No verified blanket grant. Record applicable terms, build scripts, source delivery, duration and permission for each component privately. |
| Installers and utilities | Windows wrappers, updater and flashing tools differ by historical package. | Verify provenance, embedded tools, supported platform and redistribution authority before rehosting. |
| Images and documentation | Distinguish original text from embedded art, screenshots and marks. See [brand policy](TRADEMARKS.md). | Review creators, modifications and publication rights per asset. |

For each candidate attach a file inventory from the unsigned player build. Compare it against the source tree and the exact distributed files. Hashes identify bytes and cannot establish permission. Record the upstream revision, authorship, licence, attribution, modifications, corresponding source and applicable rights evidence. Keep contracts private. The default is to hold unresolved items. Review supplying only permitted project changes against a separately obtained vendor baseline if full redistribution remains unverified.

References for review include [GPL v2 section 3](https://www.gnu.org/licenses/old-licenses/gpl-2.0.html#section3), [OFL](https://openfontlicense.org/open-font-license-official-text/) and [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).
