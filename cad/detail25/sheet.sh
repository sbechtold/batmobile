#!/bin/sh
set -eu
cd "${1:-build}"
montage side25.png roof25.png hood25.png nose25.png -tile 2x2 -geometry '960x656+5+5' -background '#23262a' detail25.png
convert -background '#23262a' -gravity center full25.png detail25.png -append -quality 92 Batmobile-V25-preview.jpg
