# Bảng kiểm nghề phim cho Bé Dê

Đọc `CACH-LAM.md` trước (cách chạy), file này là luật dựng cho hay. Mọi số khung tính ở **60 khung/giây**; "24" nghĩa là đổi từ số khung phim 24 (nhân 2,5).
Dấu: **[N]** có nguồn (phần lớn là nguồn cấp hai, làm điểm xuất phát), **[T]** tính ra từ công thức, **[Ư]** tự ước, sai thì sửa theo mắt nhìn. Nguồn và giấy phép nằm trong ghi chú nghiên cứu.

## A. Trước khi viết mã
1. Kể được tập trong một câu "Bé Dê muốn X, mà Y". Không kể được thì chưa dựng.
2. Mỗi lúc chỉ một ý. Đổ đen Bé Dê ở 6 thế chính, thu còn 108×192: vẫn đoán ra đang làm gì mới đạt **[N, cỡ thu là Ư]**.
3. Bảng 6 ô màu: vui = đậm và ấm, hụt = giảm độ đậm 40–60% và lạnh, thắng = đậm nhất phim. Chỉ một chỗ được đậm nhất **[N ý, Ư số]**.
4. Leo thang đúng 3 nấc, mỗi nấc to hoặc lạ hơn khoảng 2 lần, nấc sau ngắn hơn nấc trước 20–30% **[Ư]**.
5. Khung 0 phải là ảnh bìa: mặt rõ, đang có chuyện dở dang, không cần đọc chữ cũng tò mò.
## B. Cử động thân
6. Lò xo `kenh` chỉ cho quá đà và lắng, **không tự lấy đà**. Lấy đà phải đặt thêm phím ngược hướng trước cú chính.
7. Lấy đà: nhỏ 10–15 khung, nhảy cao 18–24 khung, cú lớn nhất phim 30–36 khung **[N mức 10–15, còn lại Ư]**.
8. Biên độ lấy đà 20–30% cú chính; nhún `sq` khoảng −0,15 tới −0,25; ngả ngược 5–10° **[N]**.
9. Bay lên 15–20 khung, rơi 12–15 khung; treo ở đỉnh thêm 4–8 khung **[N; đỉnh Ư]**.
10. Chạm đất: bẹp nhất trong 5–8 khung, còn 75–85% chiều cao; bung 115–130%; lắng 15–20 khung. Cú khổng lồ mới bẹp tới 62% **[N; 62% là giới hạn mã]**.
11. Chọn `z` theo độ quá đà mong muốn (đáp bậc, đích đứng yên) **[T]**:
    `z=.3` vọt 37% · `.4` 25% · `.5` 16% · `.6` 9% · `.7` 5%.
    Tay, đầu bông `.4–.5`; tai, râu, dây chuyền `.22–.3`; máy quay `.9–1`; vật nặng `.6–.7` **[Ư]**.
12. Đỉnh vọt tới sau `30/(f·√(1−z²))` khung; lắng còn 5% sau khoảng `28,6/(z·f)` khung **[T]**. Ví dụ `f=3,z=.4`: đỉnh khung 11, lắng khung 24.
    Muốn vọt đúng phách thì đổi đích sớm hơn phách đúng bằng số khung đỉnh.
13. Lệch nhịp: hông 0, đầu +5, tay +10, tai và râu +15 khung; phần đuôi còn đung đưa 5–10 khung sau khi thân dừng **[N]**.
14. Hai tay hai chân không đổi thế cùng một khung: lệch 2–4 khung **[Ư]**.
15. Đứng nghe nhạc vẫn thở: cao thấp 1–1,5%, chu kỳ 2–2,5 giây **[N]**.
16. Nặng nhẹ nằm ở thời gian: Bé Dê nhẹ nên bật nhanh, lông theo sau; vật khổng lồ di chuyển chậm hơn 2–3 lần, tiếng trầm hơn **[Ư]**.
## C. Mắt, lông mày, mặt
17. Thứ tự một ý nghĩ: mắt → lông mày (+2–4 khung) → đầu (+5–10) → thân (+10–15) **[N mắt trước đầu 5–10; còn lại Ư]**.
18. Bé Dê **chưa có lông mày và chưa liếc được**. Nên thêm (chưa có trong mã) `mayl, mayr, maynghieng, nhinx, nhiny, mi`. Lông mày dạng viên con nhộng dài ~.3, dày ~.045, cao hơn mắt ~.12; lên xuống ±.12; nghiêng ±25° **[Ư]**.
    Mắt đen tuyền nên "liếc" = xoay cả mắt ±12° và dời đốm sáng tối đa 25% bề rộng mắt.
19. Bốn mặt đủ xài: **tỉnh** (mi hạ 25%, mày ngang), **ủa** (một mày cao, đầu nghiêng 8°), **hoảng** (mắt to 115%, mày cao, miệng tròn), **đắc ý** (mi hạ 40%, một mày) **[Ư]**.
20. Chớp: nhắm 5, giữ 2, mở 8 khung **[N đổi từ 24]**. Không chớp đối xứng. Hai mắt lệch 1–2 khung. Nghỉ 2,5–4 giây, khoảng nghỉ không đều.
21. Chớp khi đổi ý hoặc khi quay đầu, không chớp ngay lúc va chạm **[N]**.
22. Mỗi 8 giây ít nhất một lần thấy mặt rõ ≥24 khung, mặt cao ≥18% khung hình **[Ư]**.
## D. Gây cười không lời
23. Công thức: chuyện xảy ra → giữ im 24–36 khung → **mắt** nhận ra → giữ 15–24 → thân mới phản ứng **[Ư, ghép từ C và dòng 24]**.
24. Rơi xa kiểu Chuck Jones: rơi khuất 45 khung, trống 35 khung, rồi mới "bịch" (18 + 14 khung của 24) **[N]**. Ông nói lệch 1/24 giây là bớt vui, nên thử 32/35/38 rồi chọn bằng mắt.
25. Khoảng lặng tối đa 72 khung (1,2 giây). Trong đó hình vẫn có đúng một thứ nhỏ động đậy: chớp mắt, một sợi lông, một giọt.
26. Cú cười bằng tương phản: phản ứng nhỏ cho chuyện to, hoặc ngược lại. Mặt tỉnh mặc định; mặt hoảng tối đa 2 lần/tập **[Ư]**.
27. Báo trước 2 lần, phá ở lần thứ 3. Sau cú cười giữ 20–30 khung cho người ta kịp thấy rồi mới sang chuyện mới **[Ư]**.
## E. Khung dọc và máy quay
28. Trong 1080×1920: mặt ở y 520–1050, hành động ở x 160–900. Chữ theo vùng an toàn trong `CACH-LAM.md` **[Ư]**.
29. Bé Dê chiếm: toàn 25–40% chiều cao, vừa 55–65%, sát trên 100% **[N]**. Cả tập phải có đủ ba cỡ, đổi cỡ ít nhất mỗi 8 giây **[Ư]**.
30. Trước mặt chừa trống nhiều hơn sau lưng: 60/40 **[Ư]**. Đi lên thì chừa trên đầu, rơi thì chừa dưới chân.
31. Lùi/tiến êm: 180–240 khung cho 10%. Lia gấp: 8–12 khung **[N đổi từ 24/30]**. Máy theo sau nhân vật 6–10 khung, dừng sau 10–15 khung **[Ư]**.
32. Rung máy chỉ khi đập nặng: ≤0,8 giây, tắt theo `exp(-7t)`, tối đa 3 lần/tập **[Ư]**.
## F. Dựng, tốc độ, nối cảnh
33. Đoạn thường: một việc mới mỗi 1–2 phách. Trước cú lật bỏ trống 1–2 phách.
34. Va chạm nằm đúng phách. Nếu có cắt cảnh, cắt 2–4 khung trước phách và cắt **giữa lúc đang cử động** **[Ư; cắt giữa cử động thì N]**.
35. Cắt cảnh thì điểm nhìn cảnh sau nằm trong 15% bề rộng quanh điểm nhìn cảnh trước; nếu không thì đưa về giữa **[N ý, Ư số]**.
36. Khớp hình: cùng dáng (tròn→tròn), cùng tâm, cỡ lệch ≤10%, cùng hướng và tốc độ. Che bằng nhòe 4–6 khung **[Ư]**.
37. Quay chậm: từ 100% xuống 25–30% trong 8–12 khung, giữ 30–50 khung, trả nhanh trong 4–6 khung ngay trước va chạm. Tối đa 2 lần/tập **[Ư]**. Đổi giờ bằng hàm t liên tục, không nhân đôi khung.
38. Nhòe: mở cửa 0,5 khung là chuẩn, 0,6 đang dùng là ổn; 0,3 cho cú giòn; 0,8 cho lia gấp **[T/Ư]**.
39. Số khung phụ: `n ≥ điểm ảnh đi mỗi khung × cửa / 8`. Ví dụ 130 điểm × 0,6 / 8 ≈ 10 **[Ư]**. Thấy bóng chồng thành bậc thì tăng n đúng đoạn đó trong `soPhu`.
40. Nối vòng: khớp vị trí **và vận tốc**, màu trời, sáng, máy, pha lò xo, đuôi nhạc. So khung cuối+1 với khung 0: chênh trung bình <1/255 **[Ư]**.
41. Đừng khép chuyện bằng dáng cúi chào. Việc cuối phải là nguyên nhân của khung đầu; 2 giây cuối không chữ kết, không đứng chào **[Ư]**.
## G. Tiếng
42. Va chạm có 3 lớp: đầu sắc 5–20 mili giây, thân 80–200, đuôi 300–900. Vật mềm bỏ bớt đầu sắc, vật to thêm tiếng dưới 80 Hz **[Ư]**.
43. Vút trước va chạm: dài 200–400 mili giây, to nhất cách va chạm 1–2 khung **[Ư]**.
44. Tiếng không được sớm hơn hình quá 2 khung, trễ tối đa 5; va chạm nhắm 0 đến +1 khung **[N 45/125 mili giây; mức nhắm Ư]**.
45. Trước cú to nhất: cắt nhạc 0,5–1 giây **[N]**; giữ nền thật nhỏ (gió, dế) để không tưởng hỏng tiếng.
46. Tối đa 3 tiếng rõ cùng lúc. Tiếng chính nổi hơn nhạc 4–6 dB, nhạc né 3–6 dB trong 150–250 mili giây **[Ư]**.
47. Một tiếng riêng của Bé Dê lặp mọi tập (be ngắn, 3 nốt), đặt trong 3 giây đầu. Tiếng lặp nhiều lần thì đổi cao độ ±3–6% **[Ư]**.
48. Tắt tiếng xem trọn chuyện vẫn hiểu; nhắm mắt nghe vẫn biết lúc nào hụt, lúc nào thắng.
## H. Hình trong three.js (máy không có card đồ họa)
49. Thạch: bề mặt `roughness .1–.2` + viền sáng fresnel mũ 1,5–2 + sáng xuyên lưng: `pow(sat(dot(V,-normalize(L+N*.1..3))),2..4) * (1-độ dày)` **[N công thức]**. Tâm đậm, mép sáng và ngả ấm. Đừng dùng `transmission`.
50. Tai và mũi ửng hồng khi ngược sáng: cùng công thức, mạnh 0,2–0,35 **[Ư]**.
51. Lông: chân sợi tối 50–60%, ngọn sáng 105–110% (đang có). Thêm viền sáng nhẹ và ngọn nhạt hơn 5–10%. Bé dê phụ nhỏ dưới 25% khung chỉ cần 6 lớp thay vì 11 **[Ư]**: số lớp phải là biến, vì mã đang chia cứng cho 11.
52. Vải: `roughness .8–.9`, thêm viền nhung `pow(1−dot(N,V),3)*.15`; nhẹ hơn vật liệu Physical. Nếp chỉ sâu ở khớp và gấu; gấu trễ thân 6–10 khung **[Ư]**.
53. Chất lỏng: mặt = 2–3 sóng sin khác chu kỳ + một lò xo nghiêng ngược gia tốc; giọt văng 8–20 viên, cỡ lệch 0,4–1,8, dính lại rồi rút trong 20–36 khung **[Ư]**. Metaball: lưới 32–40 là đủ, tăng gấp đôi tốn 8 lần ô nhớ **[N 8 lần]**.
54. Khói bông: 6–14 quả cầu méo, nở nhanh 6–10 khung, trôi 30–50 khung, **thu nhỏ cho hết** thay vì mờ dần; 3 bậc sáng + viền **[N hình, Ư số]**.
55. Đèn: chính ấm một bên, nền lạnh, viền sau lưng. Mặt sáng hơn nền ngay sau mặt 1,3–1,6 lần; nền xa bớt đậm 15–25% **[Ư]**.
56. Bậc gì chân chạm vào cũng phải có bóng tiếp xúc, nếu không nhìn như bay.
57. Mỗi khung phụ phải dùng số lệch chỉ phụ thuộc **số thứ tự i** (0..n−1), không dùng bộ đếm cộng dồn: `lechLong()` đang cộng dồn, nên lông có thể khác khi chia nhiều tab. Bóng: thử cộng thêm `i*.618` vào góc xoay để hạt không đứng im trên màn hình.
58. Thời gian, ống kính, đèn, khử răng cưa cần dãy lệch riêng (cơ số 2, 3, 5, 7, 11), đừng dùng chung một dãy.
59. Tiết kiệm: khung tĩnh 6 khung phụ, khung nhanh 10–14; tắt đổ bóng ở vật nền xa; gộp vật giống nhau; đo trước và sau từng thay đổi bằng cùng 3 khung.
60. Hạt phim giữ ±0,7% như hiện nay, đủ chống sọc trời. Đừng tăng vì app nén lại sẽ nát.
## I. Bìa và tiêu đề
61. Ba bìa thử trước khi dựng xong: (a) mặt Bé Dê + thứ khổng lồ, (b) giây ngay **trước** tai nạn, (c) không mặt, chỉ vật lạ. Chọn cái hiểu được ở bề rộng 120 điểm ảnh. Mặt không tự động thắng **[N]**, nên xoay vòng và đo.
62. Chữ trên bìa 0–3 từ. Chữ trong phim ≤4 từ, hiện ≥45 khung, bật vào 8–12 khung.
63. Tiêu đề 21–40 ký tự **[N tương quan]**, nêu tình huống chưa giải: "Bậc thang biến mất rồi". Không kể kết. Không gắn #Shorts vào tiêu đề.
## K. Chấm trước khi giao (thiếu một là sửa)
- [ ] 1 giây đầu có biến, 3 giây đầu có cú cười.
- [ ] Mỗi cú lớn có đủ: lấy đà, cú chính, quá đà, lắng.
- [ ] Mắt đi trước đầu ở mọi lần "nhận ra".
- [ ] Có đúng một khoảng im lớn, và nó buồn cười khi tắt tiếng.
- [ ] Đổ đen 6 thế vẫn đọc được. Thu nhỏ 120 điểm vẫn nhận ra Bé Dê.
- [ ] Khung cuối nối khung đầu cả hình, tốc độ, tiếng.
- [ ] Khác tập trước ít nhất 4 thứ, và có đúng **một** kỹ thuật mới chưa từng dùng.
