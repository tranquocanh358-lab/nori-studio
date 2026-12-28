import time,json,numpy as np
from vieneu import Vieneu
t=time.time(); v=Vieneu(); print('nạp',round(time.time()-t,1),flush=True)
P={l:i for l,i in v.list_preset_voices()}; ids=list(P.values()); print(ids,flush=True)
def g(n): return next(i for l,i in P.items() if n in l or n in i)
D=[("vit","Mỹ Duyên","Thôi, nghỉ! Cái ván này nó ghét tao."),("de","Đức Trí","Bốn mươi bảy."),("vit","Mỹ Duyên","Bốn mươi bảy cái gì?"),
("de","Đức Trí","Bốn mươi bảy lần té. Mà có đúng hai kiểu. Thiếu sáng tạo."),("trau","Thanh Bình","Xin lỗi, cho Trâu hỏi. Té, có đau không?"),
("vit","Mỹ Duyên","Đau chớ sao không!"),("ga","Quang Sơn","Tránh ra! Gà Cồ đây! Coi anh biểu diễn nè!"),("de","Đức Trí","Kiểu thứ ba."),("rua","Kim Thanh","Trà đá, không con?")]
for k,(n,vo,s) in enumerate(D):
    a=np.asarray(v.infer(s,voice=g(vo))); v.save(a,f"c{k}-{n}.wav"); print(k,n,vo,round(len(a)/48000,2),round(time.time()-t,1),flush=True)
