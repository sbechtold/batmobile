# 08 · Rear deck and afterburner

## V145 • Rear corner return

[Shell notes](../tools145/README.md) · [Checks and hashes](../tools145/results.txt) · [Sections](../tools145/sections.txt)

Replace the shell only. Discard V144 and rebuild the return beside the exhaust on V143. The original depth between lamps is restored. Both revised corners mirror exactly. Sampled optics, V124 chassis fit and four padded tire sweeps passed. No new Blender intersections. Inspect the existing underside warning and lamp overhangs before printing. No physical print test.

## V144 • Taillight surrounds

[Shell notes](../tools144/README.md) · [Checks and hashes](../tools144/results.txt) · [Sections](../tools144/sections.txt)

Replace the shell only. Both stacked lamps now share a rounded surround that flows into the quarter and the edge of the exhaust recess. Depths estimated from Mecum exterior views 3 and 5. Exact mirrored patches, unchanged sampled optics, V124 chassis fit and four padded wheel sweeps verified. No new Blender intersections. Inspect the existing underside warning and lamp overhangs in the slicer. No physical print test.

## V130 • Lower rear panel

[Shell notes](../tools130/README.md) · [Checks](../tools130/results.txt)

Replace the shell only. A flat inset panel and concentric opening replace the uneven surface below the rear lip. Afterburner and four tailpipes unchanged. Single solid, protected geometry and static fit checks passed. Inspect the first layer, nozzle gap and inherited underside warning before printing.

## V129 • Rear deck profile below the vents

[Shell notes](../tools129/README.md) · [Checks](../tools129/results.txt)

Replace the shell only. Lowered the raised areas by up to 1.97 mm. Fins, vents, nozzle and lower lip unchanged. Checked 69 sections and static fit against V124 chassis, V123 hatch and V113 box. One inherited underside warning remains. Check the slicer and physical print.

## V128 • Trunk valley, crown and lower edge

[Shell notes](../tools128/README.md) · [Checks](../tools128/results.txt)

Replace the shell only. Smoothed the inner trough beside each wing, lowered the crown about 1 mm and thinned the lower edge over the exhaust pipes. The wing surfaces, vent banks, nozzle and lamps remain fixed. Static chassis and battery checks passed. No new intersections. Inspect the inherited underside warning and the lip overhang before printing.

## V127 • Smooth trunk and afterburner transition

[Shell notes](../tools127/README.md) · [Checks](../tools127/results.txt)

Replace only the shell. Rebuilt the shoulders from V125 with a gentler taper and a continuous slope toward the nozzle. All 512,519 protected triangle records match V126 exactly. Vent coordinates unchanged. Single solid, static chassis and battery checks passed. The inherited underside intersection warning remains. Inspect the slicer preview and test physical fit.

## V126 • Rounded rear deck shoulders

[Shell notes](../tools126/README.md) · [Checks](../tools126/results.txt)

Shell only. Rounded the flat regions alongside the exhaust and smoothed the transition below the V125 louvers. Locked both fins and roots. The protected triangles match V125 byte for byte. Single solid and static fit checks passed with V124 chassis, V123 hatch and V113 box. One inherited underside intersection warning remains. Inspect slicing and fit on the print.

## V125 • Higher rear deck louvers

[Shell notes](../tools125/README.md) · [Checks](../tools125/results.txt)

Use V125 for the higher vent layout with V124 chassis, V123 hatch and V113 box. Both six-slot banks move 8 mm toward the cockpit. Single solid and static fit checks passed. No new nonadjacent triangle intersections detected. One unchanged underside warning remains from V116. Check slicer preview and physical fit.

## V50 exterior study

Thin the visible arch above the afterburner while retaining the separate nozzle, lamps, outlets and continuous intake crown. See cad/study50 for radial taper and limits.

## V49 exterior study

Use a domed quarter that rolls around the lamp housings and flows into the wing. Retain the V48 center deck, louvers, afterburner, lamps and exhaust components. Recheck the rebuilt quarter against the tires before production.

## V48 exterior study

Round the shoulders above the lights and blend the canopy toward the rear arch. Keep the existing afterburner, lamps, outlets and lower trim in place.

## V44 exterior study

Use the donor rear deck, paired vents, lamp housings and exhaust. Blend the V43 canopy out by X 65.

## V33 current design

Carry the intake into a descending spine. Include paired vents, central exhaust, four outlets and stacked lamps.

[Generation and checks](../cad/reset33/README.md)

## V32 history

Preserve the rear vents and afterburner while smoothing the deck.

[Generation and checks](../cad/fair32/README.md)

## V31 history

Recess the deck outline around the paired vents. Taper the tail shoulders toward the nozzle.

[Geometry and checks](../cad/form31/README.md)

## Design and interfaces

Use one falling center contour from the intake to the afterburner. Loft targets at X30, 57, 83 and 104 are Z53, 43.5, 35 and 29.1 before blending. Preserve two banks of six curved vents, round center nozzle, paired lower pipes per side and stacked tail lamps.

## V24 revision

V24 uses two mirrored banks of six raised curved louvers on 3 mm pitch with up to 1.68 mm relief. Keep the web below each vent solid and the edges separate. Avoid broad smoothing after adding relief.

[Current geometry and checks](../cad/detail24/README.md)

## V26 revision

Replace the original loft targets with a single 193 mm radius arc from X29 Z54.46 to X107 Z28.32 along Y0. Carry both vent banks with the deck. Check a strictly falling profile at 0.25 mm spacing with under 0.10 mm vertical deviation from the chosen arc.

[Profile generation and checks](../cad/detail26/README.md)

## Acceptance checks

Inspect the center section for a second hump and verify the underside clears the rear axle. Keep the nozzle and lights integral to the shell.

## CAD source

[rev7/cosmetic-v21/build_v21.py](../cad/rev7/cosmetic-v21/build_v21.py) · [Component index](README.md)
