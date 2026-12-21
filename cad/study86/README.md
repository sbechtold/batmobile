# V86 · Outer rear wheel opening

Build V85 first, then run `sh cad/study86/run.sh` at the repository root with Blender 4.3.2, NumPy, SciPy and ImageMagick. Set REFS to the absolute path to the private frame photos for the optional side-by-side sheet. Blender saves the exterior study and matched review views under build/m86. The bare views isolate the main mesh, including the wheel pocket back wall. The frame photographs show an empty opening.

The axle center in the side view is (66.875, 15.125) mm. model.py opens the upper lip by up to 0.45 mm, eases the lower returns separately and blends the shoulder across a radial band. The XZ mirror remains active. The deep wheel pocket, drivetrain, tire sizes and fin design are unchanged.

Verify both rear tires with 155 vertical rays each 0.25 mm beyond the outside face. Inspect the upper half of the opening on 17 planes from Y 38 through 46 at one-degree intervals against a nominal radius of 15.125 mm. Test for new triangle intersections in the outer region and compare protected vertices directly. The checks do not certify inner wheel clearance, underside integrity or printability. V85 has existing underside overlaps and open edges. This is a visual study only.
