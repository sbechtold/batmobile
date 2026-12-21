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
 double hood=c-(.019-.013*ease((x+108)/58))*y*y;
 double screen=-19+15*(1-sqrt(max(0.,1-sq(y/23))));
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
 double nose=r-15.55;
 double t=ease((x+106)/30);
 bonnet=(1-t)*nose+t*bonnet;
 double lipX=x+99.5-.38*(z-18.9);
 bonnet=join(bonnet,-lipX,1.7);
 bonnet=join(bonnet+12*ease((x-1)/32),x-34,6);
 d=blend(d,bonnet,4.4);
 double core=join(y-25.8,z-27,10);
 core+=12*ease((-x-65)/24)+12*ease((x-89)/16); core=join(core,max(-95-x,x-104),4);
 d=blend(d,core,3);
 // Windscreen wraps back in plan. Rising belt meets rear spine
 double glass=join(y-22.8+.38*(z-37),screen-x+.98*(z-39),5);
 double cab=join(glass,z-roof+.003*y*y,4);
 cab=join(cab+10*ease((x-19)/26),x-45,4);
 double tail=join(y-20+.08*(z-35),z-roof-5.8*(1-ease((x-30)/74))+.007*y*y,13);
 tail=join(tail,26-x-.56*(54-z),6);
 tail=join(tail,x-104,4);
 d=blend(d,blend(cab,tail,4),2.2);
 // swept, outward canted fin with four curved ribs
 if(x>12 && y>19){
 double u=fin-z,span=ease((x-16)/91);
 double wave=cos((u-1.5)*.91);
 double fy=26.8+span*12.5-.39*u;
 double edge=117.45-.33*u-5.3*(1-wave)*.5;
 double blade=join(abs(y-fy)-(1.18+span*(.68+.85*wave)+.035*max(u,0.)),-u,2);
 blade=join(blade,x-edge,1.65);
 blade=join(blade,u-24.,3)+7*(1-ease((x-15)/24));
 d=blend(d,blade,5.5);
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
 double motor=join(y-18.2,z-34.35-.038*(x+45)+.018*sq(max(y-10.,0.)),4);
 motor=max(motor,max(-46.4-x,x-10));
 double cap=join(y-17,z-37.45+.028*sq(y-3),6);
 motor=min(motor,max(cap,abs(x+15)-5));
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
