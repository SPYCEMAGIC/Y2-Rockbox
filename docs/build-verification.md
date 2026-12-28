# Rebuilding the Y2 player

## Scope

The [reviewed player](../rockbox) is an Android app. Compiling it requires neither a connected player nor a signing key. These results cover unsigned source builds only. The firmware also needs a compatible boot image, runtime, recovery plan and hardware qualification.

## Reproduce the comparison

1. Use the [creator guide](CREATOR_GUIDE.md#reproduce-the-reviewed-source) to initialise the player. Record the commit with `git -C rockbox rev-parse HEAD`.
2. Follow the [build recipe for player 152](https://github.com/SPYCEMAGIC/rockbox-y1/blob/10443aa30c1c86208e2a3def7911718223705166/tools/y2-build/README.md). Use the published archive hashes and review SDK terms. Keep every output outside the checkout.
3. Build twice from the same commit and image ID into empty directories. Compare with `python3 -B tools/y2-check/resources.py` from the player directory, passing both APK paths. Require identical bytes for the same inputs.
4. Reconstruct the environment separately and repeat. Compare the nested resources as well as the outer APK. Retain compiler package versions, base image digest and SDK revisions alongside the results.
5. If the hashes differ, inspect member names, contents and attributes. Keep the original files intact. Changing a compiler record to force equality invalidates the comparison.

## Results for player 152

Source commit `10443aa30c1c86208e2a3def7911718223705166`. Two Linux AMD64 environments ran on the same Mac. The second used a new Docker build without cached build steps, local verified NDK r10e and command line tools archives, and freshly downloaded Android platform 19 and build tools 19.1.0.

| Ubuntu host GCC package | Unsigned APK SHA-256 |
| --- | --- |
| `11.4.0-1ubuntu1~22.04.3` | `56d49b745ced39846780122c0251482e089cae7c5c63518ecfe74bf8fc6c9784` |
| `11.4.0-1ubuntu1~22.04.5` | `fd6f505171e6a5a0a27cbe3e60d8dc6866651b8ae1e72aeb37b33644bcd7e904` |

Each environment produced identical bytes on two runs. Across environments, only the host GCC line in `.rockbox/rockbox-info.txt` changed among 320 file entries. All other payloads, including Android bytecode, native libraries and viewers, matched. The APKs differ and have separate hashes.

For release qualification, freeze the complete package set before the final rebuild on a separate host. Preserve truthful compiler metadata. Compare again before signing. See the [roadmap](Y2_ROADMAP.md) for the remaining checks.
