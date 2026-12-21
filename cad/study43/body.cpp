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
 // Rectangular wing with a shallow top and radiused shoulders.
 double wing=ease((-x+1)/29);
 double nose=ease((-x-58)/28);
 double ftop=s-(.011-.0085*wing+.004*nose)*sq(y-w*.71);
 double rad=14.4+.096*clamp(x+92.,-12.,93.);
 double axis=c-rad;
 double screen=-15.20+1.19*max(0.,y-20.)+12.2*(1-sqrt(max(0.,1-sq(min(y,20.0)/23))));
 double rear=107-.022*sq(max(y-34.,0.));
 double boss=len(min(abs(x+95),abs(x-91)),y-23);
 for(int k=0;k<nz;k++){
 double z=k*h+.017;
 double side=y-w+.009*sq(max(0.,14-z))+.004*sq(max(0.,z-19));
 // Sweep the wing edge upward to the wheel shoulder.
 double chine=ftop-2.95-.060*(x+108);
 side+=nose*(.21*max(0.,chine-z)*ease((-x-72)/18)+.22*max(0.,z-chine)-.66);
 double d=join(side,z-ftop,10.5-3.5*wing-2.35*nose);
 d=join(d,ridge-y-2.5+wing*(rad-14.5)*.48-1.30*nose,6-1.1*wing);
 d=join(d, -109.67-x+.031*sq(y-19)+.55*max(0.,11.6-z),3.0);
 d=join(d,x-rear,5);
 // All upper sections of the cone remain circular up to the glass.
 double r=len(y*(1+.26*ease((18-z)/14)*ease((-x-63)/25)),z-axis);
 double lipX=x+97.55-.74*(z-10);
 double barrel=join(r-rad,-lipX*.804,6.98);
 barrel=join(barrel+14*ease((x+4)/29),x-30,5);
 d=blend(d,barrel,1.8+2.4*ease((x+36)/29));
 // A curved cowl grows from the window footprint. No flat hood pad.
 double cowl=ease((x-screen+12)/13);
 double deckZ=24.6+6.45*cowl-5.8*ease((-x-65)/24);
 double core=join(y-25.8,z-deckZ,7);
 core+=12*ease((x-89)/16);
 core=join(core,max(-87-x+.25*max(0.,16.-z),x-104),4);
 double base=join(y-25.8,z-27,10)+12*ease((x-89)/16);
 base=join(base,max(-87-x+.25*max(0.,16.-z),x-104),4);
 core+=(base-core)*ease((x+3)/15);
 d=blend(d,core,2.1+.9*ease((x+2)/12));
 // Widen the circular crown along two diagonal boundaries. The
 // boundaries become parallel before the wraparound windshield.
 if(x>-77 && x<0 && y<25 && z>18){
  double run=x+54;
  double seam=19.25+.157*blend(run,0.,9.);
  double t=ease((x+77)/33);
  double R=rad+17*t;
  double arc=c-sq(y)/(R+sqrt(max(0.,R*R-y*y)));
  double saddle=seam-y;
  double across=ease((2.6-saddle)/5.2);
  double upper=arc+(ftop-arc)*across;
  double rise=ease((x+54)/27);
  upper+=rise*(.53*sq(y/seam))*(1-across);
  double weight=ease((x+77)/20)*ease((-x)/12)*ease((25-y)/4)*ease((z-18)/5);
  d+=(z-upper-d)*weight;
 }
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
 double cavity=join(y-24.75+4.7*ease((-x-48)/8),z-26.95+6*ease((-x-1)/16),5);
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
