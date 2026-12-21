# V87 · Side pipes and fin surface

Rebuild the V86 proof with bash cad/review86/run.sh before running bash cad/study87/run.sh at the project root. Use Blender 4.3.2, Python with NumPy, SciPy and VTK 9.3.1, g++, and ImageMagick. The V86 Blender source, V86 proof and its intermediate half grid are prerequisites. See [V86 instructions](../review86/README.md). V87 changes the printable mesh directly. The V86 Blender study remains unchanged.

The pipe recess has a sloped backing approximately 3 mm inside the adjacent panel. Both pipe runs, bands, coupling and round fitting use a continuous height map with material behind them. This replaces the deep recessed spaces around the old pipe geometry. At the fins the scalar field is smoothed more along X than across a spine, with a broader blend on the inner roots and a tighter radius across each rib. A mask protects the trailing tips, crown bevel and outer wheel lip from the local filter. The mesh is reduced again, so individual triangles can differ elsewhere.

Render both reopened STLs with the same lights and smooth shading. The complete views include the reference wheels for scale. Only the body is exported. Inspect the cavity and supports in the slicer. Dimensions are mm. As in V86 this is an exterior proof, with generic underside relief, no mounting seats and no assurance of chassis or motor clearance.

Check directed edges, connectivity, positive volume and zero area triangles. Compare ten pipe panel depth samples and test nonadjacent triangle intersections in both edited zones. For an indicator of fine ripples, sample horizontal lines across the inner fin and compare each Y value with the midpoint of the samples 0.2 mm to either side. This measures local curvature as well as noise and cannot rule out every visible mark.
