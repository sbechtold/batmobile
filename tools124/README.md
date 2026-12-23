# V124 chassis

Replace only the chassis in the V123 build. Keep the V123 hatch, V113 box and all hardware. Each insert boss now spans the full 25 mm between the inner faces of the two posts. The new sections run from Z3.5 to 10.6, at absolute Y15 to 20.95. The box seats remain at Z12. The four Ø1.64 post pilots are clear to 4.6 mm depth, removing the old rail intrusion. The central M2 insert pockets are unchanged.

Print flat, underside down. Inspect bridges over the hatch tabs in the slicer. Dry-fit the hatch before installing two M2 heat-set inserts from below. Check the four box screws for grip, wire routing, hatch fit and bridge sag physically. Use the V123 assembly guide for everything else.

Decompress with xz -dk tools124/V124-chassis.stl.xz. To rebuild, place V123-chassis.stl and V123-hatch.stl from tools123 in out/ along with the V123 kit's print-oriented battery box and shell as V113-box.stl and V116-shell.stl. Run python tools124/build124.py and python tools124/section.py from the root. Source baseline 163ac19c1e6e4da8068a8425e0c2a81f1c155e20.
