# V91 · Fender and cockpit surface cleanup

Run `sh cad/study91/run.sh` at the repository root with the V90 exterior proof in build/m90 and the camera and wheel study in build/m86. Use the V90 software environment. No manifold3d call is needed in this pass. Outputs go to build/m91.

model.py applies 24 local inverse-edge-weighted relaxation steps with tapered masks. The side window return also receives a longitudinal correction sampled from the original surface, capped at 0.14 mm. Mirror moved vertices across Y = 0 using the original correspondence. Preserve triangle connectivity. Individual vertices can slide along the skin, so check.py also measures distances to the original surface.

check.py verifies the exact bounds, mirrored faces, protected slot and cockpit strips, rear wheel throat, floor and upper region. intersections.py reopens the proof for overlap and turbine checks. The close-ups use flat facets and matching lighting. The full views use smooth shading and reference wheels.

Exterior only. Mechanical interfaces remain outside this study. No minimum wall, slicer or physical print certification.
