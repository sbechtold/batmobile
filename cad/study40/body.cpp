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
 double screen=-15.20+1.19*max(0.,y-20.)+12.2*(1-sqrt(max(0.,1-sq(min(y,20.0)/23))));
 double rear=107-.022*sq(max(y-34.,0.));
 double boss=len(min(abs(x+95),abs(x-91)),y-23);
 for(int k=0;k<nz;k++){
 double z=k*h+.017;
 double side=y-w+.009*sq(max(0.,14-z))+.004*sq(max(0.,z-19));
 double d=join(side,z-ftop,10.5);
 d=join(d,ridge-y-2.5,6);
 d=join(d,-108.92-x+.029*sq(y-22)+.38*max(0.,11.8-z),1.3);
 d=join(d,x-rear,5);
 // Rounded centre barrel and scalloped valleys between the wings
 // Sweep the lip back progressively at the top. The lower lip stays forward.
 double r=len(y*(1+.235*ease((18-z)/14)),(z-18.15)*1.065);
 double bonnet=join(y-ridge,z-hood,10);
 double nose=r-15.45;
 double t=ease((x+59)/42);
 bonnet=(1-t)*nose+t*bonnet;
 double lipX=x+100.1-.56*(z-5)-.076*sq(max(z-22.,0.));
 bonnet=join(bonnet,-lipX,1.7);
 bonnet=join(bonnet+12*ease((x-1)/32),x-34,6);
 d=blend(d,bonnet,4.4-2.45*ease((-x-39)/42));
 double core=join(y-25.8,z-27,10);
 core+=9*ease((-x-65)/24)+12*ease((x-89)/16); core=join(core,max(-88-x,x-104),4);
 d=blend(d,core,3+1.6*ease((-x-30)/36));
 // Windscreen wraps back in plan. Rising belt meets rear spine
 double zg=z+4.3*(1-ease((x-33)/50));
 double glass=join(y-23.4+.38*(zg-37),screen-x+.90*(zg-36.95),4.8);
 double line=40.5+.182*(x+8)+.38*ease((x-3)/18);
 double cab=join(glass,z-line+.0024*y*y,2.05);
 cab=join(cab+10*ease((x-28)/17),x-45,4);
 double tail=join(y-20+.08*(zg-35),zg-roof-5.8*(1-ease((x-30)/74))+.007*y*y,13);
 double deck=51.3-.028*sq(x-33.5)+.00049*pow(max(0.,x-33.5),3);
 double tdeck=ease((x-47)/15);
 double fair=join(y-21.6+.24*(z-39),z-deck+.006*y*y,9);
 tail=tdeck*tail+(1-tdeck)*fair;
 tail=join(tail,29.45-x-.58*(51-z)+.68*max(0.,51-z)*ease((y-10)/9),1.8);
 tail=join(tail,x-104,4);
 d=blend(d,blend(cab,tail,2.45),1.55+2.5*ease((y-13)/9));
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
 double cavity=join(y-24.75+4.7*ease((-x-48)/8),z-26.95+5*ease((-x-33)/30),5);
 cavity=max(cavity,max(-70-x,x-82));
 // Exterior study only. Omit the motor and strap recesses.
 cavity=min(cavity,max(abs(x-78)-13, max(y-12,z-16)));
 d=max(d,-cavity);
 d=max(d,-max(max(cut,z-6.5),min(-70-x,16.5-y)));
 d=max(d,-max(boss-1.63,z-9.95));
 d=max(d,-max(boss-1.195,z-12.18));
 out[(i*ny+j)*nz+k]=d;
 }
 }
}
}
