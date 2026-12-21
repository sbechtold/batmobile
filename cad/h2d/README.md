# H2D co-printed wheels

Use the current print/hex-b/rim-x4.stl. Run the V29 and V30 generators first for the standard tire surfaces. The following commands use CadQuery, NumPy, lib3mf 2.5 and Blender.

```
python cad/flat29/wheels.py
mkdir -p build/m30
python cad/profile30/tire.py
python cad/h2d/build.py > evidence/h2d.txt
blender -b -t 4 --python-exit-code 1 -P cad/h2d/view.py
```

Keep the entire rigid mesh. Reverse the outer rim triangles above radius 8.8 mm into the tire, retain the original tread outside radius 10 mm, then triangulate two flat annuli. This replaces the snap bead preload and socket clearance with a shared surface. All keys and flanges remain. Wheel centers on the four-wheel plate are X ±19, front Y +19, rear Y −19. All meshes begin at Z0.

The generator strictly reopens each 3MF, checks triangle indices, coordinates, orientation and manifold edges, then compares both STL groups against their sources and the common interface. These checks do not verify slicing, extrusion or grip. [Guide](../../print/h2d/PRINT.md) · [Results](../../evidence/h2d.txt)
