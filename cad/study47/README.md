# V47 · Flush gun covers

Run `sh cad/study47/run.sh /path/to/Batmobile-V46-study.blend` from the repository root with Blender 4.3, NumPy and ImageMagick. See cad/study46 for the private input. Keep the model and derived renders private.

The surface follows two longitudinal reference curves per wing at absolute Y 22.6 and 34.2 mm. A slight transverse crown spans both the surrounding paintwork and door face. Estimated cosmetic dimensions in mm are 36.3 × 8.76 per cover, 0.48 deep perimeter, 0.62 deep slots and 0.42 deep latch outline. The 0.1 mm grid tapers back to V46 at the patch boundaries.

The CHECK rows in build/m47/report.log measure the highest exterior hit relative to the new grid at the door and seam and compare the grid with the uninterrupted wing curvature. Positive values mean proud. Review the low oblique and overview renders too. Mesh validation checks the new open surfaces only. This private visual study uses overlapping surfaces and still requires solid integration, wall and chassis checks before printing.

## Front section for slicer inspection

Run from the repository root after generating the private V47 study. Requires Blender 4.3, NumPy, SciPy and VTK 9.3.

```sh
export TMPDIR=$(realpath build/m47)
blender --disable-autoexec -b build/m47/Batmobile-V47-study.blend --python-exit-code 1 --python cad/study47/front.py -- build/m47
python cad/study47/front.py build/m47
blender --disable-autoexec -b build/m47/Batmobile-V47-study.blend --python-exit-code 1 --python cad/study47/check_front.py -- build/m47
python cad/study47/verify_front.py build/m47/Batmobile-V47-nose.stl
```

Use millimeters and 100% scale. This is a section through the front of the cockpit, excluding project wheels. A 0.18 mm sampling grid with a two-cell closing joins the study surfaces. Vertical filling behind the turbine and the flat rear slice make a solid visual sample. Check the resulting STL for zero boundary and non-manifold edges and inspect the reimported render. Small details can soften. The underside and wheel pockets are filled for review. No mounting or fit checks apply. Keep derived files private.

## Rear review

Run `sh cad/study47/rear.sh` after the V47 build to render the existing study from behind, at three quarters and in profile. No geometry changes.
