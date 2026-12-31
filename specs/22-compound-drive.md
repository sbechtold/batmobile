# 22 · Compound drive

## V176 · Final print set · December 31

[Two gears for PETG-CF](../kit176/V176-PETG-CF-Gears.3mf) · [Assembly and calibration](../kit176/Drive.md) · [Kit and rebuild instructions](../kit176/README.md)

Use the V174 shell, E chassis, F rear caps, I floating hex and sleeves, V175 narrow wheels, V95 front, V102 compound, V106 bicone and one V105 spring seat. The two-gear plate preserves all 6,060 and 4,438 triangles respectively. Assign PETG-CF to both models. The 43-entry offline kit passed source and output checks. The I axle showed initial improvement. Check printed backlash, loaded rolling and gear wear before extended use. The approved exterior is unchanged.


## December 31 • Trial I • V175 narrow rear wheels only

[Three-piece print kit](../tools/rear-sleeves/narrow/Rear-I-Narrow.zip) · [Assembly](../tools/rear-sleeves/narrow/START-HERE.md) · [Checks](../tools/rear-sleeves/narrow/checks.txt)

Extend the Ø5.90 barrels 2.25 mm toward the V175 rims, leaving 0.15 mm exposed hex per side. Move H's notch another 0.050 mm toward the compound for a nominal +0.475 mm engaged gear offset. Retain H assembly order, E chassis, F caps, one V105 cup and the V106 gear. Travel is 0.30 mm with bearings seated outward and 0.20 mm centered. Verified mesh integrity, rim and shell clearance and 721 gear positions. Extreme modeled clearance is 0.019 mm. Bench check binding, flex and spring return before power. Kit SHA256 841f37ac3ba11101caa5596e30e58faca9b6827ee6edd37b4d880e179e9027f2.


## December 30 • Trial H • Floating hex and original V106

[Two sleeves and one shaft](../tools/rear-sleeves/floating/Rear-H-2-Sleeves-Hex.zip) · [Assembly](../tools/rear-sleeves/floating/START-HERE.md) · [Checks](../tools/rear-sleeves/floating/final.txt)

Use with E chassis, F caps, original 14T gear, headless M2×3, Ø6 spring and only the gear-side V105 cup. The other spring end seats directly on the sleeve to clear the mount. The 34.20 mm bar has a Ø2.25 × 1.10 locator pocket 13.53 mm from the spring end. Travel is 0.30 mm with bearings seated outward, 0.20 centered and 0.10 inward. Engaged nominal gear offset +0.425. Verified closed parts, 3MF layout, shell envelope and 721 mesh samples. Confirm real spring compression, sliding fit, bearing seating and loaded engagement. Kit SHA256 971d88cf7d9e12a69c7efe55b979240452d9f00fbc2e19d0508a830b36ab4893.


## December 29 • Axle G for the E conversion

[Single replacement axle](../tools/rear-sleeves/shift/Rear-Axle-G-14T-0.425mm.stl) · [Mesh checks](../tools/rear-sleeves/shift/checks.txt)

Shift only the bicone +0.425 mm toward the compound gear to address skipping. Use existing E chassis and E or F caps. Print upright with the long hub down, a wide brim and the previous PETG fit settings. Check support placement and turn by hand before power. At 309 poses the minimum simulated unloaded clearance was 0.047 mm. Forced rotation reached flank interference in both directions at 78 sampled poses. Verify vertical layer strength and engagement under load physically. SHA256 d135e6cf9a5f80d5a969e795114530c4471b4ed0dfddcc375e904099c283b4a9.


## December 29 • Rear bearing conversion E • Physical trial

[Four-part print kit](../tools/rear-sleeves/captive/MR106ZZ-Rear-Captive-E.zip) · [Assembly](../tools/rear-sleeves/captive/START-HERE.md) · [CAD checks](../tools/rear-sleeves/captive/result.txt)

Use E as a matched conversion for V174 with V175 wheels. Keep V102 and its cover. The V160-derived chassis and matching caps capture MR106ZZ outer rings on both faces at ±14.45 mm. The single Ø5.90 mm shaft includes the V106 tooth profile, flat inboard stops and hex ends. Remove the spring, cups, axle locks and separate bevel. Centered play is 0.15 mm, up to 0.25 mm with outer ring movement. Use four M2×8 cap screws and the two original wheel screws. Production parts remain available below.


## V106 • Reinforced 14T axle bevel

Use V106 with the unchanged V102 compound and two V105 cups. Small-end root diameter 6.20 mm. Assembly and sampled rotation passed. H2D PETG slice showed two mid-tooth path crossings at all 462 sections. Physical durability untested. [Build and checks](../cad/drive106/README.md) · [Evidence](../cad/drive106/evidence.txt)

## V102 • Extended pair with V99 tooth widths restored

Replace both V101 gears together. Keep the 0.60 mm extension, 7T/14T ratio, axle, locator, chassis and mounts. Minimum root and crest chords meet or exceed V99 on both parts. Static assembly, sweeps and sampled rotation passed. First contact reached the extension in 27/104 centered samples each way. Motor pinion modeled as an envelope. Print fit and loaded durability remain unverified. [Print and test](../cad/drive102/README.md) · [Checks](../evidence/v102-drive.txt)

## V101 • Matched extended bevel trial

Use the V101 7T and 14T together. Toe extends 0.60 mm toward the 86 mm axle for 3.25 mm axial span. Retain original 11T spur, hex B, M2×3 locator, chassis, cover and mounts. Static checks and sampled rotation passed. First contact reached the extension in 29/104 centered samples each way. Thinner toe requires print and load testing. [Print and test](../cad/drive101/README.md) · [Checks](../evidence/v101-drive.txt)

## V99 • Matched bevel repair trial

Following a stripped V98 small bevel, replace both gears together with 7T compound bevel and 14T axle gear. Retain the 11T motor spur, 86 mm axle, hex B, headless M2×3 locator and snap cover. Journals Ø3.76, radial gap 0.17. Ten input turns give five axle turns. Nominal gear sweeps, assembly and sampled mesh passed. Physical loaded tests pending. [Print and test](../cad/drive99/README.md) · [Checks](../evidence/v99-drive.txt)

## V97 • 5 mm ride height

Keep V95 gears at original road coordinates. Upper floor relief under spur to Z7.5. [Printing](../cad/ride97/PRINT.md) · [Clearances](../cad/ride97/CLEARANCE.md) · [Evidence](../evidence/v97-ride.txt)

## V95 rear drive

Use V95 10T max OD 8.10 with unchanged 11T spur. Compound Y4.80161 Z15.125. [Assembly](../cad/rwd95/PRINT.md) · [Checks](../cad/rwd95/CLEARANCE.md)

Earlier configurations follow for reference.

## Current compound mount

Keep the 11T spur and wide-tip bevel pair. Drop the shaft into the open saddles. Thrust faces allow 0.50 mm total side play. [Rebuild and checks](../cad/snap/README.md) · [Test first](../print/snap/SNAP.md)

## Wide-tip production pair

Use the 10T wide-tip pinion with a 7.80 mm crest circle. Unchanged 11T spur, 1.65:1 overall reduction. Install both new gears together. [Instructions](../print/wide10/GEARS.md) · [CAD checks](../cad/wide10/README.md)

Earlier designs follow for reference.

## Matched coarse gears

5T bevel and unchanged 11T motor spur. Axial bevel width 1.75, maximum tip circle 7.70. Pair with 9T axle gear only. Overall reduction remains 1.65:1. [Print and test](../print/coarse/GEARS.md) · [Validation](../cad/coarse/README.md)

Earlier gear versions follow for reference.

## Extended compound bevel

Use the 10T extended pinion, 7.40 mm maximum diameter and 1.75 mm axial face. The original 11T motor spur and shaft are retained. [Checks](../cad/pinion/README.md) · [Print and test](../print/split/PRINT.md)

## Split bearing production update

Install the axle and bi-cone first. Rotate the shaft gently while lowering the compound into engagement. [Print instructions](../print/split/PRINT.md) · [Rebuild](../cad/split/README.md)

Earlier designs follow for reference.

## Hex B history

Compound assembly unchanged. Verify mesh by hand after seating the hub screw. [Assembly](../print/hex-b/PRINT.md) · [CAD and checks](../cad/hex-b/README.md)

---

**Previous configurations follow for reference.**

## V30 history

Translate the original compound gear by +3 in Z from its legacy datum. Tooth geometry and front drive ratio are unchanged.

[Generation and validation](../cad/profile30/README.md)

## V28 history

Lift the original compound gear to Z15.125 with the axle. Keep the existing ratio. At equal axle speed the front rolling distance increases by a factor of 1.5125. Test available torque.

[Current CAD and tests](../cad/flush28/README.md)

## Earlier design and retained details

Retain the successful one-piece compound gear. The factory 12T pinion drives an 11T spur, 5.6 face width, on a 3.6 journal. The coaxial 10T bevel drives the 18T front axle gear at right angles. Spur module estimate 14.5/14. Bevel module 0.6. Nominal motor to axle speed reduction 1.65 to 1.

## Acceptance checks

Check vertical installation with cover removed, journal rotation, backlash and engagement through several full rotations. The small nominal tooth overlaps in the V8 analysis require a physical check.

## CAD source

[rev5/build_drive.py](../cad/rev5/build_drive.py) · [Component index](README.md)
