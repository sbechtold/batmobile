# V38 exterior review only

Use the root build dependencies and V36 running gear. From the repository root run

```sh
mkdir -p build/m38
cp build/m36/{chassis,rim,tire,front-tire}.stl build/m38/
sh cad/study38/run.sh .24 1
python cad/study38/measure.py
sh cad/study38/review.sh /path/to/1920x1280-side-photo.png
```

The final command is optional. Keep the original reference and derived comparison private. The rendered side and quarter views need no photo. The hand trace uses wheel centers at image columns 457 and 1437, road row 1035 and a 139 mm wheelbase. Perspective and landmark estimates affect the comparison.

The shoulder and nose bevel come from V35. The upper turbine lip is compressed vertically to follow the lower crown. The windshield starts at X −15.20. The rising roof meets an intake with its crown near X33.5. Its fairing returns to the V37 deck between X47 and X62. The eight landmarks between photo columns 855 and 1250 are design targets, not independent validation. The fins retain the V36 construction. No motor pocket or strap clearances are claimed. Do not print this study for assembly.
