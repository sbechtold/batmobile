#!/bin/sh
set -eu
cd build/m28
convert -background '#282d32' -gravity center assembled.png side.png bottom.png inside.png -append -quality 90 Batmobile-V28-preview.jpg
cp Batmobile-V28-preview.jpg ../../evidence/
