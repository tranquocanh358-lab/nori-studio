// Chiếu tam giác Blender, giữ mặt gần máy nhất cho mỗi điểm ảnh.
// Bốn hàng ma trận là X, Y, khoảng cách và mẫu số phối cảnh.
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
struct Vec {
 float x,y,z;
 Vec operator+(Vec b) const {return {x+b.x,y+b.y,z+b.z};}
 Vec operator*(float a) const {return {x*a,y*a,z*a};}
};
struct P {float x,y,z,w;};
inline float dot(const float*m,Vec a){return m[0]*a.x+m[1]*a.y+m[2]*a.z+m[3];}
inline P project(const float*m,Vec v){
 float r=1.f/dot(m+12,v);
 return {dot(m,v)*r,dot(m+4,v)*r,dot(m+8,v),r};
}
extern "C" void raster(int nv,Vec*v,int nt,int*ids,float*m,int W,int H,float*depth,Vec*pos){
 vector<P> s(nv);
 for(int i=0;i<nv;i++)s[i]=project(m,v[i]);
 fill(depth,depth+W*H,1e6f);
 for(int i=0;i<3*nt;i+=3){
  int a=ids[i],b=ids[i+1],c=ids[i+2];
  P A=s[a],B=s[b],C=s[c];
  int l=max(0,(int)ceil(min({A.x,B.x,C.x}))),r=min(W-1,(int)max({A.x,B.x,C.x}));
  int u=max(0,(int)ceil(min({A.y,B.y,C.y}))),d=min(H-1,(int)max({A.y,B.y,C.y}));
  if(l>r||u>d)continue;
  float bx=B.x-A.x,by=B.y-A.y,cx=C.x-A.x,cy=C.y-A.y;
  float det=bx*cy-by*cx;
  if(abs(det)<1e-7f)continue;
  float q=1.f/det;
  for(int y=u;y<=d;y++)for(int x=l;x<=r;x++){
   float h=((x-A.x)*cy-(y-A.y)*cx)*q,k=((y-A.y)*bx-(x-A.x)*by)*q,g=1-h-k;
   if(min({h,k,g})<-.00001f)continue;
   h*=B.w;k*=C.w;g*=A.w;
   float f=1.f/(g+h+k),z=(g*A.z+h*B.z+k*C.z)*f;
   int j=y*W+x;
   if(z<depth[j]){
    depth[j]=z;
    if(pos)pos[j]=(v[a]*g+v[b]*h+v[c]*k)*f;
   }
  }
 }
}
// Trộn màu từ các tia thật của Cycles. Giảm trọng số khi có mặt khác che phía trước.
extern "C" void color(int n,Vec*pts,unsigned char*out,int w,int h,unsigned char*img,float*depth,
                      float*m,float gain, float*sum,Vec*acc){
 for(int i=0;i<n;i++){
  P p=project(m,pts[i]);
  float edge=min({p.x,p.y,w-1-p.x,h-1-p.y});
  if(edge<0)continue;
  int x=min(w-2,(int)p.x),y=min(h-2,(int)p.y),j=y*w+x;
  float a=p.x-x,b=p.y-y;
  float dist=max(0.f,p.z-depth[j+(a>.5)+w*(b>.5)]-.08f);
  float weight=gain*min(1.f,(edge+1)/38)/(1+120*dist*dist);
  sum[i]+=weight;
  auto read=[img](int k){auto c=img+k*3;return Vec{float(c[0]),float(c[1]),float(c[2])};};
  acc[i]=acc[i]+((read(j)*(1-a)+read(j+1)*a)*(1-b)+(read(j+w)*(1-a)+read(j+w+1)*a)*b)*weight;
 }
}

// Lớp trên dùng màu đã nhân alpha, kể cả khi thu nhỏ bằng nội suy.
extern "C" void over(unsigned char*dst,const unsigned char*src,int n,int fade){
 for(int i=0;i<n;i++,dst+=3,src+=4){
  int a=65536-fade*src[3]*257/256;
  for(int j=0;j<3;j++)dst[j]=min(255,(dst[j]*a+src[j]*fade*256+32768)>>16);
 }
}
