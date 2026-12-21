# V86 full car and exterior print proof

Use the V86 Blender study at commit 930130bf6251ec30e646739b17a198e9c787c6f1. Run `bash cad/review86/run.sh` from the root with Blender 4.3.2, Python with NumPy, SciPy and VTK 9.3.1, g++ and ImageMagick. Allow several GB of memory. Outputs go to build/full86.

The car and profiles show the original Blender assembly with review colors. The STL sheet shows the reopened body only. The difference matters at the rear deck, where the study has a shading discontinuity, and at the wheel pockets, lip, vents and small pipes.

## How to use the proof

Import Batmobile-V86-exterior-proof.stl in mm. Check scale against the bounds in evidence/v86-proof.txt. The flat base goes on the bed. Inspect the slicer preview for supports under the arches, cavity, turbine and fin tips. A short crop through a wheel pocket is a cheaper surface test. No physical print or minimum wall test has been performed.

This proof uses a 0.2 mm symmetric surface grid, gap closure, interior flood fill and a one-cell allowance on exposed surfaces. The output has a generic arched underside relief and drop-on axle slots. It excludes the wheels and has no threaded seats, flush chassis interface or equipment fit certification. It cannot be bolted to the production chassis as supplied. Use the existing production revision for a mechanical build. Do not substitute this proof for the production shell.

The checker reloads the STL and tests connected regions, positive volume, triangle area and opposite directed edge pairs. These tests do not detect all possible self-intersections or certify physical fit.

## Fin root diagnostic

After the complete renders, run `sh cad/review86/roots.sh`. It checks for opposing Blender corner and vertex normals, applies vertex normals locally for one render and asserts identical body vertex positions. The comparison isolates the large dark patch. A fine mark remains near its upper edge. This diagnostic changes neither the saved study nor the STL.

## Fin root diagnostic

After the complete renders, run `sh cad/review86/roots.sh`. It checks for opposing Blender corner and vertex normals, applies vertex normals locally for one render and asserts identical body vertex positions. The comparison isolates the large dark patch. A fine mark remains near its upper edge. This diagnostic changes neither the saved study nor the STL.
