#!/bin/sh
set -eu
cd build/m29
montage assembled.png detail.png -tile 2x1 -geometry '855x565+2+2' -background '#25292e' pair.png
convert -background '#25292e' -gravity center pair.png side.png bed.png bottom.png -append -quality 90 Batmobile-V29-preview.jpg
cp Batmobile-V29-preview.jpg ../../evidence/
