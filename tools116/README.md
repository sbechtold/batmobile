# V116 shell interior

Upgrade from V115 by replacing only the shell. The V115 rims and V113 chassis remain in use. Base commit 892f72030c3c2ad7c232849a2e0884087e79dec8.

Three mirrored cavity sections use shape-preserving interpolation spaced at most 0.5 mm apart. The front section widens behind the axle toward the battery box. The cockpit rises over the motor strap. The rear shoulder narrows toward the axle opening. The six insert seats remain in place.

The watertight mesh and installed hardware checks passed. Chassis intersection of 0.0000074 cubic mm at the shared seat is within numerical tolerance. Roof comparison used sampled points. See results.txt for measured section changes and hashes. The estimated plastic volume excludes supports. Preview tree access, axle openings and roof bridges on the H2D before printing. Test removal and fit physically. No toolpaths or physical validation included.

## Extract the exact print mesh
Run from repository root and compare the hash with results.txt.

    cat tools116/V116-shell.stl.xz.0[0-3] | xz -dc > V116-shell.stl
    sha256sum V116-shell.stl

## Rebuild
Use the V115 project workspace with the V115 output mesh, assembly, shell project, both original V115 kit ZIPs and prior hardware inputs in place. Run from repository root.

    python tools116/shell.py
    python tools116/check.py
    python tools116/access.py
    python tools116/estimate.py out/V115-shell.stl out/V116-shell.stl
    python tools116/sections.py
    blender -b out/V115.blend -P tools116/assembly.py
    bash tools116/images.sh
    python tools116/project.py
    python tools116/package.py
