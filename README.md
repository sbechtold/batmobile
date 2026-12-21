# 1989 Batmobile · motorized print project

The **V28 shell and flush chassis** use four existing rear wheel sets, the original compound drive and V23 keyed interfaces. Start with [printing and assembly](cad/flush28/PRINT.md) and [generation](cad/flush28/README.md). The V26 shell and older chassis are parent files only.

[25 active specs and one retired](specs/README.md) · [Change history](CHANGELOG.md) · [Fit instructions](cad/matched23/README.txt) · [Update rules](AGENTS.md)

![V28 shell, equal wheels, underside and drivetrain](evidence/Batmobile-V28-preview.jpg)

## Resume from a fresh clone

For the shell and all jobs install Blender 4.3.2 with the blender executable on PATH. Use Python 3.12 (tested on Linux with 3.12.16). Run commands from the repository root. The integrity check uses the standard library. The generators require the pinned CAD environment. Allow several GB of RAM and at least 1 GB of working disk beyond the Python installation.

```sh
git clone https://github.com/sbechtold/batmobile.git
cd batmobile
git log -3 --oneline
python3.12 tools/verify.py
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
sh cad/flush28/rebuild.sh
```

On Windows use `py -3.12` and activate with `.venv\Scripts\Activate.ps1`. The current build also uses ImageMagick for the preview and sha256sum. Use a fresh build directory. The older tools/rebuild.py jobs rebuild parent parts. The complete package is build/m28/Batmobile-V28-complete.zip.

## What to print

Use the [V28 quantities and fit instructions](cad/flush28/PRINT.md). The rear tire and keyed rim are common to both axles. Print one 82 mm front and one 92 mm rear shaft in the selected fit. Print the V28 plate and body as a pair.

## Assembly checks

1. Test the chosen shafts through the bearings and hubs. Snap tires over the aligned rim keys. Confirm assembled diameters of 30.25 on all four wheels.
2. Lower the compound gear into the open cradle and fit the flat cover with four M2×6 screws. Slide the front shaft through the bearing, bi-cone and opposite bearing. Point the short steep bevel toward the compound pinion. Keep power disconnected and turn the assembly by hand.
3. Fit the motor with its original pinion, the two forward clips and the rear strap. Check flange clearance. Mount the 9 V battery with two bridges and fit the switch with direct-thread M2 screws. Check actual fastener lengths, insert fit, voltage compatibility and wire clearance.
4. Center the axles, set tracks and check tire rotation. Lower the shell vertically and secure it from below with four recessed M2×6 screws. See [body fasteners](specs/10-body-screws-and-insert-seats.md). Check that the car rolls straight before applying power.

## How the source fits together

- [V23 generator](cad/matched23/generate.py) takes three STEP inputs, preserves the external geometry and cuts a common cross. The previous rim and gear scripts explain how to change the exteriors. If changing a parent part, explicitly refresh its STEP input here. The gear input uses assembly coordinates.
- [V14 chassis](cad/rev7/front-bore-v14/fix_front_bores.py) applies the front bearing cut to the saved [nose revision](cad/rev7/nose-v12). [V7 construction](cad/rev7/build.py), [drop-in clearance](cad/rev7/drop-in-v9), [column and cover cleanup](cad/rev7/cleanup-v10) and [sliver removal](cad/rev7/sliver-v11) document earlier operations. Changes to an upstream operation require refreshing downstream STEP inputs.
- [V24 fin roots](cad/detail24/bridge.py) join both slots in Blender. [Relief](cad/detail24/sculpt.py) applies the details to the V22 assembly. The shell job keeps the V22 parent in build for comparison. V25 adds the front rotor, hood, roof and side intake changes. V26 rounds the hood and arcs the rear deck. Use V26 as input to V28. [Validation and preview instructions](cad/detail26/README.md).
- [V22 hood](cad/rev7/hood-v22/reshape.py) uses the V21 export mask and a split, compressed V21 geometry checkpoint. [Checkpoint utility](tools/checkpoint.py) restores ordered triangles and vertices. VTK regenerates normals. The [original Blender control model](cad/rev4-input/batmobile-v3-exterior.blend) is V3. Later shell edits are scripted. Blender 4.3.2 was used for the preview. The final shell is a mesh.
- The remaining CAD folders preserve the historical generators, checks, packaging and render scripts. Some expect superseded release ZIPs, reference images or intermediate files. Use the three supported rebuild jobs above for recovery. The other fixed parts have saved STLs, STEP models and source. The jobs do not replay every historical operation.
- [Shell validation](cad/rev7/hood-v22/validation.txt), [chassis checks](cad/rev7/front-bore-v14/validation.txt) and [matched interface checks](cad/matched23/verify.txt) record separate digital tests. The shell check used the prior gear exterior and nominal hardware envelopes. The complete V23 build has not been physically tested.

## Keep the next handoff current

Read [AGENTS.md](AGENTS.md) before changing a part. Update its spec and any affected interfaces, source, inputs, print files and change log in the same revision. Run the affected job without `--check` for intentional geometry changes. Review the output before promoting it to the baseline. Update evidence/v28.sha256 for V28, evidence/v26.sha256 for V26, evidence/v25.sha256 for V25, evidence/v24.sha256 for V24 or the parent hash in the rebuild script for V22 if the shell changed, then run the checks again. Use `python tools/verify.py --write` after reviewing source and print changes. Commit and push, then verify the remote branch and share the GitHub commit link.
