# Batmobile V174 · Complete print kit

[Download the ZIP](https://github.com/sbechtold/batmobile/releases/download/v174/Batmobile-V174-Complete.zip) · [SHA-256](Batmobile-V174-Complete.zip.sha256) · [Print checklist](00%20START%20HERE.txt) · [Assembly guide](Build%20guide.txt) · [Fit report](Fit%20report.txt)

Start with the rear-drive jig and one front wheel. Use PETG for the rigid parts and TPU for the tires. For the H2D, load the combined wheel 3MF as one assembly. Use one wheel method only. The full recipe is 26 printed components including both spring seats. Four wheels printed together replace eight separate components. The optional jig stays off the car.

The V174 shell and V160 chassis are unchanged. The V123 hatch, V113 enclosure, V118 rims, V122 tires, V95 axles, V102 compound gear, V106 bevel and V105 cups are retained. See [Sources](Sources.txt) for the design commit. The source-code archive is not the print ZIP.

## Verification and rebuild

Run python kit174/verify.py beside the release ZIP and its checksum from the repository root. The verifier reopens the 55 entries and checks hashes, version-sensitive defaults, instructions and counts.

To reproduce the build from the supplied source exports, use the V123 Full Kit ZIP matching Sources.txt and extract it under kit123/. Place the byte-identical V174 shell and V160 chassis STLs under out/ using the filenames in Measurements.txt. The released ZIP also contains these STLs under 01 Body. Use the tracked h2d-wheels files and their SHA256SUMS. The four-up wheel job was regenerated with h2d-wheels/build.py and matched both published hashes. Use Python 3.12 with NumPy, trimesh and manifold3d and Blender 4.3.2. Use a fresh output directory. Blender saves and ZIP compression may vary between systems.

```sh
set -e
blender --disable-autoexec -b kit123/*/10*/CAD/*.blend --python-exit-code 1 -P kit174/assembly.py
python kit174/project.py
python kit174/validate.py
python kit174/drive.py
python kit174/package.py
python kit174/fit-extra.py
python kit174/verify.py
```

Inspect all contacts against [the report](Fit%20report.txt). The assembly sweep uses road coordinates. The motor pinion is an envelope and cannot predict tooth engagement. Check the real drivetrain and the full printed assembly before applying power. The H2D files contain no sliced toolpaths.
