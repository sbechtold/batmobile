set -eu
export TMPDIR=$(realpath build/m47)
blender --disable-autoexec -b "$TMPDIR/Batmobile-V47-study.blend" -t 6 --python-exit-code 1 --python cad/study47/rear.py -- "$TMPDIR"
cd "$TMPDIR"
convert stern.png quarter.png profile.png -background '#20262b' -splice 0x8 -append -quality 95 Batmobile-V47-rear.jpg
