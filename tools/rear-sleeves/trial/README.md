# Rear bench Trial A

[Download prototype](MR106ZZ-Rear-Trial-A.zip) · [Print sequence and limitations](START-HERE.md) · [Reference checks](result.txt)

Build from main 3d24d4fd4b9ae4c9c71e30afdec5f546c12e349e with the V174 release ZIP in the repository root. Extract Full car assembly.blend from its CAD directory into the root. Use Blender 4.3.2 and Python with numpy, scipy, trimesh 5.2.6 and manifold3d 4.0.0.

```bash
set -e
d=tools/rear-sleeves/trial
blender -b 'Full car assembly.blend' --python-exit-code 1 -P "$d/extract.py"
python "$d/build.py" > "$d/result.txt"
python "$d/shell.py" >> "$d/result.txt"
python "$d/package.py"
```

The original bench gauge must be present in the adjacent bench folder. The package checks the V174 input, rebuilds the 3MF alternatives, checks all STLs and reopens the ZIP. Published prototype SHA-256 is 2d3ddc56624b7dfa7a17ef7ecfe16d7464b3fd2f3f4283b952c29d385cb283cc. Generated data and parts directories are temporary.
