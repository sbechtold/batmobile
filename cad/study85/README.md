# V85 · Lateral spine correction

Build through V84. Run `sh cad/study85/run.sh` from the repository root using Blender 4.3.2, SciPy, NumPy and ImageMagick. Set REFS to the absolute folder containing the two private photos named in sheet.sh for the optional comparison. Outputs go in build/m85.

Replay the V84 fold coordinates from the smooth V73 mesh and move vertices in Y only. Reduce the outer bulge, ease the inward turn and taper the sides toward each point. Blend the bottom spine over a longer distance into the fender. Transform normals with the inverse transpose. The original mirror stays active.

The tests compare X and Z of every vertex against V84. For each sampled outer crest, measure the change from the largest Y to the Y at the last sampled X. Require less inward travel on all four crests. This measures the hook near the tip. It does not measure all surface ripples. Also check four trailing peaks, reflection, local intersections and local contacts with tires. The narrowest sections need print testing. Inherited open edges, the dark spot on the deck and inner wheel clearances remain outside this fin study.
