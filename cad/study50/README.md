# V50 · OBJ rear sweep and thinner deck lip

Build the private V47 and V48 Blender studies in build/m47 and build/m48. Retain the V49 renders in build/m49 for comparison only. Run `sh cad/study50/run.sh /path/to/reference.png` from the project root with the original 1920 × 1280 rear photo, Blender 4.3 and ImageMagick. Keep the model, images and photograph private.

V48 supplies the continuous central intake surface. The original OBJ rear quarter vertices come from the V47 mesh, before V48 introduced the flare. A single height-dependent rake preserves the longitudinal sweep and local recesses deepen the three scallops between the four tips. The outer shoulder is faired with a fixed lip. The two V49 replacement quarters are omitted entirely.

RIM reports a design offset at 12 mm radius from the exhaust axis where the taper has full weight. The rolled deck surface moves inward by 52 percent of the excess above 9.7 mm there. This is cosmetic relief, not a wall thickness. LIP measures the maximum coordinate change from the donor within 18.8 mm of the rear axle in XZ and beyond 30 mm from the center plane. Only deck and body vertices change from V48. This remains an overlapping visual study requiring solid integration, clearance and wall checks for production.

### Reference audit

Run `sh cad/study50/audit.sh /absolute/path/to/source.obj /absolute/path/to/rear.png` with the original private OBJ and 1920 × 1280 reference. Uses common orthographic cameras and neutral material. The photograph is cropped for context and has different perspective. The OBJ is rotated, translated and uniformly scaled to the 139 mm wheelbase. No vertex shaping is applied. Positive-side fin projections use rear-facing rays at 0.1 mm lateral spacing over X 52–135. The wheel lip check in V50 only checked a subset of vertices. It cannot establish the smoothness of the fender above them.
