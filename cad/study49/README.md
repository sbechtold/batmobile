# V49 · Swept fins and rear quarters

Start with the private V48 study and renders in build/m48. From the repository root run `sh cad/study49/run.sh`, then `python cad/study49/verify.py build/m49`. Requires Blender 4.3, Python with NumPy, SciPy and VTK, and ImageMagick. Use `sh cad/study49/compare.sh /path/to/reference.png` with the supplied 1920 × 1280 rear photograph. Keep the photograph, generated model and views private.

The generator samples deck height in Blender, builds the pair of rear quarters using a 0.24 mm implicit grid and mirrors the result. It adapts the four tapered rib paths, swept membrane and scallop formula from cad/wing36/body.cpp. V36 supplied the construction method. The V48 roof, wheel centers and lamp locations govern the dimensions. The reference and rear render are compared visually. Camera perspective differs.

The original wings are tucked into the replacements. Each replacement is checked separately for paired edges. Overlapping surfaces remain in this review model. The original production shell is still in effect. Rebuild the cavities and validate wheel travel, shell drop, wall thickness and the chassis interface before print release.
