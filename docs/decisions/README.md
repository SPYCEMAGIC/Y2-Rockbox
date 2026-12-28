# Decision record 001 — separate source and firmware approval

Accepted for project governance on 28 December 2026. The parent pins a reviewed player commit while vendor images, device records and signing material stay outside the contributor workflow. This lets contributors test changes without hardware. It leaves complete image reproduction and physical acceptance as separate obligations.

A change to that boundary requires a recorded alternative, rights review, privacy review, tests, recovery plan and owner decision. Revert source changes through a reviewed revert and matching pin update. Published artefacts require a separate correction record and fresh hashes. Never silently move release tags.
