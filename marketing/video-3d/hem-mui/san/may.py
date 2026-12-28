"""Góc máy của sân, khung dọc 9:16: tên: (vị trí, nhìn vào, tiêu cự mm trên cảm biến 36 mm).
Tập 2 khớp 12 khung N5 của Raphael (số khung ghi cuối dòng). AN: đồ nên giấu ở góc đó"""
MAY={'toan':((.75,-8.1,1.05),(-.12,2.5,2.2),25),'dj':((-1.5,-1.3,1.15),(.1,3.6,1.85),30),'doc':((1.9,-5.6,.45),(-2.2,-.2,1.35),27),'dat':((.4,-5.9,.28),(.1,1.5,1.55),24)}
TAP2={
 'te':((2.75,-5.30,.30),(.30,-3.0,1.16),23),          # N5-01  1,5 s  sát đất, Vịt bay lố qua ống kính
 'phan':((2.72,-.02,1.14),(3.13,.84,1.09),34),        #        3 s    cận móng gạch vạch 47
 'nhin_xuong':((.62,-4.35,3.7),(.80,-3.85,0),30),     #        5 s    Vịt nằm chữ đại giữa ba ghế
 'choi':((-.55,-6.7,.78),(.30,-1.5,1.32),26),         # N5-02  8 s    Dê chống chổi
 've_phan':((-.66,-8.05,.92),(-.62,-5.3,.74),23),      # N5-03  12 s   hình phấn trên sàn, ba ghế phía sau
 'mat_de':((.50,-3.98,.90),(.34,-2.75,.85),50),       # N5-07  31 s   rất cận mắt Dê, nền nhòe (xem NET)
 'quan':((2.55,-5.35,.80),(2.35,-1.0,1.22),26),       # N5-04  19,5 s bà Rùa trái, Dê cầm mâm phải
 'bay':((-1.10,-5.55,.32),(1.02,-3.25,1.24),23),         # N5-05  23 s   theo Vịt qua ba ghế
 'tuong_loa':((1.35,-.35,.62),(2.38,3.6,1.35),23),    #        25 s   Vịt với tường loa
 'phich':((.62,-1.98,.27),(.60,2.4,1.02),23),        # N5-06  28 s   phích văng ở tiền cảnh, Vịt lao về phía loa
 'leo_cot':((.70,-1.95,.70),(2.55,1.55,2.05),23),     # N5-08  36 s   Dê ngang người trên cột
 'nghien':((.12,-3.25,.42),(1.32,-1.45,1.0),27),     # N5-09  40 s   mâm nghiến thanh vàng
 'moc_vit':((-.55,-5.15,.55),(.62,-.6,1.28),25),      # N5-10  43 s   một tay trên bìa, móc cổ áo Vịt
 'den_sang':((.35,-3.35,1.02),(.45,3.2,1.70),21),    # N5-11  47 s   đèn sáng: toàn sân, cả hội (xem CHO)
 'vet_cot':((1.45,-1.20,.62),(2.62,2.4,2.45),21)}     # N5-12  59 s   ngước lên vệt bạc xoắn quanh cột
AN={'ve_phan':['bat'],'mat_de':['ghe'],'te':['bat'],'choi':['bat'],'quan':[],'moc_vit':['ghe'],'toan':['bat']}
MAY.update(TAP2)
NET={'mat_de':(1.00,1.0),'phan':(.80,2.8)}                 # lấy nét: (cách máy mấy mét, khẩu độ)
# chỗ đứng: ai -> (x, y, hướng mặt theo độ, 0 là quay lưng vào máy, 180 là nhìn ra máy)
CHO={'den_sang':{'de':(-.38,-.95,200),'vit':(2.30,2.80,150),'trau':(-1.28,1.50,-115),'ga':(-.56,1.62,-115),'rua':(-.17,1.10,-110)},
 'choi':{'de':(-.12,-3.75,170),'vit':(.72,-2.5,190)},'ve_phan':{'de':(-1.28,-5.45,215),'vit':(.22,-5.35,160)},'mat_de':{'de':(.34,-2.75,190)},'quan':{'de':(3.05,-3.2,180),'rua':(2.5,-1.28,180)}}
