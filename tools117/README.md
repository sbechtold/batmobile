# V117 common rim

Replace four rims only. Print the single PETG rim four times socket down, or use one coordinated wheel layout with the original TPU tires. Keep the 26 mm front and 30.25 mm rear tires. Check one wheel for screw seating and free rotation first. Allow 0.30 mm nominal recess above a 4 × 2 mm M2 head.

Ten domed radial spokes rise 1.45 mm above the closed web. Crown height matches the 16 mm wheel width. Compare the new rim on the right with V115 on the left. Mesh and nominal interface checks passed. Print quality, retention and strength still need a physical test.

Decompress the STL or STEP using xz -dk. Build from the V116 workspace at 476598e2a69207bd992fd04b1f18d296e5347a88 with original release inputs and V116 kit ZIPs. Run from the repository root.

    mkdir -p out117
    python tools117/rim.py
    python tools117/check.py
    python tools117/wheels.py
    blender -b -P tools117/rimview.py
    blender -b out/V116.blend -P tools117/assembly.py
    python tools117/package.py
