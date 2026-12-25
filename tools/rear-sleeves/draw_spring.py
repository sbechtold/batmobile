from PIL import Image,ImageDraw,ImageFont
S=2
im=Image.new("RGB",(1440*S,760*S),'#eff3f6');d=ImageDraw.Draw(im)
ink='#132c40'; gray='#496275'; red='#bc4825'; teal='#00796d'; blue='#23629f'
def t(x,y,s,size=24,c=ink,b=False,a='lm'):
 f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',size*S)
 d.text((x*S,y*S),s,font=f,fill=c,anchor=a)
def rect(x,y,w,h,c,r=0):
 d.rounded_rectangle((x*S,y*S,(x+w)*S,(y+h)*S),r*S,fill=c)
def line(x,y,u,v,c,w=2):
 d.line([x*S,y*S,u*S,v*S],c,w*S)
def poly(p,c):d.polygon([(x*S,y*S) for x,y in p],c)
import math
rect(0,0,1440,760,'white')
t(48,54,'Rear axle  /  Spring tensioner',42,ink,True)
t(50,111,'Spring side only   •   Section through axle   •   Gaps enlarged for clarity',24,gray)
z=393
for k in [-1,1]:
 def bar(x,y,w,h,c):rect(x,z+y if k>0 else z-y-h,w,h,c)
 bar(62,49,397,24,'#31ac99');bar(146,71,95,64,'#31ac99');bar(237,70,34,14,'#31ac99')
 bar(279,73,168,46,blue)
 bar(258,119,226,28,ink);bar(457,64,27,62,ink)
 bar(484,53,32,44,'#8d78bf');bar(510,78,49,19,'#8d78bf')
 bar(870,53,32,44,'#8d78bf');bar(827,78,49,19,'#8d78bf')
 bar(902,49,145,53,'#df7920')
 poly([(1045,z+k*49),(1045,z+k*102),(1110,z+k*78),(1177,z+k*150),(1212,z+k*95),(1212,z+k*49)],'#df7920')
rect(60,344,1315,98,'#b7c7d4')
rect(176,267,35,77,'#803e0b',4)
rect(977,299,28,73,'#803e0b',3)
for j in range(500):
 a=j*12*math.pi/500;b=(j+1)*12*math.pi/500
 if math.sin(a)>0 or abs(math.cos(a))>.72:line(522+342*j/500,z+69*math.cos(a),522+342*(j+1)/500,z+69*math.cos(b),ink,12)
for x,y,msg,c in [(190,206,'Locking sleeve',teal),(363,171,'Bearing',blue),(691,231,'Spring',ink),(1041,183,'Gear locator',red),(1195,208,'Bicone gear','#a75114')]:
 t(x,y,msg,23,c,True,'mm')
line(360,192,360,309,blue,2);line(1041,201,992,301,red,2)
for x,k in [(649,-1),(733,1)]:
 line(x,278,x+120*k,278,red,5);poly([(x+125*k,278),(x+105*k,268),(x+105*k,288)],red)
line(473,493,434,582,ink,3);t(430,606,'Fixed chassis seat',23,ink,True,'mm')
for x in [506,885]:line(x,490,695,559,'#795ba6',3)
t(695,581,'Two spring cups',23,'#795ba6',True,'mm')
t(1111,573,'Axle and gear move together →',22,ink,True,'mm')
rect(35,651,1370,82,ink,14);t(720,692,'The chassis supports one cup. The other pushes the gear and axle toward the opposite wheel.',23,'white',True,'mm')
im.resize((1440,760),Image.Resampling.LANCZOS).save('Rear-Spring-Location.png')
