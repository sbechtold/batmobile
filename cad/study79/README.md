# V79 · Fin crown and root blend

Build V78, then run `sh cad/study79/run.sh` from the repository root with Blender 4.3.2, NumPy, SciPy and ImageMagick. This produces build/m79 with the editable study and review renders. The source for the previous shell, shape key and rib coordinates remains in cad/study78.

Bake the V78 clearance key in a copy, lift the buried root above the inner wheel return, union the rib with the positive Y shell, then mirror across XZ. Use triangle areas on a 0.38 mm grid to estimate the local mean surface. Apply the lateral component of the correction through separate smooth masks for the root and the upper join. Retain longitudinal and vertical coordinates. Blend surface normals in those regions for the review renders. The inherited open body is still a study.

The check reads all four V78 apex coordinates and requires matching vertices. The profile test samples the upper outline every 0.1 mm across X = 65 to 113.5 mm, interpolating along projected triangle edges. Check XZ symmetry, local intersections and boundary counts. The shell has pre-existing open edges and an inner wheel clearance issue. Do not treat this review as a printable release.
