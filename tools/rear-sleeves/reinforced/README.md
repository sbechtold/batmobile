# MR106ZZ rear sleeves • Trial B

Use these sleeves in place of both Trial A sleeves. The axle, gear, bearings, mounts, spring seats, wheel screws, chassis and shell stay as in the rear bench trial. This is a bench prototype. Keep the full chassis on hold until the jig passes.

## Choose one plate

| Raised bumps on calibration base | Journal | H2D plate, two copies |
|---|---|---|
| 1 | 5.90 mm | Sleeve-B-5.90.3mf |
| 2 | 5.95 mm | Sleeve-B-5.95.3mf |
| 3 | 6.00 mm | Sleeve-B-6.00.3mf |

Use the closest sliding fit with the 4 mm hex bar installed. Both bearings should turn with the sleeve without rocking, splitting or forcing the fit. File names identify the size. Print one size at a time. Each STL is a single sleeve. Each 3MF has two identical sleeves. For the remaining Trial A parts, delete the original two sleeves from the old plate or use the individual Trial A STLs.

## Print

Open as geometry at 100% scale. Slice for your H2D and PETG. Use the same settings as your gauges, ideally 0.10–0.12 mm layers, a 0.4 mm nozzle, solid fill and at least three walls. Long wheel neck down, recessed bearing end up. Add an outer brim and supports from the bed under the overhanging collar. Inspect the screw opening and the thin hex walls in layer preview. Keep the flat bearing shoulder, bore and thread path free of trapped support. Let the print cool, then remove supports and check the neck for burrs.

## Fit before running

1. The new collar wraps around the screw. Its bearing-side recess must clear the stationary outer race. The smaller, flat 6.90 mm diameter shoulder contacts only the rotating inner ring. Check with a witness mark. Reject shield or outer-ring contact.
2. Fit the bearing, then slide each sleeve onto the Trial A axle. Use one M2×6 countersunk screw per sleeve, directed into the original radial pilot. This seat assumes a 4.00 mm head, 90° cone and 6.00 mm overall length. A 4.2 mm gauge opening alone cannot verify those dimensions. Start by hand. Stop if the screw bottoms, the collar opens or cracks, the head rocks, or the tip breaks through. The seat stays partially open at the axial edges. Do not torque the screw to force it flush.
3. With power disconnected and caps seated, check 0.30 mm total axial travel, return under spring pressure and smooth rotation at both stops. Check the witness marks and the screw seats after repeated reversals. Keep the jig on the bench if anything rubs or slips.
4. Before powered use, check the shell lowering path and a full turn at each stop by hand. The nominal radial clearance is small, especially at the screw. Do not modify the shell.

## What changed

Trial B uses a 12.52 mm diameter collar, 3.80 mm wide, with a 10.64 mm bearing-side relief. The bearing centers remain ±14.45 mm, shoulder planes ±16.10 mm and pilot centers ±17.20 mm. The shoulder-to-shoulder span of 32.20 mm leaves 0.30 mm over the bearing span of 31.90 mm. The shaft and gear arrangement preserves the original spring mechanism.

The modeled countersink surface within the head cone increased from 6.747 to 10.253 mm². This geometric comparison does not predict failure load. The screw envelope clears the stock V174 shell by 0.108 mm radially in a conservative sweep. The collar envelope clears by 0.298 mm. The circular recess allows 0.32 mm nominal radial clearance to a 10 mm bearing. Part variation, runout and support marks can consume these gaps. Actual fit, thread holding, slicing and strength remain unverified.

## Reproduce the sleeve trial

[Kit](MR106ZZ-Reinforced-Sleeves-B.zip) · [Checks](checks.txt) · [Comparison](Sleeve-Comparison.png)

Run from the repository root using the V174 ZIP, extracted assembly and Trial A dependencies from commit 78914447f582823372b4d6d7c59e3f45d69d65de. Also install Pillow and DejaVu Sans. The reference image uses the 5.95 mm models. Only the three revised sizes are included in the ZIP.

```sh
set -e
d=tools/rear-sleeves/reinforced
blender -b "Full car assembly.blend" --python-exit-code 1 -P tools/rear-sleeves/trial/extract.py
python "$d/build.py" > "$d/checks.txt"
blender -b --python-exit-code 1 -P "$d/render.py"
python "$d/package.py"
```

Published archive SHA-256 is 6ec5d111d90d67c3f7f381754f7a43bd4bd5376cd7bccc98c7ed46ac96b706d7.
