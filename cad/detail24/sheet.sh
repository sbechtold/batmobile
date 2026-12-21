#!/bin/sh
set -eu
cd "${1:-build}"
montage side24.png deck24.png quarter24.png full24.png -tile 2x2 -geometry '1120x740+6+6' -background '#313438' -quality 95 Batmobile-V24-preview.jpg
