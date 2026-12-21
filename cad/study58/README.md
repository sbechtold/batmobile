# V58 bare fin profile

Use Blender 4.3.2 with NumPy and ImageMagick with DejaVu Sans. Start with the private V57 study and four new*.png renders under build/m57 and the rear reference crop build/m50/ref.miff. Keep private files out of Git.

Run from the project root, passing the original 1920 × 1280 side photo.

```sh
sh cad/study58/run.sh
sh cad/study58/sheet.sh /path/to/side.png
```

Outputs are under build/m58. The comparison approximately aligns the side photo using the rear wheel center and diameter. Perspective and camera tilt limit the precision of the comparison. The upper edge rises to a crest ahead of the end and descends through a short bevel. The upper section flares outward. No ribs.

See [measurements](../../evidence/v58-profile.txt) for sampled crown heights in mm, projected tire cover and the reopened rear surface checks. The lower joint through 27 mm and the wheel opening within 20 mm of the axle stay fixed. Wall thickness, printing and physical fit are unverified.
