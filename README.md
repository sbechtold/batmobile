# 1989 Batmobile · motorized print project

## V176 · Final print set · December 31

[Two gears for PETG-CF](kit176/V176-PETG-CF-Gears.3mf) · [Assembly and calibration](kit176/Drive.md) · [Kit and rebuild instructions](kit176/README.md)

Use the V174 shell, E chassis, F rear caps, I floating hex and sleeves, V175 narrow wheels, V95 front, V102 compound, V106 bicone and one V105 spring seat. The two-gear plate preserves all 6,060 and 4,438 triangles respectively. Assign PETG-CF to both models. The 43-entry offline kit passed source and output checks. The I axle showed initial improvement. Check printed backlash, loaded rolling and gear wear before extended use. The approved exterior is unchanged.


## December 31 • Trial I • V175 narrow rear wheels only

[Three-piece print kit](tools/rear-sleeves/narrow/Rear-I-Narrow.zip) · [Assembly](tools/rear-sleeves/narrow/START-HERE.md) · [Checks](tools/rear-sleeves/narrow/checks.txt)

Extend the Ø5.90 barrels 2.25 mm toward the V175 rims, leaving 0.15 mm exposed hex per side. Move H's notch another 0.050 mm toward the compound for a nominal +0.475 mm engaged gear offset. Retain H assembly order, E chassis, F caps, one V105 cup and the V106 gear. Travel is 0.30 mm with bearings seated outward and 0.20 mm centered. Verified mesh integrity, rim and shell clearance and 721 gear positions. Extreme modeled clearance is 0.019 mm. Bench check binding, flex and spring return before power. Kit SHA256 841f37ac3ba11101caa5596e30e58faca9b6827ee6edd37b4d880e179e9027f2.


## December 30 • Trial H • Floating hex and original V106

[Two sleeves and one shaft](tools/rear-sleeves/floating/Rear-H-2-Sleeves-Hex.zip) · [Assembly](tools/rear-sleeves/floating/START-HERE.md) · [Checks](tools/rear-sleeves/floating/final.txt)

Use with E chassis, F caps, original 14T gear, headless M2×3, Ø6 spring and only the gear-side V105 cup. The other spring end seats directly on the sleeve to clear the mount. The 34.20 mm bar has a Ø2.25 × 1.10 locator pocket 13.53 mm from the spring end. Travel is 0.30 mm with bearings seated outward, 0.20 centered and 0.10 inward. Engaged nominal gear offset +0.425. Verified closed parts, 3MF layout, shell envelope and 721 mesh samples. Confirm real spring compression, sliding fit, bearing seating and loaded engagement. Kit SHA256 971d88cf7d9e12a69c7efe55b979240452d9f00fbc2e19d0508a830b36ab4893.


## December 29 • Axle G for the E conversion

[Single replacement axle](tools/rear-sleeves/shift/Rear-Axle-G-14T-0.425mm.stl) · [Mesh checks](tools/rear-sleeves/shift/checks.txt)

Shift only the bicone +0.425 mm toward the compound gear to address skipping. Use existing E chassis and E or F caps. Print upright with the long hub down, a wide brim and the previous PETG fit settings. Check support placement and turn by hand before power. At 309 poses the minimum simulated unloaded clearance was 0.047 mm. Forced rotation reached flank interference in both directions at 78 sampled poses. Verify vertical layer strength and engagement under load physically. SHA256 d135e6cf9a5f80d5a969e795114530c4471b4ed0dfddcc375e904099c283b4a9.


## December 29 • Flat cap update F for conversion E

[Replacement pair](tools/rear-sleeves/flat/Flat-Bearing-Caps-F.zip) · [Printing](tools/rear-sleeves/flat/START-HERE.md) · [Checks](tools/rear-sleeves/flat/result.txt)

Use F in place of the two caps on the E plate. Raised ears provide a single flat bed contact face per cap with bearing cradles up. The original M2×8 seats, E chassis, axle, bearings and shell remain unchanged. Verified watertight parts, screw access, at least 0.344 mm nominal clearance above the new ears and 309 gear positions. Check screw recess bridges in slice preview and verify fit physically. ZIP SHA256 edb68767b0b3d793342aec03b534b3fbab9b283318c20bea93c94c7867be97d5.


## December 29 • Rear bearing conversion E • Physical trial

[Four-part print kit](tools/rear-sleeves/captive/MR106ZZ-Rear-Captive-E.zip) · [Assembly](tools/rear-sleeves/captive/START-HERE.md) · [CAD checks](tools/rear-sleeves/captive/result.txt)

Use E as a matched conversion for V174 with V175 wheels. Keep V102 and its cover. The V160-derived chassis and matching caps capture MR106ZZ outer rings on both faces at ±14.45 mm. The single Ø5.90 mm shaft includes the V106 tooth profile, flat inboard stops and hex ends. Remove the spring, cups, axle locks and separate bevel. Centered play is 0.15 mm, up to 0.25 mm with outer ring movement. Use four M2×8 cap screws and the two original wheel screws. Production parts remain available below.


## V175 • Narrow wheels for the V174 car

[Wheel kit](tools175/Batmobile-V175-Wheels.zip) · [H2D full set](tools175/V175-H2D-Wheels.3mf) · [Assembly and tests](tools175/README.md)

Replace components 15–18 together for 2 mm more inboard clearance per wheel. Use 14 mm PETG rims and 14.72 mm TPU tires, 26 mm front and 30.25 mm rear. Existing V95 axles seat 10 mm into the 4.30 mm hex sockets with the same M2×6 screws. Outer faces, screw seats, chassis and V174 shell stay fixed. The V174 complete kit below contains the previous wider wheels.

Closed mesh and axle checks passed. Dual-material overlaps were below 0.001 mm³ per job. Sampled nominal inner gaps are about 2.88 mm front and 2.89 mm rear. These estimates assume seated wheels and rigid parts. Test screw retention, rotation and loaded drag physically.

## V174 complete print release

[Download the complete V174 ZIP](https://github.com/sbechtold/batmobile/releases/download/v174/Batmobile-V174-Complete.zip) · [Checklist and verification](kit174/README.md)

Use the V174 body unchanged with the V160 chassis, V123 hatch, V113 box, V118 rims and V122 tires. Includes both wheel methods, H2D projects, CAD, hardware, assembly and calibration guides. Shell fit, battery removal, 4,320 bevel positions and package checks passed. Confirm the real pinion, spring, printed fits and clearances by hand. No exterior or part changes.

## V174 • Flat underside repair and M2 seat verification

[Build notes](tools174/README.md) · [Checks and hashes](tools174/results.txt)

Use V174 with the unchanged V160 chassis. Two mirrored Z0 patches were retriangulated within their existing boundaries. All non-bed triangle records match V173. Blender detected zero nonadjacent intersections. All six shell and two battery hatch insert pockets have Ø3.26 mm seats 3.45 mm deep with Ø2.39 mm tip relief to 5.68 mm total. Leave direct-thread pilots and clearance holes at their specified sizes. Chassis and padded wheel checks passed. Physical shell insert fit pending. Exterior changes require an explicit user request.

## V173 • Hood and inner fender joins

[Build notes](tools173/README.md) · [Checks and hashes](tools173/results.txt)

Smooth the shell behind the V172 cap joint on both sides. Freeze the cap, groove, sloped cut, turbine and headlamps. Use the V160 chassis. See the linked measurements for face angles, protected triangle checks, symmetry, fit and wheel clearance. Inspect the three inherited underside warnings in the slicer. Physical testing pending.

## V172 • Outer rim and rearward cap seam

[Build notes](tools172/README.md) · [Checks and hashes](tools172/results.txt)

Set the crown seam 4.65 mm behind the leading face and use a 0.46 mm round through the outer edge. Rebuild the band between them on both sides. Keep the sloping cut, turbine, lamps and V160 chassis interfaces unchanged. See the linked section, mesh, fit and clearance results. Inspect the lower groove and the inherited bed warnings before printing. Physical testing pending.

## V171 • Cap joint placement

[Build notes](tools171/README.md) · [Checks and hashes](tools171/results.txt)

Move the V170 front groove back to the cap joint shown in the side tracing. Keep the cone profile, sloped cut, headlamps and turbine fixed. Use the same V160 chassis. See the linked triangle, fit and clearance checks. Inspect the recessed joint and the three inherited bed warnings in the slicer. Physical testing pending.

## V170 • Continuous cone seam and thicker sloping face

[Build notes](tools170/README.md) · [Checks and hashes](tools170/results.txt)

Use V170 with the V160 chassis. Replace the intake band with a continuous recessed joint and a thicker face sloping inward to the turbine. Retain the lamp, turbine and mount interfaces. See the linked measurements for thickness, seam, mesh and clearance tests. Check the recessed seam, overhang and inherited bed flags before printing. Physical testing pending.

## V169 • Cone shape from front and side tracings

[Build notes](tools169/README.md) · [Checks and hashes](tools169/results.txt)

Use the V169 shell with the V160 chassis. Follow the annotated front outline for the broader shoulders and rounded bottom. Use the side outline to locate the hood seam at the upper return and advance the lower edge toward the lamp tips. Keep the turbine, lamps and mount layout fixed. See linked measurements for the reference proportions, clearances, mesh and symmetry checks. Inspect the lower return and inherited bed flags before printing. Physical test pending.

## V168 • Arch seam, intake flare and fender joins

[Build notes](tools168/README.md) · [Checks and hashes](tools168/results.txt)

Use V168 with the V160 chassis. Follow one arch over the hood and a continuous flare from the turbine seat into the front face. Taper the plan outline and adjust the recessed joins on both sides. Keep the turbine, spokes, lamps and mounting interfaces fixed. See the linked measurements for cross sections, reflection, mesh, chassis and wheel tests. Inspect the intake and existing bed flags in layer preview. No physical print test.

## V167 • Swept inlet rim and inner wing surfaces

[Build notes](tools167/README.md) · [Checks and hashes](tools167/results.txt)

Use V167 with the V160 chassis. Form one continuous inlet rim with a gradual flare from the throat. Use a common spline surface on the two recessed wing walls. Preserve the turbine, spokes, lamps and mounting interfaces. See the linked measurements for wall variation, reflection, watertightness, chassis and wheel tests. Inspect the intake and inherited bed flags in layer preview. Physical testing remains outstanding.

## V166 • Intake proportions and inner fender walls

[Build notes](tools166/README.md) · [Checks and hashes](tools166/results.txt)

Use the V166 shell with the V160 chassis. The white shell photograph guides the wider lower arc and closer alignment of the arch and lower return. Retain the overhead taper, cap seam, fan, lamps and mounting positions. Smooth both inner returns while holding the outer fender lines. Check the fit, wheel envelopes and local surface variation against V165. Inspect the intake and inherited bed flags in layer preview. No physical test.

## V165 • Wraparound intake cap

[Build notes](tools165/README.md) · [Checks and hashes](tools165/results.txt)

Use V165 with the V160 chassis. The white body reference guides a shallow cap over the hood with a recessed arch seam and a tight turn into the opening. Keep the shell printable as one part. Retain the lower point, rotor, lamps, vents and fenders. See the linked results for geometry, symmetry, fit and wheel checks. Inspect the arch overhang and inherited floor flags in layer preview. Physical printing remains untested.

## V164 • Continuous intake side profile

[Build notes](tools164/README.md) · [Checks and hashes](tools164/results.txt)

Pair the V164 shell with the V160 chassis. Use the overhead outline and bare body photograph as shape guides. Carry each intake side smoothly from the arch to the existing center tip. Retain the turbine, headlights and fender lines. Check watertightness, reflection across the XZ plane, chassis fit and four wheel envelopes. Review the lower rim and inherited underside flags in layer preview before printing. No physical print test.

## V163 • Single inner shoulder and tapered intake surround

[Build notes](tools163/README.md) · [Checks and hashes](tools163/results.txt)

Use the V163 shell with the V160 chassis. Follow the supplied plan view for the inner shoulder, wider upper intake and tapered lower outline. Use the bare body photo for the arch and the depth of the two returns. Retain the turbine, lights, vents and chassis interface. Review the lower rim and pre-existing underside flags in layer preview. No physical print test.

## H2D dual-material wheels · components 15–18

[Four-wheel 3MF](h2d-wheels/H2D-Wheels.3mf) · [Aligned STL pair](h2d-wheels/H2D-Aligned-STLs.zip) · [Print guide](h2d-wheels/PRINT.md)

V118 PETG rims and V122 aligned TPU tires share a 40 mm center spacing. No geometry or axle changes. Two 26 mm fronts and two 30.25 mm rears.

## V162 • Inner shoulder bevel and front cone seam

[Build notes](tools162/README.md) · [Checks and hashes](tools162/results.txt)

Use the V162 shell with the V160 chassis. Carry a shared rounded bevel along the inner shoulders toward the lamps. Reduce the broad roll above the intake and define the upper cone seam below the swept vents. Retain the turbine, lamp faces, cockpit, outer fenders and mounting layout. Check seam resolution and bed contact in the slicer. No physical print test.

## V161 • Hood vents, cover seams and intake transition

[Build notes](tools161/README.md) · [Checks and hashes](tools161/results.txt)

Use the V161 shell with the V160 chassis. Renew the central crown, taper the center bead into the enclosure and define two curved slots per side. Both inset covers have six louvers and a rounded end with latch relief. Preserve the V160 rotor, stays, headlights, fender contours, cowl vents, canopy and mount geometry. Check the fine blind recesses and the pre-existing bed contact flags in layer preview. Physical print pending.

## V160 • Recessed fender returns and relocated front fasteners

[Build notes](tools160/README.md) · [Checks and hashes](tools160/results.txt) · [Sections](tools160/sections.txt)

Use the V160 shell and chassis together. Both fender returns now curve back to the bottom edge. Remove the front chassis ears and relocate both M2 axes from X −95, Y ±23 to X −82.5, Y ±7.25 mm. Keep the other four axes, turbine, lamps and running gear. Static fit and padded tire checks passed. Check first layers, support access, post strength and insert fit on the physical print.

## V159 • Single lower intake edge and fender transitions

[Shell notes](tools159/README.md) · [Checks and hashes](tools159/results.txt) · [Chassis fit](tools159/fit.txt)

Replace only the shell. Carry the intake to one continuous lower edge and smooth both inner fenders and the transition into the hood. Retain the V124 chassis, mounts, headlights, rotor and stays. Chassis fit, tire clearance and watertightness passed. Check supports, first layer and the inherited rear underside overlap in layer preview. No physical print test.

## V158 • Turbine enclosure and inner fender channels

[Shell notes](tools158/README.md) · [Checks and hashes](tools158/results.txt) · [Chassis fit](tools158/fit.txt)

Replace only the shell. Use the supplied bare body photo to guide the outer intake lip, lower enclosure wall, paired channels and hood transition. Preserve the V157 turbine assembly, lamp openings and bumper ends. Keep the V124 chassis perimeter and front mount axes at X −95, Y ±23 mm. Check the revised underside, intake supports and inherited rear overlap in layer preview. Physical print pending.

## V157 • Bed-side bevel and bumper ends

[Shell notes](tools157/README.md) · [Checks and hashes](tools157/results.txt) · [Lower contours](tools157/sections.txt)

Replace only the shell. Continue the lower wheel-side bevel around the bumper, turning into each inner wall beside the intake. Keep the upper brim outside the end transition, the lights and the turbine assembly. Check both sides for symmetry, chassis fit and four padded wheel clearances. Review first-layer contact at the revised perimeter and the previous underside overlap at the rear in the slicer. Physical print pending.

## V156 • Lower front fender brim

[Shell notes](tools156/README.md) · [Checks and hashes](tools156/results.txt) · [Sections](tools156/sections.txt)

Replace only the shell. Carry the side brim around both corners under the V155 lamps, retaining the side panels, vents, lights, intake and print base. The measured crest ranges from 2.80 to 2.975 mm above the base. Exact reflection, watertightness, chassis clearance and four padded wheel sweeps passed. No new intersections. Check the inherited rear underside overlap in the slicer. Physical print pending.

## V155 • Headlight corners

[Shell notes](tools155/README.md) · [Checks and hashes](tools155/results.txt)

Use the V153 wrap as the reference on both sides. Carry the curved lamp recess into the side with a rounded edge, restore the inside return and remove the projecting lower ledge. Keep the V154 intake, turbine supports, hood and side slots. Replace only the shell. Mirror, mesh, chassis and four tire clearance checks are recorded with the generator. The inherited rear underside overlap still needs slicer review. Physical print pending.

## V154 • Front fascia and turbine surround

[Shell notes](tools154/README.md) · [Checks and hashes](tools154/results.txt)

Replace only the shell. Keep the V153 rotor, spinner, hood panels and wheel openings. Use one upper and two lower stays, a rolled intake narrowing at its base, recessed lamps and a continuous lower return into each side. Check the intake supports, lamp recesses and the inherited rear underside overlap in layer preview before printing.

## V153 • Front wheel openings and lower fender join

[Shell notes](tools153/README.md) · [Checks and hashes](tools153/results.txt) · [Wheel sections](tools153/sections.txt)

Replace only the shell. Use a continuous rounded rim, remove the inner wall step and carry the lower fender into the rocker behind each front wheel. The 30.724 mm opening and V152 headlight transitions stay fixed. Exact mirror symmetry of the repairs, watertightness, chassis fit and four padded tire sweeps passed. Check arch supports and the inherited underside overlap in layer preview. Physical finish untested.

## V152 • Fender line above the headlights

[Shell notes](tools152/README.md) · [Checks and hashes](tools152/results.txt) · [Sections](tools152/sections.txt)

Replace only the shell. Extend the V151 outer fender line smoothly into each lamp wrap. Preserve the hood and lamp faces. Both patches mirror exactly and 1,162,196 outside triangles match V151 byte for byte. The shell passed watertightness, V124 chassis fit and four padded wheel sweeps. Check the existing underside overlap in layer preview. Physical print pending.

## V151 • Front fenders and side details

[Shell notes](tools151/README.md) · [Checks and hashes](tools151/results.txt) · [Wheel sections](tools151/sections.txt)

Replace only the shell. Follow the original shell and overhead reference for the fender shoulder, three angled slots and mechanical recess. The straight legs measure 30.724 mm across at all nine sampled depths. Both outer patches mirror exactly. A small difference in underside triangulation stays below Z 0.031 mm. Keep the hood, cockpit, tail, rear quarters and nose beyond the wrap on V150. The shell passed watertightness, V124 fit and four padded wheel sweeps. Check the inherited underside overlap, thin relief and arch supports in layer preview. No physical print yet.

## V150 • Wider cowl vent dividers

[Shell notes](tools150/README.md) · [Checks and hashes](tools150/results.txt) · [Divider measurements](tools150/lips.txt)

Replace only the shell. Fit 16 slots per side with 0.55 mm dividers inside the V149 footprint, preserving the curve and depth. All 975,750 triangles outside the vent patches match V149 byte for byte. Symmetry, watertightness, V124 fit and four padded wheel sweeps passed. Inspect the dividers and existing underside overlap in layer preview. Physical print pending.

## V149 • Windshield base vents

[Shell notes](tools149/README.md) · [Checks and hashes](tools149/results.txt) · [Sections](tools149/sections.txt)

Replace only the shell. The overhead reference informed two mirrored banks of 19 short longitudinal recesses. Each measures 0.94 mm deep at center. Preserve the central strip and surrounding panels. A single watertight solid, exact patch symmetry, V124 fit and all padded wheel sweeps passed. Inspect the 0.396 mm lands and inherited underside overlap in layer preview. No physical print yet.

## V148 • Body surface below the canopy

[Shell notes](tools148/README.md) · [Checks and hashes](tools148/results.txt) · [Sections](tools148/sections.txt)

Replace only the shell. Smooth the two body strips beside the canopy while keeping the seam path and V147 glazing. Across 133 measured sections the largest unwanted rise fell from 0.253 mm to zero. Exact reflected patches, single watertight solid, V124 chassis fit and four padded wheel sweeps passed. Check the existing underside warning and finish in layer preview. No physical test print.

## V147 • Cockpit

[Shell notes](tools147/README.md) · [Checks and hashes](tools147/results.txt) · [Roof sections](tools147/sections.txt)

Replace only the shell. Rebuild the two wraparound panes, sliding canopy seam, oval rear window pair, intake and two rows of cowl slots. Reduce transverse roof rise to 0.061 mm across the central 28 mm. Use Mecum exterior 1 and 2 for proportions and retain the earlier vent layout. The original interior and surrounding body remain fixed. Mirrored core, single watertight solid, V124 fit and all padded tire sweeps passed. Review the intake lip and inherited underside overlap in the slicer. Physical finish untested.

## V146 • Outside shoulder line

[Shell notes](tools146/README.md) · [Checks and hashes](tools146/results.txt) · [Sections](tools146/sections.txt)

Replace the shell only. Narrow the bevel above the quarter louvers up to the unchanged fin root. Both patches reflect exactly. The maximum measured adjustment is 0.321 mm. V124 fit and all four padded wheel sweeps passed. No new Blender intersections. Check the edge and existing underside warning in the slicer. No physical print test.

## V145 • Rear corner return

[Shell notes](tools145/README.md) · [Checks and hashes](tools145/results.txt) · [Sections](tools145/sections.txt)

Replace the shell only. Discard V144 and rebuild the return beside the exhaust on V143. The original depth between lamps is restored. Both revised corners mirror exactly. Sampled optics, V124 chassis fit and four padded tire sweeps passed. No new Blender intersections. Inspect the existing underside warning and lamp overhangs before printing. No physical print test.

## V144 • Taillight surrounds

[Shell notes](tools144/README.md) · [Checks and hashes](tools144/results.txt) · [Sections](tools144/sections.txt)

Replace the shell only. Both stacked lamps now share a rounded surround that flows into the quarter and the edge of the exhaust recess. Depths estimated from Mecum exterior views 3 and 5. Exact mirrored patches, unchanged sampled optics, V124 chassis fit and four padded wheel sweeps verified. No new Blender intersections. Inspect the existing underside warning and lamp overhangs in the slicer. No physical print test.

## V143 • Lower quarter bevel

[Shell notes](tools143/README.md) · [Checks and hashes](tools143/results.txt) · [Sections](tools143/sections.txt)

Replace shell only. Continue the wheel opening bevel along both lower quarter edges into the vent corner and lower taillight surround. Retain the wheel openings and upper body. Watertight mesh, V124 fit and all four padded tire sweeps passed. Inspect first layers and the inherited underside intersection in layer preview. Physical print untested.

## V142 • Single rear quarter crease

[Shell notes](tools142/README.md) · [Checks and hashes](tools142/results.txt) · [Sections](tools142/sections.txt)

Replace shell only. Smooth the secondary fold on both quarters while preserving the main crease vertices, wheel openings, vents, fins and trunk. Watertight mesh, V124 chassis fit and four padded wheel sweeps passed. Inspect the inherited underside intersection in layer preview. Physical print untested.

## V141 • Upper and lower quarter curves

[Shell notes](tools141/README.md) · [Checks and hashes](tools141/results.txt) · [Sections](tools141/sections.txt)

Replace shell only. Refit the upper and lower quarter curves against V139, keeping the crease and easing it into the tail. Preserve wheel openings, vents, trunk and fins. Watertight mesh, chassis fit and four padded wheel sweeps passed. Inspect the inherited underside intersection in layer preview. Physical print untested.

## V140 • Rear quarter crease

[Shell notes](tools140/README.md) · [Checks and hashes](tools140/results.txt) · [Sections](tools140/sections.txt)

Replace shell only. A mirrored crease continues over the rear wheel toward the lamps. V139 wheel openings, vents, fins and trunk stay fixed. Watertight mesh, chassis fit and four padded wheel sweeps passed. Inspect the inherited underside intersection in layer preview. Physical print untested.

## V139 • Rear quarter and wheel opening

[Shell notes](tools139/README.md) · [Checks and hashes](tools139/results.txt) · [Sections](tools139/sections.txt)

Shell study only. Both quarters now have a continuous width curve and matching outer wheel well walls. The six V138 slots, fins and trunk stay fixed. Watertight mesh, chassis and padded wheel clearances passed. Check the arch bases and existing underside intersection in layer preview. Physical fit and finish untested.

## V138 • Side louvers

[Shell notes](tools138/README.md) · [Checks and hashes](tools138/results.txt)

Replace shell only. Six mirrored blind slots per side follow the intake with a common outboard edge. V137 shoulder, trunk and fins retained. Watertight mesh, V124 fit and four padded wheel sweeps passed. Inspect thin webs and the inherited underside intersection in the slicer. Physical print untested.

## V137 • Shoulder and vent lip

[Shell notes](tools137/README.md) · [Checks and hashes](tools137/results.txt) · [Sections](tools137/sections.txt)

Replace the shell only. Rebuild the vent edge and crown together to reduce the hollow introduced in V136. Across eight sections the maximum distance below the endpoint chord fell from 1.47 to 0.10 mm. Preserve the slots, wheel openings, tail, fins and trunk. Both patches mirror exactly. One watertight solid passed V124 fit and four wheel checks with 0.5 mm padding. One inherited underside intersection remains. Inspect in layer preview. Physical fit untested.

## V136 • Vent corner

[Shell notes](tools136/README.md) · [Checks and hashes](tools136/results.txt)

Replace the shell only. Bring the shoulder and vent edge to a tighter point above the outer end of the top louver, using Mecum exterior 1 as a visual reference. V135 slots, wheel openings, fins, trunk and lamp area stay fixed. All 14,195 revised triangles per side mirror exactly. One watertight solid passed V124 fit and all four wheel checks with 0.5 mm padding. One inherited underside intersection remains. Check the point in layer preview. Physical fit untested.

## V135 • Rear quarter return

[Shell notes](tools135/README.md) · [Checks and hashes](tools135/results.txt)

Replace the shell only. A single crease turns down behind the vents, with a smoother sweep toward the lamps. Keep fins, trunk, wheel openings, vents and lamps fixed. All 22,357 revised triangles per side mirror exactly. One watertight solid passed V124 fit and all four wheel checks with 0.5 mm padding. One inherited underside intersection remains. Inspect the layer preview before printing. Physical fit untested.

## V134 • Rear quarter body lines

[Shell notes](tools134/README.md) · [Checks and hashes](tools134/results.txt)

Replace the shell only. A short fold above the vents and a longer arc over the wheel restore definition on the V133 shoulder. The shape follows the Mecum photos by eye. Keep the fins, wheel openings, trunk and tail fixed. The 10,742 revised faces on each side mirror exactly. One watertight solid passed the V124 fit and all four wheel checks with 0.5 mm padding. No new intersections. Check the inherited underside warning and surface finish in the slicer. Physical fit untested.

## V133 • Shoulder above the side vents

[Shell notes](tools133/README.md) · [Checks and hashes](tools133/results.txt) · [Sections](tools133/sections.txt)

Replace the shell only. The shoulder rises smoothly from the vent brow toward the fixed fin. Keep the V132 wheel openings, fins, trunk and vents. All six longitudinal sections show less variation in slope. Mirrored edits, one watertight solid, V124 chassis fit and four wheel checks with 0.5 mm padding passed. One inherited underside intersection remains. Check the layer preview before printing. Physical fit untested.

## V132 • Outer rear quarter

[Shell notes](tools132/README.md) · [Checks and hashes](tools132/results.txt) · [Sections](tools132/sections.txt)

Replace the shell only. Follow the Mecum exterior photograph for a longer rise above the grille and reduce the body crown under the fin. Keep V131 fins, deck, inner arches and rear panel. The arch crown opens only 0.05 mm over the last 4 mm measured. Mirrored edits, one watertight solid, V124 fit and four wheel checks with 0.5 mm padding passed. Inspect the inherited underside intersection and arch supports before printing. Physical fit untested.

## V131 • Rear quarters and wheel wells

[Shell notes](tools131/README.md) · [Checks and hashes](tools131/results.txt)

Replace the shell only. Mirrored wheel wells have straight legs, a consistent arch and a flared edge. The shoulder rises from the grille with a smaller bump below the fin. Preserve the V130 fins, trunk, vents and rear fascia. One watertight solid passed V124 chassis fit and all four wheel clearance checks with 0.5 mm padding. One inherited underside intersection remains. Check layer preview, wheel rotation and support removal before accepting the print.

## V130 • Lower rear panel

[Shell notes](tools130/README.md) · [Checks](tools130/results.txt)

Replace the shell only. A flat inset panel and concentric opening replace the uneven surface below the rear lip. Afterburner and four tailpipes unchanged. Single solid, protected geometry and static fit checks passed. Inspect the first layer, nozzle gap and inherited underside warning before printing.

## V129 • Rear deck profile below the vents

[Shell notes](tools129/README.md) · [Checks](tools129/results.txt)

Replace the shell only. Lowered the raised areas by up to 1.97 mm. Fins, vents, nozzle and lower lip unchanged. Checked 69 sections and static fit against V124 chassis, V123 hatch and V113 box. One inherited underside warning remains. Check the slicer and physical print.

## V128 • Trunk valley, crown and lower edge

[Shell notes](tools128/README.md) · [Checks](tools128/results.txt)

Replace the shell only. Smoothed the inner trough beside each wing, lowered the crown about 1 mm and thinned the lower edge over the exhaust pipes. The wing surfaces, vent banks, nozzle and lamps remain fixed. Static chassis and battery checks passed. No new intersections. Inspect the inherited underside warning and the lip overhang before printing.

## V127 • Smooth trunk and afterburner transition

[Shell notes](tools127/README.md) · [Checks](tools127/results.txt)

Replace only the shell. Rebuilt the shoulders from V125 with a gentler taper and a continuous slope toward the nozzle. All 512,519 protected triangle records match V126 exactly. Vent coordinates unchanged. Single solid, static chassis and battery checks passed. The inherited underside intersection warning remains. Inspect the slicer preview and test physical fit.

## V126 • Rounded rear deck shoulders

[Shell notes](tools126/README.md) · [Checks](tools126/results.txt)

Shell only. Rounded the flat regions alongside the exhaust and smoothed the transition below the V125 louvers. Locked both fins and roots. The protected triangles match V125 byte for byte. Single solid and static fit checks passed with V124 chassis, V123 hatch and V113 box. One inherited underside intersection warning remains. Inspect slicing and fit on the print.

## V125 • Higher rear deck louvers

[Shell notes](tools125/README.md) · [Checks](tools125/results.txt)

Use V125 for the higher vent layout with V124 chassis, V123 hatch and V113 box. Both six-slot banks move 8 mm toward the cockpit. Single solid and static fit checks passed. No new nonadjacent triangle intersections detected. One unchanged underside warning remains from V116. Check slicer preview and physical fit.

## V124 • Continuous battery hatch insert supports

[Chassis and print notes](tools124/README.md) · [Checks](tools124/results.txt)

Replace only the chassis. Keep the V123 hatch and V113 box. Filled four 7.5 mm gaps between insert bosses and posts and restored the Ø1.64 mm post pilots through the rail. Single solid, shell clearance at additions, wire routes, box, battery travel, hatch removal and fastener checks passed. Verify bridges, fit and screw grip on the print.

## V123 • Wider battery hatch tabs

[Print and build notes](tools123/README.md) · [Checks](tools123/results.txt)

Replace the chassis and hatch together. Keep the V113 battery box and V122 tires. The new tabs leave 2 mm beyond each M2 screw recess. Static clearance, battery withdrawal, tool access, wiring and mesh checks passed. Test printed bridges, insert fit and durability physically.

## V122 • Plain rounded sidewalls

[Print and build notes](tools122/README.md) · [Checks](tools122/results.txt)

Replace only the tires on the V118 ten-spoke rims. No lettering or test ring. The crown projects 0.72 mm past the rim, for 16.72 mm overall width. Diameters remain 26 and 30.25 mm. V116 shell, V113 chassis and drivetrain unchanged. The wheel envelopes cleared the shell with 0.5 mm margin. Snap and aligned meshes passed checks. Slicing and physical fit remain unverified.

## V121 • Rounded sidewalls and larger lettering

[Print and build notes](tools121/README.md) · [Checks](tools121/results.txt)

Replace only the tires on the V118 ten-spoke rims. V116 shell, V113 chassis and drivetrain unchanged. Try the front sidewall test ring first. All glyphs passed the 0.42 mm geometric line check. The wheel envelopes cleared the shell with 0.5 mm margin. Slicer paths, printed detail, fit and grip still require testing.

## V120 • GOTHAM GT 89 tires

[Print and build notes](tools120/README.md) · [Checks](tools120/results.txt)

Replace the tires only. Keep V118 ten-spoke rims, V116 shell, V113 chassis, V95 axles, V102 compound and V106 rear gear. Use 26 mm fronts and 30.25 mm rears with lettering outward. Both bead options passed geometry checks. The shell cleared a 0.50 mm expanded wheel envelope on all four corners. Floor grip, slicing and fit need physical verification.

## Current build • V118 ten-spoke bowl restored

Use the [V118 rim and wheel layouts](tools118/README.md) on all four wheels. The five-spoke V119 variant below is retired. Use the original V118 kits from ac33432e12007e64695b65e85d3a2376e39ddb37. Both archive manifests passed verification. All 19 other STLs match V119 byte for byte. The V116 shell, V113 chassis and drivetrain remain unchanged. [Nominal fit checks](tools118/results.txt) passed. Physical fit still needs testing.

## V119 • Concave five-spoke rims

[Print and build notes](tools119/README.md) · [Checks](tools119/results.txt)

Replace four rims only. Keep the V116 shell, V113 chassis, V95 axles, V102 compound and V106 rear gear. Five broad spokes with 0.78 × 0.42 mm channels surround the raised boss. Triangular pockets have closed backs. Both tire sizes and aligned layouts passed nominal mesh checks. Hex B and M2 seats unchanged. Verify slicing and fit physically.

## V118 • Concave ten-spoke rims

[Print and build notes](tools118/README.md) · [Checks](tools118/results.txt)

Replace four rims only. Keep the V116 shell, V113 chassis, V95 axles, V102 compound and V106 rear gear. Ten spokes curve into a bowl 3.36 mm below the center boss. Both tire sizes and aligned layouts passed nominal mesh checks. Hex B and M2 seats unchanged. Verify slicing and fit physically.

## V117 • Domed ten-spoke rims

[Print and build notes](tools117/README.md) · [Checks](tools117/results.txt)

Replace four rims only. Keep the V116 shell, V113 chassis, V95 axles, V102 compound and V106 rear gear. Ten radial spokes follow a convex face over a continuous web. Relief is 1.45 mm. Both tire sizes and aligned layouts passed nominal mesh checks. Hex B and M2 seats unchanged. Verify slicing and fit physically.

## V116 • Smoothed shell cavity

[Print and build notes](tools116/README.md) · [Checks](tools116/results.txt)

Only replace the shell. The front transition, cockpit and rear shoulder now use continuous sections. V115 rims, V113 chassis, switch and drive unchanged. Static clearances and mesh checks passed. Verify supports and fit on the printer.

## V115 print kits

Open `00 START HERE.txt` in either kit. The STL Kit has the print checklist, build guide and all 23 STLs grouped by assembly. Choose one wheel layout. The Full Kit adds H2D projects, renders, CAD and engineering records. No geometry changed. Run `python tools115/organize.py` after `python tools115/package.py` from the repository root. The organizer checks both archives against the original part hashes and unpacks the aligned wheels.

## V115 • Straight shell posts and deep-dish wheels

[Print notes](tools115/README.md) · [Checks and hashes](tools115/results.txt)

Use the V115 shell and four common V115 rims with the V113 chassis, battery box and hatch. V114 remains a bearing study. The middle mounting posts extend to the roof. The rear taper reduces the local 32° projected area from 914 to 482 mm². Modeled body plastic rises about 0.9% before support. The new dish has seven curved slots, a raised center post and the same M2×6 recess, 1.70 mm screw web, hex socket and tire keys. Static mesh and fit checks passed. Confirm slicing, support extraction, screw retention and load capacity with real parts.

## V113 • Enclosed battery box

[Build and wiring](tools113/README.md) · [Checks](tools113/results.txt)

Print the V113 box, chassis and hatch together. The connected battery length is 51 mm including its plug, correcting V112's 57 mm assumption. Pocket 52 × 27 × 17.6 with one 4.8 mm wire slot. Box post Y ±18.90 and hatch insert Y ±17.85. Keep V109 shell, V112 switch location and existing drive. Static checks passed with 1.6 mm leads and a 7.11 mm box to motor gap. Verify print and lead fit physically.

## V112 • Battery and motor lead clearance

[Build and wiring](tools112/README.md) · [Checks](tools112/results.txt)

Print the V112 chassis, hatch and open-ended bucket. Battery moves from X −28.50 to −31.80 and switch and riser from −61 to −63.10. Snap-to-can gap increases from 3.26 to 6.56 mm. Keep V109 body and V106 drive unchanged. Static checks passed with modeled 1.6 mm leads. Verify real terminals, switch riser clearance and flexible service loop before powering.

## V111 • Exposed battery bucket ears

[Build and install](tools111/README.md) · [Checks](tools111/results.txt)

Reprint just the bucket. Four 3 mm tabs replace the 8 mm deep counterbores at the original M2×6 locations. Keep the V109 chassis and shell and V107 hatch. All four vertical tool paths passed with an 8 mm shaft with the battery removed and a 7.4 mm shaft with a centered pack. Support the ears during printing. Verify actual driver fit, wiring and strength on the bench.

## V110 • One-piece battery bucket

[Build and install](tools110/README.md) · [Checks](tools110/results.txt)

Replace both upper straps with one bucket on the same four posts. Each motor-side wire opening is 7.6 mm wide. Retain the four M2×6 fasteners, V109 chassis and shell, two-screw V107 hatch and V106 drive. Battery travel, hardware and static envelope checks passed. Verify physical wire routing, slicing and fit before power. Build after tools109.

## V109 • Wider removable floor

[Build and print guide](tools109/README.md) · [Checks](tools109/results.txt)

Reprint the V109 shell and chassis as a pair. Central floor extends to 67.31 mm from 50 mm at the battery shoulder to improve support access. Keep the V107 hatch, six insert positions and running gear. Both wheel wells unchanged from V108. Static fit and mesh checks passed. Slice, check support access and dry-fit before installing inserts. Run the tools109 sequence after tools108.

## V108 • Lightweight shell trial

[H2D setup and build instructions](tools108/README.md) · [Checks](tools108/results.txt)

Reprint only the shell. Sloped underside cuts reduce solid volume from 282.81 to 242.62 cm³. V107 chassis, hatch and six insert seats retained. Closed single mesh, mirror and static fit checks passed. Estimated model filament reduction of 4.6% at three walls and 12% infill, or 11.7% with V108 at 8% instead. Slice, inspect supports and test physical strength before use. The complete build is generated with tools108/package.py after the V107 build.

## V107 • Underside battery access prototype

[Build, fit and service guide](tools107/README.md) · [Digital checks](tools107/results.txt)

Reprint shell, chassis and flush two-screw hatch together. Six shell screws replace four. New insert seats at X21 Y±21 and hatch inserts at X−27.24 Y±16.8. Battery center moves from −27.24 to −28.5. Existing ceiling straps remain fixed. Two cable channels and a local 56 mm cavity replace the 42.7 mm battery bay width. Same exterior, 5 mm chassis clearance and V106 drive. Modeled swap path passed with a 6 mm connector. Verify real leads, pack fit and strength on the bench before use. Run the tools107 build sequence separately from the V106 baseline.

## Complete V106 print kit

[Parts and build instructions](release/README.md) · [Release assets](https://github.com/sbechtold/batmobile/releases). Run python3 tools106/package.py for the verified ZIP. Includes 16 primary STLs, aligned wheel alternatives, H2D projects, CAD and updated spring and calibration guides. File hashes and quantities checked against the build. Physical testing remains outstanding.

## V106 • Reinforced 14T axle bevel

Use V106 with the unchanged V102 compound and two V105 cups. Small-end root diameter 6.20 mm. Assembly and sampled rotation passed. H2D PETG slice showed two mid-tooth path crossings at all 462 sections. Physical durability untested. [Build and checks](cad/drive106/README.md) · [Evidence](cad/drive106/evidence.txt)

## V105 • Keyed spring seats

Print two identical 4.30 mm AF hex cups with 0.20 mm raised contact rings. Keep V104 spring space at 5.702 mm centered. V102 drivetrain unchanged. Mesh and nominal bore and axial checks passed. Physical preload, clearance and wear unverified. [Dimensions and instructions](cad/spring105/README.md)

## V104 • Spring seat trial for 6 mm OD

Assume 0.5 mm wire and 7 mm cut length. Two 0.5 mm floors give 1.10–1.50 mm nominal compression. Check washer thickness and cut end. V102 drivetrain unchanged. Mesh and nominal bore and axial checks passed. Physical preload, clearance and wear unverified. [Dimensions and instructions](cad/spring104/README.md)

## V103 • Optional spring seat fit trial

Use two cups in place of washers only after checking spring size and installed length. V102 drivetrain unchanged. Mesh and nominal bore and axial checks passed. Physical preload, clearance and wear unverified. [Dimensions and instructions](cad/spring103/README.md)

## V102 • Extended pair with V99 tooth widths restored

Replace both V101 gears together. Keep the 0.60 mm extension, 7T/14T ratio, axle, locator, chassis and mounts. Minimum root and crest chords meet or exceed V99 on both parts. Static assembly, sweeps and sampled rotation passed. First contact reached the extension in 27/104 centered samples each way. Motor pinion modeled as an envelope. Print fit and loaded durability remain unverified. [Print and test](cad/drive102/README.md) · [Checks](evidence/v102-drive.txt)

## V101 • Matched extended bevel trial

Use the V101 7T and 14T together. Toe extends 0.60 mm toward the 86 mm axle for 3.25 mm axial span. Retain original 11T spur, hex B, M2×3 locator, chassis, cover and mounts. Static checks and sampled rotation passed. First contact reached the extension in 29/104 centered samples each way. Thinner toe requires print and load testing. [Print and test](cad/drive101/README.md) · [Checks](evidence/v101-drive.txt)

## V99 • Matched bevel repair trial

Following a stripped V98 small bevel, replace both gears together with 7T compound bevel and 14T axle gear. Retain the 11T motor spur, 86 mm axle, hex B, headless M2×3 locator and snap cover. Journals Ø3.76, radial gap 0.17. Ten input turns give five axle turns. Nominal gear sweeps, assembly and sampled mesh passed. Physical loaded tests pending. [Print and test](cad/drive99/README.md) · [Checks](evidence/v99-drive.txt)

## V98 • Sloped hood cavity and paired motor straps

V98 shell with V91 exterior, sloped front cavity and two full motor straps. V97 chassis and wheels, V96 riser and V95 rear drive retained. Mesh, symmetry, exterior, fit and gear sampling passed. Verify physical supports, wiring, bearings and pinion fit. [Printing](cad/cavity98/PRINT.md) · [Checks](cad/cavity98/CLEARANCE.md) · [Evidence](evidence/v98-cavity.txt)

## V97 • 5 mm ride height

Use V97 chassis and rear test section, V96 riser and unchanged V95 mechanical parts, wheels and shell with V91 exterior. Four body seats, 59-mesh assembly, gear sweeps, shell installation and wheel clearance passed digital checks. Physical pinion, wiring, slider and loaded wheel checks remain. [Printing](cad/ride97/PRINT.md) · [Clearances](cad/ride97/CLEARANCE.md) · [Evidence](evidence/v97-ride.txt)

## V96 switch retrofit for V95

Print one [2.4 mm riser](cad/switch96/build.py) flat in PETG at 100%. Place between the V95 deck and switch, centered X −61 Y0, holes along Y. Use two M2 screws with under-head length equal to flange thickness plus 2.4 plus about 2.5 mm deck engagement. Verify no protrusion, both detents and access from below. Nominal actuator clearance 3.4 mm, flush floor still 3 mm. [Static fit checks](evidence/v96-switch.txt) passed. Confirm actual switch and screw dimensions before use. This standalone addition supersedes the V95 switch height and screw-length instructions only.

## V95 • Current rear-drive first article

[Print and hardware](cad/rwd95/PRINT.md) · [Test section](cad/rwd95/DRIVE.md) · [Clearances](cad/rwd95/CLEARANCE.md) · [Rebuild](cad/rwd95/README.md) · [Evidence](evidence/v95-rwd.txt)

Use the revised V91 cavity, V95 chassis, shafts and compound with the wide 18T rear gear, snap cover, split caps and B wheels. Check wheel rub under load before power.

## Earlier studies and front-drive history

[V94 rear-drive layout](cad/layout94/README.md) · Feasibility only.

[V93 Option C profile comparison](cad/study93/README.md) · Preview only. V91 remains the exterior baseline.

[V92 assembly interference study](cad/fit92/README.md) · V91 and current drivetrain collide. Review only.

[V91 fender and cockpit cleanup](cad/study91/README.md) · Body-only appearance proof.

[V90 mirrored exterior and vent cuts](cad/study90/README.md) · Body-only appearance proof.

[V89 exterior detail pass](cad/study89/README.md) · Body-only appearance proof.

[V88 three-spine fins](cad/study88/README.md) · Exterior proof only.

[V87 fin cleanup and shallow side pipes](cad/study87/README.md) · Exterior proof only.

[V86 complete views and exterior print proof](cad/review86/README.md) · Body only for visual inspection.

[V86 outer rear wheel arch](cad/study86/README.md) · Exterior review only.

[V85 lateral spine correction](cad/study85/README.md) · Exterior review only.

[V84 continuous spine arcs](cad/study84/README.md) · Exterior review only.

[V83 crown bevel and lower spine](cad/study83/README.md) · Exterior review only.

[V82 continuous fin folds](cad/study82/README.md) · Exterior review only.

[V81 arched fin study and five-angle body review](cad/study81/README.md) · Exterior review only.

[V80 tapered rear fins](cad/study80/README.md) · Exterior review only.

[V79 joined crown and tapered spine roots](cad/study79/README.md) · Exterior review only.

[V78 crown-led spines](cad/study78/README.md) · Exterior review only.

[V77 swept fin spines](cad/study77/README.md) · Exterior review only.

[V76 pointed trailing edges](cad/study76/README.md) · Exterior review only.

[V75 crown-following ribs](cad/study75/README.md) · Exterior review only.

[V74 arched fin ribs](cad/study74/README.md) · Exterior review only.

[V73 outer rear fender](cad/study73/README.md) · Exterior review only. Inner tire clearance unresolved.

[V72 rear wheel arch](cad/study72/README.md) · Exterior review only.

[V71 trailing edge arc](cad/study71/README.md) · Exterior review only.

[V70 upper fin ridge](cad/study70/README.md) · Exterior review only.

[V69 inner fin and deck continuity](cad/study69/README.md) · Exterior review only.

[V68 inner fin channels](cad/study68/README.md) · Exterior review only.

[V67 trailing edges and rear deck](cad/study67/README.md) · Exterior review only.

[V66 fin transitions](cad/study66/README.md) · Exterior review only.

[V65 gradual fin rounding](cad/study65/README.md) · Exterior review only.

[V64 leading fin transition](cad/study64/README.md) · Exterior review only.

[V63 rear shoulder study](cad/study63/README.md) · Exterior review only.

[V62 mirrored fin study](cad/study62/README.md) · Exterior review only.

[V61 overhead alignment](cad/study61/README.md) · Exterior review only.

[V60 straight fin flare](cad/study60/README.md) · Exterior review only.

[V59 shark fin study](cad/study59/README.md) · Exterior review only.

[V58 bare fin profile](cad/study58/README.md) · Exterior review only.

[V57 bare fin fit](cad/study57/README.md) · Exterior review only.

[V56 arched rib study](cad/study56/README.md) · Exterior review only.

[V55 continuous fin study](cad/study55/README.md) · Exterior review only.

[V54 fin arch study](cad/study54/README.md) · Exterior review only.

[V53 covered tires and swept ribs](cad/study53/README.md) · Exterior review only.

[V52 rounded rear corners](cad/study52/README.md) · Exterior review only.

[V51 rear wing and wheel arch study](cad/study51/README.md) · Exterior review only.

[V50 rear study](cad/study50/README.md) · Private V47 and V48 inputs · Front shape accepted for this pass. Rear and finish under review.

[V43 exterior study](cad/study43/README.md) · [Hood and side renders](evidence/Batmobile-V43-side.jpg).

[H2D four-wheel plate](print/h2d/All-4-Wheels.3mf) · [Aligned STL pairs](print/h2d/Aligned-STLs.zip) · [Two-material setup and test](print/h2d/PRINT.md) · [Preview](print/h2d/plate.jpg)

Historical front drive used **V36 shell and split bearing chassis with direct M2 strap pilots**, two 26 mm front tires, two 30.25 mm rear tires and four common 19.5 mm rims. [Print guide](cad/wing36/PRINT.md) · [Rebuild](cad/wing36/README.md).

[25 active specs and one retired](specs/README.md) · [Change history](CHANGELOG.md) · [Fit instructions](print/split/PRINT.md) · [Update rules](AGENTS.md)

![V36 side profile and assembly](evidence/Batmobile-V36-preview.jpg)

## V36 history • Resume from a fresh clone

For the shell and all jobs install Blender 4.3.2 with the blender executable on PATH. Use Python 3.12 (tested on Linux with 3.12.16). Run commands from the repository root. The integrity check uses the standard library. The generators require the pinned CAD environment. Allow several GB of RAM and at least 1 GB of working disk beyond the Python installation.

```sh
git clone https://github.com/sbechtold/batmobile.git
cd batmobile
git log -3 --oneline
python3.12 tools/verify.py
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
sh cad/wing36/rebuild.sh
```

On Windows use `py -3.12` and activate with `.venv\Scripts\Activate.ps1`. The current build also uses g++ with OpenMP, Inkscape and ImageMagick for the preview and sha256sum. Use a fresh build directory. The older tools/rebuild.py jobs rebuild parent parts. The complete package is build/m36/Batmobile-V36-complete.zip.

## V36 historical print list

For the new compound supports, [download the snap mount kit](print/Batmobile-Snap-Mount.zip) and [test the 36 mm section first](print/snap/SNAP.md). Use one [two-hook cover](print/snap/compound-cover-x1.stl) and two outer M2×6 screws. [CAD and checks](cad/snap/README.md)

Use the [split axle kit](print/Batmobile-Split-Axles.zip) and [assembly guide](print/split/PRINT.md). The [chassis](print/snap/chassis.stl) takes four removable caps and two grooved shafts. Test one cap and shaft on the small sample first. Keep the Hex B rims and M2×3 set screw. Install the [matched 10T and 18T gears](print/Batmobile-Matched-Gears.zip) together. [Gear instructions](print/wide10/GEARS.md) · [CAD and validation](cad/wide10/README.md). The previous plate and Hex B kit are historical inputs. [Drive rebuild](cad/split/README.md) · [Full print list](cad/wing36/PRINT.md).

## V36 historical assembly checks

1. With power disconnected, align the gear screw with the front axle hole and lower both axles into the split mounts. Seat the caps and check free rotation. Follow the [assembly guide](print/split/PRINT.md).
2. Fit the compound gear and one-piece cover. Mount tires and rims. Check both front wheels turn together.
3. Fit the motor with its original pinion, the two forward clips and the rear strap. Check flange clearance. Mount the 9 V battery with two bridges and fit the switch with direct-thread M2 screws. Check actual fastener lengths, insert fit, voltage compatibility and wire clearance.
4. Center the axles, set tracks and check tire rotation. Lower the shell vertically and secure it from below with four recessed M2×6 screws. See [body fasteners](specs/10-body-screws-and-insert-seats.md). Check that the car rolls straight before applying power.

## How the source fits together

- Historical [V23 generator](cad/matched23/generate.py) takes three STEP inputs, preserves the external geometry and cuts a common cross. The previous rim and gear scripts explain how to change the exteriors. If changing a parent part, explicitly refresh its STEP input here. The gear input uses assembly coordinates.
- [V14 chassis](cad/rev7/front-bore-v14/fix_front_bores.py) applies the front bearing cut to the saved [nose revision](cad/rev7/nose-v12). [V7 construction](cad/rev7/build.py), [drop-in clearance](cad/rev7/drop-in-v9), [column and cover cleanup](cad/rev7/cleanup-v10) and [sliver removal](cad/rev7/sliver-v11) document earlier operations. Changes to an upstream operation require refreshing downstream STEP inputs.
- [V24 fin roots](cad/detail24/bridge.py) join both slots in Blender. [Relief](cad/detail24/sculpt.py) applies the details to the V22 assembly. The shell job keeps the V22 parent in build for comparison. V25 adds the front rotor, hood, roof and side intake changes. V26 rounds the hood and arcs the rear deck. Use V26 as input to V28. [Validation and preview instructions](cad/detail26/README.md).
- [V22 hood](cad/rev7/hood-v22/reshape.py) uses the V21 export mask and a split, compressed V21 geometry checkpoint. [Checkpoint utility](tools/checkpoint.py) restores ordered triangles and vertices. VTK regenerates normals. The [original Blender control model](cad/rev4-input/batmobile-v3-exterior.blend) is V3. Later shell edits are scripted. Blender 4.3.2 was used for the preview. The final shell is a mesh.
- The remaining CAD folders preserve the historical generators, checks, packaging and render scripts. Some expect superseded release ZIPs, reference images or intermediate files. Use the three supported rebuild jobs above for recovery. The other fixed parts have saved STLs, STEP models and source. The jobs do not replay every historical operation.
- [Shell validation](cad/rev7/hood-v22/validation.txt), [chassis checks](cad/rev7/front-bore-v14/validation.txt) and [matched interface checks](cad/matched23/verify.txt) record separate digital tests. The shell check used the prior gear exterior and nominal hardware envelopes. The complete V23 build has not been physically tested.

## Keep the next handoff current

Read [AGENTS.md](AGENTS.md) before changing a part. Update its spec and any affected interfaces, source, inputs, print files and change log in the same revision. Run the affected job without `--check` for intentional geometry changes. Review the output before promoting it to the baseline. Update evidence/v36.sha256 for V36, evidence/v35.sha256 for V35, evidence/v34.sha256 for V34, evidence/v33.sha256 for V33, evidence/v32.sha256 for V32, evidence/v31.sha256 for V31, evidence/v30.sha256 for V30, evidence/v29.sha256 for V29, evidence/v28.sha256 for V28, evidence/v26.sha256 for V26, evidence/v25.sha256 for V25, evidence/v24.sha256 for V24 or the parent hash in the rebuild script for V22 if the shell changed, then run the checks again. Use `python tools/verify.py --write` after reviewing source and print changes. Commit and push, then verify the remote branch and share the GitHub commit link.
