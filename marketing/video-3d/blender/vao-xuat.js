// Cửa vào để xuất cảnh ba chiều: nạp nguyên tập phim, không sửa file phim nào (các biến trong file phim được mở ra bởi goi-xuat.js)
import * as T from 'three';import * as D from '../src/du-an/baothuc-do.js';import '../src/du-an/de-baothuc.js';
const v=new T.Vector3,M=new T.Matrix4,IM=new T.Matrix4,b64=a=>{const u=new Uint8Array(a.buffer,a.byteOffset,a.byteLength);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s)};
let ds;
function dat_ten(){const g=new Map([[D.GI,'giuong'],[D.TU_,'tu'],[DE.root,'de'],[DH.root,'dh'],[D.DEN,'den'],[D.BAN,'ban'],[D.LO,'lo'],[D.DIA,'dia']]);D.CH.name='chan';D.NE.name='nem';D.LVM.name='longvu';let n=0;ds=[];
  const di=(o,nh)=>{nh=g.get(o)||nh;if(o.isMesh&&!(o.isInstancedMesh&&o.parent.long)){const m=[o.material].flat()[0];if(!o.name)o.name=nh+'_'+String(n).padStart(3,'0')+'_'+(m.color?m.color.getHexString():'shader');o.nh=nh;n++;ds.push(o)}for(const c of o.children)di(c,nh)};di(D.the,'phong')}
const vatLieu=m=>({loai:m.type,mau:m.color?.getHexString(),nham:m.roughness,kim:m.metalness,mo:m.opacity,trong:m.transparent,vc:!!m.vertexColors,phat:m.emissive?.getHexString(),anh:m.map?m.map.uuid:null});
const hien=o=>{for(let p=o;p;p=p.parent)if(!p.visible)return false;return true};
// trả về đỉnh thế giới; vật nhân bản (sao, khói, lông vũ) thì bung ra từng cái
function dinh(o){const p=o.geometry.attributes.position,n=o.isInstancedMesh?o.count:1,P=new Float32Array(p.count*3*n);for(let k=0;k<n;k++){M.copy(o.matrixWorld);if(o.isInstancedMesh){o.getMatrixAt(k,IM);M.multiply(IM)}for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i).applyMatrix4(M);const e=(k*p.count+i)*3;P[e]=v.x;P[e+1]=-v.z;P[e+2]=v.y}}return P}
window.mo=()=>{may.R.render=()=>{};dat_ten();const f=DE.dat;DE.dat=p=>f({...p,...(window.ep?.de||{})});const h=DH.dat;DH.dat=p=>h({...p,...(window.ep?.dh||{})})};
// tĩnh: lưới, uv, màu, vật liệu, ảnh. Gửi một lần cho mỗi vật
const da={},anh={};
window.xuat=(t,dt)=>{const chay=x=>{const ct=dat(x,0);D.the.updateMatrixWorld(true);return ct},chup=()=>{const r={};for(const o of ds)if(hien(o)&&(!o.isInstancedMesh||o.count))r[o.name]=dinh(o);return r};
  let a,c,ca,cc;if(dt){ca=chay(t-dt);a=chup();cc=chay(t+dt);c=chup()}const ct=chay(t),g=chup(),out={t,dt,may:[ca,ct,cc].map(q=>q&&({vi:q.vi,nhin:q.nhin,up:q.up,fov:q.fov,khau:q.khau})),vat:{},luoi:{},anh:{}};
  for(const o of ds){const P=g[o.name];if(!P)continue;const n=o.isInstancedMesh?o.count:1,khoa=o.name+':'+n;const r=out.vat[o.name]={n,p:b64(P)};
    if(dt&&a[o.name]?.length==P.length&&c[o.name]?.length==P.length){const V=new Float32Array(P.length);let to=0;for(let i=0;i<V.length;i++){V[i]=(c[o.name][i]-a[o.name][i])/(2*dt);to=Math.max(to,Math.abs(V[i]))}if(to>.01)r.v=b64(V)}
    if(o.long)r.gio=o.long.u.gio.value.toArray();
    if(!da[khoa]){da[khoa]=1;const G=o.geometry,q=G.attributes,ix=G.index?new Uint32Array(G.index.array):new Uint32Array(q.position.count).map((_,i)=>i),nh=G.groups.length&&Array.isArray(o.material)?G.groups.map(s=>[s.start,s.count,s.materialIndex]):null,mat=[o.material].flat(),mp=mat[0].map;let uv=null;if(q.uv){uv=new Float32Array(q.uv.array);if(mp){mp.updateMatrix();const w=new T.Vector2;for(let i=0;i<q.uv.count;i++){w.fromBufferAttribute(q.uv,i).applyMatrix3(mp.matrix);uv[i*2]=w.x;uv[i*2+1]=w.y}}}
      if(!q.normal)G.computeVertexNormals();
      out.luoi[o.name]={n,nh:o.nh,dem:q.position.count,ix:b64(ix),nm:b64(new Float32Array(G.attributes.normal.array)),lp:b64(new Float32Array(q.position.array)),uv:uv&&b64(uv),mau:q.color&&b64(new Float32Array(q.color.array)),mi:o.isInstancedMesh&&o.instanceColor?b64(new Float32Array(o.instanceColor.array.slice(0,n*3))):null,nhom:nh,vl:mat.map(vatLieu),long:o.long?{dai:o.long.u.dai.value,day:o.long.u.day.value,mau:o.long.color.getHexString(),ngan:b64(new Float32Array(q.ngan.array)),goc:b64(new Float32Array(q.goc.array))}:null}}
    for(const m of[o.material].flat())if(m.map&&m.map.image?.toDataURL&&anh[m.map.uuid]!==m.map.version){anh[m.map.uuid]=m.map.version;out.anh[m.map.uuid]=m.map.image.toDataURL('image/png')}}
  return JSON.stringify(out)};
