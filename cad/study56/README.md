# V56 arched ribs

Start from the private V55 study in build/m55, including the four new*.png renders. Use the rear crop build/m50/ref.miff from study50. Keep the reference and derived models private. Use Blender 4.3.2 with NumPy, ImageMagick and DejaVu Sans. From the repository root run

```sh
sh cad/study56/run.sh
sh cad/study56/sheet.sh
```

The Blender file and review sheets are in build/m56. On Circle_Circle.002, set the Arched ribs shape key to zero to inspect the V55 bare fin and one to view V56.

The script depends on V55 vertex order. Only the rib shape key changes. Each ridge rises to an inboard crest, then falls toward a point at the outside. The tip is slightly softened for the mesh. Compare the matched rear views with the source photograph for visual guidance.

The reopened file is checked for identical base coordinates, rib edit bounds and nonadjacent fin triangle intersections. The generator also samples overhead tire coverage. See [results](../../evidence/v56-arches.txt). Wall thickness, tip printability and assembly fit remain unverified.
