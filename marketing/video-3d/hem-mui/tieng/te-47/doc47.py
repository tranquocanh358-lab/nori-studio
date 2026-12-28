import sys,time,json
from vieneu import Vieneu
v=Vieneu(); t=time.time()
D=[("vit","Trúc Ly","Thôi, nghỉ! Cái ván này nó ghét tao."),("de","Đức Trí","Nhấc chân lên. Quét."),("de","Đức Trí","Mày toàn ngó cái ghế."),("de","Đức Trí","Ngó đâu, tới đó."),("vit","Trúc Ly","Ủa? Mày biết trượt hả?"),("de","Đức Trí","Biết quét."),
("ga","Quang Sơn","Tránh ra! Coi anh nè!"),("de","Đức Trí","Ui. Rớt."),("vit","Trúc Ly","Ê, thắng sao? Thắng sao?"),("trau","Minh Triết","Ơ, tối thui."),("vit","Trúc Ly","Tao, tao làm được hả?"),("de","Đức Trí","Ờ. Có té đâu."),
("rua","Kim Thanh","Gió mạnh ha, con."),("de","Đức Trí","Dạ. Gió."),("trau","Minh Triết","Gió, mà chạy lên tới đó luôn hả?"),("ga","Quang Sơn","Không sao!")]
json.dump(D,open('t47/loi.json','w'),ensure_ascii=False)
for k,(n,vo,s) in enumerate(D):
    if k%2!=int(sys.argv[1]): continue
    for b in range(3): v.save(v.infer(s,voice=vo),f"t47/{k:02d}-{n}-{b}.wav")
print('xong',round(time.time()-t))
