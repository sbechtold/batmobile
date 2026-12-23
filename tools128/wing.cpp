#include <cstdio>
#include <cmath>
#include <algorithm>
using namespace std;
const int W=900,H=980;
float depth[H][W];unsigned char img[H][W];
int main(int argc,char**argv){
FILE* f=fopen(argv[1],"rb"); fseek(f,80,0);int n;fread(&n,4,1,f);
double a=atof(argv[2]),c=cos(a),s=sin(a);
for(int i=0;i<n;i++){
float d[12];fread(d,4,12,f);fseek(f,2,1);
double X[3],Y[3],Z[3];
for(int k=0;k<3;k++){auto p=d+3+3*k;
X[k]=W*.5+(p[1]+21)*24;Y[k]=H*.5+((p[0]-53)*c-(p[2]-36)*s)*24;Z[k]=p[0]*s+p[2]*c;}
double u=X[1]-X[0],v=Y[1]-Y[0],w=X[2]-X[0],r=Y[2]-Y[0],det=u*r-v*w;
if(det>=0)continue;
double shade= min(248.,max(25.,116+105*(d[0]*.94-d[1]*.14+d[2]*.16)));
for(int y=max(0,int(*min_element(Y,Y+3))); y<=min(H-1,int(*max_element(Y,Y+3)));y++)
for(int x=max(0,int(*min_element(X,X+3)));x<=min(W-1,int(*max_element(X,X+3)));x++){
double m=x-X[0],l=y-Y[0],b=(m*r-l*w)/det,g=(l*u-m*v)/det;
if(b>=0&&g>=0&&b+g<=1){double h=Z[0]+b*(Z[1]-Z[0])+g*(Z[2]-Z[0]);if(h>depth[y][x]){depth[y][x]=h;img[y][x]=shade;}}}
}printf("P5\n%d %d\n255\n",W,H);fwrite(img,1,W*H,stdout);}
