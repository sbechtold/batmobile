# H2D dual-material wheel set

Source 20b913b6b6fc93d57ecb488e5834f59cf5b17c88. Components 15–18 use V118 ten-spoke rims and V122 aligned rounded tires. Two 26 mm fronts and two 30.25 mm rears. Each wheel is 16.72 mm wide.

1. Import H2D-Wheels.3mf as geometry at 100% in Bambu Studio. Alternatively select both extracted STLs together and load as one object with multiple parts. Keep the two material groups aligned. Do not arrange them separately.
2. Select your H2D, installed nozzle sizes and calibrated filament profiles. Assign Rims-PETG to one nozzle and Tires-TPU to the other. Use a feed path compatible with your TPU. Check nozzle alignment.
3. Inspect the sliced preview by filament. All eight bodies start on the bed with sockets down and spokes up. Check the six keys, bead edges and open screw holes. Above 16 mm only TPU should print.
4. Cool fully. Check each tire resists twisting and pulling off. Fit the rounded side outward with the recessed M2×6 screw. Check free rotation before powering the car.

Model only. Slicing, adhesion and physical fit remain untested. Rebuild from the repository root with python h2d-wheels/build.py.
