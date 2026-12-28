# After V2.5 · three open engineering problems

28 December 2026 · **Firmware on hold** · Proposed target **V2.6**. No candidate has been approved for installation. Use this page to contribute without running a device writer.

## Which version am I looking at?

| Reference | What it establishes |
|---|---|
| V2.5 beta, tag `v0.2.5-beta` | Historical Stock 3.2FM baseline. The [player source](https://github.com/SPYCEMAGIC/rockbox-y1/tree/573485e9903ee01d0039558c355bb259cb509e1e) is the starting point for comparisons. Use the [V2.5 source revision 07](https://github.com/SPYCEMAGIC/Y2-Rockbox/releases/download/v0.2.5-beta/Y2-Rockbox-V2.5-Source-r07.zip) for offline compilation. Avoid redistributing earlier project archives containing machine-specific records. |
| Private player builds through 150 | Experimental boot, receiver and UX observations across multiple revisions on one unit. No single image passed all three priorities. |
| [Public development player 155](https://github.com/SPYCEMAGIC/rockbox-y1/tree/437995f3ca50b291d504902ce37f57af92077a4a) | Android application version code. Adds explicit Android component visibility, packaging checks, asset credits, file inventory and an isolated migration rehearsal. It excludes the private receiver, modified boot image and early display experiments. |
| Private player 153 and receiver 12 | Unsigned integration experiment. Simulated audio faults now require mute, power-down and release of the audio route. A frequency change invalidates the previous safety check. Reception and hardware shutdown remain unverified on this pair. |
| Proposed V2.6 | Next integration target in the V2 series. The maintenance goal is reliable behaviour on the existing base. Reserve `v0.2.6` for a qualified stable release. Keep intermediate builds private and out of updater feeds. |

## 1. [FM reception and shutdown · #20](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/20)

The [Stock launch permission report](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/17) concerns one entry path. A working launch still leaves tuning, reception, audio rendering and shutdown to verify.

On one receiver with wired headphones, automatic routing gave faint programme under static at 107.1 MHz. The indirect route was clearer in a short comparison. A subsequent one-minute trial on that route had intermittent static. On-device routing worked in a supervised test. Forced mono gave no clear improvement. A separate battery-only attempt failed to acquire a station. A 103.5 MHz trial produced static despite an active mixer. Frequencies are observations from one reception area, never universal presets.

**Next contribution.** Model the sequence from wired antenna detection through muted tune, stable reception, route acquisition, playback, mute, power-down and restoration. Compare repeated centre measurements with neighbours on both sides, reversing sweep order. Keep relative signal, programme intelligibility and route cleanup as separate results. Simulate a single marginal reading, repeated weak readings, disconnection and loss of the service. A route or headphone fault must stop audio safely. Qualify multiple local broadcasts on battery and USB before shipping.

## 2. [SPYCE motion from first light · #21](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/21)

The original logo can remain still before Android starts animating. A private change waited for the destination window and removed a reported black interval on one Stock start. A separate Rockbox start showed the brief title and menu. Neither result verifies the initial frames. All three destinations have opened in earlier tests on different revisions.

**Next contribution.** Model loader display, kernel takeover, Android animation and destination reveal on a single monotonic timeline. Track which buffer actually reached the panel. A callback alone can represent an earlier frame. Inject missing or stale completion, a delayed decompression step and a handoff during rotation. Compare first visible motion and worst frame interval with the original animation cadence. Preserve the original artwork, phase and short Rockbox title. Check for stale icons, blank transitions and unnecessary time to the usable menu on every route.

## 3. [Brightness continuity · #22](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues/22)

Dimming was visible before rotation. A software brightness request of 128 preceded the first observed running animation in one trace. A later Android restart held a logical 128 through reveal. Neither observation measures light output. Emulation suggests the loader and kernel configure the backlight differently. Actual panel wiring and the first enabling component remain unconfirmed.

**Next contribution.** Track owner, requested level and measured light separately. Replay duplicate writes, delayed ownership changes and steady logical values with changing optical output. For physical qualification use fixed exposure and an invariant illuminated area, or a calibrated sensor. Account for moving artwork and sensor noise. Observe first light to usable menu on cold Rockbox, Stock and Boot Settings starts, at multiple saved levels. Keep sleep and normal user brightness controls working after handoff.

## Start without hardware

From the [project checkout](CREATOR_GUIDE.md#reproduce-the-reviewed-source), run these commands before entering the player directory.

```sh
python3 -B tools/test_y2_priorities.py
python3 -B tools/check_public.py
```

The [synthetic examples](../tools/test_y2_priorities.py) cover signal versus programme, failed cleanup, held or skipped frames, wraparound, dimming and incomplete input. All timing and noise limits in the examples are invented for the fixtures. The code assumes uniform cadence and an already normalised light sample. It cannot measure hardware, authorise unmute or certify a build. A useful first extension would handle variable source-frame durations, or check a time limit for each shutdown acknowledgement.

Use the issue number in a pull request. Include source revision, synthetic input, expected result, actual result and remaining uncertainty. Leave device identities, personal recordings, raw traces and vendor files offline. Do not flash experimental code.

## Other work available now

The [player changes since V2.5](https://github.com/SPYCEMAGIC/rockbox-y1/compare/573485e9903ee01d0039558c355bb259cb509e1e...437995f3ca50b291d504902ce37f57af92077a4a) include staged library generations, folder and pitch viewer installation, chapter navigation, reduced diagnostic exposure and deterministic skin ordering. Host tests covered two 11,000-track layouts, interrupted storage operations and damaged viewer resources. Player 151 produced matching payloads with differing archive bytes. Player 152 normalises the archives before alignment. Two clean builds with the same pinned toolchain produced an identical unsigned APK. See the [developer map](https://github.com/SPYCEMAGIC/rockbox-y1/blob/437995f3ca50b291d504902ce37f57af92077a4a/docs/Y2-DEVELOPMENT.md) for code locations.

The [roadmap](Y2_ROADMAP.md) and [release policy](RELEASE_POLICY.md) still require an independently repeatable build, device regression coverage, recovery and platform-specific installer evidence on the same candidate. No release date is set.
