# Batmobile project instructions

## Exterior lock

Keep the approved V173 body exterior unchanged. V174 repairs only the triangulation of two flat underside patches. Do not modify any exterior detail or contour unless the user explicitly requests that exterior change. Verify the exterior against the approved shell before publishing subsequent internal work.

## Synchronize every chat

Before making changes, including when resuming an existing chat, check the working tree and pull the latest `main` from `sbechtold/batmobile`. On a clean local main, run `git pull --ff-only origin main`. On a feature branch, fetch and merge the latest `origin/main` into the working branch. With the GitHub connector, resolve the current main SHA and read files from that revision. Preserve uncommitted work and other chats' changes. Never reset or force-push over them.

Re-read this file after syncing. Read README.md, the relevant specs and the latest change record before editing. Keep component IDs stable. Use millimeters. Preserve unrelated interfaces and never silently substitute an earlier design.

Before pushing, check main again. If it advanced, integrate the new work, reconcile overlapping changes and repeat affected checks. If a conflict cannot be resolved from the specs and user decisions, report it before publishing.

## On each design change

1. Update affected specs, mating specs, generator code and required input models together. Check in every new CAD, rendering, validation and packaging script.
2. Rebuild affected parts. Check clearances and mesh integrity. Record tests, assumptions and outstanding physical checks in CHANGELOG.md. Refresh affected delivery files and hashes.
3. Commit and push the changes to this repository. Use a branch and pull request when branch protection or the user requires it. Never rewrite shared history.
4. Verify the remote branch contains the commit. Report the branch, linked commit SHA, changes and test results to the user. Clearly identify local-only work if a push fails.

## Every final package

1. Sync with main again immediately before packaging. Record the source commit. Use the latest compatible production revision of **each** component and its instructions, including parts maintained by other chats. Check the README, component specs, change record and current generators. A newer shell study alone does not replace a production component. Resolve conflicting version information before release.
2. Build in a clean output directory. Carry forward all current components when creating a new packaging script. Include the shell, chassis, drivetrain, wheels, tires, retainers, spacers, covers and all other required parts, with printable files and available CAD. Include the main print and assembly guide and every applicable component guide, calibration procedure, hardware list, quantity, orientation and assembly check. Bundle the instructions inside the ZIP so they work offline.
3. Reopen the finished ZIP. Compare its contents against the complete current parts and instructions list, verify file hashes against the selected source or build outputs, and check that the guides match the actual parts and fasteners. Exclude superseded alternatives and stale instructions. Fix missing or mismatched entries and rebuild before calling it final.
4. Check remote main once more before delivery. If it changed, integrate the updates and revalidate the package, rebuilding as needed. Report the source SHA, included component revisions, verification results and outstanding physical tests.

Keep credentials, personal photos, raw conversations and unrelated workspace files out of this public repository.
