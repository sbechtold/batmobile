if(details){
 // Oblique planar mouth. The rotor and its blades sit on a separate
 // plane perpendicular to the longitudinal axis, ahead of the backing.
 if(x<-71 && y<17){
  double rr=len(y,z-19.25);
  double inner=len(y*(1+.32*ease((18-z)/11)),(z-18.1)*.938);
  double mouth=inner-11.53+1.38*ease(lipX/10);
  d=max(d,-join(mouth,x+78.2,1.55));
  double rotor=join(rr-7.75,max(-84.65-x,x+76.7),.42);
  d=min(d,rotor);
  d=min(d,max(abs(rr-7.51)-.38,abs(x+84.81)-.62));
  if(rr<7.54){
   double slot=abs(sin(20*atan2(y,z-19.25)))*rr/20;
   d=min(d,max(slot-.19,abs(x+84.94)-.52));
  }
  d=min(d,max(rr-3.74,abs(x+85.25)-1.23));
  double along=clamp((-x-86.3)/9.73,0.,1.);
  double spinner=3.48-.16*along-.80*along*along;
  d=min(d,join(rr-spinner,max(-97.18-x,x+85.55),3.05));
 }
 if(x<-84 && y>13){
  double lip=join(y-w+1.02+.016*sq(x+98),abs(z-4.75)-1.35,1.45);
  d=min(d,join(lip,max(15-y,max(-107.65-x+.033*sq(y-19),x+86)),1.8));
 }
 if(x<-89 && y>16){
  d=max(d,-max(box(y-23.4,z-8.1,5.9,1.65,1),x+103.6));
  for(int n=0;n<3;n++)
   d=max(d,-max(box(x+99-3.7*n+.76*(z-10.2),z-10.2-.75*n,.68,3.45,.68),-side-2.4));
 }
 // Narrow recessed cowl slots following the windshield.
 if(x>-29 && x<-10 && z>27 && y<22){
  double dx=x+20.25-.015*sq(y);
  double stripe=box(dx,y-11.6,1.94,9.35,.64);
  double flute=abs(remainder(y,1.65))-.40;
  double amount=.22*ease((.24-stripe)/.5)+.38*ease((.17-max(flute,stripe+.42))/.34);
  d+=amount*ease((z-27)/1.6);
 }
 // Separate glass recesses follow the same canopy skin
 if(x>-29 && x<29 && zg>31){
  // Slender split glazing with a rising sill and curved rear corner.
  double bottom=32.95+6.25*sq(ease((x+13)/53));
  double upper=39.2+.115*(x+8)-.002*y*y;
  double mask=join(1.12-y,x-25.8+.25*sq(max(0.,z-39)),2);
  mask=join(mask,max(bottom-z,z-upper),3.5);
  mask=join(mask,abs(glass)-2.15,1);
  d+=.85*ease((.46-mask)/.86)*ease((zg-31)/2);
 }
 if(x>20 && x<38 && z>34 && y>13){
  double seam=x-28.1+.078*sq(max(0.,z-38));
  d+=.47*ease((.72-abs(seam))/.54)*ease((z-37)/2)*ease((46.8-z)/1.5);
  d+=.8*ease((3.1-len(x-32.25,(z-45.35)*1.25))/.65);
 }
 if(x>21 && x<37 && z>44){
  double scoop=box(y,z-48.13,11.65-.42*(z-48),1.62,1.55);
  d=max(d,-join(scoop,x-34,1.15));
 }
 if(x<-20 && x>-99 && z>25){
  double door=box(x+58,y-27.7,19.7,5.4,4.1);
  d+=.52*ease((.53-abs(door))/.42)*ease((z-26)/3)*ease((x+78)/10);
  if(abs(y-27.7)<3.15 && abs(x+52)<5.9)
   d=max(d,-max(abs(remainder(x+52,1.95))-.50,ftop-z-1.45));

 }
 // Duct, exposed pump, ribbed coupler, pipes and access panel
 if(x>-54 && x<50 && y>25){
  // Forward-looking ducts in mirrored local coordinates.
  double angle=.53, sn=sin(angle), cs=cos(angle);
  double along=(y-36.55)*cs-(x-12)*sn;
  double across=(x-12)*cs+(y-36.55)*sn;
  double rr=len(across,z-14.15);

  if(x>-32 && x<-16 && z>18)d+=.58*ease((.64-abs(box(x+24,z-22,5.5,3.3,1.5)))/.56)*ease((y-26)/3);
  double panel=box(x+41,z-21.8,9.4,2.75,1);
  if(panel<0)d=max(d,-max(panel,-side-1.2));
  double pipe=box(x+22,z-10.6-.17*(x+22),23,2.16,2);
  if(x<3){
   for(int n=0;n<3;n++) d=min(d,max(abs(x+31+6*n)-.55,len(z-10.6-.17*(x+22),side)-2.52));
   d=min(d,max(pipe,abs(side)-1.37));
   if(abs(x+19)<4.15)
    d=min(d,max(abs(z-11.15)-3.1,abs(side)-1.75-.48*cos(4*x)));
   double tube=abs(z-6.8-.03*(x+10));
   d=min(d,max(abs(x+12)-15,len(tube,side-.2)-1.1));
   d=min(d,max(len(x+3.6,z-14.6)-3.5,abs(side)-1.75));
   d=min(d,max(len(x+3.6,z-14.6)-1.45,abs(side)-2.65));
  }
  if(x>25 && x<43){
   for(int n=0;n<6;n++)
    d=max(d,-max(box(x-34+.32*n,z-7-3.5*n,6.5,1.11,1),-side-2.25));
  }
  double fairing=join(rr-10.08,max(along,27-y),1.1);
  d=blend(d,fairing,2.9);
  d=max(d,-join(rr-8.79,join(-11.7-along,27.4-y,5.4),1.7));
  d=min(d,len(rr-9.39,along)-.66);
 }
 if(x>58){
  if(x<88 && y>3 && y<15 && z>28){
   double l=box(x-72-.021*y*y,y-9,9,5.9,1.2);
   if(l<0)d=max(d,-max(abs(remainder(x-72-.021*y*y,3.25))-.83,roof+5.8*(1-ease((x-30)/74))-.007*y*y-z-2));
  }
  if(x>94){
   double jet=len(y,z-15.4);
   d=blend(d,max(jet-10.4,abs(x-105)-5.7),1.4);
   d=max(d,-max(jet-8.4,105-x));
   d=min(d,len(jet-9.6,x-110.5)-.91);
   d=min(d,max(jet-5.2,abs(x-105.2)-1));
   double light=min(len(y-36.8,z-14)-3.3,len(y-36.8,z-7.7)-2.27);
   d=min(d,max(light,abs(x-105.8)-1.9));
   double exhaust=len(abs(y-18.6)-3.65,z-6.5);
   d=min(d,max(exhaust-2.55,abs(x-106)-4));
   d=max(d,-max(exhaust-1.43,105.2-x));
  }
 }
}
