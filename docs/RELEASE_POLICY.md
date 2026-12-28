# Governance and release policy

SPYCEMAGIC is the steward of these repositories. The maintainer controls official merges, signing, tags, names and promotion. Contributors retain their own rights and grant permissions under the applicable licence. Independent forks and downstream distributions operate under their applicable licences. A release by another party is not an endorsement. Community mirrors and updater catalogues are independently operated.

## Review and decisions

Use [issues](https://github.com/SPYCEMAGIC/Y2-Rockbox/issues) to describe the user problem and expected outcome. Explain significant design choices, compatibility and alternatives in the pull request. Keep the change small. The maintainer weighs user safety, recoverability, compatibility, evidence, accessibility and maintenance cost. Disagreements can be revisited with new evidence. Contributors do not need collaborator access, membership in a chat service or access to hardware.

The [roadmap](Y2_ROADMAP.md) defines current priorities. Code owner routing helps direct reviews. It does not transfer rights or enforce approval by itself. Automation can check documentation or run synthetic tests. It has no mandate to sign, upload or promote releases.

## Change control

Use a pull request for main and development/y2-player. Bring the branch up to date and pass the required GitHub Actions check before merging. The project check is named `review` and the player check is named `test`. Resolve review conversations before merge. The maintainer decides whether to merge. A green check does not approve distribution.

Maintain one area, priority and status label per open engineering issue. Triage establishes scope. Ready means the task has acceptance criteria. In progress means implementation or diagnosis is underway. Verification requires evidence for the affected version. Close issues with the evidence and any remaining limits. Critical issues block stable promotion.

## Release evidence

Before approving a build, record the exact public parent and player revisions, toolchain version and digest, input provenance and permissions, asset licence inventory, package SHA-256, size, partition fit and a tested recovery path. Keep signed private data, keys, raw logs and device identities out of public evidence.

- Check repeat builds and account for byte differences. Compare the actual packaged libraries, plugin resources and version identity.
- Verify storage, interrupted updates, backup and restore, boot routes, accessibility, audio, controls and power on the exact candidate. Identify supported variants and known gaps.
- Verify production debugging and permissions independently of host tests. Review the corresponding source and notices for each binary, including the scripts needed to build it.
- Check each installer and operating system separately. Never present update-only inputs as a full restore. Publish the data-loss warning and rollback guidance before any write.
- Verify the actual download and catalogue after approval. A prerelease can be visible in normal updater browsing. Never use a public release for staging.

If an unsafe package appears, stop promotion and retain checksums. Warn users, preserve evidence privately, investigate affected distribution paths and publish a correction only after review. Never silently change the bytes behind an existing checksum. Security reports go through [private reporting](../SECURITY.md).
