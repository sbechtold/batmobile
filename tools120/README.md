# V120 GOTHAM GT 89 tires

Use the V118 ten-spoke wheels. Print two 26 mm fronts and two 30.25 mm rears. Both are 16 mm wide. For existing rims choose the snap STLs in TPU, flat face down, lettering up and outward. Keep the 0.10 mm radial bead preload. The aligned versions have a shared boundary for co-printing only. Never substitute the snap tires on the dual-material plate.

Start with a single front tire at 100% scale. For a 0.4 mm nozzle try 0.12 mm layers with a calibrated TPU profile and variable line widths. Inspect the small letters, sidewall, six key pockets and tread bridges before printing. The sidewall lettering stands 0.36 mm above the recessed band. The shoulder slots alternate between sides at 17 degrees. Each side has 18 cuts on the front and 21 on the rear. Nominal cutter depths are 0.78 and 0.98 mm. A continuous center rib runs between two channels.

After cooling check both beads, then spin by hand. Compare launches on the same clean floor under similar battery conditions. Check for slip at the rim and tread. Extra traction may increase torque at the bevel gear. Stop if it skips. No physical grip or durability test has been performed.

The tread area calculation sums triangles with all vertices within 0.005 mm of the outer radius over a full revolution. Actual contact depends on load and material. The shell test uses a circumscribed cylinder expanded radially and on each side by up to 0.5 mm. The full layout showed 0.00062 cubic mm overlap at the shared mesh boundary, below the 0.001 tolerance. Single-wheel models showed zero. These are unsliced models.

Extract the compressed assets with xz -dk. For a rebuild run bash tools120/run.sh then python tools120/package.py in the V118 production workspace at 06459b77fc40cf86407c9f20c70f6117388f5b7b with the restored V118 kits, assembly, wheel layouts and earlier release inputs available.
