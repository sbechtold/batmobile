# V174 underside repair and M2 insert audit

Use V173-shell.stl and V160-chassis.stl in out/. See [results.txt](results.txt) for the exact hashes. Only the shell needs replacing.

Blender flagged three pairs of nonadjacent faces around X −55.7, Y +41.9, Z 0 mm. Inspecting the flat bed faces showed three reversed overlapping triangles there and three more on the mirrored patch. Each patch covers 0.124 mm². Recover its 14 directed perimeter edges, remove the folded triangulation, then fill that polygon with 12 downward facing triangles. Both patches have identical mirrored geometry. The perimeter and signed area are unchanged. Every other triangle, including the entire detailed exterior and all mounts, retains its original STL record.

## Heat-set seats

The reference is the pair of V160 hatch insert bosses at X −27.24, Y ±17.85. The six shell seats are at X −82.5, Y ±7.25, X 21, Y ±21 and X 91, Y ±23. Dimensions in mm.

All eight have a Ø3.26 seat from Z3.50 to 6.95 and a Ø2.39 screw-tip relief to Z9.18. Seat the same M2 inserts used on the hatch flush with the entry face. The deeper, narrower section is for the screw tip. Each body screw passes through a Ø2.30 hole above a Ø4.30 × 2.10 head recess. With a 1.40 web an M2×6 screw projects 4.60, leaving 1.08 nominal tip clearance. The battery box screws and other direct-thread hardware retain their smaller pilots.

The circular walls have different polygon counts. Compare both end rings and the projected clearance along the open bore. The maximum difference in minimum seat diameter relative to the hatch is under 0.002. No seats were resized. Confirm on the first print with the same inserts and material. Inspect for support residue before fitting.

## Rebuild

From the repository root use Python with NumPy, Shapely 2.1 or newer, trimesh, manifold3d and Matplotlib plus Blender 4.3.2.

```sh
set -e
python tools174/build.py
python tools174/check.py
python tools174/seats.py
blender -b --python-exit-code 1 -P tools174/model.py
python tools174/diagram.py
```
