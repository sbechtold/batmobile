set -eu
python -u cad/rwd95/chassis.py
python cad/rwd95/parts.py
python -u cad/rwd95/rotation.py
python -u cad/rwd95/collisions.py
python -u cad/rwd95/drop.py
