# Batmobile project instructions

Read README.md, the relevant specs and the latest change record before editing. Keep component IDs stable. Use millimeters. Preserve unrelated interfaces and never silently substitute an earlier design.

On each design change
1. Update affected specs, mating specs, generator code and required input models together. Check in every new CAD, rendering, validation and packaging script.
2. Rebuild affected parts. Check clearances and mesh integrity. Record tests, assumptions and outstanding physical checks in CHANGELOG.md. Refresh affected delivery files and hashes.
3. Commit and push the changes to this repository. Use a branch and pull request when branch protection or the user requires it. Never rewrite shared history.
4. Verify the remote branch contains the commit. Report the branch, linked commit SHA, changes and test results to the user. Clearly identify local-only work if a push fails.

Keep credentials, personal photos, raw conversations and unrelated workspace files out of this public repository.
