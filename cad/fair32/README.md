# V32 shell

Run `sh cad/fair32/rebuild.sh` from the repository root with the environment in the project README and several GB of free working space. The first step builds V31 and its mechanical inputs. For an existing complete V31 build, omit the parent job. Assembly coordinates use the road at Z0. The print file puts the flat underside on Z0.

The skin pass smooths selected areas with weighted neighbor constraints. The loft pass replaces broad surfaces with fitted curves, keeping the cavity separate. Edit the profile stations in loft.py. The overlap probe records triangle contacts for local correction. An intermediate assertion can trigger this repair. The last probe must pass. The sheet uses actual Blender mesh views.

See [checks](../../evidence/v32-fit.txt). The clip check traces vertically at 0.25 mm intervals across X −44 to −34 and Y ±17 mm. The hood metric measures short ripples on six longitudinal paths against a Gaussian baseline. Neither test establishes global wall thickness or photographic accuracy. Inspect the lower fender corners, duct transitions and support interfaces in the slicer. Verify fit before applying power.
