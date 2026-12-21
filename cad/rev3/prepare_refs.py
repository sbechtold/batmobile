from PIL import Image
from pathlib import Path
p=Path(__file__).parent
# Patent drawings are original reference, by Anton Furst; crop individual views and orient nose left.
def crop(n,b,rot=0):
 im=Image.open(p/n).convert('RGB').crop(b)
 return im.rotate(rot,expand=True) if rot else im
crop('patent-4.png',(367,143,584,1004),90).save(p/'orthographic-side.png')
crop('patent-5.png',(267,140,629,1000),-90).save(p/'orthographic-top.png')
crop('patent-3.png',(345,135,657,364)).save(p/'orthographic-front.png')
crop('patent-3.png',(352,302,656,480)).save(p/'orthographic-rear.png')
# Real movie car photos, cropped to car extents for review. 
Image.open(p/'museum.png').crop((48,221,951,437)).save(p/'photo-side-crop.png')
Image.open(p/'museum-front.png').crop((210,120,994,570)).save(p/'photo-front-crop.png')
