// Flat-shaded orthographic STL inspection under a narrow strip light.
#include <cmath>
#include <fstream>
#include <vector>
#include <algorithm>
#include <iostream>
using namespace std;
struct V {float x,y,z;
 V operator-(V b)const{return {x-b.x,y-b.y,z-b.z};}
 float dot(V b)const{return x*b.x+y*b.y+z*b.z;}
 V cross(V b)const{return {y*b.z-z*b.y,z*b.x-x*b.z,x*b.y-y*b.x};}
 V unit()const{float d=sqrt(dot(*this));return {x/d,y/d,z/d};}
};
int main(int argc,char**argv){
 const int w=2100,h=1500;
 vector<float> depth(w*h,-1e6);vector<unsigned char> image(w*h,26);
 ifstream in(argv[1],ios::binary);in.seekg(80);int count;in.read((char*)&count,4);
 float side=atoi(argv[2]);
 V view=V{-1,.27f*side,.88f}.unit(),right=V{0,0,1}.cross(view).unit(),down=right.cross(view),target{-92,side*13,25};
 while(count--){
 V n,p[3];short tag;in.read((char*)&n,12);in.read((char*)p,36);in.read((char*)&tag,2);
 if(p[0].x>-70)continue;
 n=(p[1]-p[0]).cross(p[2]-p[0]).unit();
 if(n.dot(view)<=0)continue;
 for(auto &a:p){V q=a-target;a={w/2+q.dot(right)*95,h/2+q.dot(down)*95,q.dot(view)};}
 auto [a,b,c]=p;
 int x0=max(0,int(min({a.x,b.x,c.x}))),x1=min(w-1,int(max({a.x,b.x,c.x})));
 int y0=max(0,int(min({a.y,b.y,c.y}))),y1=min(h-1,int(max({a.y,b.y,c.y})));
 if(x1<x0||y1<y0)continue;
 float light=n.dot(V{-.4f,.62f*side,.68f});
 float shade=43+72*n.dot(view)+50*light+83*exp(-pow((light-.735)/.052,2));
 V u=b-a,v=c-a;float det=u.x*v.y-u.y*v.x;
 if(abs(det)<1e-8)continue;
 for(int j=y0;j<=y1;j++)for(int i=x0;i<=x1;i++){
 float s=((i-a.x)*v.y-(j-a.y)*v.x)/det,t=(u.x*(j-a.y)-u.y*(i-a.x))/det;
 if(s<0||t<0||s+t>1)continue;
 float z=a.z+s*u.z+t*v.z;
 int k=j*w+i;if(z>depth[k]){depth[k]=z;image[k]=clamp(shade,12.f,250.f);}
 }
 }
 cout<<"P5\n"<<w<<" "<<h<<"\n255\n";cout.write((char*)image.data(),image.size());
}
