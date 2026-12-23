#include <algorithm>
#include <cmath>
using namespace std;
// Bin intersections along horizontal rays, accumulating solid winding from the nose.
extern "C" void sampleGrid(const float *p,int count, float *out, int nx,int ny,int nz, double pitch) {
 for (int i=0;i<count;i++,p+=9) {
  double x[3],y[3],z[3];
  for (int j=0;j<3;j++) {
   x[j]=(p[3*j]+113.)/pitch;
   y[j]=(p[3*j+1]+4.)/pitch;
   z[j]=(p[3*j+2]+3.)/pitch;
  }
  if(min({x[0],x[1],x[2]})>nx)continue;
  double a=y[1]-y[0],b=z[1]-z[0],c=y[2]-y[0],d=z[2]-z[0], det=a*d-b*c;
  if(abs(det)<1e-10)continue;
  int zl=max(0,int(ceil(min({z[0],z[1],z[2]})))),zh=min(nz-1,int(floor(max({z[0],z[1],z[2]}))));
  int yl=max(0,int(ceil(min({y[0],y[1],y[2]})))),yh=min(ny-1,int(floor(max({y[0],y[1],y[2]}))));
  for(int iz=zl;iz<=zh;iz++)for(int iy=yl;iy<=yh;iy++){
   double u=((iy-y[0])*d-(iz-z[0])*c)/det,v=((iz-z[0])*a-(iy-y[0])*b)/det;
   if(u<0||v<0||u+v>1)continue;
   int ix=int(ceil(x[0]+u*(x[1]-x[0])+v*(x[2]-x[0])));
   if(ix<nx)out[(iz*ny+iy)*nx+max(0,ix)]+=det<0?1:-1;
  }
 }
}
