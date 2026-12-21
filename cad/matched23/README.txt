BATMOBILE V23   |   Matched axle and hub kit   |   mm
Use with V22 chassis, original compound drive and existing TPU tires.
Print separate parts so the axles can slide through the chassis bearings.
All sockets share a 4.86 mm cross span and 1.85 mm arm slot with 0.30 mm entry relief at both ends. All shafts have a 4.66 mm rotating envelope with four small flats for bed contact. The cross transmits torque. Friction controls axial movement.

1   Print STL/0-test/fit-ladder.stl first. Keep the seven pieces in their supplied orientations. Use the same dry PETG, 100% scale, slicer compensation, 0.12 mm layers and solid infill for test and final parts. Start with supports off. Place seams away from contact surfaces if possible. Remove brim and first-layer burrs. Let parts cool fully.
The three sockets from shortest to tallest reproduce the engagement lengths of the gear, front rim and rear rim. The four shafts are identified by length.
  A   18 mm   1.65 mm arm   0.20 mm total clearance
  B   22 mm   1.75 mm arm   0.10 mm total clearance    START HERE
  C   26 mm   1.85 mm arm   nominal line fit
  D   30 mm   1.95 mm arm   0.10 mm total interference, only if C prints loose
Try B in the shortest and front sockets. Look for firm thumb pressure and no easy sliding. Try A if tight, C if loose. Repeat with the tall socket for the rear. Never hammer or force D. Skip D if C is snug. Printed tolerances depend on the printer. The coupons copy the bore and depth, but actual hub stiffness can differ. If no sample works, adjust the shaft width list in generate.py and the associated overlap assertions and rerun with CadQuery 2.7 and VTK 9.3. The input folder contains reference solids only.

2   Print STL/1-common front rim twice, rear rim twice and front bi-cone once. The keyed rims rely on friction for axial retention. Check for migration after rolling. Reuse the existing tires. Front flange OD 16.10, barrel OD 14.50, width 12. Rear flange OD 24.30, barrel OD 22.60, width 16. Original keys and tire grooves unchanged.

3   Print ONE shaft per end with the chosen letter. The two length folders are alternatives.
STL/2-recessed-ends is recommended for the V22 wheel center spacings of 64 front and 78 rear. Center the 74 front and 92 rear to leave each axle tip 1 mm inside the rim face. This gives 11 and 15 mm nominal insertion respectively. Keep the original wheel positions.
STL/3-original-lengths has 60 front and 100 rear as originally requested. These give only 4 mm front insertion and 3 mm rear protrusion per side. Use only if your build needs them.

4   With power disconnected, slide the front shaft through the first support, gear and opposite support. Face the short steep bevel toward the compound pinion. The longer taper sits on the print bed. Install wheels with decorative faces outward. Check free rotation, gear engagement over several turns and shell clearance before applying power. A bowed shaft or excess material at the seam can bind. The V22 tooth form and mating position are unchanged. This kit addresses shaft fit only.

Verification in verify.txt includes CAD differences outside a 3.05 mm hub radius, mesh boundary and nonmanifold edge checks, and aligned CAD overlap. D deliberately overlaps. Physical retention and gear mesh under load have not been tested. STEP mirrors STL for CAD editing.
