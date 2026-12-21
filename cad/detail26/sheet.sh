#!/bin/sh
set -eu
cd "${1:-build}"
montage hood26.png rear26.png front26.png roof26.png -tile 2x2 -geometry '996x697+2+2' -background '#20262d' detail26.png
convert -background '#20262d' -gravity center profile26.png curves26.png detail26.png -append -quality 92 Batmobile-V26-preview.jpg
