# Reporting a security or privacy problem

Use [Report a vulnerability](https://github.com/SPYCEMAGIC/Y2-Rockbox/security/advisories/new) on the main project for both the Y2 project and its Rockbox fork. Sign in to GitHub first. If private reporting is unavailable, keep the details offline until the channel is available.

Send the affected version, affected feature, expected behaviour, impact and minimal steps using synthetic data. Keep credentials, keys, serial numbers, device IDs, network addresses, personal paths, full logs, backups, private messages and media off GitHub, including private reports. Do not reproduce a fault by flashing, wiping storage or bypassing access controls.

A maintainer will assess the report privately, confirm the affected revisions and coordinate a fix and disclosure when appropriate. Please wait for coordination before public disclosure. No response time or bounty is promised.

## Scope

Current Y2 player development and project documentation are maintained. Historical beta downloads and upstream Y1 builds have no guaranteed security support. We welcome safety reports about older releases. Updaters and mirrors have independent maintainers.

## If information was posted by mistake

Stop sharing the material. Revoke or rotate an exposed credential with its issuer immediately. Record the affected URL and time without copying the value. Privately report the location. Deleting a branch or editing a post cannot remove other copies. Maintainers should check history, assets, caches and forks before announcing containment.

## Maintainer triage

Review GitHub security advisories, dependency alerts, static analysis, Android security bulletins and upstream Rockbox changes weekly and before release. Record affected revisions, applicability, remediation, tests and residual risks privately. Track the impact of old SDKs and vendored native libraries separately because dependency alerts may miss them. Verify scans completed for each language before drawing conclusions. Keep fork workflows read-only and unprivileged. Never run contributions with a signing key, connected device or privileged self-hosted runner.

Use [maintenance controls](MAINTAINERS.md) for recovery exercises. A corrected download cannot recall historical clones, forks, caches or external copies. Assess residual exposure and applicable obligations privately.
