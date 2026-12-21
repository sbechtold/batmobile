set -eu
mkdir -p build/m49
export TMPDIR=$(realpath build/m49)
blender --disable-autoexec -b build/m48/Batmobile-V48-study.blend -t 6 --python-exit-code 1 --python cad/study49/deck.py -- build/m49
python cad/study49/wing.py build/m49
blender --disable-autoexec -b build/m48/Batmobile-V48-study.blend -t 6 --python-exit-code 1 --python cad/study49/rear.py -- build/m49 >build/m49/log
cd build/m49
convert stern.png quarter.png profile.png -background '#20262b' -splice 0x8 -append -quality 96 Batmobile-V49-rear.jpg
