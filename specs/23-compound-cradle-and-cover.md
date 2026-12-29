# 23 · Compound cradle and cover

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

Retain snap cover and thrust stop. Use the V97 rear-drive-test before printing chassis. [Printing](../cad/ride97/PRINT.md) · [Clearances](../cad/ride97/CLEARANCE.md) · [Evidence](../evidence/v97-ride.txt)

## V95 rear drive

Extended thrust cheek limits total axial travel to 0.25. Retain the dual-hook cover and two M2×6. [Assembly](../cad/rwd95/PRINT.md) · [Checks](../cad/rwd95/CLEARANCE.md)

Earlier configurations follow for reference.

## Current compound mount

Replace the entire four-post cover and cradle with two 3.60 mm wide supports, one 2.60 mm thick U-shaped cover with a 3.10 mm wide outer crossbar, two motor-side snaps and two outer M2×6 screws. Use 4.10 mm seats around 3.60 mm journals. [Rebuild and checks](../cad/snap/README.md) · [Test first](../print/snap/SNAP.md)

## Wide-tip production pair

Historical four-post version. Minimum sampled plate and cover gaps at the 18T sweep are 0.37 and 0.31 mm respectively. Install both new gears together. [Instructions](../print/wide10/GEARS.md) · [CAD checks](../cad/wide10/README.md)

Earlier designs follow for reference.

## Matched coarse gears

Retain split plate, cover and screws. At nominal centers the new pinion sweep clears the plate by 0.79 and cover by 0.92. The 9T sweep clears the cover by 0.35. [Print and test](../print/coarse/GEARS.md) · [Validation](../cad/coarse/README.md)

Earlier gear versions follow for reference.

## Extended compound bevel

Retain cradle, bottom pocket and cover. The new bevel sweep clears the plate by 0.87 mm and cover by 0.92 mm minimum at nominal centers. [Checks](../cad/pinion/README.md) · [Print and test](../print/split/PRINT.md)

## V30 datum

Lower the V28 cradle, screw mounts and cover together by 2.125. Keep the cover file and flange relief. Check the compound drop path.

[Generation and validation](../cad/profile30/README.md)

## V28 history

Cover seat Z17.125. Raise the entire cradle and cover 5.125. Keep screw pilots and pinion opening. Confirm free drop with power disconnected.

[Current CAD and tests](../cad/flush28/README.md)

## Earlier design and retained details

Open 4.10 journal path with a flared 5.10 entry. Preserve the heel and sliver removal, open pinion side and flat 3 thick one-piece cover. Four M2×6 screws pass through 2.3 holes into 1.65 pilots at X −63.3 and −52.2, Y equal to compound center ±6. Seat Z12.

## Acceptance checks

Use the flat face on the bed. Check straight drop-in, free spin with screws installed, and motor flange clearance. The modeled 0.25 axial gap assumes the specified flange envelope. See drop-in-v9 and sliver-v11 for the lower support cuts.

## CAD source

[rev7/cleanup-v10/build_cleanup.py](../cad/rev7/cleanup-v10/build_cleanup.py) · [Component index](README.md)
