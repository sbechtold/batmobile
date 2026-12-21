# Private OBJ comparison with V43

Visual reference only. No design or production change. Supply the original OBJ locally. No textures required. The Blender 2.90 export contains 22 mesh objects with 136,767 vertices and 194,708 polygons. The tire contact patch midpoints give approximate OBJ Z stations +2.200 and −1.872826. At 139 mm wheelbase the nose reaches 46.45 mm ahead of the front axle versus 36.47 mm on V43. Use the reference for the hood cross section, inlet lip and shoulder blend. Check overhang against the vehicle photographs.

With V43 built and rendered, run from repository root using Blender 4.3 and ImageMagick.

```sh
blender -b --python-exit-code 1 --python cad/reference_obj/render.py -- "$OBJ" build/objreview
blender -b --python-exit-code 1 --python cad/reference_obj/baseline.py -- build/m43 build/objreview
sh cad/reference_obj/compare.sh build/m43 build/objreview
```

The plan uses a wider field for both models. Keep the supplied model and resulting images private.
