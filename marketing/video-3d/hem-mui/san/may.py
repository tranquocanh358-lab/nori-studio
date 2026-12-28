"""Góc máy của sân, khung dọc 9:16: tên: (vị trí, nhìn vào, tiêu cự mm trên cảm biến 36 mm). Tập 2 theo bảng cảnh trong phoi-hop/tap/hem-mui-02.md"""
MAY={'toan':((.75,-8.1,1.05),(-.12,2.5,2.2),25),'dj':((-1.5,-1.3,1.15),(.1,3.6,1.85),30),'doc':((1.9,-5.6,.45),(-2.2,-.2,1.35),27),'dat':((.4,-5.9,.28),(.1,1.5,1.55),24)}
TAP2={
 'te':((-.30,-6.35,.20),(.92,-3.3,1.05),23),          # 0–2,5   sát đất, Vịt bay lố qua ống kính
 'phan':((2.62,-.28,1.16),(3.17,.86,1.10),40),        # 2,5–4   cận móng gạch vạch 47
 'nhin_xuong':((.62,-4.35,3.7),(.80,-3.85,0),30),     # 4–7     Vịt nằm chữ đại giữa ba ghế
 'choi':((-1.0,-6.2,.80),(.95,-2.4,.95),33),          # 7–16    trung cảnh Dê với cây chổi, sàn trước mặt để vẽ bụi
 'bay':((-1.75,-6.75,.40),(.95,-3.45,.98),25),         # 21–25   theo Vịt qua ba ghế
 'tuong_loa':((1.35,-.35,.62),(2.38,3.6,1.35),23),    # 25–27   Vịt với tường loa
 'doan_dep':((-.15,-4.9,.55),(2.35,.8,1.55),22),      # 29–46   cột, thanh vàng, bìa cứng trong cùng một khung
 'leo_cot':((.75,-1.75,.75),(2.95,1.25,1.75),23),     # 36       Dê ngang người trên cột
 'den_sang':((-.35,-7.3,.95),(1.15,2.4,1.60),25),     # 46–48,5 toàn, đứng yên: Dê trái, Vịt và loa phải
 'vet_cot':((2.05,-1.35,.95),(3.30,1.1,2.05),25)}     # 57–61   từ chỗ Trâu ngước lên vệt trên cột
MAY.update(TAP2)
