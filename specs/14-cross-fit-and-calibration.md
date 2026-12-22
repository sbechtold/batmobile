# 14 · Hex fit and calibration

## V106 • Reinforced 14T axle bevel

Use V106 with the unchanged V102 compound and two V105 cups. Small-end root diameter 6.20 mm. Assembly and sampled rotation passed. H2D PETG slice showed two mid-tooth path crossings at all 462 sections. Physical durability untested. [Build and checks](../cad/drive106/README.md) · [Evidence](../cad/drive106/evidence.txt)

## V105 • Keyed spring seats

Print two identical 4.30 mm AF hex cups with 0.20 mm raised contact rings. Keep V104 spring space at 5.702 mm centered. V102 drivetrain unchanged. Mesh and nominal bore and axial checks passed. Physical preload, clearance and wear unverified. [Dimensions and instructions](../cad/spring105/README.md)

## V102 • Extended pair with V99 tooth widths restored

Replace both V101 gears together. Keep the 0.60 mm extension, 7T/14T ratio, axle, locator, chassis and mounts. Minimum root and crest chords meet or exceed V99 on both parts. Static assembly, sweeps and sampled rotation passed. First contact reached the extension in 27/104 centered samples each way. Motor pinion modeled as an envelope. Print fit and loaded durability remain unverified. [Print and test](../cad/drive102/README.md) · [Checks](../evidence/v102-drive.txt)

## V101 • Matched extended bevel trial

Use the V101 7T and 14T together. Toe extends 0.60 mm toward the 86 mm axle for 3.25 mm axial span. Retain original 11T spur, hex B, M2×3 locator, chassis, cover and mounts. Static checks and sampled rotation passed. First contact reached the extension in 29/104 centered samples each way. Thinner toe requires print and load testing. [Print and test](../cad/drive101/README.md) · [Checks](../evidence/v101-drive.txt)

## V99 • Matched bevel repair trial

Following a stripped V98 small bevel, replace both gears together with 7T compound bevel and 14T axle gear. Retain the 11T motor spur, 86 mm axle, hex B, headless M2×3 locator and snap cover. Journals Ø3.76, radial gap 0.17. Ten input turns give five axle turns. Nominal gear sweeps, assembly and sampled mesh passed. Physical loaded tests pending. [Print and test](../cad/drive99/README.md) · [Checks](../evidence/v99-drive.txt)

## V95 rear drive

Use the 30 × 40 rear test section with actual driven shaft and two caps. Check both limits of axial play. [Assembly](../cad/rwd95/PRINT.md) · [Checks](../cad/rwd95/CLEARANCE.md)

Earlier configurations follow for reference.

## Split bearing production update

Retain B interfaces at the wheels and gear. Trial-fit the actual cap and journal with two M2×8 screws on the test seat. Check 0.20 nominal radial clearance and 0.40 total lateral play. [Print instructions](../print/split/PRINT.md) · [Rebuild](../cad/split/README.md)

Earlier designs follow for reference.

## Hex B history

Sample A was too tight. B slid through and was selected for screw retention. Both shaft profiles are 4.00 across flats, sockets 4.30. End pilots 1.65 × 5.50. Verify grip and rotational play on printed parts. [Assembly](../print/hex-b/PRINT.md) · [CAD and checks](../cad/hex-b/README.md)

---

**Previous configurations follow for reference.**

## V30 history

Reuse the V29 rim and V23 calibration series across both tracks. Only the front TPU tire changes in the wheel set.

[Generation and validation](../cad/profile30/README.md)

## V29 history

Keep 4.86 span and 1.85 slot width in the new rim, with a 0.30 deep lead-in at both ends. Use the same 16 mm test socket.

[Generator and tests](../cad/flat29/README.md)

## V28 history

Use the 16 mm socket for all wheels and the short gear gauge for the front. Select one variant per shaft. The 12 mm socket is historical.

[V28 CAD and tests](../cad/flush28/README.md)

## Earlier design and retained details

All V23 sockets share a 4.86 span, 1.85 arm slot and 0.30 deep relief at both entries. Shaft envelope 4.66 with 4.14 diagonal flats and 0.23 end chamfers. A, B, C, D arms measure 1.65, 1.75, 1.85, 1.95 respectively. The four test shafts are 18, 22, 26, 30 long in that order.

## Acceptance checks

Print the seven-piece fit ladder in the final PETG profile. Start with B. Try A if tight or C if loose. D has deliberate interference and is only for a loose C. Do not force it. Record the chosen letter, printer, material, layer height and any compensation. Grip is pending a physical test.

## CAD source

[matched23/generate.py](../cad/matched23/generate.py) · [Component index](README.md)
