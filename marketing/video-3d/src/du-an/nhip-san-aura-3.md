# Cửa 1 · Bảng nhịp "Săn aura" tập 3 · Chợ hoa Tết

- Nhánh: `grok/san-aura-3`, tách từ `claude/awesome-ramanujan-x072nr`. Phát triển từ ý tập 3 ở N11.
- Dự kiến: `marketing/video-3d/src/the-gioi-3.js`, `marketing/video-3d/src/du-an/san-aura-3.js` (chép từ `san-aura.js`), `marketing/video-3d/src/nhac-san-aura-3.py`. Không sửa `may.js`, `de-bong.js`, `the-gioi.js`, `the-gioi-2.js`.
- Khuôn: **23,5 giây**, 120 nhịp/phút, 47 nhịp (1 nhịp = 0,5 giây), 60 khung/giây = 1.410 khung. 1080×1920, một cú máy liền, 0 lần cắt, khung cuối nối khung đầu.
- Nhân vật: Bé Dê (mắt lờ đờ, mảng lông cam, sừng vàng, dây chuyền vàng, áo **GOAT** trước ngực, lưng áo in riêng **2027** đọc xuôi) và Cục Aura (giọt sáng vàng). Người đi chợ là bóng người phụ tự dựng, đơn giản, không lấy nhân vật của ai. Nhạc và tiếng tự tổng hợp. Không gắn sản phẩm.

## Mục tiêu duy nhất
Bé Dê ôm cành đào to gấp đôi người, lách giữa chợ hoa chật cứng, và muốn bắt Cục Aura đang nhún trên cành. Tắt tiếng vẫn hiểu: cành đào quét qua làm cả chợ cúi né; Bé Dê đuổi Aura qua rừng quất và vườn đào, hụt ba lần khác nhau rồi dùng chính cánh hoa đào để dụ Aura; về chợ, cả đám đông **đã cúi né từ trước** dù Bé Dê chưa xoay cành.

## Ba điểm hơn tập 2
1. **Hình:** chợ hoa đông người, phản ứng nối nhau thành một làn sóng; ba thế giới tím xanh, xanh lá cam và hồng, khác biển phở vàng và trang vở của tập 2.
2. **Diễn xuất:** một đạo cụ đi suốt phim là cành đào. Bé Dê tỉnh bơ suốt cảnh, chỉ **cười thật một lần** khi bắt được Aura (16,0s). Cách bắt mới: dùng cánh hoa dụ, không lặp cảnh giả thua của tập 2.
3. **Tiếng và nhịp:** nhạc tự làm bằng tiếng gảy, tiếng tre và gõ gỗ tự tổng hợp; mỗi lần đám đông cúi né là một chuỗi tiếng "sột" liên tiếp. Kết phim gọi lại trò quét cành ở đầu phim.

## Ba thế giới

| Thế giới | Đạo cụ chính | Bảng màu |
|---|---|---|
| **1. Chợ hoa Tết** | Sạp hoa cúc, chậu quất, bó đào, lì xì trơn không chữ, mái bạt, cành đào dài của Bé Dê, người đi chợ ôm hoa | Trời chiều tím xanh #3D356E, mái bạt xanh ngọc #2E8C8A, đất nâu đỏ #8A4B3C, điểm hoa vàng #F6C945. Giữ nền đủ tối để giọt Aura vàng nổi lên |
| **2. Rừng quất khổng lồ** | Cây quất cao như cột, quả quất to bằng quả bóng lớn có thể giẫm và lăn, lá quất làm bậc, vỏ quả có lỗ sần | Lá xanh đậm #145C3E, xanh tươi #3E9B4F, quả cam #FF8A1F, sương xanh #6FAE7A |
| **3. Vườn hoa đào hồng** | Cành đào khổng lồ uốn làm cầu, hoa đào năm cánh to bằng cái bát, cánh hoa bay, cổng hoa ở cuối vườn | Hồng đậm #E84D8A, hồng phấn #FFB3D1, cành nâu tím #5A3048, trời tím nhạt #B9A4E8 |

## Luật dàn cảnh
- Máy luôn bám Bé Dê, cách tâm Bé Dê **ít nhất 3,5 đơn vị** (dự kiến 7–12). Máy luôn lệch sang **bên phải của Bé Dê**; cành đào cầm bên tay trái, nằm phía xa máy. Khi đổi bên phải đi vòng phía trên và phía trước, không đi xuyên người.
- Mỗi cổng rộng hơn cả Bé Dê lẫn cành đào dựng dọc. Thấy rõ thế giới bên kia trước khi qua. Viền cổng, ánh sáng sát cổng và sương giống nhau ở hai bên; trộn ánh sáng dần trong khoảng 1 giây trước cổng bằng `tronNen`, không chớp màu. Kiểm dòng `chớp` phải rỗng.
- Bé Dê luôn trong khung, không để lá, hoa hay người che mặt quá 0,2 giây. Đám đông đứng sau và hai bên, không đi cắt trước mặt máy.
- Chữ trên hình tối đa 5 từ mỗi dòng, 2 dòng, trong y 150–420, x 90–990. Tiếng chạm khớp lệch không quá 2 khung, lấy mốc từ `window.suKien`.

## Bảng nhịp (12 nhịp · 23,5 giây)

| # | Giây | Cảnh | Dáng và hành động | Máy quay | Chữ trên hình | Tiếng | Đạo cụ cổng |
|---|---|---|---|---|---|---|---|
| 1 | 0,0–2,0 | Chợ hoa Tết chật người, chiều tà. Ngay từ khung 0 thấy mặt Bé Dê, cành đào và các sạp hoa. | Bé Dê đi ngang từng bước như cua, tay trái ôm cành đào dài, người ngả sang phải giữ thăng bằng. Mặt lờ đờ. Cục Aura nhún trên nhánh đào ngang ngực. **1,5s, lần thử 1:** Bé Dê hất cành lên và chụp tay phải; Aura bật sang nhánh cao hơn, tay Bé Dê chỉ nắm được một cánh hoa. | 3/4 trước mặt, cách 9 đơn vị, lùi dần theo bước ngang. Bé Dê cao khoảng 40% khung. | **Ôm đào, bắt aura!** (đã rõ từ cuối phim trước; mờ dần 2,5–3,0s) | Nhạc vào ngay; 1,5s tiếng cành "vút", 1,6s tiếng nắm hụt "phạch". | Chưa có. Chỉ là cành đào của Bé Dê. |
| 2 | 2,0–4,0 | Vẫn chợ hoa. Phía trước, hai chậu quất lớn ở một sạp đan cành thành vòm lá. | Bé Dê xoay ngang để nhường một người ôm chậu cúc. Cành đào quét ngang sau lưng: **2,5s** cả dãy người đi chợ cúi rạp nối nhau như sóng. Bé Dê từ từ quay mắt nhìn lại, mặt tỉnh bơ. Aura bay vào vòm lá; **3,0s** Bé Dê dựng cành thẳng, cúi thấp người chạy tới. | Vòng cao hơn một chút, nhìn chéo từ trên để thấy làn sóng người cúi, rồi hạ xuống theo sau lệch bên phải, cách 10 đơn vị. | **Ôm đào, bắt aura!** tới 3,0s rồi tắt | Chuỗi "sột, sột, sột" theo từng người cúi; tiếng lá mở "soạt" ở 3,0s; nhạc nín nửa nhịp trước 4,5s. | **Cổng 1 · vòm lá quất.** Hai chùm lá tách ra, qua vòm thấy rừng quất xanh. Ánh sáng xanh và viền lá #145C3E giống nhau hai bên. |
| 3 | 4,0–6,0 | **Cổng 1 lúc 4,5s** → rừng quất khổng lồ. | Bé Dê nhảy qua cổng, ôm cành đào dựng dọc. Bên kia đáp xuống lúc **5,0s**, hai gối khuỵu, đứng thẳng nhìn lên những quả quất khổng lồ, mắt mở to. | Đi sau lệch phải và cao hơn vai, cách 8 đơn vị, qua cổng sau Bé Dê; bên kia vòng dần ra 3/4 trước mặt. Không cắt. | Không | **4,5s** "vù" lá dày; **5,0s** "bịch" đáp đất; nhạc đổi sang tiếng gảy trầm hơn. | Cổng 1 · vòm lá quất, bên rừng cũng viền lá xanh đậm và quả cam. |
| 4 | 6,0–8,0 | Rừng quất. Aura nhảy trên một quả quất lớn nằm sát đất. | **Lần thử 2:** Bé Dê nhảy lên quả quất, dùng đầu cành đào khum lại như vợt vớt Aura lúc **6,5s**. Aura bay vút lên. Quả quất lăn dưới chân: Bé Dê chạy tại chỗ trên quả, rồi **7,5s** dang hai chân ngồi phịch, cành đào vẫn dựng. | Bám ngang, cách 11 đơn vị để thấy trọn người, cành đào và quả quất. | Không | **6,5s** cành quét "vút"; quả lăn "rột rột"; **7,5s** ngồi phịch "bộp". | Không có cổng mới. |
| 5 | 8,0–10,0 | Rừng quất → **cổng 2 lúc 9,0s** → vườn hoa đào hồng. | **8,0s** Bé Dê bật dậy bằng một cú chống cành đào. Aura chui vào nụ đào khổng lồ đang nở. Bé Dê chạy ba bước, **9,0s** nhảy chúm chân qua cổng; đáp xuống cành đào lớn bên kia lúc **9,5s**, hai tay dang ra giữ thăng bằng. | Theo sau lệch phải, cách 9 đơn vị; qua cổng thì nâng cao, nhìn theo chiều dọc của vườn đào. Không cắt. | Không | **8,0s** chống cành "cốc"; **8,3s** nụ nở "bừng" nhẹ; **9,0s** "vù" mềm; **9,5s** đáp "cạch". | **Cổng 2 · nụ đào khổng lồ** rủ xuống cuối lối đi, nở thành vòm năm cánh. Ánh hồng lan dần lên lá quất từ 8,0s. Hai bên cùng hồng #E84D8A và #FFB3D1. |
| 6 | 10,0–12,0 | Vườn hoa đào. Aura đậu giữa một bông đào to bằng cái bát. | **Lần thử 3:** Bé Dê nhón chân, co người lấy đà rồi **11,0s** phóng dài ngang người, vươn tay phải. Aura lách lên trên. Bé Dê rơi ngồi vào lòng bông hoa lúc **11,5s**; cánh hoa ôm tới ngang bụng rồi bật ra, hất Bé Dê lên. Mặt luôn lộ. | Máy ngang tầm mắt rồi hạ thấp khi Bé Dê nhảy, cách 10 đơn vị; nâng lên theo cú bật. | Không | **11,0s** "vút"; **11,5s** rơi vào hoa "bụp"; cánh hoa bật "boing". | Không có cổng mới. |
| 7 | 12,0–14,0 | Vườn hoa đào. | Bé Dê đáp xuống, đứng dang chân, gỡ một cánh hoa trên sừng vàng. Mắt nhìn cánh hoa, rồi nhìn cành đào, rồi nhìn Aura. **13,0s** Bé Dê lắc nhẹ cành đào, làm rơi một làn cánh hoa. Aura bị cuốn, bay theo từng cánh, lượn gần lại. | Vòng ra 3/4 trước mặt, cách 8 đơn vị; thấy rõ mắt liếc và cánh hoa rơi. | Không | **12,0s** đáp "cạch"; **13,0s** lắc cành "lách cách", kèm vài tiếng chuông nhỏ tự tổng hợp. | Không có cổng mới. |
| 8 | 14,0–16,5 | Vườn hoa đào. | Bé Dê **quỳ một gối**, uốn ngọn cành đào thành một tổ hoa ngang hông, phía xa máy. Aura đáp vào tổ lúc **14,5s**. Bé Dê đứng yên có chủ ý tới **15,0s**, chỉ mắt liếc. **15,5s** tay phải khép nhẹ ôm Aura vào bên hông phải. **16,0s** Bé Dê đứng bật dậy, cười thật, giơ cành đào. Aura không che mặt. | Đẩy chậm từ 9 xuống 7 đơn vị, ngang tầm mắt; lùi nhẹ khi Bé Dê bật dậy. | Không | Nhạc nhỏ dần; **14,5s** Aura đáp "tách"; im từ 14,7 tới 15,3s; **15,5s** "bụp"; **16,0s** nhạc bung vui. | Cuối nhịp, vòm hoa đào lớn hiện phía sau, lệch sang bên. |
| 9 | 16,5–18,5 | Vườn hoa đào → **cổng 3 lúc 17,0s** → chợ hoa Tết, đúng chỗ mở đầu. | Bé Dê ôm Aura bên hông phải (hạ ngang bụng dưới để không che mặt), tay trái cầm cành đào, nhảy chân trước qua cổng. **17,5s** đáp xuống chợ, ưỡn ngực, cành đào dựng thẳng đứng. | Theo sau lệch phải, cách 8 đơn vị; qua cổng vòng ra trước mặt Bé Dê, về góc máy mở đầu, cách 9 đơn vị. Không cắt. | Không | **17,0s** "vù" ngược; **17,5s** đáp "bịch"; tiếng chợ rì rào trở lại. | **Cổng 3 · vòm hoa đào lớn.** Bên chợ là vòm hoa đào của sạp hoa đào phía sau Bé Dê. Hai bên cùng sắc hồng #FFB3D1; ánh sáng chỉ chuyển dần sang tím xanh sau khi máy đã qua cổng. Vòm khép sau lưng Bé Dê. |
| 10 | 18,5–20,5 | Chợ hoa Tết. **Cú chốt.** | Bé Dê mới nhấc một chân bước tới, **19,0s cả đám đông đồng loạt cúi rạp**, dù cành đào vẫn dựng thẳng và chưa quét ai. Bé Dê khựng lại trên một chân, nhìn lên cành đào, nhìn đám đông, nhướng một bên mày. Giữ mặt này để người xem kịp hiểu. | Giữ 3/4 trước mặt, lùi từ 9 lên 11 đơn vị để thấy đám đông phía sau cùng cúi. Ổn định. | Không | **19,0s** cả đám đông "soạt" một lần thật to; sau đó nhạc tắt, chỉ còn tiếng chợ rất nhỏ. | Vòm hoa đào đã khép phía sau, chỉ còn là sạp hoa. |
| 11 | 20,5–22,0 | Chợ hoa Tết. | Cục Aura thấy đám đông cúi thì rung người cười, ở **20,5s** thoát khỏi tay, túm lấy cành đào. **21,0s** Aura giật cành: cành đào hạ ngang và xoay một vòng, kéo Bé Dê xoay theo. Lần này đám đông đã cúi sẵn nên không ai trúng. Bé Dê trợn mắt. | Lùi thêm tới 12 đơn vị, hơi cao, giữ trọn vòng xoay của Bé Dê và cành đào. Không tới gần khi Bé Dê xoay. | Không | **20,5s** Aura bật ra "tín"; **21,0–22,0s** "vù vù" theo vòng xoay; nhạc trở lại. | Không có cổng mới. |
| 12 | 22,0–23,5 | Chợ hoa Tết. Đám đông từ từ đứng dậy về đúng vị trí đầu phim. | **22,0s** Aura buông tay, đáp xuống nhánh đào ngang ngực, đúng chỗ ban đầu. Bé Dê dừng xoay, chân đứng lại đúng vị trí khung 0, mặt trở về lờ đờ, cành đào về góc cầm ban đầu. **23,0s** bắt đầu bước ngang đầu tiên để nối vào khung 0. | Về chính xác góc, khoảng cách và tốc độ của khung 0. **Khung cuối nối khung đầu** cả hình lẫn tiếng. | **Ôm đào, bắt aura!** hiện dần từ 23,0s, rõ hẳn đúng lúc sang khung 0 | **22,0s** "tách" khi Aura đáp; nhạc khép về đúng phách đầu, không có tiếng tách. | Không có cổng mới. |

## Rủi ro khi dựng
1. **Khó nhất: đám đông.** Nhiều nhân vật làm chậm lúc dựng và dễ che Bé Dê. Dùng ít mẫu người phụ lặp bằng InstancedMesh, đặt sau và hai bên, giữ lối trước mặt máy luôn trống.
2. **Cành đào** dài, dễ che mặt hoặc lướt qua máy, nhất là lúc xoay ở 2,0–3,0s và 21,0–22,0s. Luôn để cành ở phía xa máy; kiểm đường máy mỗi 0,25 giây quanh ba cổng và hai lần xoay.
3. **Nối vòng:** vị trí từng người trong đám đông, các cánh hoa rơi và góc cành đào phải khớp khung 0. Hạt cánh hoa tính theo hàm lặp của thời gian.

Chưa dựng khung nào; khoảng cách máy, độ che mặt và mối nối vòng hiện **chưa kiểm**.

## Tự chấm
**8/10** (chấm trên giấy, như người xem điện thoại tắt tiếng). Ba giây đầu hiểu ngay: bê hoa lớn giữa chợ đông và định bắt Aura; cú chốt cả chợ cúi né từ trước gọi lại đúng trò đùa đầu phim. Điểm trừ: 12 nhịp trong 23,5 giây khá dày, và cú bắt ở 14,0–16,0s có thể khó hiểu nếu cánh hoa không dẫn mắt người xem rõ từ Bé Dê sang Aura.

## Câu hỏi
HỎI CLAUDE: Tập này dùng 3 thế giới và 3 cổng, cổng cuối quay về chợ hoa như tập 2, thay cho 3 thế giới mới cộng một cổng về trong N11; được không?
HỎI CLAUDE: Cành đào của Bé Dê thay cho chậu quất trong N11 có ổn không, hay Claude muốn giữ cảnh ôm chậu quất?
