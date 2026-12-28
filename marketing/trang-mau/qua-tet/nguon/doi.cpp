// Bộ dò tia nhỏ viết riêng cho hộp quà: đọc cảnh do canh.js (three.js) xuất ra, tính ánh sáng dội, bóng mềm,
// ép kim loại, thịt quả trong mờ (đi ngẫu nhiên bên trong), xóa phông.  g++ -O3 -march=native -ffast-math -fno-finite-math-only -pthread doi.cpp -o doi
// ./doi <cảnh.bin> <ra.f32> <rộng> <cao> <mẫu> <luồng> [chỉ-nền]
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <vector>
#include <thread>
#include <atomic>
#include <algorithm>
#include <cstdint>
#include <chrono>
using namespace std;
struct V{float x,y,z;V(float a=0):x(a),y(a),z(a){}V(float a,float b,float c):x(a),y(b),z(c){}};
static inline V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};}static inline V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};}
static inline V operator*(V a,V b){return{a.x*b.x,a.y*b.y,a.z*b.z};}static inline V operator*(V a,float b){return{a.x*b,a.y*b,a.z*b};}static inline V operator-(V a){return{-a.x,-a.y,-a.z};}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static inline V cross(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
static inline float len(V a){return sqrtf(dot(a,a));}static inline V nor(V a){return a*(1.f/max(1e-20f,len(a)));}static inline V mix(V a,V b,float k){return a*(1-k)+b*k;}static inline float mx(V a){return max(a.x,max(a.y,a.z));}
static inline float cl(float x,float a=0,float b=1){return x<a?a:x>b?b:x;}static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a));return x*x*(3-2*x);}
struct Rng{uint64_t s;Rng(uint64_t a){s=a*0x9E3779B97F4A7C15ull+0x632BE59BD9B4E019ull;(*this)();(*this)();}float operator()(){s=s*6364136223846793005ull+1442695040888963407ull;uint32_t x=((s>>18)^s)>>27,r=s>>59;x=(x>>r)|(x<<((-r)&31));return (x>>8)*(1.f/16777216.f);}};
const int NM=40;struct Mat{float f[NM];};
// 0-2 màu 3 nhám 4 kim loại 5 F0 6 loại(0 thường,1 kính mỏng,3 nền) 7 tán xạ mfp(cm,0=không) 8 ảnh màu 9 ảnh mặt nạ(R ép kim,G cao độ) 10 gồ ghề tần số 11 gồ ghề mức
// 12-14 màu kim 15 nhám kim 16 mức dập theo G 17 loang màu 18 đốm muối 19-21 màu muối 22 tần số loang 23-25 màu loang 26 nhám sợi
struct Tex{int w,h,c;vector<float>d;};struct Den{V o,u,v,n,e;float a;};
struct Tri{V a,e1,e2;};struct Att{V n0,n1,n2;float uv[6];int m,ob;};
struct Node{float lo[3],hi[3];int l,n;}; // n>0: lá
static vector<Mat>M;static vector<Tex>TX;static vector<Den>D;static vector<Tri>T;static vector<Att>A;static vector<Node>B;
static V cO,cR,cU,cF;static float cH,cAp,cFd;static float ENV[16];
struct Hit{float t,u,v;int i;};
static void dung(vector<Tri>&t,vector<Att>&a){int n=t.size();vector<int>ix(n);vector<V>c(n),lo(n),hi(n);for(int i=0;i<n;i++){ix[i]=i;V p=t[i].a,q=p+t[i].e1,r=p+t[i].e2;lo[i]={min(p.x,min(q.x,r.x)),min(p.y,min(q.y,r.y)),min(p.z,min(q.z,r.z))};hi[i]={max(p.x,max(q.x,r.x)),max(p.y,max(q.y,r.y)),max(p.z,max(q.z,r.z))};c[i]=(lo[i]+hi[i])*.5f;}
 B.reserve(2*n);B.push_back({});struct S{int k,a,b;};vector<S>st{{0,0,n}};
 while(!st.empty()){S s=st.back();st.pop_back();V l(1e30f),h(-1e30f),cl_(1e30f),ch(-1e30f);auto gr=[](V&l,V&h,V a,V b){l={min(l.x,a.x),min(l.y,a.y),min(l.z,a.z)};h={max(h.x,b.x),max(h.y,b.y),max(h.z,b.z)};};
  for(int i=s.a;i<s.b;i++){gr(l,h,lo[ix[i]],hi[ix[i]]);gr(cl_,ch,c[ix[i]],c[ix[i]]);}Node&N=B[s.k];N.lo[0]=l.x;N.lo[1]=l.y;N.lo[2]=l.z;N.hi[0]=h.x;N.hi[1]=h.y;N.hi[2]=h.z;int cnt=s.b-s.a;N.l=s.a;N.n=cnt;if(cnt<=3)continue;
  float best=1e30f;int ba=-1,bb=0;const int K=16;auto ar=[](V l,V h){V d=h-l;return d.x*d.y+d.y*d.z+d.z*d.x;};
  for(int ax=0;ax<3;ax++){float o=(&cl_.x)[ax],w=(&ch.x)[ax]-o;if(w<1e-9f)continue;V L[K],H[K];int C[K]={};for(int i=0;i<K;i++)L[i]=V(1e30f),H[i]=V(-1e30f);for(int i=s.a;i<s.b;i++){int b=min(K-1,(int)(((&c[ix[i]].x)[ax]-o)/w*K));C[b]++;gr(L[b],H[b],lo[ix[i]],hi[ix[i]]);}
   float ra[K];int rc[K];V l2(1e30f),h2(-1e30f);int q=0;for(int i=K-1;i>0;i--){if(C[i])gr(l2,h2,L[i],H[i]);q+=C[i];ra[i]=q?ar(l2,h2):0;rc[i]=q;}l2=V(1e30f);h2=V(-1e30f);q=0;for(int i=0;i<K-1;i++){if(C[i])gr(l2,h2,L[i],H[i]);q+=C[i];if(!q||!rc[i+1])continue;float co=q*ar(l2,h2)+rc[i+1]*ra[i+1];if(co<best)best=co,ba=ax,bb=i;}}
  int m;if(ba<0){if(cnt<=8)continue;m=(s.a+s.b)/2;}else{float o=(&cl_.x)[ba],w=(&ch.x)[ba]-o;m=partition(ix.begin()+s.a,ix.begin()+s.b,[&](int i){return min(K-1,(int)(((&c[i].x)[ba]-o)/w*K))<=bb;})-ix.begin();}
  int k=B.size();N.l=k;N.n=0;B.push_back({});B.push_back({});st.push_back({k,s.a,m});st.push_back({k+1,m,s.b});}
 vector<Tri>t2(n);vector<Att>a2(n);for(int i=0;i<n;i++)t2[i]=t[ix[i]],a2[i]=a[ix[i]];t.swap(t2);a.swap(a2);}
template<bool ANY>static inline bool ban(V o,V d,Hit&h){float id[3]={1/(fabsf(d.x)<1e-9f?1e-9f:d.x),1/(fabsf(d.y)<1e-9f?1e-9f:d.y),1/(fabsf(d.z)<1e-9f?1e-9f:d.z)};const float*O=&o.x;
 auto bx=[&](const Node&n){float a=0,b=h.t;for(int i=0;i<3;i++){float x=(n.lo[i]-O[i])*id[i],y=(n.hi[i]-O[i])*id[i];float m=min(x,y),M=max(x,y);a=max(a,m);b=min(b,M);}return a<=b*1.00001f?a:1e30f;};
 int st[64],sp=0,k=0;h.i=-1;if(bx(B[0])>1e29f)return false;for(;;){const Node&n=B[k];if(n.n){for(int i=n.l;i<n.l+n.n;i++){const Tri&t=T[i];V p=cross(d,t.e2);float de=dot(t.e1,p);if(fabsf(de)<1e-12f)continue;float iv=1/de;V s=o-t.a;float u=dot(s,p)*iv;if(u<0||u>1)continue;V q=cross(s,t.e1);float v=dot(d,q)*iv;if(v<0||u+v>1)continue;float w=dot(t.e2,q)*iv;if(w>1e-4f&&w<h.t){if(ANY&&M[A[i].m].f[6]==1)continue;h={w,u,v,i};if(ANY)return true;}}if(!sp)break;k=st[--sp];}
  else{float a=bx(B[n.l]),b=bx(B[n.l+1]);if(a>1e29f&&b>1e29f){if(!sp)break;k=st[--sp];}else if(b>1e29f)k=n.l;else if(a>1e29f)k=n.l+1;else if(a<b){st[sp++]=n.l+1;k=n.l;}else{st[sp++]=n.l;k=n.l+1;}}}
 return h.i>=0;}
static V moi(V d){float k=cl(d.y);V c=mix(V(ENV[0],ENV[1],ENV[2]),V(ENV[3],ENV[4],ENV[5]),sqrtf(k));return c*(1+ENV[6]*d.x+ENV[7]*d.z);}
static inline float bam(int x,int y,int z){uint32_t h=x*374761393u+y*668265263u+z*2147483647u*0x27d4eb2du+z*1274126177u;h=(h^(h>>13))*1274126177u;h^=h>>16;return (h&0xffffff)*(1.f/16777215.f);}
static float nh(V p){int x=floorf(p.x),y=floorf(p.y),z=floorf(p.z);float a=p.x-x,b=p.y-y,c=p.z-z;a=a*a*(3-2*a);b=b*b*(3-2*b);c=c*c*(3-2*c);float r=0;for(int i=0;i<8;i++)r+=bam(x+(i&1),y+(i>>1&1),z+(i>>2))*((i&1)?a:1-a)*((i&2)?b:1-b)*((i&4)?c:1-c);return r;}
static float fbm(V p){return nh(p)*.55f+nh(p*2.13f+V(7.7f))*.28f+nh(p*4.41f+V(3.1f))*.17f;}
static float lay(const Tex&t,float u,float v,int c){float x=u*t.w-.5f,y=(1-v)*t.h-.5f;int X=floorf(x),Y=floorf(y);x-=X;y-=Y;auto g=[&](int i,int j){i=i<0?0:i>=t.w?t.w-1:i;j=j<0?0:j>=t.h?t.h-1:j;return t.d[(j*t.w+i)*t.c+c];};return (g(X,Y)*(1-x)+g(X+1,Y)*x)*(1-y)+(g(X,Y+1)*(1-x)+g(X+1,Y+1)*x)*y;}
static inline void khung(V n,V&t,V&b){float s=copysignf(1,n.z),a=-1/(s+n.z),c=n.x*n.y*a;t={1+s*n.x*n.x*a,s*c,-s*n.x};b={c,s+n.y*n.y*a,-n.y};}
static V cosn(V n,Rng&r){float a=6.2831853f*r(),q=r(),s=sqrtf(q);V t,b;khung(n,t,b);return nor(t*(cosf(a)*s)+b*(sinf(a)*s)+n*sqrtf(max(0.f,1-q)));}
struct Mm{V col;float ro,met,f0;float mfp;};
static inline float Dg(float nh,float a){float a2=a*a,d=nh*nh*(a2-1)+1;return a2/(3.14159265f*d*d+1e-12f);}static inline float G1(float c,float a){return 2*c/(c+sqrtf(a*a+(1-a*a)*c*c)+1e-9f);}
static inline V Fr(V f0,float c){float k=powf(cl(1-c),5);return f0+(V(1)-f0)*k;}
// f*cos và pdf
static V bsdf(const Mm&m,V n,V wo,V wi,float ps,float&pdf){float ni=dot(n,wi),no=max(1e-4f,dot(n,wo));pdf=0;if(ni<=0)return V(0);V h=nor(wi+wo);float nh=max(0.f,dot(n,h)),oh=max(1e-4f,dot(wo,h)),a=max(.0016f,m.ro*m.ro);V f0=mix(V(m.f0),m.col,m.met);V F=Fr(f0,oh);float d=Dg(nh,a);V s=F*(d*G1(ni,a)*G1(no,a)/(4*no+1e-6f));
 float pd=m.mfp>0?0:ni/3.14159265f;V df=m.mfp>0?V(0):m.col*((1-m.met)*pd)*(1-Fr(V(m.f0),max(ni,no)).x);pdf=ps*d*nh/(4*oh)+(1-ps)*pd;return s+df;}
static bool CHINEN=false;
struct Ra{V c,al,n;};
static Ra vet(V o,V d,Rng&r){V L(0),th(1);Ra R{V(0),V(0),V(0)};bool dau=true;float pdfT=-1;V al(1);int kinh=0;float gioi=1e30f;
 for(int b=0;b<14;b++){Hit h;h.t=1e30f;if(CHINEN){/* chỉ có mặt nền y=0 */h.i=-1;if(d.y<-1e-6f){float t=-o.y/d.y;if(t>1e-4f){h.t=t;h.i=0;}}}else ban<false>(o,d,h);
  // đèn mặt chữ nhật
  float dt=h.i>=0?h.t:1e30f;int di=-1;for(size_t i=0;i<D.size();i++){float c=dot(d,D[i].n);if(c>=-1e-5f)continue;float t=dot(D[i].o-o,D[i].n)/c;if(t<1e-3f||t>=dt)continue;V p=o+d*t-D[i].o;float u=dot(p,D[i].u)/dot(D[i].u,D[i].u),v=dot(p,D[i].v)/dot(D[i].v,D[i].v);if(fabsf(u)<1&&fabsf(v)<1)dt=t,di=i;}
  if(di>=0){float w=1;if(pdfT>=0){float c=-dot(d,D[di].n),pl=dt*dt/(c*D[di].a*D.size());w=pdfT*pdfT/(pdfT*pdfT+pl*pl);}if(!dau){V x=th*D[di].e*w;float k=mx(x);if(k>gioi)x=x*(gioi/k);L=L+x;}break;}
  if(h.i<0){if(dau){R.al=V(1);}V x=th*moi(d);L=L+x;break;}
  V p=o+d*h.t,ng,n;const Mat*mt;float uv[2]={0,0};V e1,e2;const Att*at=nullptr;if(CHINEN){ng=n={0,1,0};mt=nullptr;for(auto&m:M)if(m.f[6]==3)mt=&m;}else{const Tri&t=T[h.i];at=&A[h.i];ng=nor(cross(t.e1,t.e2));float w=1-h.u-h.v;n=nor(at->n0*w+at->n1*h.u+at->n2*h.v);uv[0]=at->uv[0]*w+at->uv[2]*h.u+at->uv[4]*h.v;uv[1]=at->uv[1]*w+at->uv[3]*h.u+at->uv[5]*h.v;mt=&M[at->m];}
  const float*f=mt->f;if(dot(ng,n)<0)ng=-ng;bool trong=dot(ng,d)>0;if(trong)ng=-ng,n=-n;
  if(f[6]==1){// kính mỏng
   float c=fabsf(dot(n,d)),F=.04f+.96f*powf(1-c,5);F=2*F/(1+F);if(dau&&r()<F){d=nor(d-n*(2*dot(n,d)));o=p+ng*1e-3f;pdfT=-1;dau=false;R.al=V(1);R.n=n;continue;}else if(!dau&&r()<F){d=nor(d-n*(2*dot(n,d)));o=p+ng*1e-3f;pdfT=-1;continue;}th=th*V(f[0],f[1],f[2]);o=p+d*1e-3f;if(++kinh>12)break;b--;continue;}
  Mm m;m.col=V(f[0],f[1],f[2]);m.ro=f[3];m.met=f[4];m.f0=f[5];m.mfp=f[7];float bump=0;V g(0);
  if(f[8]>=0){const Tex&t=TX[(int)f[8]];V c(lay(t,uv[0],uv[1],0),lay(t,uv[0],uv[1],1),lay(t,uv[0],uv[1],2));m.col=m.col*c;}
  if(f[17]>0){float k=ss(.35f,.7f,fbm(p*f[22]+V(at?at->ob*3.17f:0)))*f[17];m.col=mix(m.col,V(f[23],f[24],f[25]),k);}
  if(f[9]>=0){const Tex&t=TX[(int)f[9]];float k=lay(t,uv[0],uv[1],0);if(k>0){m.col=mix(m.col,V(f[12],f[13],f[14]),k);m.met=k;m.ro=m.ro*(1-k)+f[15]*k;m.mfp=k>.5f?0:m.mfp;}
   if(f[16]!=0&&at){const Tri&t3=T[h.i];float du1=at->uv[2]-at->uv[0],dv1=at->uv[3]-at->uv[1],du2=at->uv[4]-at->uv[0],dv2=at->uv[5]-at->uv[1],de=du1*dv2-du2*dv1;if(fabsf(de)>1e-12f){V Pu=(t3.e1*dv2-t3.e2*dv1)*(1/de),Pv=(t3.e2*du1-t3.e1*du2)*(1/de);float eu=1.f/t.w,ev=1.f/t.h;float hu=(lay(t,uv[0]+eu,uv[1],1)-lay(t,uv[0]-eu,uv[1],1))/(2*eu),hv=(lay(t,uv[0],uv[1]+ev,1)-lay(t,uv[0],uv[1]-ev,1))/(2*ev);g=Pu*(hu/dot(Pu,Pu)*f[16])+Pv*(hv/dot(Pv,Pv)*f[16]);}}}
  if(f[18]>0){float s=nh(p*f[27]+V(at?at->ob*1.7f:0)),s2=nh(p*f[27]*.23f);float k=ss(1-f[18],1-f[18]+.12f,s*.75f+s2*.25f);if(k>0){m.col=mix(m.col,V(f[19],f[20],f[21]),k);m.ro=m.ro*(1-k)+.55f*k;if(k>.5f)m.mfp=0;}}
  if(f[11]>0){float e=.35f/f[10];V q=p*f[10];float c0=fbm(q);g=g+V(fbm(q+V(.35f,0,0))-c0,fbm(q+V(0,.35f,0))-c0,fbm(q+V(0,0,.35f))-c0)*(f[11]/e);}
  if(dot(g,g)>0){float gl=len(g);if(gl>1.2f)g=g*(1.2f/gl);V n2=nor(n-(g-n*dot(g,n))*(trong?-1.f:1.f));if(dot(n2,d)<-.02f)n=n2;}
  if(dot(n,d)>-.01f)n=nor(n-d*(dot(n,d)+.01f));
  V wo=-d;if(dau){R.al=m.met>.5f?mix(V(.9f),m.col,.5f):m.col;R.n=n;}
  V f0=mix(V(m.f0),m.col,m.met);float Fs=mx(Fr(f0,dot(n,wo)));float dfl=m.mfp>0?.8f:mx(m.col)*(1-m.met);float ps=cl(Fs/(Fs+dfl+1e-6f),.08f,m.met>.98f?1.f:.95f);if(m.mfp>0)ps=cl(Fs,.1f,.9f);
  auto nee=[&](V p,V n,V ng,bool ex,const Mm*mm,V wo,float ps,V th){if(D.empty())return;int k=min((int)(r()*D.size()),(int)D.size()-1);V q=D[k].o+D[k].u*(2*r()-1)+D[k].v*(2*r()-1),w=q-p;float d2=dot(w,w),l=sqrtf(d2);w=w*(1/l);float c=-dot(w,D[k].n);if(c<=0||dot(w,n)<=0||dot(w,ng)<=0)return;float pl=d2/(c*D[k].a*D.size()),pb;V fc;if(ex){pb=dot(w,n)/3.14159265f;fc=V(pb);}else fc=bsdf(*mm,n,wo,w,ps,pb);if(mx(fc)<=0)return;Hit s;s.t=l*.9999f;if(CHINEN||!ban<true>(p+ng*1e-3f,w,s)){V x=th*fc*D[k].e*(1/pl)*(pl*pl/(pl*pl+pb*pb));float kx=mx(x);if(kx>gioi)x=x*(gioi/kx);L=L+x;}};
  nee(p,n,ng,false,&m,wo,ps,th);
  if(r()<ps||m.mfp<0){// thùy bóng
   float a=max(.0016f,m.ro*m.ro),u=r(),ph=6.2831853f*r(),ct=sqrtf((1-u)/(1+(a*a-1)*u)),st=sqrtf(max(0.f,1-ct*ct));V t,bb;khung(n,t,bb);V hh=nor(t*(cosf(ph)*st)+bb*(sinf(ph)*st)+n*ct);V w=hh*(2*dot(wo,hh))-wo;if(dot(w,ng)<=0)break;float pdf;V fc=bsdf(m,n,wo,w,ps,pdf);if(pdf<=0)break;th=th*fc*(1/pdf);d=w;o=p+ng*1e-3f;pdfT=pdf;}
  else if(m.mfp>0&&!trong){// đi ngẫu nhiên trong thịt quả
   th=th*((1-Fs)/(1-ps));V A3=m.col,al3;auto iv=[](float a){a=cl(a,0,.99f);return 1-expf(-5.09406f*a+2.61188f*a*a-4.31805f*a*a*a);};al3={iv(A3.x),iv(A3.y),iv(A3.z)};V q=p-ng*2e-3f,w=cosn(-n,r);bool ra=false;V no;for(int s=0;s<90;s++){float l=-logf(max(1e-7f,1-r()))*m.mfp;Hit hh;hh.t=l;if(ban<false>(q,w,hh)){const Tri&t=T[hh.i];no=nor(cross(t.e1,t.e2));if(dot(no,w)<0)no=-no;q=q+w*hh.t;ra=true;break;}q=q+w*l;th=th*al3;float k=mx(th);if(s>6){float z=cl(k,.05f,1);if(r()>z)break;th=th*(1/z);}float z=1-2*r(),a=6.2831853f*r(),s1=sqrtf(max(0.f,1-z*z));w={cosf(a)*s1,sinf(a)*s1,z};}
   if(!ra)break;p=q;ng=no;nee(p,no,no,true,&m,wo,0,th);d=cosn(no,r);o=p+no*1e-3f;pdfT=max(0.f,dot(d,no))/3.14159265f;}
  else{V w=cosn(n,r);if(dot(w,ng)<=0)break;Mm m2=m;m2.mfp=0;float pdf;V fc=bsdf(m2,n,wo,w,ps,pdf);if(pdf<=0)break;th=th*fc*(1/pdf);d=w;o=p+ng*1e-3f;pdfT=pdf;}
  dau=false;gioi=12;if(b>2){float z=cl(mx(th),.05f,1);if(r()>z)break;th=th*(1/z);}}
 R.c=L;if(!(R.c.x==R.c.x)||!(R.c.y==R.c.y)||!(R.c.z==R.c.z))R.c=V(0);return R;}
int main(int c,char**v){FILE*f=fopen(v[1],"rb");int W=atoi(v[3]),H=atoi(v[4]),N=atoi(v[5]),TH=atoi(v[6]);CHINEN=c>7;auto rd=[&](void*p,size_t n){if(fread(p,1,n,f)!=n){puts("thiếu dữ liệu");exit(1);}};
 int hd[4];rd(hd,16);float cam[18];rd(cam,72);cO={cam[0],cam[1],cam[2]};V at{cam[3],cam[4],cam[5]};cF=nor(at-cO);V up{cam[9],cam[10],cam[11]};cR=nor(cross(cF,up));cU=cross(cR,cF);cH=tanf(cam[6]*.00872664626f);cAp=cam[7];cFd=cam[8]>0?cam[8]:len(at-cO);float sx=cam[12],sy=cam[13];rd(ENV,64);
 M.resize(hd[0]);rd(M.data(),hd[0]*sizeof(Mat));for(int i=0;i<hd[1];i++){float q[12];rd(q,48);Den d;d.o={q[0],q[1],q[2]};d.u={q[3],q[4],q[5]};d.v={q[6],q[7],q[8]};d.e={q[9],q[10],q[11]};d.n=nor(cross(d.u,d.v));d.a=4*len(cross(d.u,d.v));if(dot(at-d.o,d.n)<0)d.n=-d.n;D.push_back(d);}
 for(int i=0;i<hd[2];i++){int q[4];rd(q,16);Tex t;t.w=q[0];t.h=q[1];t.c=3;vector<unsigned char>b((size_t)t.w*t.h*3);rd(b.data(),b.size());t.d.resize(b.size());for(size_t j=0;j<b.size();j++){float x=b[j]/255.f;t.d[j]=q[2]?(x<=.04045f?x/12.92f:powf((x+.055f)/1.055f,2.4f)):x;}TX.push_back(move(t));}
 int n=hd[3];T.resize(n);A.resize(n);for(int i=0;i<n;i++){float q[24];int m[2];rd(q,96);rd(m,8);V a{q[0],q[1],q[2]},b{q[3],q[4],q[5]},g{q[6],q[7],q[8]};T[i]={a,b-a,g-a};A[i].n0={q[9],q[10],q[11]};A[i].n1={q[12],q[13],q[14]};A[i].n2={q[15],q[16],q[17]};memcpy(A[i].uv,q+18,24);A[i].m=m[0];A[i].ob=m[1];}fclose(f);
 auto t0=chrono::steady_clock::now();dung(T,A);auto S=[&]{return chrono::duration<float>(chrono::steady_clock::now()-t0).count();};printf("tam giác %d, cây %.1fs\n",n,S());fflush(stdout);
 vector<float>O((size_t)W*H*9);atomic<int>y(0);vector<thread>th;for(int k=0;k<TH;k++)th.emplace_back([&]{for(int j;(j=y++)<H;)for(int i=0;i<W;i++){Rng r((uint64_t)j*W+i+1);V C(0),Al(0),Nn(0);for(int s=0;s<N;s++){float jx=(s+r())/N,jy=0;{uint32_t b=s;b=(b<<16)|(b>>16);b=((b&0xff00ff)<<8)|((b&0xff00ff00)>>8);b=((b&0xf0f0f0f)<<4)|((b&0xf0f0f0f0)>>4);b=((b&0x33333333)<<2)|((b&0xcccccccc)>>2);b=((b&0x55555555)<<1)|((b&0xaaaaaaaa)>>1);jy=fmodf(b*2.3283064e-10f+r()/N,1.f);}
   auto tent=[](float u){u=2*u;return u<1?sqrtf(u)-1:1-sqrtf(2-u);};float px=((i+.5f+tent(jx)*.85f)/W*2-1)*cH*W/H+sx*cH,py=(1-(j+.5f+tent(jy)*.85f)/H*2)*cH+sy*cH;V d=cF+cR*px+cU*py,fp=cO+d*cFd,o=cO;if(cAp>0){float a=6.2831853f*r(),q=sqrtf(r())*cAp;o=o+cR*(cosf(a)*q)+cU*(sinf(a)*q);}
   Ra R=vet(o,nor(fp-o),r);float k=mx(R.c);if(k>20)R.c=R.c*(20/k);C=C+R.c;Al=Al+R.al;Nn=Nn+R.n;}float*q=&O[((size_t)j*W+i)*9];float z=1.f/N;q[0]=C.x*z;q[1]=C.y*z;q[2]=C.z*z;q[3]=Al.x*z;q[4]=Al.y*z;q[5]=Al.z*z;q[6]=Nn.x*z;q[7]=Nn.y*z;q[8]=Nn.z*z;}});for(auto&t:th)t.join();
 FILE*g=fopen(v[2],"wb");fwrite(O.data(),4,O.size(),g);fclose(g);printf("xong %.1fs\n",S());}
