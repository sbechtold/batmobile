# V55 continuous fins with wrapped triangular ribs

Use Blender 4.3.2 with NumPy, ImageMagick and DejaVu Sans. Put the private V54 study and its new*.png views in build/m54 and retain build/m50/ref.miff from study50. Keep photos, meshes and renders private.

Run from the project root

```sh
sh cad/study55/run.sh
sh cad/study55/sheet.sh
```

The Blender study, comparison images and log are in build/m55. On Circle_Circle.002 use the Triangular rib wrap shape key. Zero shows the uninterrupted base. One is the saved design with four raised ribs per side.

The plane x + 1.5z = 137.5 mm separates two closed loops from the original rear quarters. Loft each boundary into one swept, tapered fin with a rounded trailing edge. Each tapered triangular section continues from the inside around the end to the outside, with softened tips. Both states share topology. The crown sweep is reconstructed from the previous plan view. Individual fin vertices and outline differ from V54.

The generator checks manifold edges on the new patch, winding at both joins and overhead tire cover. Reopen the study to check the evaluated ribbed surface for nonadjacent triangle intersections in the fin region and compare protected coordinates against V54. See [results](../../evidence/v55-fins.txt). The study has no new print release. Wall thickness and fit remain unverified.
