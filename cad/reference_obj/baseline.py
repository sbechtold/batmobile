"""Reuse V43 setup and render its extended plan in a separate directory."""
from pathlib import Path
import sys
out=Path(sys.argv.pop()).resolve()
script=Path('cad/study43/render.py')
exec(compile(script.read_text().split("render('side',")[0],str(script),'exec'))
P=out
render("baseline",(-58,0,325),(-58,0,0),136,(1380,1040))
