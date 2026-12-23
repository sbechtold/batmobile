# V122 plain rounded TPU tires

Replace the four tires only. Print two fronts (26 mm OD) and two rears (30.25 mm OD) with the flat inner side on the bed and the curved side up. Install the rounded faces outward. The crown projects 0.72 mm past the 16 mm rim face, giving 16.72 mm overall width. The mounting depth, bead, six key pockets, tread pattern and V118 rims stay the same. The curved shoulder changes how the slots end. The old lettering sample is retired.

Use snap tires for existing rims with 0.10 mm radial preload. Use the aligned tires only with the corresponding PETG rim layout for dual-material printing. The top 0.72 mm is TPU only. Start at 100% scale with your calibrated TPU profile. Inspect the sidewall layers, fit both beads and spin by hand before testing under load.

All four positions cleared the V116 shell with an extra 0.50 mm on the radius and each side of the full-width rotating envelope. See results.txt for modeled overlap at the shared boundary. The numerical tolerance is 0.001 cubic mm. Confirm physical fit and grip after slicing and printing.

Extract the compressed files with xz -dk. Run bash tools122/run.sh and python tools122/package.py from the project root using the V121 workspace at 9efc33107595b88adeed6f92995e9d29e723c360 with both V121 kits, V120 snap meshes, V118 assembly and wheel layouts, V116 shell, V113 chassis and release inputs.
