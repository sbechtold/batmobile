set -eu
cd build/m61
convert newtop.png -quality 98 Batmobile-V61-overhead.jpg
convert newrear.png newangle.png newside.png -append -quality 96 Batmobile-V61-views.jpg
