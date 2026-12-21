set -eu
cd build/m62
convert root.png inside.png -append -quality 97 Batmobile-V62-roots.jpg
convert newrear.png top.png -append -quality 97 Batmobile-V62-symmetry.jpg
convert newangle.png newside.png -append -quality 97 Batmobile-V62-profile.jpg
