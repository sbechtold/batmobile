#include <algorithm>
#include <cmath>
#include <cstdio>
using namespace std;
struct P{
 float x,y,z;
 P operator-(P q){return {x-q.x,y-q.y,z-q.z};}
 P operator+(P q){return {x+q.x,y+q.y,z+q.z};}
 P operator*(float k){return {x*k,y*k,z*k};}
 float length(){return sqrt(x*x+y*y+z*z);}
};
unsigned char grid[1181][261][301];
int main(){
 P a,b,c;
 while(fread(&a,sizeof(P),1,stdin)){
  if(!fread(&b,sizeof(P),1,stdin)||!fread(&c,sizeof(P),1,stdin))return 1;
  P d=b-a,e=c-a;
  int n=ceil(max({d.length(),e.length(),(c-b).length()})*10)+1;
  for(int i=0;i<=n;i++)for(int j=0;j<=n-i;j++){
   P p=a+d*(float(i)/n)+e*(float(j)/n);
   grid[lround(590+p.x*5)][lround(abs(p.y)*5)][lround(p.z*5)]=1;
  }
 }
 fwrite(grid,1,sizeof(grid),stdout);
}
