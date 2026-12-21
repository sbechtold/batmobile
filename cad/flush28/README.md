# Equal wheels and recessed floor

Run `sh cad/flush28/rebuild.sh` from the repo root using the pinned Python environment, Blender 4.3.2 and ImageMagick. Use a fresh build directory. The output is build/m28/Batmobile-V28-complete.zip. See [printing and assembly](PRINT.md).

The V27 wheel changes and V28 flush pocket ship together. V26 is a required intermediate. The axle generator calls the same cross section as V23. build.py extracts the bearing, saddle, cradle and tray solids from the V14 STEP, raises the front group and models the paired ledge and plate. shell.py lifts the upper wheel arches and motor region, joins the perimeter frame and cuts the removable plate pocket, insert seats and drop slots. finish.py removes coincident boolean debris and flips collinear triangles. Run finish once on fresh Blender output. The shell STL uses bed coordinates. The chassis STEP uses assembly coordinates.

check.py checks meshes and samples the vertical installation path at 0.25 mm, using the original drive proxies, V8 tooth exterior, mirrored clip, battery and switch envelopes. mechanics.py checks nominal solid envelopes and four compound lift positions against the chassis. These tests do not establish dynamic tooth contact, strength, universal wall thickness or fit with real wiring. The preview omits electronics and fasteners. The blue part is the removable floor.
