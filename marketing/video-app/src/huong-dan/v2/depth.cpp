// Bộ lấy mẫu cho máy không GPU. Cùng hệ tọa độ và tia nhìn với FS trong san.js.
// dst BGR, tex BGRA đã nhân alpha, depth lấy từ cao.bin 2160 x 2376 của lop.py.
#include <algorithm>
#include <cmath>
using namespace std;
constexpr int W=1080,H=1188;

extern "C" void project(unsigned char *dst, const unsigned char *tex,
                        const float *depth, const float *M, float kx, float ky,
                        int left, int top, int right, int bottom) {
    const auto height = [&](float u,float v) {
        return depth[clamp(int(v*2),0,2*H-1)*2*W + clamp(int(u*2),0,2*W-1)];
    };
    const float travel=hypotf(kx,ky);
    const int steps=int(11+travel*2.1f);
    // Duyệt từ gần tới xa, chia đôi khoảng có giao điểm. Giữ mặt tường gần
    // tại chỗ khuất; không trộn độ sâu giữa lan can và căn phòng phía sau.
    const float dh=7.3f/steps;
    for (int y=top; y<bottom; y++) {
        for(int x=left; x<right; x++){
            float d=1.f/(M[6]*x+M[7]*y+M[8]);
            float u=(M[0]*x+M[1]*y+M[2])*d, v=(M[3]*x+M[4]*y+M[5])*d;
            if (u<0 || v<0 || u>=W || v>=H) continue;
            float a=u, b=v;
            if(travel>.03f){
                float lo=3.52f;
                for(int n=0;n<steps && height(u+lo*kx,v+lo*ky)<lo;n++) lo-=dh;
                float hi=lo+dh;
                for(int n=0;n<6;n++){
                    float mid=(hi+lo)*.5f;
                    if(height(u+mid*kx,v+mid*ky)>=mid) lo=mid;
                    else hi=mid;
                }
                a+=lo*kx; b+=lo*ky;
                if(height(a,b)-lo>.16f){
                    float edge=hi+1.25f/travel;
                    float ex=u+edge*kx,ey=v+edge*ky;
                    float back=min(height(ex,ey),lo);
                    float mx=2*ex-u-back*kx,my=2*ey-v-back*ky;
                    bool mirror=fabsf(height(mx,my)-back)<.5f;
                    a=mirror?mx:ex; b=mirror?my:ey;
                }
            }
            a-=.5f; b-=.5f;
            if(a<0 || b<0 || a>=W-1 || b>=H-1) continue;
            int i=int(a), j=int(b);
            const unsigned char *s=tex+4*(W*j+i);
            float dx=a-i,dy=b-j;
            auto sample=[&](int c){
                return (s[c]*(1-dx)+s[c+4]*dx)*(1-dy)
                     +(s[c+4*W]*(1-dx)+s[c+4*W+4]*dx)*dy;
            };
            float alpha=sample(3);
            if(alpha<.5f) continue;
            unsigned char *out=dst+(W*y+x)*3;
            for(int c=0;c<3;c++)
                out[c]=min(255.f,sample(c)+(1-alpha/255.f)*out[c]+.5f);
        }
    }
}
