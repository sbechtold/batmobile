# V57 bare fin fit

Use the private V56 Blender file in build/m56. Its bare basis is the V55 continuous fin. The comparison uses bare.png and block.png from build/m55. Keep all private geometry and renders local.

Run from the repository root using Blender 4.3.2 with NumPy, a separate python on PATH with NumPy and SciPy, ImageMagick and DejaVu Sans.

```sh
sh cad/study57/run.sh
sh cad/study57/sheet.sh
```

Outputs are in build/m57. The model removes the rib shape keys and fairs the shared surface across the original cut, including the adjacent shoulder. The local weights pin the crown above 47 mm, the wheel aperture and the lower tail. The external sparse solve smooths the dense lower transition. The result is a continuous exterior study. The rear projections test tire coverage only. Wall thickness, printability and assembled fit remain unverified.

See [mesh checks](../../evidence/v57-fit.txt). The intersection test covers nonadjacent triangles in the rear patch. The protected coordinate test compares the reopened study to the V56 bare basis.
