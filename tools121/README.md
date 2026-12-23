# V121 rounded TPU tires

Print the 1.64 mm front sidewall sample in 06 first. It is a section of the finished front tire, flat side down. At 100% scale try a 0.4 mm nozzle, 0.20 mm first layer, 0.12 mm later layers, variable line width and a calibrated TPU profile. Inspect the letters in preview. Look closely at the front G opening and A center. If they close up, tune extrusion before printing the full tire. This test checks lettering only.

Use two 26 mm front tires marked GOTHAM GT and two 30.25 mm rear tires marked GOTHAM GT 89. Width remains 16 mm. Print lettering up and install lettering outward. For V118 rims use snap tires with 0.10 mm radial preload or select the shared-boundary layout for dual printing. Keep the two workflows separate.

The sidewall rises from a valley at the rim into a rounded shoulder. Tops of the letters are level with the rim. Strokes are nominally 0.52 mm front and 0.64 mm rear. Letter height above the crown is at least 0.44 mm. Sidewall curvature changes the shoulder ends of the grooves. The V120 tread pitch, center strip, angles and diameters are retained.

The letter check offsets actual mesh sections inward 0.21 mm to test continuity for a 0.42 mm line. This does not simulate flow or establish legibility. Check actual toolpaths and test a print. Full wheel envelope tests use 0.50 mm extra radial and lateral clearance. The aligned four-wheel layout had a numerical overlap below 0.001 cubic mm at the shared boundary. Check free rotation, fit and grip physically.

Extract the compressed files with xz -dk. Run bash tools121/run.sh then python tools121/package.py in the V120 workspace at 3f985fb5cfb6f10a633be76990e2bda919b43da1 with both V120 kits, V120 tire meshes, restored V118 wheel layouts and assembly, V116 shell, V113 chassis and prior release inputs.
