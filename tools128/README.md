# V128 shell

Mecum Indy 2025 S341 exterior photos 5 and 9 at https://www.mecum.com/lots/1144589/1989-batmobile/ show a thin edge returning from the arch across the pipe recess and down into the lamp pods. The fit to perspective photographs is approximate. The vent banks, afterburner and lamps keep their coordinates.

V127 froze the entire band beyond absolute Y22.5. That also froze part of the valley. V128 smooths the trunk side of the valley from X36 to X61 below absolute Y24.38 and reshapes the low return from X94 out to the stop lamp housings. The protection test freezes all triangles reaching absolute Y24.8 before X88, the rear wing above Z16.3 beyond absolute Y22.5, and everything beyond absolute Y31.8. All 480,023 protected records match V127. The crown uses a cubic between the vent banks and nozzle arch. See results for the 0.25 mm longitudinal samples.

Only the shell changes. Keep the V116 orientation and mounting hardware. Inspect support access under the lip and the inherited underside warning near (80.67, −23.92, 2.34). No new intersection detected. Clearance tolerance 0.0001 cubic mm. Physical fit and finish remain untested.

Source main 1709921a56fecfe8dbb330182e55c82854e103b0. From the root run python tools128/apply.py with out/V127-shell.stl for an exact rebuild. For design changes use python tools128/body.py then python tools128/check.py with V124-chassis.stl, V123-hatch.stl and V113-box.stl in out. Use V127 dependencies. Run blender -b -P tools128/model.py for the editable mesh and intersection check, bash tools128/preview.sh for rear views and bash tools128/inspect.sh for flat-shaded comparisons.
