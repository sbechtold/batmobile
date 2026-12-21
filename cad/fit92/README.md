# V92 · Interference study only

Source revision d841c83021114610782c2d48637702923745399c. Run `sh cad/fit92/run.sh` at repository root after V91 with its Python environment, matplotlib, Blender 4.3.2 and ImageMagick. Use a fresh build/m92 directory. The resulting Blender scene uses mm coordinates. Select the shell and press H to inspect the chassis. Alt+H restores the shell.

Use the exact snap plate, one-piece cover, split journals and grooved shafts, wide10 pair and H2D aligned meshes. Use the original assembly references for the clips, bridges and motor with the offsets from cad/wing36/check.py. The battery, switch clearance and screws are nominal envelopes. No wire paths, insert models or switch screws. Gear engagement, driving loads, print tolerances, runout, shaft end play and fastener strength are outside this shell check.

The shell sits at Z3 as if seated, including overlaps. The plate recess and four insert seats are absent from V91. clearance.py compares first shell material from below against highest hardware in each column on a 0.2 mm grid, excluding body screws fitted last. Negative drop gaps include material that can be removed internally. A positive gap applies only to that static orientation and sampled path.

section.py independently compares the top of each motor component against the outer hood on a 0.10 mm XY grid by ray intersection. A positive value here is a breach. The unit has a 3 mm lateral motor offset. The two clips therefore have different clearances under a symmetric hood. Add wall and running allowance to the measured projection before considering packaging changes. The measured 3.10 mm bridge projection alone cannot establish a safe motor shift. No changes to production geometry or print instructions.

[Measurements](../../evidence/v92-fit.txt)
