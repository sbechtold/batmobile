#include <algorithm>
#include <cmath>
using namespace std;
double sq(double a){return a*a;}
double len(double a,double b){return sqrt(a*a+b*b);}
double blend(double a,double b,double r){return min(a,b)-sq(max(0.,r-abs(a-b)))*.25/r;}
double join(double a,double b,double r){return -blend(-a,-b,r);}
double ease(double t){t=clamp(t,0.,1.);return t*t*(3-2*t);}
double box(double u,double v,double a,double b,double r){
 u=abs(u)-a+r;v=abs(v)-b+r;
 return min(max(u,v),0.)+len(max(0.,u),max(0.,v))-r;
}
extern "C" void generate(int nx,int ny,int nz,double h,double *station,double *plate,float *out,int details){
#pragma omp parallel for schedule(dynamic,4)
for(int i=0;i<nx;i++){
 const double *a=station+i*6;
 double x=a[0],w=a[1],s=a[2],c=a[3],roof=a[4],fin=a[5];
 for(int j=0;j<ny;j++){
 double y=j*h,cut=plate[i*ny+j]-.28;
 double ridge=18.2+4*ease((x+90)/70);
 double ftop=s-.011*sq(y-w*.73);
 double hood=c-(.004+.016*ease((-x-62)/31)*ease((y-3)/7))*y*y;
 double screen=-23.65+1.19*max(0.,y-20.)+12.2*(1-sqrt(max(0.,1-sq(min(y,20.0)/23))));
 double rear=107-.022*sq(max(y-34.,0.));
 double boss=len(min(abs(x+95),abs(x-91)),y-23);
 for(int k=0;k<nz;k++){
 double z=k*h+.017;
 double side=y-w+.009*sq(max(0.,14-z))+.004*sq(max(0.,z-19));
 double d=join(side,z-ftop,10.5);
 d=join(d,ridge-y-2.5,6);
 d=join(d,-117.35-x+.036*sq(y-21)+.028*sq(z-6),3);
 d=join(d,x-rear,5);
 // Rounded centre barrel and scalloped valleys between the wings
 double r=len(y,z-18.9);
 double bonnet=join(y-ridge,z-hood,10);
 double nose=len(y,(z-18.9)*(z>18.9?15.55/(c-18.9):1.))-15.55;
 if(z>26)nose+=(z-hood-nose)*ease((z-26)/8)*ease((9-y)/6);
 double t=ease((x+94)/30);
 bonnet=(1-t)*nose+t*bonnet;
 double lipX=x+99.5-.68*(z-18.9);
 bonnet=join(bonnet,-lipX,1.7);
 bonnet=join(bonnet+12*ease((x-1)/32),x-34,6);
 d=blend(d,bonnet,4.4);
 double core=join(y-25.8,z-27,10);
 core+=12*ease((-x-65)/24)+12*ease((x-89)/16); core=join(core,max(-95-x,x-104),4);
 d=blend(d,core,3);
 // Windscreen wraps back in plan. Rising belt meets rear spine
 double glass=join(y-23.4+.38*(z-37),screen-x+.96*(z-36.95),4.8);
 double cab=join(glass,z-roof+.003*y*y,2.9);
 cab=join(cab+10*ease((x-19)/26),x-45,4);
 double tail=join(y-20+.08*(z-35),z-roof-5.8*(1-ease((x-30)/74))+.007*y*y,13);
 tail=join(tail,26-x-.56*(54-z),6);
 tail=join(tail,x-104,4);
 d=blend(d,blend(cab,tail,4),1.55+2.5*ease((y-13)/9));
 // Single membrane with a swept leading edge. Every rib grows
 // smoothly from this same sheet and converges toward its root.
 if(x>12 && y>20){
  double u=fin-z, span=ease((x-28)/81);
  double fy=26.1+span*13.8-(.31+.12*span)*u;
  double phase=(u-1.5)/6.8;
  double lobe=abs(sin(3.14159265359*phase));
  double notch=3.6*(sqrt(lobe+.047)-.2168);
  double end=117.55-.381*(u-1.5)-notch;
  double width=1.15+.028*max(u,0.);
  double fan=clamp((x-61)/53,0.,1.);
  for(int n=0;n<4;n++){
   double path=1.5+6.8*n*(.22+.78*fan)+1.9*(1-fan);
   double taper=ease((x-66-4*n)/(49.-6.3*n));
   double dist=(u-path)/(.12+1.74*taper);
   width+=(n==0?.55:.49)*sqrt(taper)*exp(-dist*dist);
  }
  double blade=join(abs(y-fy)-width,-u,1.55);
  blade=join(blade,x-end,1.48);
  blade=join(blade,u-26.,2.3)+8*(1-ease((x-17)/27));
  d=blend(d,blade,4.6);
 }
 // wheel envelope and open slots for vertical assembly
 double ax=x<0?-72.12:66.88,az=x<0?13:15.125;
 double ar=len(x-ax,max(0.,z-az));
 double well=max(ar-az-1.28,(x<0?25.1:30.1)-y);
 // Details are separate from the broad surfaces
 #include "details.inc"
 d=join(d,3-z,2);
 d=join(d,-well,1.5);
 d=max(d,3.55-ar);
 // Equipment tunnel, hollow cockpit, insert bosses and flush plate
 double cavity=join(y-24.75+4.7*ease((-x-48)/8),z-26.95,5);
 cavity=max(cavity,max(-82-x,x-82));
 double motor=join(y-18.2,z-34.42+.026*sq(max(y-7.,0.)),4);
 motor=max(motor,max(-46.4-x,x-10));
 double cap=join(y-17,z-37.45+.028*sq(y-3),6);
 motor=min(motor,max(cap,abs(x+15)-4.44));
 motor=min(motor,max(abs(x+39)-5,join(y-18,z-34,3)));
 cavity=min(cavity,motor);
 cavity=min(cavity,max(abs(x+54)-9,join(y-12,z-30.5,3)));
 cavity=min(cavity,max(abs(x-19)-30,join(y-16,z-37,7)));
 cavity=min(cavity,max(abs(x-78)-13, max(y-12,z-16)));
 d=max(d,-cavity);
 d=max(d,-max(cut,z-6.5));
 d=max(d,-max(boss-1.63,z-9.95));
 d=max(d,-max(boss-1.195,z-12.18));
 out[(i*ny+j)*nz+k]=d;
 }
 }
}
}
