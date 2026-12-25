from PIL import Image,ImageDraw,ImageFont
S=2
im=Image.new("RGB",(1440*S,1130*S),'#eff3f6');d=ImageDraw.Draw(im)
ink='#132c40'; gray='#496275'; red='#bc4825'; teal='#00796d'; blue='#23629f'
def t(x,y,s,size=24,c=ink,b=False,a='lm'):
 f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',size*S)
 d.text((x*S,y*S),s,font=f,fill=c,anchor=a)
def rect(x,y,w,h,c,r=0):
 d.rounded_rectangle((x*S,y*S,(x+w)*S,(y+h)*S),r*S,fill=c)
def line(x,y,u,v,c,w=2):
 d.line([x*S,y*S,u*S,v*S],c,w*S)
def poly(p,c):d.polygon([(x*S,y*S) for x,y in p],c)
teal='#0a8879';mint='#50c8ad';gold='#f7ae3e';purple='#51468c';ice='#dce7f1'
def dot(x,y,r,c):d.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),fill=c)
def label(x,y,u,v,s,c):
 line(x,y+20 if y<v else y-20,u,v,c,3);dot(u,v,5,c);t(x,y,s,23,c,True,'mm')
rect(0,0,1440,144,ink);t(50,49,'Rear axle   /   Separate sleeve lock and wheel screw',42,'white',True)
t(52,106,'One side in section   •   The opposite side mirrors this arrangement   •   Gaps enlarged for clarity',23,'#c7ddea')
rect(30,166,1380,646,'white',24)
t(67,206,'←   TOWARD BICONE GEAR',19,gray,True)
t(1374,206,'OUTSIDE OF WHEEL   →',19,gray,True,'rm')
z=495
# Main view
for k in [-1,1]:
 def block(x,a,w,h,c):rect(x,z+a if k>0 else z-a-h,w,h,c)
 block(258,149,240,57,ink)
 block(258,127,66,27,ink);block(432,127,66,27,ink)
 block(324,141,108,27,blue)
 block(324,100,108,21,teal)
 block(338,121,80,20,ice)
 for i in range(4):dot(348+i*20,z+k*131,9,gray)
 block(316,74,496,26,mint)
 block(444,98,70,19,mint)
 block(511,97,95,94,mint)
 block(634,112,150,115,'#aebdcc')
 for off in range(6):line(638+off*24,z+k*118,658+off*24,z+k*148,'#8199ac',2)
 block(836,75,247,103,purple)
 block(836,171,421,45,ink)
 block(1080,125,177,49,purple)
 block(1083,61,47,74,purple)
 block(1130,88,105,41,purple)
 block(1083,36,47,28,purple)
 block(1097,36,20,50,purple)
rect(70,z-74,1013,148,'#829bb1')
rect(70,z-54,1013,20,'#afc1d1')
rect(940,z-25,190,50,gold)
for i in range(12):
 x=942+i*12
 line(x,z+22,x+10,z-22,'#ab5b0b',2)
rect(1130,z-59,75,118,'#da7b13',8);rect(1174,z-24,35,48,'white')
t(247,z,'4 mm printed hex axle',23,ink,True,'mm')
t(664,z,'Rotates with wheel',21,ink,True,'mm')
# independent radial fastener, shown seated on the axle flat
rect(531,316,55,105,'#d96518')
for i in range(8):line(533,330+i*11,583,337+i*11,'#863609',3)
rect(548,315,20,17,ink)
label(302,249,375,316,'Bearing cap',ink)
label(541,246,559,317,'Sleeve set screw','#a63e00')
label(773,238,722,293,'Shell wall',gray)
label(1013,239,985,358,'Rim',purple)
label(149,335,365,342,'Outer ring',blue)
label(138,661,356,605,'Inner ring',teal)
label(301,753,366,684,'Chassis seat',ink)
label(542,750,558,671,'Thick collar',teal)
label(786,750,692,581,'6 mm neck',teal)
label(1038,750,823,577,'Gap to rim',purple)
t(1316,385,'M2×6',26,'#a15000',True,'mm');t(1316,419,'wheel screw',19,'#a15000',True,'mm')
line(1240,495,1371,495,'#ba6400',6);poly([(1222,495),(1248,481),(1248,509)],'#ba6400')
rect(30,834,1380,266,ink,22)
t(68,884,'The sleeve locks to the axle before the shell goes on.',33,'white',True)
for i,(title,desc) in enumerate([('Collar','A recessed set screw bears on a hex flat. The collar stays inside the body.'),('Neck','Only the narrow sleeve passes through the shell opening.'),('Wheel','The original end screw holds the rim independently of the sleeve.')]):
 y=942+i*56;t(68,y,title,23,'#7ce0c9',True);t(235,y,desc,23,'#ebf3f9')
im.resize((1440,1130),Image.Resampling.LANCZOS).save('Rear-Axle-Stepped-Sleeve.png')
