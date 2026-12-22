# H2D PETG four-part retrofit plate

Original four-object 3MF from cad/plate105 at 9911b2e. Use Bambu Studio 02.09.02.65 Linux AppImage extracted as squashfs-root. Copy the source plate to input.3mf and link b to squashfs-root/resources/profiles/BBL. Run python profiles.py, bash init.sh, bash test.sh and python verify.py here. Deliver H2D-PETG-V102-V105.3mf only. The intermediate test.3mf is for G-code verification only.

Use Open Project. Confirm 0.4 mm standard H2D nozzles, textured PEI and regular Generic PETG. Map to the loaded material. Slice the plate and preview before printing. The Fine preset has a 0.10 mm layer override. Four walls, solid fill and Arachne. Only the 461 triangles on the lower face of the large compound spur at 8.47 mm receive manual support paint. Support from the build plate only. Inspect teeth and remove support fully before installation.

CLI returned success with empty plate warning. The headless thumbnail step lacked a display. The analyzer flagged T1001, T65535 and T65279 in stock H2D start and end templates. No machine commands were edited. No physical print or printer-side validation.
