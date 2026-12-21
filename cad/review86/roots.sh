set -eu
blender --disable-autoexec -b build/m86/Batmobile-V86-study.blend -t 5 --python-exit-code 1 -P cad/review86/views.py -- --inspect-roots build/full86
cd build/full86
montage -label 'V86    /    Original shading' Batmobile-V86-rear.png -label 'V86    /    Same geometry, corrected shading' Batmobile-V86-root-check.png -crop 680x430+1370+335 -tile 2x -geometry +6+9 -background '#202329' -font DejaVu-Sans -pointsize 23 -fill white Batmobile-V86-fin-roots.jpg
