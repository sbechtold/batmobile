# V37 exterior review only

Use the root build dependencies and V36 running gear. From the repository root run

```sh
mkdir -p build/m37
cp build/m36/{chassis,rim,tire,front-tire}.stl build/m37/
sh cad/study37/run.sh .24 1
python cad/study37/measure.py
sh cad/study37/review.sh /path/to/1920x1280-side-photo.png
```

The final command is optional. Keep the original reference and derived comparison private. The rendered side and quarter views need no photo. The hand trace uses wheel centers at image columns 457 and 1437, road row 1035 and a 139 mm wheelbase. Perspective and landmark estimates affect the comparison.

The shoulder and nose bevel come from V35. The upper turbine lip is compressed vertically to follow the lower crown. The V36 glazing, canopy and scoop move down 4.3 mm, blending back into the rear deck from X33 through X83. The fins retain the V36 construction. No motor pocket or strap clearances are claimed. Do not print this study for assembly.
