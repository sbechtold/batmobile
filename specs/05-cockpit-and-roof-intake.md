# 05 · Cockpit and roof intake

## V150 • Wider cowl vent dividers

[Shell notes](../tools150/README.md) · [Checks and hashes](../tools150/results.txt) · [Divider measurements](../tools150/lips.txt)

Replace only the shell. Fit 16 slots per side with 0.55 mm dividers inside the V149 footprint, preserving the curve and depth. All 975,750 triangles outside the vent patches match V149 byte for byte. Symmetry, watertightness, V124 fit and four padded wheel sweeps passed. Inspect the dividers and existing underside overlap in layer preview. Physical print pending.

## V149 • Windshield base vents

[Shell notes](../tools149/README.md) · [Checks and hashes](../tools149/results.txt) · [Sections](../tools149/sections.txt)

Replace only the shell. The overhead reference informed two mirrored banks of 19 short longitudinal recesses. Each measures 0.94 mm deep at center. Preserve the central strip and surrounding panels. A single watertight solid, exact patch symmetry, V124 fit and all padded wheel sweeps passed. Inspect the 0.396 mm lands and inherited underside overlap in layer preview. No physical print yet.

## V148 • Body surface below the canopy

[Shell notes](../tools148/README.md) · [Checks and hashes](../tools148/results.txt) · [Sections](../tools148/sections.txt)

Replace only the shell. Smooth the two body strips beside the canopy while keeping the seam path and V147 glazing. Across 133 measured sections the largest unwanted rise fell from 0.253 mm to zero. Exact reflected patches, single watertight solid, V124 chassis fit and four padded wheel sweeps passed. Check the existing underside warning and finish in layer preview. No physical test print.

## V147 • Cockpit

[Shell notes](../tools147/README.md) · [Checks and hashes](../tools147/results.txt) · [Roof sections](../tools147/sections.txt)

Replace only the shell. Rebuild the two wraparound panes, sliding canopy seam, oval rear window pair, intake and two rows of cowl slots. Reduce transverse roof rise to 0.061 mm across the central 28 mm. Use Mecum exterior 1 and 2 for proportions and retain the earlier vent layout. The original interior and surrounding body remain fixed. Mirrored core, single watertight solid, V124 fit and all padded tire sweeps passed. Review the intake lip and inherited underside overlap in the slicer. Physical finish untested.

## V48 exterior study

Continue the intake crown into a smooth falling arc ending ahead of the rear louvers. Preserve the intake mouth and front glass.

## V46 exterior study

Preserve both rows of slots independently of the continuous surface. Terminate the new panel below the upper glass trim. Leave the roof and scoop in place.

## V45 exterior study

Keep the paired slots recessed independently of the surround. Round into the lower windshield while retaining the roof, scoop and upper glass.

## V44 exterior study

Keep the native V43 center glass, roof and intake triangles. Blend the perimeter to sampled OBJ heights. Preserve the donor hood, fenders and rear deck beyond the join.

## V43 exterior study

The broad hood now reaches full width about 34 mm ahead of the center glass datum. Add twin rows of recessed slots following the windshield arc, leaving the canopy and aft geometry definitions in place.

## V42 exterior study

Join the wings to the hood ahead of the glass. Both boundaries run parallel from X −31.5, about 16 mm before the center windshield datum. Preserve the existing glass, roof, side hardware and rear body. Compare the high view with V41 and measure the transverse arc.

## V41 exterior study

Retain the V40 glass and roof profile. Sweep the cowl along the lower windshield arc, rising over the last 13 mm to meet the cone and both shoulders. Review the overhead and high three-quarter views.

## V38 exterior study

Set the center windshield base at X −15.20, moving it aft 8.45 mm. Retain the split glass. Sweep the lower edge up to a rounded rear corner. Shape the roof into the scoop at X29.45 with a 51.3 mm crown at X33.5. Blend the fairing back into the existing deck by X62. Check the side silhouette against the same eight wheel-aligned photo landmarks as V37.

## V37 exterior study

Translate V36 windshield, glass, roof and intake down 4.3 mm together. Return to deck height from X33 to X83.

## V36 current design

Set the center glass transition to X −23.65 at hood height. Blend the lower windshield into the shallow shoulder minimum. Retain the split panes and roof scoop.

[Generation and checks](../cad/wing36/README.md)

## V35 history

Start the center windshield at X −24.8 at the hood datum and wrap it farther back on each side. Shape the lower edge on the rising glass. Retain two panes and the upper scoop.

[Generation and checks](../cad/wing35/README.md)

## V34 history

Bring the windshield base forward 3 mm to clear the high end of the bridge pocket. Retain the divided glass and roof intake.

[Generation and checks](../cad/shape34/README.md)

## V33 history

Define two recessed panes wrapping around a narrow divider. Round the upper intake into the descending tail.

[Generation and checks](../cad/reset33/README.md)

## V32 history

Use a tapered windshield transition and retain the divided glazing and roof opening.

[Generation and checks](../cad/fair32/README.md)

## V31 history

Round the windshield footprint, maintain a central divider, taper the raised roof and sweep the outer intake corners back.

[Geometry and checks](../cad/form31/README.md)

## V30 history

Move the high windshield surface rearward by up to 4.5 relative to the frame build. Recess the side glass up to 0.68 with a rising sill and tapered trailing edge.

[Generation and validation](../cad/profile30/README.md)

## Design and interfaces

Two windshield panes with one central divider, a low narrow canopy and a tapered roof. Preserve the recessed intake above the cockpit and its smooth transition to the rear deck. V21 refines the scoop and divider.

## V25 revision

Broaden the scoop at its base. Arch the crown, sweep the ends rearward and blend the outer corners locally. Keep a recessed closed back.

[Generator and validation](../cad/detail25/README.md)

## V26 revision

Tuck the upper intake lip back and fair its jambs into the canopy. The crown is the start of the single deck arc in spec 08. Keep the two windshield panes.

[Profile generation and checks](../cad/detail26/README.md)

## Acceptance checks

Review front and overhead renders. Reject extra window divisions, visible gaps in the roof scoop or interior ribs intruding into the arched cavity.

## CAD source

[rev4/refine_two_windows.py](../cad/rev4/refine_two_windows.py) · [Component index](README.md)
