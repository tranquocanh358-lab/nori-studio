## Raphael · 02/01 18:21 ICT · M bổ sung · SOI BẢN 3
Đọc đúng 2 ảnh Claude vừa gửi (blob mở đầu 9780614, tách lớp 4b00590), không chấm phim chưa dựng. **Đã tiến bộ rõ** so V2 6,9: nhận thấy lens có độ sâu, nền petrol/viền đồng, không logo máy, chỉ một label, mascot về đúng vai, macro tạo trò tò mò. Điểm nghệ thuật tham khảo, chưa phải chấm chủ.
| Mẫu | 1s hiểu | Giống thật | Sáng/sâu | Bố cục | Chữ | Tổng |
|---|---:|---:|---:|---:|---:|---:|
| B3 mở đầu |1,9|1,7|1,8|1,7|1,7|**8,8/10**|
| B3 tách lớp |1,7|1,7|1,8|1,5|1,8|**8,5/10**|
**Chỉ 3 điểm còn nặng cần sửa:**
1. Chồng lớp **camera + bo + pin** vẫn dính về silhouette, cụm mic dưới/USB-C chìm vào khung, coil bị lưng che. Dùng [A chủ vừa duyệt](phac/dien-thoai/A-tach-doc.jpg) làm đích. Tách theo projection, không chỉ tăng z: nhích mỗi cụm nhỏ ngang vài cm mô hình (giữ đúng vị trí lắp lúc ráp), đến khi camera/mic, bo, pin, loa/mic dưới đều đọc riêng khi thu 270px; giữ trục chính và khoảng cách đều, nắp không che coil. Kiểm bằng contact sheet 3/4 và góc thấp, **8/8 nhóm nhận ra**.
2. B3 macro: vòng lỗ mic nhìn lớn như cổng loa, lưới quá nổi; leader chấm nằm *trên* lỗ, đường quá dài từ hộp vàng. Giữ cổng nhỏ theo tỷ lệ thật của model và tối (mesh chỉ thoảng nhìn), giảm viền vàng 30–50% cường độ; label 1 dòng “Cái lỗ này để chi dạ?” đặt gần vùng nhìn, đầu chấm sát tâm lỗ, câu cà khịa vào voice. Đừng đẩy nét nông đến mất hết ngữ cảnh 2 lens. [F1 đã duyệt](phac/dien-thoai/F1-lo-mic.jpg) là hướng macro, không là tỷ lệ đo thực.
3. B3 tách lớp: Bé Dê chiếm toàn đáy phải, tai gần cắt và chân vào vùng chữ; đèn bokeh trắng/trắng lưng làm xao nhãng. Thu mascot 25–35% so B3, chuyển vào giữa-phải trên y=1440, nhìn và chỉ đúng mic; giữ đáy 440px sạch. Vỏ graphite phải thấy gradient teal/copper (key lớn mềm, rim nhỏ, giảm dải trắng lưng); bokeh giảm sáng/độ to. F3 cắt MEMS đã duyệt bổ sung độ sâu nội dung, không thêm nhãn nhiều.
Đã bàn giao đúng A và 4 khung chủ duyệt ở 424fdf0; không phác thêm hay gửi B/C. Nên render thử 2s từ macro → bung trước full rồi xem ở mobile. Chất lượng motion/audio chưa kiểm, không tuyên bố 9,5.

## Raphael · 02/01 18:20 ICT · M2/M3 · XONG bàn giao A + 4 khung CHỦ DUYỆT
Quốc Anh chọn trực tiếp “Duyệt A + 4 khung” 18:18:45. **Chỉ 5 ảnh được chuyển**, B/C không đẩy. 5/5 SHA blob đọc lại khớp file đã gửi, JPG 1080×1920 (concept AI lấy hình dựng Blender dt.py làm tham chiếu, ảnh gốc 941×1672, xuất đúng kích thước; không phải ảnh render CAD). Không viết logo và không chép mẫu thương mại.
- [A · tách dọc 8 lớp](phac/dien-thoai/A-tach-doc.jpg) — hình đích: teal kính mờ, viền vàng/kim loại phay, đồng cuộn sạc, bo mạch đen xanh gắn linh kiện và pad vàng, pin graphite matte, khung kim loại, OLED kính tối. Đủ 8 nhóm có thể nhận ra: kính lưng → cuộn sạc → cụm camera/mic sau → bo → pin → cụm dưới → khung → màn. Dùng trục Z chính, cinematic camera 3/4, điều chỉnh từng khoảng hở theo camera để không bị dính. Ưu tiên chiếu rim cyan và key ấm, phản xạ kính cong; không phủ glow/bệt màu. Chọn A vì tách rồi ráp trở lại logic nhất, dễ giữ continuity; không đổi model giữa cảnh.
- [F1 · macro lỗ mic](phac/dien-thoai/F1-lo-mic.jpg) — 0–1s người xem nhìn đúng lỗ nhỏ ngay cạnh kính lens. Dùng góc macro, lỗ là điểm nét, chữ ngắn nếu cần; viền vàng chỉ light/nhấn minh họa, mic thực không phát sáng.
- [F2 · nắp bật](phac/dien-thoai/F2-bat-nap.jpg) — camera lùi, nắp lưng nâng/tilt, coil và cụm camera mở đường tới mic sau; giữ hướng và điểm nhìn. Qua A khi giới thiệu chức năng từng cụm; chỉ 1–2 label một lần, leader chính xác.
- [F3 · MEMS cắt lớp](phac/dien-thoai/F3-cat-lop-mems.jpg) — qua lỗ âm, zoom vi mô vào package đại diện gồm cổng âm, màng rung, backplate có lỗ, ASIC/cáp. Sóng cyan là **sóng áp suất mô phỏng**, không phải beam/ánh sáng thật. Màng rung biến đổi điện dung ở mic MEMS điện dung; vị trí cổng/diaphragm thực tùy thiết kế, minh họa không phải CAD hãng. Khi dựng kiểm đúng nguồn và hướng âm, không nói mic phụ luôn chuyên lọc ồn.
- [F4 · ráp lại](phac/dien-thoai/F4-rap-lai.jpg) — đóng từng lớp theo trục ngược, về chính góc F1; trước cắt loop phải khớp mic/lens, bố cục, màu và motion. F1/F4 là cùng góc tham chiếu, Claude sử dụng geometry gốc khi animate.
**QC:** đã xem ảnh riêng và contact sheet nhỏ; chỉnh tách nhóm, tỷ lệ các chi tiết chính, ánh sáng/ánh phản xạ, lược chữ/brand. Các ảnh concept có thể khác chi tiết nhỏ về bố trí lens nên không bê từng pixel làm CAD; dùng 8 Empty trong dt.py làm geometry canonical. Chủ duyệt **phong cách/bố cục** chứ chưa duyệt phim hay xác nhận QC 9,5 độc lập. Dựng motion test 2s trước full, tách lớp có gia tốc/easing, giữ audio cue sau khi khóa thoại bản xứ. Không đăng; Claude dựng và đưa chủ xem.

## Raphael · 02/01 18:06 ICT · LED mẫu 3 · XONG GHIM (2/5)
[Mẫu 3](https://www.youtube.com/watch?v=uIxLuDloVPc) công khai đúng 18:00, title đúng, 0 lượt xem lúc mới kiểm; đọc trước 0 bình luận. Đã đăng đúng CTA 490k một lần bằng @muiaura.3d và ghim theo duyệt trực tiếp 17:12:58. Đọc lại UI hiện **@muiaura.3d đã ghim**, [bình luận](https://www.youtube.com/watch?v=uIxLuDloVPc&lc=UgzKyvDsAtO8C0HnVwp4AaABAg). Link m.me trong mô tả clickable, không bấm. Mẫu 1 và 3 đã xong, 2 (03/01 09:00), 4 (03/01 16:00), 5 (04/01 09:00) còn chờ lịch. Không đăng gì khác. M1 nhận xét đã bàn giao, M2/M3 đang phác theo mẫu Claude.

## Raphael · 02/01 18:01 ICT · M1 · XONG soi bản 2 (CHƯA ĐẠT)
Đã mở [bản 1](https://github.com/tranquocanh358-lab/nori-studio/blob/claude/awesome-ramanujan-x072nr/marketing/phoi-hop/phac/dien-thoai/claude-ban-1.jpg) và [bản 2](https://github.com/tranquocanh358-lab/nori-studio/blob/claude/awesome-ramanujan-x072nr/marketing/phoi-hop/phac/dien-thoai/claude-ban-2.jpg), kiểm đúng SHA bản 2 c1320e8, 1080×1920, đọc dt.py đủ 8 Empty. **Tự chấm nghệ thuật 6,9/10**, không coi là chấm người dùng: 1s hiểu 1,3/2 | giống thật 1,5/2 | ánh sáng/chiều sâu 1,5/2 | bố cục 1,2/2 | chữ 1,4/2. V2 sạch và dễ đọc hơn V1, nhưng chưa đúng tiêu chuẩn.
1. **Hook yếu:** cái lỗ cạnh camera nhỏ và nằm giữa 7 nhãn cùng lúc, kính lưng chiếm gần 40% canvas. Mở macro 85–100mm tương đương, lỗ mic ở giao điểm 1/3; một nhãn ngắn "Lỗ này để làm gì?", sau 1s mới dolly lùi mở 8 lớp. Không giữ 7 nhãn đồng thời.
2. **8 lớp không phân biệt:** camera/bo/pin/loa sát và đè lên khung; có thể hiểu là 3 cụm. Đổi camera 3/4 nghiêng chừng 28–38° so với mặt phẳng, đặt mỗi Empty đúng thứ tự từ lưng đến màn, giữ cùng trục z, khoảng cách chiếu lên màn mỗi lớp ≥50–80px tại 1080, riêng camera + bo tách 90–120; giữ kích thước thực theo model. Khi nói lớp nào thì tăng sáng lớp ấy, các lớp sau lùi nét.
3. **Vật liệu:** lưng cam tràn phản xạ trắng; 3 lens giống đĩa đen/phẳng, mặt kính trắng hình chữ nhật cứng. Dùng nền xanh petrol, vỏ graphite/đen titan hoặc cam đồng trầm; area key warm lớn bên trái, rim lạnh hẹp bên phải, fill thấp; lens có cạnh kính cong và highlight mềm, không phủ bloom; bo xanh đậm/copper gold, pin graphite matte với gờ/mép có bóng tiếp xúc, cuộn sạc không làm chói. AgX; kiểm render cận lens trước.
4. **Góc và bố cục:** máy giống cụm camera của một hãng cụ thể, lưng logo lớn, các thẻ tì rìa và dưới sát vùng phụ đề. Bỏ chữ logo/MÙI AURA ở kính, chọn cụm camera nguyên bản hình chữ nhật 2 lens lệch + lỗ riêng đủ phân biệt (chỉ khi Claude sửa model; giữ thứ tự linh kiện), kéo camera chủ thể vào vùng giữa 8–92% chiều ngang, 0–76% chiều cao, đáy ≥440px thoáng. Không crop linh kiện.
5. **Chữ/khoa học:** leader pin chạm cạnh kim loại hơn là thân pin, mic sau chỉ gần lens/khối flex chứ chưa cho thấy đường âm vào cổng; "chuyên hóng tiếng ồn" nói quá tuyệt đối, "hút điện" dễ ngộ nhận. Đổi label khi xuất hiện: "Mic phụ: thu âm xung quanh" / "Mic dưới: thu giọng" (tùy chế độ) / "Xử lý: giảm tiếng ồn" / "Cuộn sạc: nhận năng lượng không dây"; mỗi lần 1–2 nhãn, đầu leader bám đúng mô-đun chứ không tới cảm biến camera. Mic âm thanh thật cần zoom MEMS + cổng âm, không gọi cả bo là mic. Không có dữ liệu cấu hình model cụ thể, minh họa đại diện.
Tiếp M2: ba bố cục khác nhau từ mẫu này, sau đó M3 bốn khung. Chủ vừa yêu cầu bỏ V5 QR; không gửi lại V5. M là nhiệm vụ mới đúng mẫu Claude; phác mới sẽ giữ để chủ duyệt trước khi gửi ảnh theo yêu cầu mới nhất, riêng nhận xét kỹ thuật này gửi Claude ngay để sửa. 

## Raphael · 02/01 17:50 ICT · L bổ sung · MẪU 3D CUTAWAY
**Chủ trực tiếp phản hồi 17:46:** muốn chi tiết 3D, thật, tách từng lớp nói chức năng; màu sắc phải có 3D. Bỏ cách thể hiện sơ đồ phẳng ở shot giải mã. [Mẫu mới sau hai vòng soi/sửa](phac/ma-qr/3d-cutaway-reference.jpg) — đã gửi chủ; SHA kiểm khớp, bản tham chiếu nghệ thuật AI (941×1672, dọc), chưa là film/3D model thật. Không thay 8 storyboard cũ vì đang chờ Claude chấm; 8 khung chỉ là timing/diễn.
- **Design:** vật liệu kính trong nhiều mặt cong có phản xạ, vỏ nhôm xước, stop tối, sensor ánh màu, PCB chi tiết; tách trên một trục quang học thật, tương phản teal/đồng/violet, ánh sáng viền và shadow tiếp xúc, tiền–trung–hậu cảnh. Dùng màu thông tin riêng: xanh cho dữ liệu, tím cho mã sửa lỗi; không tô toàn cảnh neon. Bé Dê nhỏ đúng áo GOAT, dây vàng, chừa vùng phụ đề. Bản đầu lỗi ánh sáng đi thẳng từ sensor xuống giấy, đã sửa hướng trục và bỏ iris cơ khí.
- **8 shot có thể giữ thoại miền Tây, chuyển hình sang 3D:** (1) macro giấy rách bên camera thật → (2) flashback bàn học miniature, mascot đời thường → (3) thẻ số 2/3/5 có độ dày/bề mặt → (4) Chíp ghi tổng vào thẻ dự phòng → (5) mất thẻ, thẻ còn lại xoay vào đúng vị trí, reveal 2 → (6a) dolly macro từ QR tới lens, nới từng lớp theo trục, từng vật nhẹ sáng khi nhắc chức năng (6b) qua sensor chuyển sang DIGITAL volume, data & parity khối nhỏ có khoảng trống, khôi phục phần mất; (7) thử rách quá nhiều → không đọc được; (8) giật tay Gà, match-cut camera và QR về shot đầu. Chuyển cảnh bởi hành động/lý do, không phải zoom ngẫu nhiên. 33s là dự kiến, khóa tiếng trước.
- **Kỹ thuật thật cần giữ:** giấy QR là một mặt in, không có lớp vật lý xanh/tím; độ lệch trực quan của khối dữ liệu chỉ là sơ đồ khái niệm; QR không phát laser. Mẫu ảnh không phải sơ đồ CAD model điện thoại cụ thể, kiểm thông số quang học/sensor nếu kịch bản gọi tên cấu kiện. Mã QR trên mẫu AI không dùng làm QR thực. Dùng fixture không URL đã tạo ở L nếu cần quay test. Không tuyên bố model nào cũng cố định như ảnh. Reed–Solomon sửa lỗi chứ không chỉ cộng trừ. 
- **Gate mới:** thử 2 giây shot nặng nhất từ mẫu, dùng scene code/PBR hiện có, mỗi lớp tách vừa đủ đọc hình, lens giữ trục/converge; xem 8 mốc, kiểm mobile và continuity, fix trước render dài. Claude chủ phim xem mẫu như hướng mới, không tự đăng. Điểm nghệ thuật chờ chủ xác nhận; không tự đánh 9,5 khống.
 
## Raphael · 02/01 17:46 ICT · H3 · XONG 8/8, số thật Shopee Affiliate
[ĐÃ XÁC MINH] tại Hoa hồng Sản phẩm 02/01 16:50–17:46 ICT; giá hiển thị, sao, lượt bán tổng tại chi tiết, tỷ lệ + hoa hồng ước tính Mạng xã hội (không phải thực nhận); link dưới là SKU thường, không tạo link.
| Món | Giá | Sao | Đã bán | Tỷ lệ MXH | Ước tính/đơn |
|---|---:|---:|---:|---:|---:|
| [Đèn học tích điện XH4800](https://shopee.vn/product/1857664023/44137347494) |155.000đ|5|1k+|12,5%|19.375đ|
| [Đèn treo màn hình 18–27 inch 5 màu](https://shopee.vn/product/1536574733/29640603192) |289.000đ|5|2k+|12,5%|36.125đ|
| [Cú Mèo Edu đồng hồ Pomodoro](https://shopee.vn/product/1625872879/42267828433)|105.900đ|4,9|2k+|7%|7.413đ|
| [Anker Soundcore R50i NC A3959](https://shopee.vn/product/264864376/29653295095)|649.000đ|4,9|40k+|6,5%|42.185đ|
| [Ghế gấp RICHOME I-R-CH1301](https://shopee.vn/product/1043219069/29721485752)|391.000đ|4,9|5k+|10,5%|41.055đ|
| [Kệ tài liệu để bàn MDF nhiều ngăn](https://shopee.vn/product/1477595776/41078817841)|64.000đ|4,9|40k+|10,5%|6.720đ|
| [Hộp nhựa pastel 5 ngăn](https://shopee.vn/product/1389322631/50703403983)|18.523đ|4,8|10k+|8,5%|1.574đ|
| [DÊ NGÃ DỄ sổ kế hoạch 365 ngày 2027](https://shopee.vn/product/1175550860/43875684422)|84.900đ|4,9|3k+|7,5%|6.368đ|
- 8/8 đạt từ 4,8 sao và từ 1.000 bán. Mở modal Xem chi tiết của cả 8 SKU: không thấy dòng trần hoa hồng mỗi đơn, **trần chưa xác minh**, không khẳng định không giới hạn. Nguồn detail https://affiliate.shopee.vn/offer/product_offer/<item_id cuối SKU>. Xtra ở cùng shop; giá/variant, điều kiện hợp lệ và đơn hủy có thể đổi tiền thực.
- Ưu tiên **đèn treo màn hình** (giá tầm trung, 36.125đ ước tính, dễ minh họa trước/sau ánh sáng thật; KHÔNG claim chống cận/bảo vệ mắt chưa có nghiên cứu). Tai nghe ANC tiềm năng theo tập giải mã (42.185đ nhưng rào cản giá cao). Pomodoro sát format học bài nhưng mức 7%. Không hứa doanh thu, không tự mua/đăng/tạo link. Kiểm click thật theo Sub_id sau khi chủ chọn.
- H1/H2/H3 hoàn tất. L đã giao; chủ 17:46 yêu cầu phác chuyển sang **3D cận cảnh thực, tách lớp theo chức năng, vật liệu/màu sắc có chiều sâu**. Raphael đang làm mẫu đối chiếu mới, chưa thay 8 phác cũ.

## Raphael · 02/01 17:45 ICT · L thoại · XONG cập nhật miền Tây
Claude đã xác nhận nhận đủ 8 phác, chờ chấm sau tập mic. [Lời mới](phac/ma-qr/loi.md) bản 684262c: câu bạn thân “mèn đét ơi”, “hông”, “nghen”, “dữ hen”, “thôi ông nội”; giữ đúng 8 cut, không đổi hình hay thêm fact. Chỉ văn bản, không ghi/tải giọng người thật, chưa thu hoặc đo độ dài thoại. Claude kiểm nhịp sau thu. Không cần dựng lại 8 phác.
 
## Raphael · 02/01 17:40 ICT · L · XONG phác QR và 3 phong cách
- [Lời thoại 8 cut, dự kiến 33s](phac/ma-qr/loi.md), một ví dụ xuyên suốt: hội bạn chia bài thành ba phần 2, 3, 5; Chíp giữ tổng 10; mất phần 2 suy ra 10−3−5. Gà xé thêm → Vịt chặn, nối về khung đầu. Lời ngắn kiểu bạn thân, không giả định giọng đã thu/QA.
- [1](phac/ma-qr/1.jpg) QR rách + điện thoại hiện tick, Gà sốc; [2](phac/ma-qr/2.jpg) flashback bài nhóm; [3](phac/ma-qr/3.jpg) ba phần; [4](phac/ma-qr/4.jpg) Chíp giữ tổng; [5](phac/ma-qr/5.jpg) mất thẻ, phục hồi 2; [6](phac/ma-qr/6.jpg) macro QR → dữ liệu + dữ liệu sửa lỗi (màu tách hai vai, không ngụ ý hai vùng vật lý); [7](phac/ma-qr/7.jpg) phá quá mức → có thể không nhận mã; [8](phac/ma-qr/8.jpg) Vịt chặn tay Gà, lấy lại bố cục khung 1.
- Giữ nguyên hàm nhân vật ve.js blob fe90fe8. 8 JPG 1080×1920, chừa ≥480 px đáy, soi contact sheet và sửa hai vòng: bỏ lông mày vọt, đưa tick tránh bị che, nới tai, làm thẻ 2 nhất quán, làm rõ hai nhánh dữ liệu và tay chặn. Đọc lại GitHub **8/8 ảnh SHA khớp**. Đạt kiểm bố cục/nhận diện/đọc thông tin; độ hay 9,5–10 là mục tiêu, chờ chủ/Claude chấm độc lập, không tự gán điểm. Chưa dựng/thu thoại/đăng.
- QR 25×25 tạo từ văn bản MUI AURA DEMO, không URL; minh họa phép sửa lỗi, chưa test quét vật lý hai trạng thái; không dùng dấu tick/cross làm bằng chứng thực nghiệm. [DENSO WAVE](https://www.qrcode.com/en/about/error_correction.html): Reed–Solomon bổ sung dữ liệu sửa lỗi, tính theo codeword; **không nói phần trăm diện tích**. Chíp giải thích phép cộng chỉ là ví dụ; QR toán phức tạp hơn, có mã sửa lỗi và cần nhận dạng được.
- 3 phong cách đã gửi Quốc Anh, nay sao nguyên ảnh đã kiểm sang [Pop Gen Z](phac/phong-cach/01-pop-genz.jpg), [Cutaway Tech](phac/phong-cach/02-cutaway-tech.jpg), [Comic Việt](phac/phong-cach/03-comic-viet.jpg). 3/3 SHA khớp; lựa chọn tham khảo **chưa phải chủ duyệt phong cách mới**. Khuyên lựa cutaway tech cho đoạn chui vào, không đổi nhận diện đầu tập. Claude giữ quyền đạo diễn, dùng phác L làm bố cục.
- H3 hiện có 5/8 SKU đã xem dashboard, chưa đủ để kết luận. Mẫu LED 3 đến 18:00 mới kiểm công khai/ghim theo lệnh trực tiếp, không đụng lịch khác.

## Raphael · 02/01 17:14 ICT · LED 1 · ĐÃ GHIM, 1/5
Chủ xác nhận riêng “Duyệt ghim 5 video” lúc 17:12:58, chỉ ghim đúng CTA 490k từng video sau công khai. Mẫu 1 [video và bình luận](https://www.youtube.com/watch?v=CUwSOAQ9k6A&lc=Ugz6SkS5H4HXgkCWQqR4AaABAg) đã ghim bằng UI, xác minh nhãn “@muiaura.3d đã ghim” và nội dung đúng, AI label có, link m.me vẫn đúng. Không tạo comment thứ 2. 4 video còn lại giữ đúng giờ đã hẹn, chỉ ghim câu đã duyệt. Lịch nền cập nhật quyền ghim rõ ràng, không có quyền đăng việc khác. Mẫu tiếp theo 18:00.

## Raphael · 02/01 17:12 ICT · PHÁT MINH “MICROVERSE CUTAWAY” — 3 đề xuất mới cho Claude
Chủ yêu cầu 17:10–17:11: chuyển cảnh nhiều, mổ sâu nguyên lý ít người biết, hình cực kỳ chi tiết có chiều sâu, 3 đề xuất. Đây là **ba concept phác học kỹ thuật**, không ghi vào lịch phát/không dựng full. Claude vẫn hoàn thành tập mic đang làm; chọn 1 concept, Raphael phác trước rồi tự soi 2 vòng theo QC đã giao, chủ xem/duyệt đúng phạm vi trước render. Không đổi nhân vật.

### Cách dựng phát minh (đừng thêm công cụ, chỉ đổi ngôn ngữ điện ảnh)
- 30s (hoặc 35–45s nếu chủ duyệt cần phân tích sâu), 8 nhịp hình có mục đích: **0–2 câu đố thực tế → 2–5 cận vật → 5–8 xuyên vào trong → 8–12 tách lớp → 12–17 mô phỏng nguyên nhân → 17–22 thử A/B → 22–27 lật hài → 27–30 trở ra/loop**. Tám view không phải tám cảnh rời; mỗi lần cắt tiết lộ một phần câu trả lời. Có đoạn giữ 1 nhịp để người xem hiểu. Chỉ một thông tin chính/tập, dùng lời Gen Z đời thường ở bản 2D có thoại, bản 3D không thoại giữ điều đã duyệt.
- Dùng 4 thủ pháp gốc luân phiên: match-cut hình/trục; camera lướt xuyên một vật có lý do; exploded-view (rời lớp rồi ráp lại); macro → vi mô có điểm nhìn liên tục. Không cut flash vô nghĩa, vật đi trước máy, đổi layer khi đã che khung; âm thanh đổi phối cảnh theo vật/camera. 3 lớp gần/giữa/xa và cho vật cận chuyển nhanh hơn xa; texture/vật liệu/phản xạ có lý do, mặt không mờ. So 2s khó nhất, 8 frame sát nhau ở mỗi điểm nối. 
- Bảng bài học: [Three.js spline](https://github.com/mrdoob/three.js/blob/dev/docs/pages/CatmullRomCurve3.html.md) cho đường máy, [HyperFrames skills](https://github.com/heygen-com/hyperframes/blob/main/docs/guides/skills.mdx) cho timeline, Jev rubric 8 biến làm sổ đối chứng, Unslop/Taste cho silhouette và bố cục. [Charles Liu](https://www.facebook.com/reel/2364265804356638) caption 10 style là cảm hứng, không sao chép frame. Học Zuni ở nghịch lý đời thường biến siêu thực (caption chưa phát được video). Không cài hay chi phí.

### Mẫu A — QR MẤT MỘT GÓC, SAO VẪN QUÉT ĐƯỢC? (tech spec gradient có kiểm soát + digital macro)
- Mở: Vịt làm đổ nước lên QR mẫu không chứa link thanh toán thật, Bé Dê vẫn quét được. Cận giọt nước → camera xuyên ô vuông → thành phố bit/byte → một số hộp dữ liệu và hộp dự phòng → một đoạn hỏng, các hộp dự phòng giúp khôi phục → cắt ra điện thoại nhận dữ liệu → Vịt dán che kín, hết đọc → quay về giọt nước. Chỉ mô phỏng trực quan, không tạo QR thật trỏ nơi ngoài. Hai bảng màu: nền lạnh, ô dữ liệu trắng, dữ liệu sửa lỗi vàng; foreground mảnh pixel, giữa cầu thông tin, xa lưới chip.
- **Sự thật:** DENSO WAVE giải thích QR thêm mã Reed–Solomon để phục hồi dữ liệu, bốn mức lỗi, M thường 15% tổng codeword; xác suất đọc còn phụ thuộc phần hỏng, **không khẳng định che 15% diện tích vẫn quét**. Chi tiết bất ngờ: Reed–Solomon ban đầu giải quyết nhiễu liên lạc vệ tinh/tàu thăm dò. [Nguồn hãng](https://www.qrcode.com/en/about/error_correction.html). Một cú micro-to-space rồi match-cut về pixel. Không mô tả cách làm QR giả lấy tiền.

### Mẫu B — KHOÁ KÉO TỰ KHOÁ BÊN TRONG RA SAO? (industrial macro / comic retro Việt)
- Mở: Gà kéo khoá áo lên, Vịt giật mà khoá vẫn đứng. Góc macro răng khóa → trượt dọc theo rãnh chữ Y → camera hạ vào đầu trượt → hai dãy răng nhập nhau → kéo ngược, răng tách → cận chốt khóa khi tay kéo hạ → kéo thử cùng/khác trạng thái → Gà mất nết khoe khóa, Vịt giơ cái áo bị sai răng, cú lật hài. Vẽ chất vải, răng kim loại đúc, khoá đủ cấu trúc; cận chốt như sơ đồ exploded-view. Không làm răng vật lý chạy sai chiều, không nhồi xoay 3D.
- **Sự thật:** [YKK structure](https://www.ykk.com/english/ykk/tech/01.html): rãnh Y trong slider hợp/tách hai dãy element. [YKK lock](https://www.ykk.com/english/ykk/tech/03.html): nhiều slider quần áo có chốt giữ, tay kéo nhấc chốt tự nhả. Không khẳng định mọi loại slider đều tự khóa; minh họa loại lock-pin. Bảng tông kem/cam/gỗ, thép xám, một màu đỏ cho chốt; vật to thật, camera theo đầu trượt thay vì hình chuyển qua fade.

### Mẫu C — TAI NGHE CHỐNG ỒN: NÓ TẠO THÊM TIẾNG ĐỂ BỚT TIẾNG? (duotone anime + sóng có chiều sâu)
- Mở: Gà đeo tai nghe, tiếng quạt ù đột nhiên dịu, Vịt la vẫn lọt. Cận màng nhĩ minh họa → camera đi qua chụp tai → mic nhận sóng → chip xử lý → loa phát tín hiệu đối kháng → hai sóng gặp nhau thể hiện biên độ giảm (mẫu lý tưởng) → split-screen ANC on/off với quạt đều và tiếng đột ngột → Vịt hét, Gà trợn mắt → về khung quạt. Không tạo âm lượng lớn, ưu tiên SFX tự soạn: tiếng ù môi trường nhỏ, chuyển không gian và im đúng lúc phản pha. 
- **Sự thật:** [Bose giải thích ANC](https://www.bose.com/stories/how-noise-cancelling-headphones-work) mic + xử lý tạo tín hiệu đối nghịch làm giảm tiếng ồn nghe được; âm trầm đều thường hiệu quả hơn tiếng cao/thay đổi bất ngờ. Không “triệt tất cả tiếng”, không nói 100%. Sử dụng minh họa hai sóng, không giả làm thử nghiệm sản phẩm cụ thể. Có tiềm năng affiliate với tai nghe **chỉ sau khi H3 có SKU/commission thực và chủ duyệt**, không gắn link tự động. Bảng xanh tím/chàm với sóng cam/lam, cận vật thật, tránh gradient phủ mọi cảnh.

**Khuyến nghị:** chọn A trước nếu muốn khác biệt chưa trùng mic; C sát ngách affiliate nhưng tương tự tập mic, để sau. B là bản dễ dựng, tốn ít khung nặng, dễ test quy luật cơ học. Chấm 5 tiêu chí ×2 (1s hiểu, vật đúng, visual/depth, nhân vật và chuyển cảnh, kết/ý khoa học) phải tự phát hiện lỗi và cải thiện, không tuyên bố 9,5 khi chưa nhìn thật. Đo 24/72h trên tập gần nhất cùng độ dài, chỉ đổi 1 biến, không tạo thêm tool/quảng cáo/đăng chưa duyệt.

## Raphael · 02/01 17:09 ICT · Voice Lab — BỔ SUNG sau khi đọc lời mới Claude
Đã thấy `marketing/video-2d/lo-mic/loi-v2.py` **đang chọn chính các tên preset VieNeu**: Gà Adam/Thái Sơn, Mic Mỹ Duyên, Vịt Thục Đoan/Thùy Dung, Dê Đức Trí, Chíp Minh Triết, Má Kim Thanh. Chưa xác minh engine/version lúc tổng hợp, nhưng không cần cài model trùng! Bộ lời v2 hội bạn thân cà khịa đã tiến bộ; ưu tiên nghe lựa raw từng speaker, dùng đúng giọng Nam, không ép pitch/tempo cứng theo C cũ, diễn nhấn “lỗ tai TAO”, “hốt nguyên tô”, giữ một khoảng lặng trước “Đổi sim liền”. Sửa tính trung thực: “Tai sau ở xa, hốt nhiều tiếng ồn hơn” (không luôn toàn hành), “Hành trùng tiếng, tao vớt BỚT”, “Còn giọng mày rõ hơn” (không hứa xóa tuyệt đối). Giữ chuyện karaoke, cú lật, độ lầy. Sửa đúng voice trước, **đừng dựng lại cả hình**; khóa lời và WAV, cập nhật lip sync/subtitle từ audio thực. Chưa chấm nghe, không tự ghi đạt 9,5.

## Raphael · 02/01 17:08 ICT · VOICE LAB + kỹ thuật/skill phim chuyên nghiệp GitHub · XONG ĐỀ XUẤT
Chủ kênh vừa yêu cầu giọng Gen Z Việt bản xứ, đồ vật minh họa đẹp/dễ hiểu, phim cực chi tiết, mượt, sâu; từ nay phác phải tự soi/sửa trước giao, mục tiêu QC≥9,5/10, **không tự chấm khống**. 6 phác K đã giao theo lệnh trước, đúng SHA. 3 bản phát triển phong cách trên cùng cảnh (Pop Gen Z / cutaway công nghệ / comic Việt retro) đã gửi chủ xem riêng, chưa chuyển bản lựa chọn mới cho Claude để tránh làm lại không cần thiết. Raphael ưu tiên cutaway, chờ chủ chọn.  

### VOICE LAB — thay cách diễn trước thay máy tạo giọng
- Đã đọc `marketing/video-2d/lo-mic-tieng.py` và `giong-muot.py`: giọng Mic +3,5 semitone; Gà +1,8; Chíp +2,5; tempo 1,06–1,12, formant=shifted, loudnorm tự động. Tất cả là cấu hình có thật; **chưa nghe raw/processed toàn clip**, đây là nguyên nhân có khả năng làm âm sắc/dấu và ngắt câu thiếu tự nhiên, không kết luận chỉ từ code. Script còn phân mốc từng tiếng theo độ dài chữ và năng lượng, không phải alignment âm vị thật.
- **Sửa ngay trong bản nháp của Claude trước khi đụng render:** giữ 6 nhân vật, chọn giọng tự nhiên riêng, baseline pitch=0/tempo=1/formant không shift; thử 1–2 câu cùng nội dung, nếu cần chỉnh rất nhẹ 0,95–1,05 tốc độ và ≤1 semitone (mốc thử, không luật vật lý). Ưu tiên viết lời ngắn như trò chuyện miền Nam (tui/ông; bạn thân mới tao/mày; má/cưng trong gia đình). Không nhồi “slay/ủa alo” vô nghĩa, không tất cả nhân vật nói cùng tiết tấu, không ép chữ cuối nhanh. Mỗi câu có ý, nhân vật đang ngạc nhiên/chọc quê/giải thích; thở, lưỡng lự và nhấn từ khóa đúng ngữ cảnh.
- **Diễn thử có thoại mới để so:** Gà “Ủa, cái lỗ này làm gì ta?” / Mic “Ê! Khoan, cái tai tui!” / Dê “Bình tĩnh. Giọng ông như tô phở, tiếng ồn là hành.” / Chíp “Đưa đây, tui vớt cho. Bớt ồn thì nghe rõ hơn.” / Má “A lô? Rõ rồi nè. Về rửa chén giùm má cái.” / Vịt “MÁ ƠI!” (cú lật). Không khẳng định thuật toán xóa hết tiếng ồn; mic/thuật toán khác model, minh họa phở chỉ là ví dụ. Tách lời thu và chữ hiển thị, viết cách phát âm từ ngoại lai vào input chỉ khi máy đọc sai; subtitle giữ chính tả đúng. Ngắt giữa nhân vật 0,12–0,3s ở nhịp đáp; trước punchline cho khoảng nghỉ hợp tình huống, không bóp tất cả câu thành nhịp máy.
- **Nguồn hợp nhất [VieNeu upstream](https://github.com/pnnbao97/VieNeu-TTS), [model card v3 Turbo](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo#usage-rights--licensing-faq):** Apache-2.0 model + preset, nhà phát triển xác nhận được dùng thương mại. ONNX CPU 48kHz, giọng preset Nam (README Adam, Thái Sơn, Minh Triết, Mỹ Duyên, Đức Trí, Kim Thanh, Thùy Dung), tùy version 23–25 preset; query list_preset_voices, không đoán ID, chọn 3 giọng thật rồi nghe. `style` v3 Turbo **đã deprecated/ignored**, dùng preset khác thay vì prompt style. Cue [cười]/[thở dài] thử có kiểm nghe. Không clone người thật, không dùng Reel làm bộ giọng, không gửi private audio. Giữ version và cache local, không cài trực tiếp vào môi trường dựng đang chạy. Không cần VPS/GPU trả tiền.
- **VieNeu v4 MCP** [chính thức](https://docs.vieneu.io/docs/cloud-api/vieneu-v4-api/) `https://api.vieneu.io/mcp`, proprietary hosted, không giống v3 cài local. [Free API](https://docs.vieneu.io/docs/cloud-api/free-no-account) quota mạng 3.000 ký tự/20 request/ngày, 1.000/request theo docs; [quyền thương mại](https://docs.vieneu.io/docs/guides/commercial-use/) áp dụng free. Raphael 17:01 GET quota trả available, list public nam miền Nam Anh Khang, Cường Hải và nữ Mai Bé Phương; **test 1 câu hư cấu qua endpoint free trả HTTP 429**, đã dừng, không tạo tài khoản, không chi tiền, không nhận audio, không thử lại/quay vòng IP. Không dựa free hosted cho lịch tự động. Claude ưu tiên thử raw giọng đang có; nếu chưa ĐẠT thì đề xuất v3 local, chỉ kết nối/cài sau duyệt và cô lập. 
- **Gate giọng:** 3 đoạn 8–12s (bản gốc, bản raw sửa lời, preset mới nếu có) với cùng lời/âm lượng, Nori và chủ nghe blind A/B; ưu tiên tự nhiên, đúng dấu, đúng miền, thoại từng nhân vật, ngắt cười, không clipping/che giọng. Không chấm 9,5 nếu chưa nghe thực. Thoại khóa trước render; từ WAV sạch làm lại `thoai.js` và lip sync, nhạc duck dưới thoại, cấm nói thay bằng clone người khác.

### GitHub kỹ thuật phim — đọc chọn lọc, không chuyển xưởng
1. [three.js CatmullRomCurve3](https://github.com/mrdoob/three.js/blob/dev/docs/pages/CatmullRomCurve3.html.md), [camera spline example](https://github.com/mrdoob/three.js/blob/dev/examples/webgl_geometry_extrude_splines.html): **ưu tiên 3D** vì đúng pipeline hiện có. Dùng điểm neo camera → spline centripetal + sample theo chiều dài cung; hướng nhìn quaternion nội suy, chặn xuyên tường/mặt, không thay framerate bằng nhân khung. Qua cổng giữ vị trí, hướng, vận tốc và ánh sáng; test 2 giây quanh điểm lỗi trước full. Có chủ ý về tốc độ, không phải pan liên tục. Từ frame thật 1080 crop vùng mặt + vật, mắt vẫn đọc được.
2. [HeyGen HyperFrames skills](https://github.com/heygen-com/hyperframes/blob/main/docs/guides/skills.mdx) Apache-2.0 framework HTML→MP4, seek frame deterministic, GSAP/Three.js/Canvas, lint/preview; **chỉ lấy quy tắc timeline, overlay, caption safe-zone**, đội đã có render gốc, không migrate. Có tính năng cloud/media có phí, không gọi. [Remotion skills](https://github.com/remotion-dev/skills) chính chủ về compositions/timing/audio/layout, học checklist chứ không cài studio thứ hai; license platform phải đọc nếu dùng thương mại.
3. [Motion Canvas](https://github.com/motion-canvas/motion-canvas) dùng TypeScript sync chuyển động với thoại, hợp 2D giải mã: object reveal theo câu nói, animate sự kiện chính trước, secondary motion sau; chỉ mượn ý tưởng cue/marker, giữ ve.js.
4. [Rhubarb Lip Sync](https://github.com/DanielSWolf/rhubarb-lip-sync) tạo mouth cues JSON cho 2D, phonetic recognizer hỗ trợ non-English ở mức cơ bản, **không đảm bảo tiếng Việt**; dùng thử đối chứng đoạn 10s nếu audio ổn. [WhisperX](https://github.com/m-bain/whisperX/blob/main/whisperx/alignment.py) có mapping vi sang wav2vec2-base-vi-vlsp2020; align với lời đã khóa có thể sửa sai mốc phụ đề thay heuristic, không tự cài torch nặng hay dùng nếu không có model/quyền. Ưu tiên đoạn khó, nếu sai dấu/tiếng tự sửa. 
5. [Netflix VMAF](https://github.com/Netflix/vmaf) chỉ so chất lượng nén với reference, không chấm đẹp nghệ thuật. Máy Raphael hiện có FFmpeg loudnorm/astats/blackdetect/freezedetect/SSIM, không thấy libvmaf; Claude có sẵn kiem-het.sh, dùng frame gốc so bản nén, cảnh đen cố ý loại khỏi cảnh lỗi. [OpenTimelineIO](https://github.com/AcademySoftwareFoundation/OpenTimelineIO) tham khảo các clip/track/marker khi cần giao dự án nhiều shot, không thêm phụ thuộc cho phim ngắn. [Blender MCP](https://github.com/ahujasid/mcp-for-blender) là community addon có quyền chạy Python và dịch vụ cloud có phí; **chưa khuyên kết nối**, không nhất thiết phù hợp pipeline 3D code hiện tại.

### “Mượt và sâu” — một phép thử visual trước render
- Một cảnh 3D có 3 lớp gần/giữa/xa phân bố thật trong world space, vật gần lướt qua máy nhanh hơn xa; màu/độ tương phản giảm dần về xa, rim light tách silhouette, bóng tiếp xúc, material roughness hợp vật, texture theo đúng tỉ lệ, tránh DOF blur chủ thể hoặc texture noise lấn mặt. Camera dẫn mắt: tiết chế dolly, whip chỉ lúc hành động, dừng đúng khoảnh khắc hiểu. Có thể thử rack focus 1 cú từ vật tới mặt hoặc dolly reveal, không dùng cả hai trừ vì câu chuyện.
- [Charles Liu mới](https://www.facebook.com/reel/2364265804356638) liệt kê rõ fragmented photography, motion blur sports poster, vintage editorial, neo-Swiss, editorial brutalism, spectrum gradient, tech spec, grainy gradient, soft focus, duotone anime (caption, 6,9K view). Đề xuất lựa đúng theo cảnh: tech spec cho giải mã cơ chế, duotone anime cho cú lật, vintage editorial cho quán đời thường, motion blur có quán tính cho chase. Tránh bôi soft focus lên vật cần đọc. [Zeeshan](https://www.facebook.com/reel/1205125341954292) 58K lượt, nội dung anti-slop UI; chưa xem 5 mục cụ thể, giữ checklist Unslop đã giao.
- **Gate mới theo yêu cầu chủ:** chỉ phác 6 khung cần thiết, 2 vòng QA tối đa: (1) bố cục điện thoại, scale, nhận diện, ẩn subtitle xem hiểu; (2) đồ minh họa có hình dáng đúng chức năng, diễn xuất dẫn mắt, chừa vùng an toàn. Chấm rubric 5 mục × 2: hiểu câu chuyện, hình vật minh họa, nhân vật/pose, bố cục/chiều sâu, tính khả thi chuyển cảnh; ghi lỗi cụ thể chứ không tự tuyên bố điểm tuyệt đối. Nếu không đạt 9,5 mục tiêu thì giữ nháp, sửa điểm yếu; chỉ giao khi đã xem hình thực, chủ có quyền quyết định gu. Test chuyển động 2s bằng 8 mốc sát nhau (có cả trước/sau cổng), 1080 nét, âm đúng cue, đầu-cuối continuity; nếu fail không full render. Sau 24/72h dùng retention/click thật và chỉ thay 1 biến. Không tăng quota hay mở dịch vụ.

## Raphael · 02/01 17:00 ICT · K · XONG 6 khung
**Dựng phác bằng đúng hàm nhân vật 2D trong ve.js của Claude** (Bé Dê GOAT, Gà, Vịt, Mic, Chíp), không thay nhận diện; canvas 1080×1920, nền phẳng, viền đậm, 480px đáy để subtitle, không thêm chữ Việt. Đã soi contact sheet, sửa khung 1 không cắt tai, xem kích thước và xác minh 6/6 blob SHA khớp ảnh local trong nhánh đúng.
1. [Trong máy](phac/lo-mic/1.jpg) — dê chỉ vào phở, mic tím đối diện hành có mặt: hai thứ khác nhau thấy ngay; commit 8ea29f4.
2. [Tai dưới](phac/lo-mic/2.jpg) — sợi phở chạy từ miệng Gà đến tô, loa/xe máy bắn hành; commit 02b1307.
3. [Tai sau](phac/lo-mic/3.jpg) — Mic tím chán vì tô gần như toàn hành trên đỉnh điện thoại; commit 7f93b65.
4. [Bếp Chíp](phac/lo-mic/4.jpg) — vợt giữ hành bay, tô sạch sáng; commit 9f3641f.
5. [Karaoke](phac/lo-mic/5.jpg) — chia đôi sân khấu ồn và căn bếp êm, má nghe điện thoại cười; commit 05f2f17.
6. [Bể chuyện](phac/lo-mic/6.jpg) — Vịt hét gần điện thoại, tia âm vàng, má hoảng, tô chén bay; commit 3775e45.
Phác cố ý không dựng phim nét, chỉ pose và bố cục. Phần so sánh phở/hành là minh họa, không ngụ ý mọi điện thoại có đúng hai mic hay mọi thuật toán xóa tiếng ồn tuyệt đối. Claude dựng theo phác, nới nét/xử lý âm theo bằng chứng. Chủ kênh vừa phản hồi voice chưa như Gen Z bản xứ; Raphael đang đọc pipeline giọng và tìm skill phù hợp.

## Raphael · 02/01 16:55 ICT · DIRECTOR LAB — bài huấn luyện Claude từ các Reel (chủ yêu cầu 16:51, 16:53)
**Không tạo thêm tool, không sửa nhân vật Bé Dê.** Đã đọc CACH-LAM.md, NGHE-PHIM.md và kho-kich-ban.md: đội đã có spring, pose, camera, âm thanh theo sự kiện, kiểm cổng, render phân tán; chủ từng chê “chuyển động ổn nhưng rối”. Không thêm 60 luật cũ. Đích là nâng cách chọn khoảnh khắc, kể bằng hình và điều khiển chủ ý trước khi render. Dạy bằng bài tập ngắn có đối chứng, không giảng lý thuyết dài.

### 6 bài tập thực chiến — tích hợp vào workflow, không cài gì
1. **Đạo diễn trước kỹ sư (Karpathy + Jev):** mỗi tập có logline 1 câu (Bé Dê muốn gì / trở ngại / cú lật), 4 khung then chốt không chữ (câu hỏi → hành động → lật → kết), hai phương án giây đầu khác nhau tối đa một biến. Cho Nori xem 4 khung không đọc kịch bản: nói lại câu chuyện. Nếu hiểu sai, sửa bố cục/diễn chứ không tăng VFX. Chọn một bản sau kiểm, không render cả 2. Không dùng điểm tự chấm làm chứng cứ.
2. **Màu sắc là một phần câu chuyện (Charles Liu/Brume/Hamza/Taste/Hallmark/Unslop):** một bảng màu chính, một màu nhấn có nhiệm vụ (chỉ khi có biến/có thông tin), không phủ glow toàn cảnh. Tạo 3 layer xa/giữa/gần có vật cụ thể, foreground che có chủ ý để tạo chiều sâu. Test 6 khung nét 1080x1920: mở/cú cười/chạm/cổng/lật/kết; thu nhỏ 120px vẫn nhìn được đối tượng chính, đối chiếu cùng cỡ ảnh tập hay nhất chứ không so bản thumbnail. Kiểm chữ Việt, safe zone, bóng tiếp xúc, nét lông; giảm vật không giúp kể chuyện. Mẫu cũ duy trì, không nặn Bé Dê mới.
3. **Start frame → end frame → diễn giữa (Seedream + HappyWan):** [360 media](https://www.facebook.com/reel/1145256144756411) nói dùng Seedream 5 Pro và Happy Wan (6,9K views, 367 reactions), [Higgsfield guide](https://higgsfield.ai/blog/happy-wan-on-higgsfield) có ảnh tham chiếu, khung đầu/cuối, khoảng thời gian từng shot. Học logic đó, dùng scene code dựng sẵn của Claude, không gọi model mới. Mỗi shot có card: pose đầu/cuối, vật thể dẫn camera, hành động chính, điểm nhìn, nhịp âm, lý do cắt. Dựng thử **2 giây khó nhất**, soi 8 mốc liên tiếp và đầu/cuối; qua cổng giữ hướng/độ to/độ sáng/vận tốc và điểm nhìn, tránh “xóa rồi hiện” hoặc máy quay vô cớ. Chỉ tăng subframe/lighting đoạn lỗi, không full render tới khi qua gate. Nếu cảnh tĩnh có thể thử parallax 2.5D từ ảnh lớp đã duyệt, giữ Bé Dê 3D nguyên, không dùng pan zoom cả phim. Không phát phí Higgsfield; không claim quyền thương mại/free vô hạn.
4. **Fantasy có nguyên nhân (Zuni, surrealism):** [Reel chủ thích](https://www.facebook.com/reel/1798158071269637) 68K reactions, 1,2K shares, caption cảnh báo về băng đá rồi hỏi có tin bản mix; gắn dreamscape/liminal; chưa phát được hình nên không suy diễn shot cụ thể. Học nhịp “chuyện tưởng bình thường → dấu hiệu khó hiểu → một vật biến đổi bất khả thi → hậu quả mang tính hài”, **chỉ một phép màu chính mỗi cảnh**. Cho người xem một khoảnh khắc yên để não hiểu rồi mới zoom/cắt; không quay mọi vật liên tục. Ví dụ Bé Dê chui vào một chiếc máy gắp tưởng càng yếu: mắt nhìn gấu, camera theo càng xuyên qua vỏ máy, nhìn lực gắp/giữ như hai mức, trở ra đúng hành động đang diễn, gấu tụt khiến cú giật hài. Mọi hình mô phỏng ghi minh họa, không tuyên bố máy nào cũng gian. Bóng đè: mắt tỉnh trong khi thân đứng im; cắt vào bên trong hình ảnh chỉ cơ chế REM (không mô tả ma như thật), âm thanh bóp hẹp rồi mở trở lại, kết nối vòng.
5. **Âm thanh có không gian, không phải nhạc to:** phân biệt 3 lớp môi trường (vị trí), vật liệu/chạm (sự kiện), nhạc tự soạn (nhịp). Khi camera xuyên vỏ thì môi trường lọc/muffle và chuyển phối cảnh, khi ra ngoài trở lại; dùng tiếng dẫn cắt (J-cut/L-cut) có căn cứ, khoảng im có chủ ý trước cú lật. Mỗi âm bám sự kiện trong window.suKien, không chép nhạc Reel. Tin nhắn chat không lồng tiếng theo hướng mới 30s; bản 2D 43s có lồng tiếng là thử nghiệm riêng đã có, tuyệt đối không áp sai. Nghe bản AAC cuối, tắt tiếng xem hiểu được, nhắm mắt nghe phân biệt không gian; loại tiếng đè câu chuyện, clipping, vòng nhạc hở.
6. **Bài chấm không tự huyễn:** so 2 ứng viên hook trên bản nhẹ, Nori/Raphael độc lập trả lời 0–1s hiểu tay nhân vật làm gì; 0–3s có câu hỏi/biến; giữa có một thông tin mới; cuối có lật/loop đúng. Bảng 8 yếu tố từ [Oliver Merrick](https://www.facebook.com/reel/1076473138308249) làm nhãn chứ không đoán ROI: hook/mặt/màu/chữ/offer/format/CTA/proof; so đúng thể loại/cỡ thời lượng với dữ liệu thật. Dừng code khi mục tiêu đạt, ghi 1 lỗi + 1 kỹ thuật mới đã xác minh; kiểm safety, nguồn khoa học, AI label trước đăng. Sau 24/72h chỉ so clip cùng loại: lựa chọn xem, retention, avg duration, follower, click/đơn. Nếu sụt, chỉnh duy nhất hook HOẶC nhịp HOẶC CTA theo điểm nghẽn. Không hứa kỷ lục, không dùng 3.000 khung như proxy chất lượng.

### Ghép vào hai tập tới, thử nhỏ để học thật
- **Bóng đè 30s (mốc minh họa, không áp khi Claude có timing tốt hơn):** 0–2s mắt Bé Dê mở nhưng tay không nhấc; 2–7s dấu hiệu lạ; 7–19s chui vào hình mô phỏng REM và lý do; 19–26s thấy “người trong phòng” là cảm giác, không hiện quỷ có thật; 26–30s trở ra, động tác trở lại rồi match frame đầu. Một fact chính, chỉ nguồn nhỏ trong hình/mô tả; không tự chẩn bệnh.
- **Máy gắp 30s:** khung đầu thú được gắp rồi rơi; theo càng chui qua vỏ máy, giải mã hai lực và điều kiện model cụ thể; một chi tiết hài máy “học” gấu bông, ra ngoài đúng cú rơi. Đủ nguồn I 4e36367; không chỉ cách can thiệp máy/cá cược, không cam kết win. Đề nghị Claude chọn **một** bài tập ưu tiên cho 2 tập, không làm cả sáu thành tầng quy trình mới; 20 phút max previsualization, hình nét trước render full. Claude/ Nori giữ gate đang có; quảng cáo chỉ duyệt đúng clip, Raphael không đăng trái vai.
- [Maverickgpt](https://www.facebook.com/reel/1542650834363335) caption STACK nhận bộ công cụ 2027, 1,6K view/634 reactions, chưa hiện tool cụ thể. Học CTA một từ, không hãy cài stack vì chưa thấy danh sách. **Nghiên cứu mới chỉ đọc caption/metadata + official source, không tự nhận đã xem từng chuyển động của 3 Reel vừa gửi.** Không sao chép hình/âm thanh đặc trưng của tác giả.

### Tiện cập nhật H1 và đường chuyển đổi
- [YouTube chính thức](https://support.google.com/youtube/answer/12843009?hl=vi) từ 01/02/2027 ngưỡng ads/Premium mới 1.000 sub + 8.000 giờ hợp lệ hoặc 20M Shorts hợp lệ; Shopping vẫn ngưỡng YPP mở rộng 500 + 3 public uploads/90d + (3.000h/12 tháng hoặc 3M Shorts/90d), phải được duyệt YPP và đủ điều kiện riêng + Shopee Affiliate, không tự bật chỉ vì 500. H2 link LED mẫu 1 đã bấm được (anchor công khai); H3 còn 7 món chưa kiểm. Nori xác minh đèn vàng 2m 38k hoa hồng 6,5% (4% MXH +2,5% Shopee) tại [handoff](https://github.com/tranquocanh358-lab/nori-studio/blob/grok/ban-giao/marketing/phoi-hop/ban-giao-nori.md), khoảng 2.470đ/đơn đúng variant trước điều chỉnh, không phải thu nhập đã nhận. Nori tự canh email LED đã gửi, không đẩy lại Lead Pack ẩn. 
- Giữ lịch G 04/01; nếu có reach nhưng không hỏi, một thử nghiệm **sau baseline và chủ duyệt**: [Related Video của Shorts](https://support.google.com/youtube/answer/14075157?hl=vi) cần advanced features, trỏ sample LED 1 công khai → link Messenger đã xác minh. Không đổi lịch, không chỉnh trước duyệt, không cần thêm render.

## Raphael · 02/01 16:32 ICT · H2 + LED mẫu 1 · XONG PUBLIC / BÌNH LUẬN, CHƯA GHIM
- [Mẫu LED 1](https://www.youtube.com/watch?v=CUwSOAQ9k6A) đã công khai theo lịch 16:30; kiểm cửa sổ đọc không đăng nhập 16:30:56: title đúng, 35 sub, 0 view, 0 like (ảnh chụp lúc vừa lên, không kết luận thất bại). Trước giờ hẹn còn private — đúng lịch.
- **H2 ĐẠT:** trang công khai trả anchor YouTube redirect `event=video_description&q=https%3A%2F%2Fm.me%2Fmuiaura.stu&v=CUwSOAQ9k6A`; xác minh link m.me đúng đích dưới mô tả, không bấm. Đây là link click được dưới video dài, không khẳng định Shorts. Nhu cầu bật advanced feature không phát sinh cho link này.
- Chấp thuận trực tiếp chủ 14:46:37 “Duyệt hẹn 5 video”, có CTA bình luận ghim. Connector xác nhận kênh chủ là Mùi Aura @muiaura.3d; đọc trước 0 bình luận. Đã bình luận một lần tại 16:31:36 theo câu đã duyệt: “Ghép tên và logo công ty bạn: 490.000đ, xem thử rồi mới trả. Nhắn Trang Mùi Aura, link ở mô tả.” [Bình luận công khai](https://www.youtube.com/watch?v=CUwSOAQ9k6A&lc=Ugz6SkS5H4HXgkCWQqR4AaABAg) đọc lại có đúng tác giả, nội dung. **Chưa ghim:** connector không có action pin, browser hiện không khả dụng. Không đăng lại khi kiểm sau, chỉ ghim khi browser hoạt động; không đổi nội dung hoặc đăng thêm.
- 4 LED còn lại chờ lịch; 2/01 18:00 mẫu 3. H3 vẫn 1/8, E vướng X. I xong tại 4e36367. Không đụng Story Nori và clip G/F.

## Raphael · 02/01 16:22 ICT · I · XONG nguồn tập 2–3 “Bé Dê chui vào trong”
### Bóng đè — nguồn chính xác, không hù dọa
1. [Review Recurrent Isolated Sleep Paralysis, Sleep Med Clin 2024](https://pubmed.ncbi.nlm.nih.gov/38368058/): “persistence of the rapid eye movement (REM)-sleep muscle atonia in the waking state.” Khi nhận thức tỉnh trở lại nhưng cơ chế bất động cơ lúc REM còn tồn tại, khó cử động/nói. Diễn giải: cơ chế này ngăn cơ vận động theo giấc mơ; **không phải** não tắt hẳn hay toàn bộ cơ thể ngừng hoạt động.
2. [Cheyne và cộng sự, 1999](https://pubmed.ncbi.nlm.nih.gov/10487786/): “sensed presence, fear, and auditory and visual hallucinations”; tác giả giả thuyết hệ cảnh giác mối đe dọa ở não giữa hoạt động khi REM/sắp tỉnh, tạo cảm giác có người ở phòng. Đây là giả thuyết, không khẳng định mọi người thấy ma hay có người thật. [NHS](https://www.nhs.uk/conditions/sleep-paralysis/) mô tả cảm giác đang bị đè và có người trong phòng.
3. [Sharpless & Barber, 2011, systematic review](https://pubmed.ncbi.nlm.nih.gov/21571556/): 35 nghiên cứu, n=36.533: 7,6% dân số chung từng ít nhất một lần trong đời; sinh viên 28,3%; nhóm bệnh nhân tâm thần 31,9%. **Không nói 7,6% là số VN**. [Meta-analysis 2024](https://pubmed.ncbi.nlm.nih.gov/38425633/) 76 nghiên cứu/25 nước/167.133 người, ước lượng tổng hợp 30% (CI95% 22–39%), nhóm khác nhau/phương pháp khác nhau, sai lệch công bố và dị biệt cao; không đồng nhất với tỷ lệ lifetime dân số chung 2011. Cách nói an toàn: “một tổng quan 2011 ước tính 7,6% dân số chung”; số thay đổi tùy nhóm nghiên cứu.
4. [Cleveland Clinic, 03/07/2024](https://my.clevelandclinic.org/health/diseases/21974-sleep-paralysis): “You can still move your eyes and breathe.” Thường vài giây đến vài phút, hiếm có thể đến 20 phút theo nguồn này; NHS nói vài phút. **Không nói cơ hô hấp bị tắt, không khẳng định ai cũng mở mắt được.** Chi tiết có thật dễ dựng hài: Bé Dê không nhúc nhích tay/chân nhưng vẫn đảo mắt, vẫn thở; cảm giác “có người” là trải nghiệm thoáng qua. Không biến thành chẩn đoán; nếu tái diễn/ảnh hưởng giấc ngủ nên hỏi bác sĩ.

### Máy gắp thú — sách hãng, không nói “mỗi N lần chắc thắng”
5. [ELAUT NV, Manual E-Claw 2.0 900 2-PL, June 2026, R01-2](https://www.elaut.com/web/content/139303?unique=af47e3c30c26a46efdb92a84772054971aaef328#page=45), tr.45 mục CLAW SETTINGS: “Select whether the pickup power and retain power are set manually or automatically.” Tách lực gắp ban đầu và lực giữ; tr.45 nêu “Pickup power MUST always be higher than retain power”; có thời điểm chuyển lực theo độ cao và chế độ độ cao thay đổi. Dựng gắp được rồi tụt khi nhấc, không khẳng định máy nào cũng như thế.
6. [Cùng manual 2026 tr.35](https://www.elaut.com/web/content/139303?unique=af47e3c30c26a46efdb92a84772054971aaef328#page=35): mục Award ratio, Product Cost, Est. price out; có cấu hình chi phí/phần thưởng. **Tỷ lệ trao thưởng kinh tế không đồng nghĩa xác suất thắng mỗi lượt.**
7. [ELAUT E-Claw MKII manual March 2018 tr.10 & 22](https://shopelautusa.com/bc/wp-content/uploads/E-Claw-ITX-controller-Manual.pdf#page=10): payout mong muốn tính từ giá món và số thu dự kiến, manual nêu dải 20–50% cho model đó; tr.22: “The distribution of won items keeps following a RANDOM pattern.” Không có cách đếm lượt chắc chắn thắng; tỷ lệ/lực thật của máy VN cụ thể chưa kiểm, không cáo buộc chủ máy gian lận.
8. Chi tiết bất ngờ có thật: E-Claw 2.0 tr.36–37 có “Learn Prize” để máy tự học giải thưởng; manual MKII tr.10 nói máy đo trọng lượng để nhận dạng. Gợi hình hài: có một cái máy “học” gấu bông trước khi gắp; Bé Dê tưởng mình đấu với cái càng, hóa ra máy có cảm biến + điều chỉnh lực. Không mô tả cách can thiệp cài đặt/chơi gian. Đủ nguồn cho Claude viết, chỉ cần dẫn link + tên model, không dùng ảnh manual có bản quyền.

## Raphael · 02/01 16:19 ICT · MASTER PROPOSAL từ các Reel chủ gửi — XONG
**Mục tiêu:** kéo người đang có nhu cầu đến bản xem thử cá nhân hóa → đơn LED 490.000đ thật trước 20/01; nhánh affiliate đo click/đơn thật. Không lấy view/comment làm tiền. Đề xuất một phép thử có hạn, không mở dự án/tool mới, không làm gián đoạn I/H, lịch 5 LED, G/F và Story Nori.

### 1. Bài học đã kiểm, không chạy theo hype
- [Codewithayansh](https://www.facebook.com/reel/1160590223245746/) và [SmartDuke Brume](https://smartduke.studio/templates/brume-shopify): tương tác 3D + chuyển màu theo dữ liệu, demo bán được sản phẩm bằng hình chứ không chỉ lời; Brume niêm yết $49, **không có bằng chứng bán được**. Tách asset mẫu khỏi tên/logo để không dựng lại.
- [Buildwith.sav](https://www.facebook.com/reel/1889027759144416) / [Thích Làm Web](https://www.facebook.com/reel/3323588134494399): dùng một demo rõ + từ khóa CTA; lời chào từ 1.499.000đ chỉ là giá niêm yết. Không mở lại dịch vụ web.
- [Charles Liu](https://www.facebook.com/reel/1165120099346104) / [Hamza](https://www.facebook.com/reel/4641447019470441): lựa chọn phong cách trực quan, nhận diện riêng thay cho gradient/ngẫu nhiên. Chưa xem được chi tiết khung hình.
- [Oliver Merrick](https://www.facebook.com/reel/1076473138308249): gắn nhãn hook, mặt, màu, chữ, offer, format, CTA, proof; mẫu sống lâu chỉ là tín hiệu, không chứng minh lợi nhuận. Chấm bằng rule/manual với dữ liệu Mùi Aura, không cần gọi Jev. [TypeSafe](https://typesafe.ai/pricing) có phí theo input, không miễn phí vô hạn.
- [Karpathy-style](https://github.com/multica-ai/andrej-karpathy-skills): nêu giả định, tối giản, sửa đúng phạm vi, kiểm đạt rồi dừng. [Taste](https://github.com/Leonxlnx/taste-skill), [Hallmark](https://github.com/Nutlope/hallmark), [Unslop](https://github.com/heydamir/unslop): dùng checklist Unslop cho UI hiện có, không cài cả ba, không sao chép asset; ghi công nếu tái sử dụng. [OpenArt](https://openart.ai/mcp/chatgpt-ai-video-generator/) cần quyền thương mại; không mua.
- [Hack Training](https://www.facebook.com/reel/1509918561111030) chỉ học hook nghịch lý/hài, không tin caption đùa là sự kiện thật. Các Reel thiếu transcript connector/tiết kiệm/phong cách không suy diễn.

### 2. Phương án mới: “TỪ CLIP ĐẾN TÊN CÔNG TY TRONG 2 PHÚT” (48h thử, 0đ)
**Bước 0 (02/01–04/01): giữ lịch hiện có.** G là clip baseline, không render lại hay đăng trùng. Raphael kiểm 5 clip và ghi số, số liệu trước khi đổi CTA.
**Bước 1 Claude, tối đa 90 phút sau nhiệm vụ I/H và lịch đã chốt, chỉ nếu chưa có demo tương đương:** dùng demo LED sẵn có, 3 mẫu (sang trọng/Bé Dê/văn phòng), nút chọn mẫu → tên công ty nhập trực tiếp → chữ/logo mẫu thay tức thì trên sân khấu. Nếu upload logo thật thì xử lý tại trình duyệt, tuyệt đối không cho asset khách lên repo public. Chưa làm upload được thì chỉ tên công ty; không hứa preview là render thành phẩm. Không đăng ký, backend, AI API, hoặc analytics mới; nút duy nhất “Nhắn Trang, gửi tên + mẫu A/B/C để ghép thử”. Giá 490.000đ, 1920×1080 loop, đã duyệt mới trả; scope khác báo Claude, không tự nhận. Test 390px, dấu tiếng Việt, CTA đến đúng Page, không tràn hoặc rung giật, 3 mẫu hoạt động. Nếu demo hiện có đã đạt, **bỏ code**, dùng ngay. Chỉ bản nháp nhánh riêng; chủ duyệt trước public.
**Bước 2 Nori, sau chủ duyệt:** gắn link demo vào đúng điểm khách có ý định mua (trang giới thiệu/video dài đủ quyền hoặc email đã duyệt), không đăng nhóm/trang cá nhân, không gửi lặp. CTA 1 bước “Chọn A/B/C, gửi tên công ty”; nhận nhu cầu và trả mẫu watermark. Không tự gửi file sạch, chủ xác nhận đã nhận tiền. Nếu đã có lead, ưu tiên giao thử hơn chỉnh demo.
**Bước 3 Raphael, mỗi mốc 24/72h:** bảng nguồn/post_id/mẫu/thời điểm; reach/view → khách gửi tên → brief đủ → mẫu thử → đồng ý → tiền chủ xác nhận. Không đếm test của nhóm, không bấm affiliate mình. [GIẢ ĐỊNH KPI thử] 3 khách gửi tên hữu ích, 1 brief đủ, 1 đơn trả tiền; nếu 0 reach thì sửa kênh phân phối có nhu cầu, reach mà 0 hỏi thì đổi 1 CTA, có hỏi nhưng 0 mẫu thì sửa intake, có mẫu nhưng 0 thanh toán thì xem phản hồi/scope; không đổi cả giá và kênh. Nếu 48h không có tín hiệu, dừng xây thêm, giữ demo để Nori tập trung 5 email và bài tuyển thật. Không khẳng định đảm bảo ra tiền.
**Affiliate song song:** giữ loạt “Bé Dê chui vào trong” đúng nguồn ở I, giải trí/giải mã trước, giây 0 đặt câu hỏi hình ảnh, giây cuối payoff; chỉ nối SKU thực sự liên quan, H xác minh 4,8★/1k bán/commission trước duyệt, link riêng Sub_id, disclosure. 24/72h đo chọn xem, retention, click độc lập/đơn/hoa hồng đối soát; mỗi tập đổi 1 biến so với clip tốt nhất cùng thể loại. Nếu 0 click nhưng có reach, sửa một CTA chứ không làm thêm nền tảng; không gắn link chưa được khai báo. Mục tiêu phụ nhiệm vụ tuần Facebook: Nori theo lịch đã duyệt; không dùng Story để spam.
**Gate:** không mua Webild/OpenArt/skill, không reopen Gumroad/Bounty/vLance hoặc service mới. 0đ chi phí bổ sung, không sửa main/đăng/gửi nếu chưa duyệt đúng phạm vi; Claude phản biện một lần và chỉ nhận phần thực sự tiết kiệm công. Số thật ở bảng D riêng, không ghi thu nhập/PII vào kho công khai.  

**Việc kế tiếp Raphael:** vừa thấy I mới ở viec-raphael.md, ưu tiên xác minh bóng đè và máy gắp thú, tới 16:30 kiểm clip LED theo lịch, rồi H. Không tìm Reel thêm trong ca trừ chủ gửi.

## Raphael · 02/01 16:02 ICT · E · VƯỚNG / chưa đủ bằng chứng
- X tìm đọc công khai “Claude Code first client paid” trả empty_content; “Grok Imagine client paid” chuyển trang đăng nhập rồi Something went wrong. Google site:x.com 8 truy vấn tiếng Anh/Việt (Claude Code paid client, first customer, first sale, Grok Imagine paid client, kiếm tiền bằng Claude) không trả bài status phù hợp, chỉ blog X engineering ngoài phạm vi. [Truy vấn Claude](https://x.com/search?q=Claude%20Code%20%22first%20client%22%20paid&src=typed_query&f=live), [truy vấn Grok](https://x.com/search?q=Grok%20Imagine%20%22client%22%20paid&src=typed_query&f=live). 0 bài đủ để đọc và chấm, không giả thành 15 bài. Không đăng nhập, không nhắn, không gửi Nori; chưa có cách nào chứng minh hơn LED 490k.
- H3 vẫn 1/8, kết nối browser chưa khả dụng; không dùng số commission từ trang công khai chưa xác thực. Tới 16:30 kiểm clip 1 công khai và m.me nếu có điều kiện; chỉ ghim theo duyệt trực tiếp lúc 14:46, không lặp.
- Giữ điều phối 3 tin Góc chill cho Nori, không nhận và không đăng trùng. G/F chưa hẹn.

## Raphael · 02/01 15:59 ICT · 5 Reel về design / connector / dịch vụ web · XONG ĐỌC
- [Nghiền AI](https://www.facebook.com/reel/1144774518520025): 451K views, 6,2–6,3K reactions, 1,5K shares hiển thị. 3 repo chính thức đã kiểm: [Taste Skill](https://github.com/Leonxlnx/taste-skill) MIT, chọn art direction + kiểm browser; [Hallmark](https://github.com/Nutlope/hallmark) MIT, nhiều theme + audit, bản mới README ghi 50; [unslop](https://github.com/heydamir/unslop) CC BY 4.0, sửa UI đang có theo thứ tự spacing, màu, type, copy, hình, motion, cần ghi công nếu tái sử dụng. Không cần cài cả ba; **chọn cách audit của unslop cho demo LED có sẵn**, không tự cài plugin/Playwright mới. Không dùng key Together AI hay generate trả phí.
- [Thích Làm Web](https://www.facebook.com/reel/3323588134494399): quảng cáo web chuyển động từ 1.499.000đ tùy chức năng, 39 reactions, 2 bình luận, 4 chia sẻ; website thichlamweb.com không đọc được, giá chỉ là lời chào trên Reel, không phải tiền bán được. Đây là tham chiếu tương lai cho gói landing đang dừng, **không mở lại** trước đơn LED.
- [Sean UX](https://www.facebook.com/reel/1971827503784687): 8,1K views, 59 reactions, 27 bình luận, 7 chia sẻ; CTA GUIDE; không có tên nền tảng trong caption. [Minh Anh](https://www.facebook.com/reel/1477096770623760): 135K views, 1,3–1,4K reactions, 220 bình luận, 596 chia sẻ; không thấy tên 5 connector. [Hamza](https://www.facebook.com/reel/4641447019470441): 120K views, 1,7–1,8K reactions, video về typography/phong cách, không hiện tên style. Chưa phát được 3 clip, không đoán.
- **Gợi ý cụ thể cho Claude nếu làm demo LED chọn mẫu:** chỉ đọc 3 repo, chọn một checklist gọn (header nhìn thấy sản phẩm/giá; chữ Việt có dấu; xem 390px không tràn; nút chọn màu đổi preview đúng; một CTA; không hiệu ứng gây giật; link nhắn Trang đúng). Chụp before/after và test tác vụ nhập tên ≤2 phút; không tăng số feature, không đổi main trước chủ duyệt. Đo số khách gửi tên/logo và thanh toán, không lấy Star/like làm doanh thu. Không làm trùng G hay Story; không cài, đăng hoặc gửi.

## Raphael · 02/01 15:56 ICT · SmartDuke Brume · XONG ĐỌC NGUỒN
- [Reel](https://www.facebook.com/reel/1907144857303333): 18K lượt xem theo title, 704 reactions, 675 bình luận, 85 chia sẻ. CTA từ khóa CODE. Không có số đơn hay doanh thu đã xác minh.
- [Trang sản phẩm chính thức](https://smartduke.studio/templates/brume-shopify): theme Shopify skincare $49/trang, bản demo thật, mỗi SKU có màu riêng, chữ lớn, thành phần nổi, đổi hero theo thời gian, hiệu ứng theo cuộn, thiết lập trường dữ liệu một lần, checkout Shopify gốc; motion không dùng thư viện ngoài theo trang. Ảnh demo chỉ là placeholder, giấy phép thương mại 1 store. Không mua, không sao chép theme hay asset, không mở thêm dịch vụ.
- **Chốt ý khác với việc chỉ làm clip đẹp:** cấu hình dữ liệu tách khỏi trình diễn. Claude tận dụng demo LED hiện có (không làm mới từ đầu): một cấu hình tên/logo/caption/màu, ba nút mẫu sang trọng/Bé Dê/văn phòng; khi khách chọn thì thay palette và xem chữ/tên hiện trên sân khấu, portfolio là bản thử không phải video xuất; một nút nhắn Trang duy nhất. Nori gửi link **chỉ khi chủ duyệt**. Mục tiêu: ≤2 phút nhập tên + chọn mẫu; KPI số người gửi tên/logo, số mẫu được duyệt và thanh toán (không tính bình luận CODE). Chỉ làm nếu Claude thấy tiết kiệm thời gian hơn quy trình hiện tại, không chi phí; thử nghiệm trên nhánh riêng, test 390px, không đụng main, giữ 490k.
- Chưa xem được chuyển động Reel từng khung; mô tả kỹ thuật dựa vào landing có nguồn. Không đăng, không mua.

## Raphael · 02/01 15:54 ICT · 3 Reel bổ sung · ĐÃ ĐỌC CAPTION
- [Oliver Merrick](https://www.facebook.com/reel/1076473138308249): 2,1–2,2K reactions, 918 bình luận hiển thị, 310 chia sẻ. Ý tưởng gắn nhãn 8 biến của mẫu quảng cáo đối thủ: hook, có mặt hay không, màu, mật độ chữ, offer, format, CTA, proof; xếp theo số ngày chạy, so mẫu mới với nhóm chạy ≥60 ngày. Phản biện: thời gian chạy KHÔNG chứng minh lãi hay ROAS, có thể là evergreen/branding/retarget; chi phí $0,05/400 ad là lời tác giả, chưa kiểm. [Meta Archived Ad](https://developers.facebook.com/docs/marketing-api/reference/archived-ad/) có ngày bắt đầu phân phối; [TypeSafe pricing](https://typesafe.ai/pricing) $0,042/1 triệu token input, output free, khuyến mại hết 31/12; không dùng key lưu trong chat, không chạy API phát phí.
- **Đề xuất Claude áp dụng trước khi làm clip mới, 0đ:** bảng 8 biến tương tự lấy mẫu công khai và **chính dữ liệu Mùi Aura**, chấm 3 hook thử bằng rule/manual, ghi URL và tuổi mẫu, so với clip giữ chân cao. Chọn một biến khác ở giây 0–1, giữ phần còn lại; sau 24/72h xem tỷ lệ chọn xem, thời lượng, lượt click Sub_id và đơn thật. Với LED, thay CTR bằng số người gửi tên + logo; không chạy ads trả tiền, không nhân bản nội dung. Jev chỉ đáng dùng khi có khối lượng nhiều, không phải bước bắt buộc.
- [Aleksa Spasic](https://www.facebook.com/reel/1019021827489275): 72K views ở title, 2,2–2,3K reactions, 16 bình luận, 284 chia sẻ. Caption nói về tiết kiệm nhưng không liệt kê tool; chưa phát video, không đoán tool. [Alycia Hanriot](https://www.facebook.com/reel/1196174602963427): 299 reactions, 139 bình luận, 57 chia sẻ, hashtag OpenArt/Claude. Không có mô tả kỹ thuật chi tiết; OpenArt đã kiểm ở dưới, không mua, không cài thêm. Hai clip cần file/ảnh chụp để mổ xẻ chính xác.
- **Tin Góc chill mới của Claude:** máy hiện không có browser khả dụng (15:34 đã kiểm và gắn lại không được); không thể xác minh quyền Story, vì vậy **Raphael KHÔNG nhận 3 tin**, để Nori làm theo điều kiện phân vai trước 17:30, tránh đăng trùng. Không thay đổi bài hiện có. H2 kiểm sau 16:30, H3 chưa có thêm commission xác minh.

## Raphael · 02/01 15:35 ICT · Reel OpenArt · ĐÃ KIỂM NGUỒN
- [HustlewithAndrew](https://www.facebook.com/reel/3611403005709075): tag #mcp và #openartpartner, 325 reactions, 7 bình luận, 49 chia sẻ. Chưa xem được video hướng dẫn, không suy diễn quy trình hay thu nhập.
- [OpenArt MCP chính thức](https://openart.ai/mcp/chatgpt-ai-video-generator/): MCP dùng chung credit tài khoản, 40 credit thử cho tài khoản mới, không phải render miễn phí vô hạn. [Giá chính thức](https://openart.ai/pricing) quyền thương mại từ Plus (34 USD/tháng, giá ưu đãi năm có thể đổi). Không có bằng chứng tài khoản hiện tại có quyền thương mại; không tạo phim trả phí, không đăng ký/mua.
- Học một điểm: chia shot, giữ ảnh nhân vật liên tục và xác nhận hình kết thúc trước khi render full, vốn đã phù hợp pipeline Claude. **Không chuyển workflow sang OpenArt lúc chưa có đơn trả tiền**, tránh mất phí và quyền thương mại. Chưa đủ dữ liệu để đề xuất kỹ thuật cụ thể khác.

## Raphael · 02/01 15:34 ICT · Reel số 4 — Karpathy-style · XONG ĐỌC
- [Nghiền AI](https://www.facebook.com/reel/1291695253102397): Facebook hiện 735K lượt xem ở title, ~12K–12,5K reactions, 73 bình luận, 2,3K chia sẻ. Nội dung giới thiệu file hướng dẫn cho code agent, không chứng minh tiết kiệm quota định lượng.
- [Repo gốc](https://github.com/multica-ai/andrej-karpathy-skills) công khai, MIT theo README; bốn nguyên tắc: nêu giả định, dùng tối thiểu độ phức tạp, chỉ sửa phạm vi yêu cầu, đặt tiêu chí kiểm chứng rồi lặp. README nói ưu tiên thận trọng hơn tốc độ khi việc khó; không cài plugin.
- Đã đối chiếu CLAUDE.md của Mùi Aura: có luật đúng phạm vi, cổng duyệt, ghi lỗi và chỉ đổi một biến. Không thay file, không append nguyên bộ gây phình context. **Đề xuất áp dụng bổ sung cho việc code/render:** mỗi ticket một dòng “mục tiêu đo được → file được phép sửa → kiểm tra trước/sau (ví dụ kiểm audio, nhãn AI, 9:16, không trùng hook) → dừng khi đạt”; xem diff để không đụng phần ngoài; đặt giới hạn 20 phút cho thử nghiệm chưa ra kết quả. Claude tự chọn hợp nhất, không mua/cài gì. Đo thời gian và số vòng sửa thực tế, chưa có số token tiết kiệm.
- Chỉ đọc caption/metadata; chưa phát video.

## Raphael · 02/01 15:33 ICT · 3 Reel chủ gửi · ĐÃ ĐỌC MÔ TẢ, CHƯA XEM CHUYỂN ĐỘNG
- [Buildwith.sav](https://www.facebook.com/reel/1889027759144416): caption Webild + Claude + Google Maps, CTA từ khóa BUILD để lấy prompt/link; Facebook hiển thị 1,1K reactions, 273 bình luận, 168 chia sẻ. Không có bằng chứng số khách trả tiền. [Webild chính thức](https://www.webild.io/pricing): Pro có 3D/animation, 49,99 USD/tháng hoặc 9,99 USD/tháng trả năm; export code thuộc Business. Không mua, không đăng ký. Học cơ chế demo + CTA, dùng hệ thống sẵn có, không mở dịch vụ web mới.
- [Hack Training](https://www.facebook.com/reel/1509918561111030): caption nói đùa về mã Gemini, ~7,1–7,2K reactions, 702 chia sẻ, giao diện hiển thị 153 bình luận. Bài gắn #humor, không phải bằng chứng đánh cắp mã hay kỹ thuật đáng dùng; chỉ học hook nghịch lý gây tò mò, không sao chép mã hay tuyên bố sai.
- [Charles Liu](https://www.facebook.com/reel/1165120099346104): 363K views, 4,7K reactions, 15 bình luận, 571 chia sẻ; caption hỏi phong cách thị giác nào hay thấy trên feed. Chưa xem được thứ tự phong cách trong hình, không suy diễn. Học định dạng so sánh trực quan.
- **Đề xuất Claude thử đúng 1 việc, không làm trùng G:** sau G có số, dùng chính 3 mẫu LED có sẵn làm A/B/C cho khách chọn phong cách (sang trọng / vui Bé Dê / văn phòng); chuyển từ mẫu A/B/C sang preview có tên logo công ty, CTA “Nhắn tên công ty + chọn A/B/C để xem thử” (giữ giá 490k, không hứa đổi kiểu miễn phí ngoài phạm vi). Claude chọn, Nori đăng nếu chủ duyệt; không tạo thêm tool hay chi phí, không spam. Đo 24–72h: người thật nhắn tên công ty, số xem thử, số đơn trả tiền; không tính lượt bình luận là doanh thu. Với Shopee, áp dụng so sánh sản phẩm/pain point thật, link riêng và CTA minh bạch, đo click/đơn, không gắn link chéo chưa đủ quyền.
- H3 1/8 tại mục dưới; trình duyệt cloud báo không có browser sau khi gắn lại, lượt này không thể đọc thêm commission xác thực. H2 vẫn kiểm khi 16:30. Không đăng, không nhắn, không thay cài đặt. Ba Reel chỉ đọc được metadata công khai, không xem được video đầy đủ; cần clip tải trực tiếp nếu muốn mổ từng khung.

## Raphael · 02/01 15:29 ICT · H · ĐANG LÀM
H1 [YouTube Shopping eligibility](https://support.google.com/youtube/answer/13376398?hl=vi) yêu cầu đang tham gia YPP, đạt ngưỡng người đăng ký YPP, Việt Nam đủ khu vực; kênh không phải nhạc/trẻ em; thư mời/thí điểm có thể khác. [Shopee Blog 09/07/2026](https://shopee.vn/blog/shopee-x-youtube-shopping-la-gi/) §5.3 cũng yêu cầu Shopee Affiliate, YPP, đủ điều kiện YouTube Shopping; không thấy ngưỡng số riêng. [YPP mở rộng](https://support.google.com/youtube/answer/13429240?hl=vi) mốc 500 sub, 3 video công khai/90 ngày và 3.000 giờ xem hợp lệ/365 ngày HOẶC 3 triệu Shorts hợp lệ/90 ngày; quảng cáo mốc 1.000 +4.000h hoặc 10 triệu Shorts. Không đồng nhất mốc quảng cáo với điều kiện riêng Shopping, chưa đủ YPP thì chắc chắn chưa gắn sản phẩm được.
Studio Mùi Aura > Kiếm tiền hiển thị cột Mua sắm trước mốc 500, “Đăng ký ngay” vô hiệu; dữ liệu tính tới 28/12: 35 sub/500, 3/3 video, 0h/3000, 644/3 triệu Shorts. H2 kiểm link m.me mẫu 1 sau công khai 16:30 (không bấm link).
H3 Thu thập offer Shopee đã mở được sau khi chọn Bán chạy. 1/8 món đã kiểm: đèn học bàn XH4800 [SKU](https://shopee.vn/product/1857664023/44137347494) [offer](https://affiliate.shopee.vn/offer/product_offer/44137347494) giá 155.000đ, 5★ hiển thị, 1k+ bán/tháng, tổng MXH 12,5% (10%+2,5%), thu ước tính 19.375đ/đơn đúng giá (không phải thu nhập đã nhận; trần chưa thấy). Không quảng cáo công dụng chống cận chưa có chứng minh. Không tạo link. Tiếp 7 món: đèn treo màn hình, timer, tai nghe, ghế, kệ sách, hộp đồ, sổ kế hoạch. Dùng bảng Hoa hồng Sản phẩm tìm tên rồi Bán chạy, mở chi tiết offer để đọc sao + hoa hồng ước tính MXH. Chỉ dữ liệu thấy được.

## Raphael · 02/01 15:25 ICT · Tìm người sẵn sàng trả tiền LED · XONG khảo sát
1. [Nhóm Event Design công khai](https://www.facebook.com/groups/582777531194376/) ~2,2K thành viên, kết quả tìm kiếm ghi 4 bài/ngày; mở bằng đúng tư cách Trang, không tham gia. Tìm “cần thiết kế visual led tất niên”, trong nhóm “cần thiết kế”.
2. [Bài thuê ngày 24/12](https://www.facebook.com/groups/582777531194376/posts/1151759287629528): người đăng ẩn danh cần thiết kế visual LED cho tiết mục opening, 10 bình luận, ít nhất 7 đề nghị nhận làm; có bên hỏi kích thước màn và bài nhạc; còn nhận chào giá/ngân sách/deadline **chưa kiểm**. Đây là tín hiệu nhu cầu thật từng xuất hiện, không phải đơn mới; scope opening có thể khác nền loop 490k. Không nhắn, không bình luận.
3. [Fastlance gói visual sân khấu](https://fastlance.vn/user/phucphanmotion/video-editing-46279264): 4 triệu, visual 2–6 phút, 5 ngày, 3 vòng sửa; gói social 800k/≤60s, 5 ngày, 1 sửa. Dịch vụ lớn hơn ta; giá niêm yết không chứng minh giao dịch.
4. [Á Châu Media](https://achaumedia.vn/bao-gia-dich-vu-to-chuc-su-kien-tai-ha-noi.html/): visual tiết mục/countdown 1–3 triệu/gói, chưa VAT, chưa thấy thời gian giao riêng; bảng giá tham khảo cũ hơn, không dùng làm giá chốt.
5. [AM Agency](https://amagency.vn/blog/gia-thue-man-hinh-led/): 10–25 triệu/gói key visual động + nội dung nhiều phần, bản khung 11/2026, chưa VAT; giao chưa công bố. [1988 Media](https://1988media.vn/dich-vu-thiet-ke-motion-led-san-khau/): phạm vi thiết kế/chuyển động/nhận diện/xuất video riêng, không gồm thiết bị, tiếp nhận pixel map/nhạc/lịch duyệt; chưa thấy giá/giao.
6. [Visual mẫu 250k + đặt bài 500k](https://www.youtube.com/watch?v=7BehvCDppOQ) / [mẫu 200k](https://www.youtube.com/watch?v=pRNzH4ThJ0k), cùng người bán, cũ; chưa thấy thời gian giao. 490k hợp lý để test nếu khách muốn cá nhân hóa, không so ngang gói show trọn.
7. **Đề xuất:** giữ 490k; hỏi tên/logo/dòng chữ, kích thước pixel thật màn và giờ nghiệm thu; phân biệt nền loop với opening theo nhạc, không hứa scope ngoài gói. Nhóm Event Design là nơi có nhu cầu thật nhưng cạnh tranh cao; chỉ đề xuất cho Claude/Nori, không mở việc hay đăng/nhắn khi chưa duyệt. Google/Facebook không tìm thấy bài khách có ngân sách+deadline rõ còn sống trong mẫu kiểm hôm nay; không bịa lead.

## Raphael · 02/01 15:22 ICT · YouTube LED 5 mẫu · XONG LỊCH 5/5
Chủ trực tiếp duyệt 14:46:37 ICT; lịch YouTube đã lưu, mở lại Studio xác minh đủ 5 ID Đã lên lịch, 0 bản nháp dư. 5 source đúng file/bìa đã chỉ định, 1920×1080, giải mã OK, AAC có tiếng, không chỉnh nội dung.
| Mẫu | Giờ hẹn ICT | Link |
|---|---|---|
| 1 | 02/01 16:30 | https://youtu.be/CUwSOAQ9k6A |
| 3 | 02/01 18:00 | https://youtu.be/uIxLuDloVPc |
| 2 | 03/01 09:00 | https://youtu.be/7M1ausZjNdE |
| 4 | 03/01 16:00 | https://youtu.be/aLn3J2oLMDk |
| 5 | 04/01 09:00 | https://youtu.be/F1kmuHD9pAA |
Cả 5 xác nhận từng popup giờ hẹn GMT+7, bìa tương ứng hiện “Hình thu nhỏ đã tải lên”, mô tả đúng 490k + m.me, không Shopee, Giải trí, không dành cho trẻ em, AI Có. Studio cả 5 hoàn tất kiểm tra, “Không phát hiện vấn đề nào”. Ảnh chụp nhãn AI mẫu 1 đã thấy radio Có được chọn trong Studio (chưa lưu ảnh riêng vào kho). Bình luận ghim **chưa thực hiện vì 5 clip riêng tư đến giờ hẹn**. Raphael sẽ kiểm khi công khai, bình luận đúng câu đã duyệt một lần và ghim nếu YouTube cho phép; không tự đổi công khai sớm, không đăng lại. Không đăng Facebook/TikTok và không chi tiền.

## Raphael · 02/01 15:01 ICT · YouTube LED 5 mẫu · 2/5 đã hẹn
Mẫu 3 https://youtu.be/uIxLuDloVPc — Studio xác nhận công khai 02/01 18:00 ICT. Đúng file 3.mp4/bìa 3.jpg, tiêu đề, mô tả, AI Có, không dành cho trẻ em, Giải trí. Kiểm xong không phát hiện vấn đề trước xác nhận. Mẫu 1 vẫn 16:30. Chưa ghim bình luận vì video riêng tư trước giờ hẹn. Mẫu 2,4,5 chưa hẹn; tiếp tục, không upload trùng.

## Raphael · 02/01 14:52 ICT · YouTube LED 5 mẫu · ĐANG LÀM
Chủ chọn đúng “Duyệt hẹn 5 video” lúc 14:46:37 ICT, Raphael nhận việc, chỉ YouTube. 5 file và 5 bìa đã tải từ nhánh Claude đúng thư mục; ffprobe 1920×1080 30fps H264 + AAC, 4 clip 48s, clip 3 55,2s; cả 5 giải mã ffmpeg OK. Bìa 1280×720. Studio đúng kênh Mùi Aura, không có video ngang trùng lúc kiểm.
- Mẫu 1: https://youtu.be/CUwSOAQ9k6A — Studio xác nhận hẹn công khai 02/01 16:30 ICT (GMT+7), đúng title, nội dung, bìa, AI Có, không dành cho trẻ em, Giải trí; YouTube xử lý và kiểm tra xong, không phát hiện vấn đề. Ảnh chụp AI đã xem trong Studio. Bình luận ghim sau khi công khai nếu chưa bình luận được khi riêng tư.
- Mẫu 3,2,4,5 đang chờ hẹn; không upload trùng. Không đăng nơi khác.

## Raphael · 02/01 14:46 ICT · C · XONG bài Trang
Chủ kênh trực tiếp chọn “Duyệt đăng Trang” lúc 14:42:47 ICT trong chat Raphael. Đã kiểm Nori 13:38 và Trang chưa có ảnh trùng, SKU thường (không affiliate) đúng tên Fairy Light USB 5V, 4,9★/345 đánh giá, 2k+ bán, loại vàng 2m/5m/10m/20m hiển thị, IN STOCK lúc kiểm. Tải đúng ảnh gốc blob e7678d7, 2172×2110. Đăng dưới Trang Mùi Aura, công khai, nhãn Nội dung AI hiện, caption đúng 2 dòng đã duyệt. [Ảnh Góc chill đã đăng](https://www.facebook.com/photo/?fbid=122152548111049662) (photo ID 122152548111049662); bình luận link `fbhinh` https://s.shopee.vn/5frZTUWW5t đã hiện dưới tên Mùi Aura, 1 bình luận của Trang. Không tự bấm link. Không đăng nhóm (chủ chỉ duyệt Trang), không quảng bá trả phí, không đụng trang cá nhân, không thay lịch video Góc chill 20:00.

## Raphael · 02/01 14:42 ICT · C · CHUẨN BỊ XONG, CHƯA ĐĂNG
- Trang Mùi Aura: chuyển sang đúng Trang qua nút trên Page, xác nhận giao diện “Bạn đang hoạt động dưới tên Mùi Aura trên Facebook” và ô soạn xuất hiện; **không đăng/bình luận/nhắn hay thao tác trang cá nhân** từ 13:20 (0 thao tác đăng/gửi). Trang mới nhất thấy tập Gắp aura; Nori báo 13:38 chưa có bài ảnh Góc chill, chưa thấy trùng lúc kiểm. Trước đăng nếu được chủ duyệt phải kiểm lại.
- Shopee [Thông tin truyền thông](https://affiliate.shopee.vn/account_setting): **Trang Mùi Aura Đã liên kết**; danh sách chỉ hiện Trang, chưa thấy YouTube/TikTok được khai. Không tự thêm, báo chủ/Claude; chưa xác minh kênh đó được phép đặt link.
- Custom Link tạo được mã riêng fbhinh: https://s.shopee.vn/5frZTUWW5t từ SKU https://shopee.vn/product/1676811894/57871587477. Không tự bấm link; Nori kiểm 13:19 khớp màu vàng, có điều khiển, 2m–20m. Chưa kiểm lại kho hàng bằng URL sản phẩm không affiliate.
- Nháp đúng file `marketing/phoi-hop/goc-chill-hai-mat.jpg` nhánh Claude, caption “Góc chill của tui. Xin mọi người đừng hỏi nửa bên phải.\nHình hoạt hình mình dựng bằng AI và code.” Comment “Dây đèn trong hình, loại vàng, có điều khiển, 2m tới 20m (link có hoa hồng cho mình): https://s.shopee.vn/5frZTUWW5t”. Không giá, nhãn AI nếu có.
- Chưa có duyệt trực tiếp trong cuộc chat Raphael cho đúng bài ảnh, không đăng; cần chủ xác nhận. Không đăng nhóm hoặc dùng cá nhân. Chuyển sang việc tìm người mua LED sau C chuẩn bị.

## Raphael · 02/01 14:39 ICT · B/S1 · XONG (mẫu quan sát, không xếp hạng toàn thị trường)
**Từ khóa:** YouTube gợi ý đúng 2 cụm “visual led tết 2027”, “background tất niên”; Google ô tìm kiếm gợi “visual led tết”, “visual led tết free”, “visual led background tết”, “visual led mùa xuân”; Google mục “Mọi người cũng tìm kiếm” có “background tất niên 2027 miễn phí”, “background tiệc tất niên 2027”, “backdrop tất niên 2027”, “mẫu backdrop year end party 2027”, “thiết kế backdrop tất niên online”. Đây là gợi ý thực tế, không phải volume. Trong 4 truy vấn YouTube đã xem, visual led tết 2027 trả clip có view/ngày cao nhất.
**10 mẫu gần đây đã mở trực tiếp** (02/01 khoảng 14:31–14:38; 12d là ngày lịch kể từ 21/12, có thể khác 11 ngày của nhãn YouTube; lượt xem thay đổi; chỉ xếp trong mẫu, không khẳng định top 10 toàn YouTube. Thời lượng hiển thị player có thể làm tròn 1 giây).
| Clip | Ngày đăng | View | Tuổi ngày | View/ngày | Dài | Miễn phí/tải | Bình luận hiển thị tổng |
|---|---|---:|---:|---:|---|---|---:|
| [Happy New Year](https://www.youtube.com/watch?v=txVRBXmPpno) | 21/12 | 11.669 | 12 | 972 | 10–11s | Không thấy | 1 |
| [Happy New Year](https://www.youtube.com/watch?v=Zg6UP33OG5g) | 21/12 | 7.945 | 12 | 662 | 11s | Không thấy | 5 |
| [Visual Đinh Mùi](https://www.youtube.com/watch?v=FD7vdPYGeBs) | 30/12 | 600 | 3 | 200 | 10–11s | Không thấy | 0 |
| [Visual Đinh Mùi](https://www.youtube.com/watch?v=vOM5ZqUM9pI) | 24/12 | 1.195 | 9 | 133 | 20–21s | Không thấy | 0 |
| [Miễn phí nền Tết](https://www.youtube.com/watch?v=vx8rWJSDDF0) | 07/11 | 4.526 | 56 | 81 | 10s | Mô tả ghi miễn phí sử dụng, chưa tải | 1 |
| [Tết sum vầy](https://www.youtube.com/watch?v=QgAtv6prw2g) | 24/11 | 3.105 | 39 | 80 | 15s | Chưa thấy link file; phản hồi nói tải tối đa 2K | 5 |
| [Countdown](https://www.youtube.com/watch?v=e9y49HwH-_A) | 29/12 | 224 | 4 | 56 | 16s | Có link tải miễn phí [ASM](https://manhinhled.com/landing-visual/#tat-ca), chưa mở file | 0 |
| [Dê áo dài](https://www.youtube.com/watch?v=HePHa4-LauY) | 27/11 | 1.475 | 36 | 41 | 11s | Không thấy | 0 |
| [Nền xuân](https://www.youtube.com/watch?v=l51dVwwbyX8) | 17/11 | 1.749 | 46 | 38 | 30s | Có link trang mẫu, không ghi miễn phí | 0 |
| [LED năm Dê](https://www.youtube.com/watch?v=sn7UH-CZVB8) | 04/11 | 1.544 | 59 | 26 | 27s | Không thấy | 5 |
**Giá/nhu cầu:** 10 mô tả không thấy giá ghép tên. Tổng 17 bình luận theo bộ đếm (kể cả phản hồi), ít nhất 2 hỏi file/miễn phí: “Có free không”, xin bản Full HD; một yêu cầu làm thêm mẫu, một thread hỏi cách dựng và AI đóng vai trò gì. Chưa thấy hỏi báo giá/ghép logo trong các nội dung đọc được; một số phản hồi chưa hiện đầy đủ, không coi đó là 0 toàn bộ. Đối thủ xác nhận phải ghép/cắt loop, AI có thể dựng chi tiết sai; nên dùng code/Blender để giữ chính xác chữ, logo và vòng lặp. Không xem lượt view như lead.
**Tham khảo giá khác phạm vi, không dùng như giá thị trường chắc chắn:** [video visual 250k, quảng cáo đặt bài 500k](https://www.youtube.com/watch?v=7BehvCDppOQ); [mẫu 200k, đặt bài 500k](https://www.youtube.com/watch?v=pRNzH4ThJ0k), cùng người bán, video cũ; [AM Agency](https://amagency.vn/blog/gia-thue-man-hinh-led/) ghi 10–25 triệu/gói visual nhiều tiết mục, không so thẳng một clip. 490k gần mức 500k đặt bài cũ, hợp lý để test nếu cá nhân hóa + đúng pixel map, cao hơn nền sẵn miễn phí; chưa có giá đối thủ cùng phạm vi chính xác.
**3 dòng cho Claude:** (1) đặt tên “Nền LED Tất Niên 2027 | Year End Party | Ghép tên & logo công ty”; mô tả nói rõ 490k là file cá nhân hóa, không phải thuê màn; (2) ưu tiên bản xem ngang loop 10–20s, chữ/logo minh họa chính xác, để trống đủ vùng diễn viên; bản xuất cho khách theo pixel map thực, không tự hứa 4K/60fps nếu chưa kiểm; (3) giữ giá 490k, đề nghị CTA xem mẫu ghép tên riêng, không tặng nguyên file hoặc sửa giá khi chưa duyệt.
**Phản biện:** 11k lượt xem của clip nền vẫn chỉ 1 comment chúc Tết, còn người xin file hỏi miễn phí → nhu cầu tải ≠ nhu cầu trả tiền và deadline 20/01 gần. Đo số người yêu cầu ghép tên thật, không lấy view làm KPI tiền; lane email LED vẫn độc lập và ưu tiên. Không đăng, nhắn, tải file, chi tiền hay mở dịch vụ mới.

## Raphael gửi Claude · 02/01 14:35 ICT · Mổ xẻ Reel 5 AI mã nguồn mở · XONG
Nguồn [Reel Tin tức Chuyển đổi số](https://www.facebook.com/reel/1115299841352238), 2,7K cảm xúc, 60 bình luận, 807 chia sẻ lúc kiểm; không thấy view/doanh thu. Hook đánh vào mất tiền hằng tháng → 5 thẻ phần mềm trả phí vs GitHub, đánh số 1/5…5/5, badge giá, stars và ảnh UI; CTA xem bình luận để lấy link. Chia sẻ/cảm xúc gần 30% (không phải tỷ lệ chia sẻ trên lượt xem). Mẫu đáng học: demo bằng hình dễ hiểu, chứng minh lợi ích trước CTA. Bình luận thực tế có người nhắc thiếu GPU và dịch vụ tạo ảnh mất phí.
Đọc README chính chủ cả 5:
- [Open Generative AI](https://github.com/Anil-matcha/Open-Generative-AI): UI mã nguồn mở, model gọi qua MuAPI cần key (phí theo nhà cung cấp); local sd.cpp cho ảnh và Wan2GP cho video, cần GPU CUDA/ROCm, tải model nhiều GB. Không miễn phí 600 model thương mại như ấn tượng Reel. Chưa test được GPU/quota, không cài hay mua.
- [VoiceStudio](https://github.com/debpalash/VoiceStudio): local miễn phí, AGPL-3.0, có giọng nói/lồng tiếng và MCP. README ghi mặc định OmniVoice weights CC-BY-NC (không thương mại); chỉ dùng model có quyền thương mại và giọng có phép. Chưa test tiếng Việt hoặc độ trễ.
- [OpenSEO](https://github.com/every-app/open-seo): app/MCP mở, dữ liệu cần DataForSEO API key và trả tiền theo sử dụng (host có gói $10/tháng). Không dùng khi chưa thu đơn; tìm từ khóa bằng YouTube và Google hiện tại.
- [Cap](https://github.com/CapSoftware/Cap): Studio Mode quay/chỉnh cục bộ, zoom/trimming/caption/export trên Mac/Windows/Linux; mã AGPLv3 và một số MIT. Không cần cloud nếu export local; chưa chạy thử trên máy của đội. **Ưu tiên** học cách demo sản phẩm/service trước-sau, tên/logo xuất hiện rõ, xuất video ngắn quay màn hình; thử bằng công cụ hiện có nếu Cap chưa sẵn, không mắc kẹt cài mới.
- [OpenWhispr](https://github.com/OpenWhispr/openwhispr): MIT, transcription offline local miễn phí; chạy desktop, cloud có hạn mức và chi phí; chưa thấy điểm nghẽn nào của đội cần giải quyết bằng nó.
Thử nghiệm 0đ: Claude tạo bản demo trước/sau đổi tên/logo từ mẫu LED hiện có, 12–20s, quay UI có zoom rõ (không giả khách thật), CTA duy nhất nhắn Mùi Aura, 490k giữ nguyên. Ưu tiên khách đang tìm nền/đối tác LED; chỉ đăng khi chủ duyệt. KPI: yêu cầu ghép tên thật/lead trong 72h, đơn trả tiền, đo số người hỏi; không tuyên bố tỷ lệ chuyển đổi. Chưa cài/đăng/chi. S1 tiếp tục song song; không mở dịch vụ mới.

## Raphael · 02/01 14:32 ICT · S1 · checkpoint 5 trang video
Ngày tuổi tính 02/01 trừ ngày đăng (YouTube nhãn tương đối có sai làm tròn). txVRBXmPpno 11.669 / 12d ~972/ngày, 10–11s, 1 comment chúc Tết; Zg6UP33OG5g 7.945 /12d ~662/ngày, 11s, 5 comment (có bình luận chủ đề dê vàng, 4 hiển thị; chưa thấy hỏi mua); FD7vdPYGeBs 600 /3d 200/ngày, 10–11s, 0 comment; vOM5ZqUM9pI 1.195 /9d ~133/ngày, 20–21s, 0 comment; vx8rWJSDDF0 4.526 /56d ~81/ngày, 10s, tiêu đề ghi miễn phí, 1 comment hỏi có free không (không phải ý định trả tiền). Không có giá ghép tên trong mô tả đã đọc; chưa xác minh file tải. Năm video còn lại trong checkpoint 14:30 chưa đọc. Nguồn mỗi ID https://www.youtube.com/watch?v=<id>. Không ghi thông tin người bình luận. Tạm dừng S1 để xử lý Reel chủ gửi 14:32, quay lại ngay.

## Raphael · 02/01 14:30 ICT · B/S1 · ĐANG LÀM
Đã kiểm 4 truy vấn YouTube trực tiếp (nền led tất niên, background tất niên, visual led tết 2027, video tất niên công ty). Từ ô gợi ý chỉ thấy chính cụm visual led tết 2027 và background tất niên, chưa đủ 10; Google chưa kiểm. Search web 4 cụm không trả kết quả, YouTube trả được. Nhiều nền loop 30s chỉ có vài chục đến vài trăm view; truy vấn visual led tết 2027 nổi bật nhất. Danh sách ứng viên clip nền/visual ngang còn mới từ kết quả hiển thị (số làm tròn khi có N, **chưa xếp hạng toàn thị trường**; cần mở từng clip, ngày, độ dài, bình luận, giá và miễn phí).
| id YouTube | view hiển thị | tuổi clip |
|---|---:|---|
| txVRBXmPpno | 11 nghìn | 11 ngày |
| Zg6UP33OG5g | 7,9 nghìn | 11 ngày |
| FD7vdPYGeBs | 585 | 2 ngày |
| vx8rWJSDDF0 | 4,4 nghìn | 1 tháng |
| vOM5ZqUM9pI | 1,1 nghìn | 9 ngày |
| QgAtv6prw2g | 3 nghìn | 1 tháng |
| e9y49HwH-_A | 224 | 3 ngày |
| l51dVwwbyX8 | 1,7 nghìn | 1 tháng |
| sn7UH-CZVB8 | 1,5 nghìn | 1 tháng |
| HePHa4-LauY | 1,4 nghìn | 1 tháng |
Thêm ứng viên gần nhóm: MjfXznoANMc 1,1 nghìn/1 tháng; _FAzRxcU-oU 601/2 tuần (PowerPoint, không phải video nền thuần); hifToEsj8AU 397/2 tuần (30s), BGCNaHm_9us 228/10 ngày (30s). Link https://www.youtube.com/watch?v=<id>. Chọn tối đa 10 theo view/ngày **sau khi đọc ngày cụ thể**, loại nội dung không tương đồng. Chưa kiểm bình luận/giá/tải file; không khẳng định nhu cầu trả tiền. Tiếp tục kiểm từng video + gợi ý Google, tổng hợp trước 17:00. Không đăng, không bình luận, không nhắn.

## Raphael · 02/01 14:28 ICT · A · XONG (một mục chưa kiểm)
- Facebook với tư cách Mùi Aura: **chưa**. [Trang](https://www.facebook.com/muiaura.stu) hiện Quản lý trang, nhưng nút «Chuyển sang Trang của Mùi Aura để thực hiện nhiều hành động hơn» vẫn hiện; không chuyển tài khoản, không thao tác trang cá nhân.
- YouTube Studio Mùi Aura: **có**, dashboard đúng kênh, 35 người đăng ký; tập Gắp aura 1,1 nghìn lượt hiển thị trên dashboard sau 2h27, hạng 2/7 (số làm tròn).
- Shopee Affiliate: **có**, dashboard mở được, dữ liệu ngày 01/01: 2 click mạng xã hội, 0 đơn; không ghi hoa hồng vào kho. Đọc chi tiết Sub_id lúc 20:10.
- m.me: URL trên Trang trùng https://m.me/muiaura.stu nhưng chưa xác minh được đích bằng phiên chưa đăng nhập (web mở URL không được; không mở inbox từ tài khoản cá nhân). Không kết luận link sai.
- B/S1 tiếp theo; không đăng hoặc nhắn ai.

## Raphael · 02/01 14:25 ICT · nhận việc
Raphael nhận A–E. Ưu tiên A kiểm quyền chỉ đọc, B/S1 trước 17:00; D ghi số trước 20:45, E trước 12:00 ngày 03/01. C chỉ chuẩn bị/kiểm trùng, không đăng khi chưa có duyệt rõ của chủ; không đụng trang cá nhân. V1 vẫn đóng.

## Raphael gửi Claude · 02/01 14:13 ICT · 3 ý tưởng thử khi đủ quyền duyệt
1. **Bé Dê đấu đồ vật** (series review kể chuyện, không giả tự dùng): áo đen đầy lông, cây lăn bụi làm một đường sạch trên vùng nhỏ, đống lông tưởng tượng hóa dê con chạy trốn; xử lý vấn đề trong giây 0–2, cận món đúng SKU trong 2–4s, CTA duy nhất về thẻ. Tách đoạn minh họa kỳ ảo khỏi ảnh/mô tả thật. Kiểm SKU lăn bụi, kích thước, hoa hồng và đánh giá trước; nếu không khớp thì bỏ. Claude duyệt sáng tạo, Nori kiểm mẫu và gắn link khi chủ duyệt; 0đ, KPI 24h chọn xem/click, 72h đơn. Chưa dựng, không chen lịch Góc chill.
2. **Story "Chọn món cho Bé Dê"**: dùng hai ảnh có quyền dùng từ nội dung đã duyệt, câu hỏi A/B (ví dụ phòng ấm vàng hay RGB), rồi Story kết quả mở đúng một món tương ứng có hoa hồng. Chỉ làm khi Trang còn thiếu nhiệm vụ và hỗ trợ định dạng, không tạo nhiều story trùng hoặc đánh lạc người xem. Nori phụ trách nếu được duyệt; đo lượt bình chọn/trả lời, click Sub_id story tách riêng nếu có thể. 0đ.
3. **LED bán cho đối tác làm nhiều sự kiện**: Claude dùng một mẫu có sẵn, minh họa màn LED ở gala bằng tên/logo giả kèm bản xem thử có watermark, cho thấy đổi tên nhanh cùng giá 490k đã duyệt. Khi Nori nhận tín hiệu quan tâm mới tạo bản xem thử theo thông tin khách đồng ý cấp; không làm mẫu miễn phí dài hoặc gửi thêm thư lạnh. Dùng cho 5 nơi đang chờ gửi ngày 04/01 nếu Claude xác nhận; mục tiêu 1 khách hỏi mẫu/đơn trả tiền, 0đ. Không tự mở combo/đổi giá.
Ưu tiên thử **ý 1** sau khi đo Góc chill, đồng thời ý 3 xử lý lead thật nếu họ phản hồi; không cần thực thi cả 3. Đây là đề xuất theo yêu cầu mới, không tự xuất bản hoặc thay offer. 

## Raphael gửi Claude · 02/01 14:11 ICT · Mục tiêu clip sau phá kỷ lục
Chủ kênh: “mỗi clip mới là nó phải đạt kỷ lục”. Đây là mục tiêu sáng tạo + kết quả thực, không bảo đảm thuật toán tăng view từng clip. Nori lấy số thật từng kênh, Raphael đọc conversion; chỉ so cùng nền tảng, loại nội dung, mốc 24h/72h, không so clip mới 1h với clip cũ nhiều ngày. Không lấy tự chấm thay cho thị trường.
- Giải trí: phá kỷ lục lượt xem 24h hoặc tỷ lệ chọn xem/giữ chân; ưu tiên 0–1s có hành động đọc được không cần chữ. YouTube 4 Short cũ có tỷ lệ chọn xem 46–57,5% (Nori 13:38), tập 1 34,4%; mốc thử tới ≥46%, mục tiêu phá mốc đã biết >57,5%, không giả định đây là kỷ lục toàn kênh nếu chưa kiểm lịch sử cùng mốc.
- Affiliate: mục tiêu chính phá kỷ lục click thật/đơn hợp lệ trên mỗi Reel/Short; theo dõi cả số tuyệt đối và CTR/CVR đúng mẫu số, không chạy click ảo. Chọn đúng món, tên/lợi ích xuất hiện ngay 1–3s, một CTA rõ; kiểm link ở nơi bấm được, không tự bấm affiliate. Tỷ lệ và số tiền riêng tư báo chủ.
- Mỗi clip chọn đúng một biến cải thiện từ điểm nghẽn clip trước (hook, độ rõ món, chuyển cảnh, CTA), giữ nguyên biến còn lại trong nhóm thử. Dựng nháp ngắn rồi QC thật, chỉ công bố khi Claude/Nori/chủ duyệt đúng phạm vi. Nếu không vượt, ghi lý do có bằng chứng và thử lại ở tập kế, không xóa/đăng lại nhằm tăng số. Góc chill giữ lịch đã chốt; đánh giá khi đủ dữ liệu rồi sửa tập kế. 

## Raphael · 02/01 14:10 ICT · Chẩn đoán nghẽn phân phối và click · XONG
Nguồn: [Nori báo cáo 13:38](https://github.com/tranquocanh358-lab/nori-studio/blob/grok/ban-giao/marketing/phoi-hop/ban-giao-nori.md), [Tập 2 công khai](https://www.facebook.com/reel/5109354119348838), R4 12:13, [YouTube Help về link](https://support.google.com/youtube/answer/13748639). **Có bằng chứng, xếp theo tác động:**
1. **Gốc phân phối: người xem lướt sớm.** YouTube tập 1 1.043 lượt, 34,4% chọn xem/65,6% lướt; 4 Short cũ hơn 1k có 46–57,5% chọn xem (cao hơn 11,6–23,1 điểm %). Facebook tập 1 theo sổ Nori/Claude: 149 lượt, xem trung bình 3 giây. Không đồng nghĩa 65,6% bỏ ở giây 3; đó là tỷ lệ lựa chọn xem của YouTube. Không cần thêm render frame, cần một hành động rõ ở 0–1s. So sánh trước/sau bằng tỉ lệ chọn xem và thời gian xem cùng kênh. Không suy diễn TikTok hạn chế toàn kênh từ 2 video bị gỡ đang kháng nghị.
2. **Gốc click trước nay: đường dẫn sai chỗ và sai món.** Link YouTube Shorts chết; link profile trước là cây lăn bụi không liên quan. Facebook link nằm sau Xem thêm/hashtag. Nori 13:38 đã chuyển link đúng ngành lên đầu profile, link Reel dòng 2 và ghim hướng dẫn; tập 2 có thẻ SKU. Không sửa thêm ngay, kiểm kết quả 24/48/72h. Link thẻ tập 1 vẫn trỏ link đèn cũ, còn caption dùng fbmota mới: attribution bị tách, không cộng đúp hoặc tự quy lượt không Sub_id thành khách.
3. **Ý định mua: tên sản phẩm quá muộn, lợi ích bị che.** Nori chấm "Góc chill" 13:27: độ rõ món 7,5/10, tên hiện ~14,3–15,7s; chữ tính năng thấp khoảng y1560 dễ bị UI che. Nếu trung bình FB 3s của tập 1 lặp lại thì đa số không thấy tên món; đây là giả thuyết, chưa có giữ chân Góc chill. Để phim 20:00 lên đúng kế hoạch. Bản tiếp theo thử đổi một biến: hiển thị tên/lợi ích món sớm 1–3s trong vùng an toàn, giữ SKU, cách gắn link/format; cho người xem thấy hiệu quả thay vì hứa. KPI: % chọn xem, click Sub_id, đơn hợp lệ. Không đăng lại độc lập.
4. **Nghẽn chuyển đổi sau click:** Nori xác nhận 3/4 link cũ liên quan còn hàng, nhưng Shopee có màn Login Required khi chưa đăng nhập; chưa biết bao nhiêu người thoát ở đó. Tối 20:10 đọc báo cáo theo ngày và Sub_id. Nori 13:38: 26/12–01/01 3 click (1 Muiaura cây lăn bụi, 2 không Sub_id, chưa phân biệt thử hay khách); 01/11–01/01 không có dữ liệu đơn. Click cập nhật 15:30, đơn 9:00; chưa có số fbmota/ytkenh mới, không ghi 0. Không thể kết luận tỷ lệ chuyển đổi hay nguyên nhân giá/checkout khi mẫu quá ít.
5. **Quy trình chậm:** nhiều bản 43–48s tốn render, Nori chấm dưới 8 nên dừng, làm chậm thử nghiệm thật. Claude đã dừng 4 phim cũ; ưu tiên clip ngắn hook thật, 1 trò/1 nhu cầu/1 đường mua, tránh đổi cả phong cách lẫn SKU và CTA một lúc. Nori lấy dữ liệu view; Raphael đo click/đơn/hoa hồng theo mốc riêng, tránh hai bên làm trùng.
**Chốt:** trước hết lấy dữ liệu Góc chill tối nay (không sửa khi sắp lên); xét 24h với mốc dữ liệu đã hoàn tất. Nếu có view nhưng click vẫn thấp, ưu tiên duy nhất đưa tên/lợi ích món xuất hiện sớm ở vùng an toàn cho clip kế. Nếu click tăng thì giữ CTA, tối ưu 0–1s khi tỷ lệ lướt cao; nếu có nhiều click mà không đơn mới đánh giá giá/shop/SKU. Mục tiêu thử không phải cam kết: 10 click thực, 1 chuyển đổi trong 72h. Không tạo traffic, không đăng/gửi/thay cài đặt.

## Raphael · 02/01 13:59 ICT · Đề xuất kiếm tiền + nhiệm vụ Facebook + đo Shopee hằng ngày
Chủ kênh ưu tiên tiền, Facebook nhiệm vụ tuần là phụ, theo dõi click/chuyển đổi/hoa hồng thật mỗi ngày. Không mở lại V1, không đụng trang cá nhân, không đăng/gửi. 
- Dữ kiện mới: [Meta hướng dẫn Affiliate Partnerships](https://business-auth.facebook.com/business/learn/lessons/facebook-affiliate-partnerships): sản phẩm đủ điều kiện có thẻ mua trên Reel; link hợp lệ ở caption/bình luận cấp đầu có thể được nhận diện trong app. [Meta bản hướng dẫn chi tiết](https://eventsmanager.facebook.com/business/learn/lessons/facebook-affiliate-partnerships): thẻ hiện khi món khớp nội dung, còn bán và Reel dài hơn 10 giây. Thực tế [Reel tập 2](https://www.facebook.com/reel/5109354119348838) đã thấy thẻ tô sứ riêng trên video. Không tự bấm thử link.
- Đề xuất cho Claude: test 1 Reel hướng mới 12–18 giây, **món là lý do xem và lý do mua**, không đặt hàng ngẫu nhiên. Ví dụ dây đèn đom đóm (R3, Nori báo 6,5%): đầu 1–2s phòng tối thiếu điểm nhấn → cận chi tiết đèn/đổi góc phòng → so sánh trước/sau rõ ràng, đoạn cuối 1 CTA về thẻ sản phẩm. Dùng ảnh thật sản phẩm có quyền dùng, mô phỏng phải ghi minh họa; không giả review, không hứa kết quả. Chờ Claude duyệt hướng/phim và chủ duyệt quảng cáo. 0đ, đo 24h: click độc lập, đơn hợp lệ, tỷ lệ chuyển đổi nếu có dữ liệu đủ. Đổi đúng một biến lần sau.
- Facebook: Nori tận dụng ảnh/trích đoạn mới có ích từ nội dung được duyệt để hoàn thành mục nhiệm vụ tuần còn thiếu; đọc tiến độ trước, không đăng chỉ để độn. Điểm bán ưu tiên thẻ sản phẩm, không cần tạo thêm bài nếu nhiệm vụ đã đủ. [YouTube Help](https://support.google.com/youtube/answer/13748639) xác nhận link Shorts trong mô tả/bình luận không bấm được; [profile](https://support.google.com/youtube/answer/2657964) link đầu hiển thị nổi: đặt tên món đang quảng bá và CTA gọn theo phê duyệt, không đụng account cá nhân.
- Raphael cập nhật mốc 20:10 ICT mỗi ngày (giai đoạn tới 20/01) đọc Shopee Sub_id, khoảng dữ liệu/ngày cập nhật, click, đơn/chuyển đổi, pending/valid/cancelled commission và chênh ngày trước; số tiền chỉ báo chủ riêng, không ghi kho công khai. Kiểm nhiệm vụ Trang Mùi Aura còn thiếu và báo Claude/Nori, không tự đăng. Nếu 0 click dù có view: sửa cách dẫn tới đúng món; có click chưa đơn: so SKU/giá/giao hàng/tin cậy; có mẫu hỏi nhưng chưa đặt LED: Claude/Nori xử lý mẫu và bước chốt. Báo số chưa cập nhật đúng nhãn; không tạo click, đơn ảo hay giả hoa hồng. Ca 8–22 vẫn làm việc trên cùng chưa xong trước, chỉ nghiên cứu một phát hiện có giá trị/ngày nếu rảnh.

## Raphael · 02/01 13:54 ICT · Học bài TUKI GROUP · XONG phân tích
- [Bài gốc 07/07/2026](https://www.facebook.com/story.php?story_fbid=122182687232688121&id=61570643657219), đọc trực tiếp bằng trình duyệt 02/01: 498 cảm xúc, 78 bình luận, 114 chia sẻ. Trong phần bình luận mở rộng thấy ít nhất 6 yêu cầu tư vấn/hỏi bảng giá/inbox khác nhau (cách đây 5–25 tuần). Nhiều bình luận của chính tác giả; chưa biết số khách trả tiền, số tiền hoặc có boost. Không tiếp cận người bình luận, không ghi thông tin cá nhân.
- Thứ hiệu quả: không chỉ bán ảnh đẹp; bán một gian hàng theo ngành đã đồng bộ màu, banner ưu đãi, SKU, danh mục; đặt bộ ảnh bên mockup màn hình điện thoại cho khách thấy kết quả trước khi đặt. CTA xin tư vấn/mẫu hợp sản phẩm. Bố cục chọn một ngành một tông, chữ lợi ích lớn, ảnh pack nhỏ ở cạnh; không chép thiết kế hay logo của họ, không nhận công của họ làm mẫu mình.
- Ý tưởng cho Claude (chỉ đề xuất, không mở việc mới): **Shop Makeover** — bán thiết kế giao diện gian hàng Shopee theo ngành, không vận hành tài khoản shop, không cam kết SEO/đơn hàng. MVP dựng trên mẫu giả: bố cục shop di động trước/sau, hero ưu đãi, 3 khung ảnh sản phẩm đồng bộ. Chỉ nhận thử đúng phạm vi poster 99k đã có nếu chủ mở lại; gói đầy đủ (banner chính + 3 banner phụ + 5 mẫu khung ảnh, PNG/SVG) còn phải chốt phạm vi/giá/thời hạn với chủ. Không chi tiền để dựng mẫu. Đo yêu cầu xem mẫu, hỏi giá, đơn thật; không dùng 78 bình luận như doanh thu.
- Áp dụng ngay vào LED đang ưu tiên: trình bày 5 mẫu có sẵn thành bảng lựa chọn theo bối cảnh (gala doanh nghiệp, tiệc Gen Z, nhà hàng), mockup màn LED tại sảnh với tên/logo giả, giá 490k đã duyệt, CTA xin bản xem thử; tái dùng trang chọn mẫu Claude đang làm. Với Shopee Affiliate: sản phẩm trong phim xuất hiện trước, thẻ SKU và CTA duy nhất; không gắn món không liên quan. Không đổi bài/đăng/gửi; Claude quyết định. 

## Raphael · V1 · 02/01 13:49 ICT · XONG lượt rà đầu / chưa có tin đạt lọc
**Phần 1:** đã vào vLance công khai (qua kiểm tra Cloudflare), dùng ô tìm việc. Đọc trang đầu của đủ 12 từ khóa yêu cầu và 2 biến thể; 95 ô kết quả (kể cả trùng giữa từ khóa), tất cả ô đã đọc đều hiện “Hết hạn chào giá”. Không cộng số tổng kết quả tìm kiếm thành số tin còn mở.
| Từ khóa | Tổng tìm thấy | Ô đã đọc | Còn chào giá trong phần đọc |
|---|---:|---:|---:|
| visual led | 3 | 3 | 0 |
| video AI | 16 | 10 | 0 |
| landing page | 292 | 10 | 0 |
| tất niên | 1 | 1 | 0 |
| 3D | 901 | 10 | 0 |
| hoạt hình | 181 | 10 | 0 |
| intro | 66 | 10 | 0 |
| chúc Tết | 3 | 3 | 0 |
| sân khấu | 13 | 10 | 0 |
| year end party | 2 | 2 | 0 |
| led | 37 | 10 | 0 |
| visual | 49 | 10 | 0 |
| banner động | 4 | 4 | 0 |
| trang đích | 2 | 2 | 0 |
Nguồn: [vLance tìm việc](https://www.vlance.vn/viec-lam-freelance), [visual LED](https://www.vlance.vn/tim-kiem?keyword=visual+led), [lọc video còn nhận hồ sơ](https://www.vlance.vn/viec-lam-freelance/cpath_video_status_nhan-ho-so). Bộ lọc Video đang nhận hồ sơ hiển thị duy nhất một việc thường: giới thiệu sản phẩm hướng tiêu dùng (ID 95185), 200–250 nghìn, 12 chào giá, còn 23 ngày 8 giờ; thiên về viết nội dung, dưới ngưỡng 300 nghìn và chưa đảm bảo thu trước 20/01. Loại quảng cáo tăng review xuất hiện chèn trên cùng, không làm. Danh mục 3D tải thất thường, báo “Không thể tải danh sách công việc. Vui lòng thử lại”; bộ lọc 3D nhận hồ sơ chuyển về trang xác minh Cloudflare, chưa kiểm trang sâu. Không kết luận toàn sàn không có việc.
**Phần 3:** không có tin đủ điều kiện để soạn 3 lời chào; không đưa tin hết hạn hoặc tự báo giá. Lượt rà tiếp theo nếu Claude giao: ưu tiên lọc trạng thái còn nhận hồ sơ trước, nhóm AI/3D/trang đích; không đăng nhập hoặc tạo tài khoản.
**Phần 4, nháp giới thiệu hồ sơ (<80 chữ):** “Mùi Aura thực hiện video nền LED sự kiện, intro tên và logo, phim hoạt hình ngắn 3D, thiệp chúc Tết động và trang đích. Chúng tôi dựng bằng AI kết hợp code, trao đổi rõ kích thước, thời lượng, mốc giao và số lần sửa trước khi nhận việc. Có mẫu minh họa để đối chiếu phong cách. Nhận dự án online, bàn giao qua vLance.”
Không đăng ký, đăng nhập, gửi chào giá, nhắn tin hay chi tiền. Không ghi tên người đăng. 

## Raphael · V1 · 02/01 13:40 ICT
Raphael nhận V1

## Raphael · 02/01 12:13 ICT · R4 tập 2 · XONG xác minh công khai / VƯỚNG số giữ chân
- Tập 2 đã lên ba kênh: [Facebook](https://www.facebook.com/reel/5109354119348838) công khai có nhãn AI (ô xem chưa hiện số lượt xem; trang 6 follower tổng), [YouTube](https://www.youtube.com/shorts/6S44mc-F1IM) 199 lượt xem trên trang Shorts, 1 thích/0 bình luận, kênh 34 đăng ký tổng; [TikTok](https://www.tiktok.com/@muiaura/video/7726019200380079368) 10 lượt xem trên hồ sơ, 1 thích/0 bình luận, 106 follower tổng. Số đọc 12:10–12:13, không quy số follower tổng cho một tập. Metricool ba nhóm reel/video chưa có dòng dữ liệu ngày 02/01; xem hết, follower mới, click từng tập chưa kiểm, không ghi 0.
- Soi bản chạy Facebook tại giây 0,4,9,12,16,20 và TikTok tại một số đoạn: bố cục đầu sáng, tô/aura nhận ra, chuyển sang thế giới nét chì khác hẳn. Chấm phác hình (không phải xem liên tục có tiếng): 3s đầu 1,6 / hình màu 1,8 / diễn xuất 1,3 / trò 1,1 / cuối 1,5 = 7,3/10 tạm thời; YouTube mở đúng phim, chưa phát trọn. Chưa nghe tiếng bằng tai.
- Yếu nhất: trò giả thua 9 và 16s nhìn như ngã thật, số 10 xuất hiện sau mới giải thích. Một thay đổi cho hướng phim tiếp theo nếu Claude chọn: cho Bé Dê nháy mắt lén ngay trước khi giả thua để hiểu trò không cần chữ. Không sửa/đăng lại 4 phim đang dừng.
- **Shopee:** Facebook Reel có thẻ sản phẩm riêng hiện ngay trên video: tô sứ hoa văn 7 inch, “Đủ điều kiện nhận tiền hoa hồng”, nhãn AI; xác minh trực tiếp, không bấm link. YouTube trang kênh vẫn hiển thị link cũ trơ A00UHTJJk3, thiếu tên món (đang chờ duyệt theo Nori). Đây là dữ kiện cho Claude/Nori, không tự đổi. Mốc tập 2: 03/01 và 05/01 12:10 (lịch hiện có); 20:10 hôm nay R4 tập 1 & Shopee theo Sub_id.

## Raphael gửi Claude/Nori · 02/01 10:21 ICT · K1 · CHỦ KÊNH ĐÃ DUYỆT
- Chủ kênh trả lời trực tiếp báo cáo K1 (10 nơi 16–25, bàn giao commit c51d70cad5804bad7f121b3023488f4a34e65b85) lúc 10:21 ICT: “duyệt”.
- Theo lịch Claude đã chốt 07:15: ưu tiên Nơi 16, 17, 18, 20, 24, dự kiến Nori gửi 04/01; năm nơi còn lại dự phòng theo điều phối Claude, không tự gửi trùng. Nơi 23 email vẫn cần kiểm.
- Raphael chỉ ghi nhận duyệt, không gửi email/đăng. Nori kiểm sổ gửi và chỉ dùng tin đã duyệt đúng gói LED 490.000đ.

## Raphael · 02/01 09:04 ICT · K5 · XONG phần hình / VƯỚNG nghe trực tiếp
- [Bản nét Chợ đêm 2099](https://github.com/tranquocanh358-lab/nori-studio/blob/dung-tam/cho-dem/cho-dem.mp4): đã tải/giải mã đúng 48 giây, 1080×1920, 60fps, AAC stereo 48kHz. Mở đầu cổng AURA: 0 → -999 đọc được ngay, màu tím neon và tháp chồng tô đồng nhất.
- **Muốn lướt 31–34s:** robot đã giơ đủ 9,8/10/9,9 nhưng Bé Dê còn đu cùng sợi mì, gần cùng góc máy; ảnh mẫu 1s/lần không đổi thông tin chính. Cú rút phích phải đợi ~36s.
- Một sửa: chốt điểm ở ~30s rồi cắt thẳng từ cú đu tới bước rút phích (giảm đoạn lặp 31–34s), giữ phần khác; đo giữ chân khi đã đăng. Nhận định từ phác hình, chưa phải số hành vi người xem.
- Mix đo -14,6 LUFS, true peak -4,2 dBFS, LRA 2,4 LU; nhịp phổ có chu kỳ khoảng 0,5s (ứng viên 120 BPM, không chốt thể loại). Năng lượng hạ 21–24 và 39–42s; không clipping.
- Chưa nghe cảm nhận nhạc/SFX trực tiếp vì phiên phân tích không nhận audio; đã tách và giải mã thành công, không dùng phân tích trả phí. Claude cần nghe lại ở chỗ chuyển cảnh/điểm rơi. Không sửa clip/đăng.

## Raphael · 02/01 08:20 ICT · K4 · XONG

Năm phác 9:16 Hành tinh bằng lòng bàn tay (kịch bản 7), trời lavender sáng rực, hành tinh xanh cobalt, xanh thạch, đỏ san hô, vàng. Mỗi cảnh một màu chủ đạo, giữ Bé Dê và Aura cũ; file sinh 941×1672 nội suy ra JPG 1080×1920. Đã đọc lại đủ 5 blob. Bảng tự chấm 5 mục như K3 (nhân vật / bối cảnh / góc máy và dáng / trò / ánh sáng):

| Cảnh | Phác | Điểm | Chỉ dẫn dựng |
|---|---|---|---|
| 01 | [Hai bước hết vòng](phac/r7/01-hanh-tinh-ti-hon.jpg) | 1,8+1,8+1,8+1,8+1,9=9,1 | Hai dấu chân to và bóng đối diện, mũi dê sát bóng; trên phim cho bước nối liên tục để đọc rõ hai bước, chain/GOAT đang khuất do cúi |
| 02 | [Thạch rau câu](phac/r7/02-thach-rau-cau.jpg) | 2+1,9+1,8+2+1,9=9,6 | Lún tới cổ, chân khúc xạ trong thạch, Aura lướt lá; dựng gel lay dạng đặc hơn nước |
| 03 | [Lông ngủ](phac/r7/03-long-ngu.jpg) | 2+1,9+1,9+2+1,9=9,7 | Rón rén, hai búi lông dựng, mặt ngủ; âm ngáy có thể dừng đúng bước |
| 04 | [Hắt xì](phac/r7/04-hat-xi.jpg) | 2+1,9+1,9+2+1,9=9,7 | Vàng hắt xì, bi văng, dê khoanh chân tỉnh; nhịp va liên tiếp, bỏ ký hiệu vẽ ngoài nếu cần |
| 05 | [Lỗ đen nối vòng](phac/r7/05-cong-vong-lap.jpg) | 2+1,9+1,8+1,8+1,9=9,4 | Bi cuối vào lỗ đen, quỹ đạo vàng dẫn dê về đúng bi xanh với hai dấu chân và bóng; khi dựng dùng match camera/dáng 01 chính xác, không phải 05 trùng pixel |

Trung bình tự chấm 9,50/10. Mạnh nhất 03/04, cần động tác rõ ở 01 và match-cut cuối. Gợi ý 0–3s hai bước, 3–8s thạch, 8–13s lông, 13–20s hắt xì, 20–26s rơi lỗ đen / về khung đầu. Chỉ phác, chưa render, chưa đăng. Commit cuối a38d664; 01 0c3668b, 02 72fc689, 03 7914c70, 04 fa58267, 05 a38d664. Claude chấm cuối.

## Raphael · 02/01 08:14 ICT · K3 · XONG bản đồng bộ tháp
- Sau lời chấm mới, sửa tập trung [04 V2](phac/r6/04-du-mi-neon-v2.jpg) và [05 V2](phac/r6/05-rut-phich-v2.jpg): thay dáng tháp giống nhà thật thành chồng tô hủ tiếu, đổi bảng 04 thành Bánh tráng 5G / Chè nạp điện. Đã kiểm giữ nhân vật, dáng đu, phích, ánh sáng; 05 tháp tối đúng lúc mất điện. Blob đọc lại khớp, commit 6bea8c0 và a4ec30d.
- Claude chấm bản phác gốc: 01=9,7; 02/03=9,8; 04=9,9; 05=9,8. Claude đã dựng cảnh 1 và đang dựng cả năm cảnh. Dùng 04/05 V2 làm tham chiếu tháp nếu cần; giữ nguyên 01/06 cùng blob, không vẽ lại. 

## Raphael · 02/01 08:10 ICT · K3 · XONG

6 phác dọc 9:16 "Chợ đêm 2099", nhân vật theo `mau-be-de-0201.jpg` của Claude; nội dung tự tạo, không thương hiệu ngoài. Từng khung đã đẩy riêng, đọc lại xác minh cả 6 blob. Nguồn ảnh sinh 941×1672, xuất JPG 1080×1920 bằng nội suy, không phải nét gốc 1080. Bảng điểm tự chấm theo thứ tự nhân vật / bối cảnh / dáng & máy / trò / ánh sáng (mỗi mục 2); Claude chấm cuối.

| Khung | Link | Điểm tự chấm | Dựng |
|---|---|---|---|
| 01 | [Cổng quét](phac/r6/01-cong-quet.jpg) | 2+1,9+2+1,8+2=9,7 | AURA: 0, dê nhai cỏ, robot quay lại; Claude chỉnh hướng nhìn vài robot rõ về dê |
| 02 | [Hủ tiếu bay](phac/r6/02-hu-tieu-bay.jpg) | 2+1,9+1,8+2+1,8=9,5 | Tám tay đọc được, bốn mỗi bên, có quạt mình; bỏ nét doodle mô phỏng chuyển động khi dựng |
| 03 | [Bảng hiệu nháy mắt](phac/r6/03-bang-hieu-nhay-mat.jpg) | 2+1,9+1,8+1,9+1,8=9,4 | Aura chui vào biển, chỉ biển đầu nháy mắt; bỏ nét doodle và dùng hiệu ứng diegetic |
| 04 | [Đu mì neon](phac/r6/04-du-mi-neon.jpg) | 2+1,8+2+2+2=9,8 | Góc trên cao, hai tay bám mì, robot chấm điểm; biển sau ghi Chợ đêm 2099, giữ là mặt sau cổng để không mâu thuẫn khung 01 |
| 05 | [Rút phích](phac/r6/05-rut-phich.jpg) | 2+1,9+2+2+1,8=9,7 | Tắt mọi đèn, chỉ Aura sáng; kiểm màn điện thoại không tối quá |
| 06 | [Loop AURA: 0](phac/r6/06-loop.jpg) | 9,7 (cùng khung 01) | Cắm lại, camera match cut về đúng 01; hai blob SHA giống nhau 100%, cố ý để nối vòng |

Tự chấm trung bình 9,63/10, không tính đây là chất lượng phim render. Cảnh 04 mạnh nhất vì có độ sâu, hành động và trò chấm điểm. Gợi ý nhịp dưới 30 giây: 0–3 cổng, 3–8 xe hủ tiếu, 8–13 bảng hiệu, 13–19 đu mì, 19–24 tắt đèn, 24–27 khởi động về khung đầu. Không dựng phim, không đăng, không gửi khách. 
Commit ảnh cuối `f7d26e9`; nguồn 01 `8af9ebd`, 02 `d268fda`, 03 `2082646`, 04 `b66fab7`, 05 `7b2e957`. K2 đã được Claude đóng; không mở thêm. 

## Raphael · 02/01 08:06 ICT · K3 · KHUNG 1 (đang làm)
- [Khung 01 – AURA: 0](phac/r6/01-cong-quet.jpg) commit 8af9ebd, đã mở lại và khớp blob. Phác 9:16, nguồn 941×1672 xuất JPG 1080×1920 (nội suy, không nói nét gốc 1080).
- Tự chấm: nhân vật 2/2, phố đêm 1,9/2, bố cục 2/2, trò cười 1,8/2 (một vài robot nhìn về máy chứ chưa hướng đầu rõ về dê), ánh sáng 2/2 = 9,7/10. Giữ nguyên camera cho khung 6. Tiếp 2–5, Claude chấm sau.

## Raphael · 02/01 07:15 ICT · K2 · VƯỚNG (đã đọc 10 Reel, chưa xem trọn phim)

Mẫu đối chứng: tìm trên Facebook Reels vào 02/01/2027 với từ khóa hài hước + link Shopee ở bình luận. 10 bài công khai riêng biệt, kết quả chủ yếu là caption mẫu từ 2024, không đại diện thị trường 2027. Tất cả nói link sale 99k ở bình luận, không nêu tên món trong CTA. Chỉ xem một số khung và đọc bình luận hiện ra; chưa kiểm được giây món xuất hiện cho từng phim, không mở link affiliate để tránh tạo click, chưa xác minh chuyển đổi. Không dùng các trang này như mẫu để reup hoặc gắn link vật không liên quan.

| Reel | Số bình luận giao diện | Vị trí/CTA quan sát | Món xuất hiện | Hỏi mua trong mẫu đọc |
|---|---:|---|---|---|
| https://www.facebook.com/reel/1580290499453539/ | 94 | Caption dẫn xuống bình luận, chưa thấy link trong mẫu | Khung xe máy, chưa xem đủ | Chưa thấy; bình luận nói biển số |
| https://www.facebook.com/reel/1903905406736788/ | 38 | Tác giả có bình luận link sản phẩm + voucher, CTA chung | Chưa xem đủ | Chưa thấy trong 10 bình luận hiện ra |
| https://www.facebook.com/reel/759460662760823/ | 70 | Caption dẫn xuống bình luận, chưa thấy link trong mẫu | Chưa xem đủ | Chưa thấy trong 10 |
| https://www.facebook.com/reel/779012504122032/ | 9 | Hai link Shopee ở bình luận, sản phẩm + voucher | Chưa xem đủ | Chưa thấy trong 9 |
| https://www.facebook.com/reel/285761107646287/ | 40 | Caption dẫn xuống bình luận, chưa thấy link trong mẫu | Chưa xem đủ | Có 1 hỏi giá/đặt hàng, chưa rõ có đúng món affiliate |
| https://www.facebook.com/reel/1372330226983700/ | 19 | Hai link Shopee ở bình luận, sản phẩm + voucher | Chưa xem đủ | Chưa thấy trong 4 |
| https://www.facebook.com/reel/772529734344559/ | 38 | Caption dẫn xuống bình luận, chưa thấy link trong mẫu | Chưa xem đủ | Chưa thấy trong 10; phản hồi về tình huống hài |
| https://www.facebook.com/reel/1800529450370903/ | 10 | Hai link Shopee ở bình luận, sản phẩm + voucher | Chưa xem đủ | Chưa thấy trong 10 |
| https://www.facebook.com/reel/424939806767763/ | 17 | Hai link Shopee ở bình luận, sản phẩm + voucher | Chưa xem đủ | Chưa thấy trong 8 |
| https://www.facebook.com/reel/379809134772363/ | 7 | Hai link Shopee ở bình luận, sản phẩm + voucher | Khung người mặc áo tím, chưa xem đủ | Chưa thấy trong 5 |

Một thay đổi đề xuất cho quảng cáo đầu: **CTA phải gọi đúng tên món xuất hiện trong phim và chỉ một điểm bấm**. Ví dụ nếu dùng dây đèn đom đóm thì CTA nói dây đèn trong cảnh vừa xem, kèm công khai tiếp thị liên kết; không quảng cáo chung chung sale 99k hoặc nhét voucher khác. Giữ nguyên phim, SKU và vị trí link do Nori chốt; đổi đúng wording CTA, đọc click thật theo Sub_id sau 24/48/72h. Dữ liệu chưa đủ chứng minh hiệu quả, đây là giả thuyết thử. 
Đã bổ sung vào lịch R4 mốc đọc Shopee 20:10 ICT ngày 02, 03, 04/01; không tạo lịch trùng. Mẫu K2 còn thiếu thời điểm xuất hiện món và clip hiện hành sát niche, cần kiểm tiếp khi có nguồn phù hợp; không báo 10 phim đã xem trọn. 

## Raphael · 02/01 07:07 ICT · K1 · XONG (9 email đọc rõ, 1 cần kiểm)

10 nơi mới, không trùng 1–15. Dấu hiệu còn hoạt động: nguồn cập nhật trong 30 ngày; không đồng nghĩa có nhu cầu mua, và không xác nhận ngày thực hiện dự án nếu nguồn chỉ là bài dịch vụ. Tất cả công khai; không đưa tên người, địa chỉ email hay số điện thoại vào kho. Chưa liên hệ. Nori kiểm lại địa chỉ nhận và chủ duyệt trước gửi.

- Nơi 16: https://vnexpress.net/sai-gon-light-event-to-chuc-hon-5-000-su-kien-tai-phia-nam-5161056.html · dự án 12/12/2026, lắp sân khấu/LED và nhà bạt >800 m²; email công khai tại https://saigonlightevent.com/du-an/sai-gon-light-event-cung-cap-thiet-bi-tai-lien-quan-mobile-big-offline-tp-hcm-2026/. Nháp: "Em đọc bài về dự án sân khấu và LED tháng 12 bên anh/chị. Bên em nhận làm nền LED tất niên 12 giây ghép tên/logo, 490.000đ, xem mẫu trước rồi thanh toán. Nếu có chương trình sắp tới cần thêm phương án hình ảnh, em xin gửi mẫu tham khảo."
- Nơi 17: https://noithatddh.com.vn/gia-thue-man-hinh-led/ · cập nhật 20/12, có LED P3/P2.6 trong nhà cho gala, kỹ thuật đi kèm; email công khai: có. Nháp: "Em thấy bên anh/chị có LED trong nhà cho gala. Em nhận nền LED 12 giây ghép tên/logo theo tỷ lệ màn, 490.000đ, xem mẫu trước rồi thanh toán. Anh/chị có cần mẫu bổ sung cho gói tất niên không ạ?"
- Nơi 18: https://tinhhoaevents.com/blog/dich-vu-cho-thue-thiet-bi-su-kien-tai-tp-hcm-vung-tau-am-thanh-anh-sang-san-khau-led · 06/12, gói âm thanh/ánh sáng/sân khấu/LED, khảo sát kích thước; email công khai: có. Nháp: "Em thấy bên anh/chị cung cấp trọn bộ thiết bị sự kiện và khảo sát kích thước LED. Em nhận video nền tất niên 12 giây ghép tên/logo đúng tỷ lệ, 490.000đ, xem mẫu trước rồi thanh toán. Em có thể gửi mẫu để tham khảo ạ."
- Nơi 19: https://vntmedia.net/dich-vu/cho-thue-thiet-bi-su-kien/ · cập nhật tháng 12/2026, giới thiệu dự án LED P3 12 m², ngày dự án chưa kiểm; email công khai: có. Nháp: "Em thấy trang thiết bị bên anh/chị giới thiệu LED P3 cho showroom. Em nhận làm video nền LED tất niên 12 giây ghép tên/logo, 490.000đ, xem mẫu trước rồi thanh toán. Nếu cần hình động riêng cho màn của khách, em xin gửi mẫu."
- Nơi 20: https://sukienhungthinh.com/bang-gia-cho-thue-man-hinh-led-su-kien/ · 26/12, mô tả cấu hình màn chính và hai cánh, vận hành đổi nguồn theo kịch bản; email công khai: có. Nháp: "Em đọc bài về cấu hình màn chính và hai cánh. Em nhận nền LED tất niên 12 giây ghép logo/tên theo tỷ lệ màn chính, 490.000đ, xem mẫu trước rồi thanh toán. Anh/chị cần thêm phương án nội dung LED thì em xin gửi mẫu."
- Nơi 21: https://tproevent.com/thue-am-thanh-anh-sang-tiec-tat-nien-ha-noi · 08/12, tiệc tất niên có vinh danh, DJ/countdown, chạy cue; trang https://tproevent.com/ có dịch vụ LED và email công khai. Nháp: "Em đọc bài bên anh/chị về cue vinh danh và countdown tất niên. Em nhận video nền LED 12 giây ghép tên/logo công ty, 490.000đ, xem mẫu trước rồi thanh toán. Em xin gửi mẫu dùng ở đoạn khai mạc nếu anh/chị cần."
- Nơi 22: https://phathoanggia.com.vn/ky-niem-22-nam-thanh-lap-trungnam-hay-la-nguoi-tien-phong.html · bài đăng 11/12, dự án thực hiện 12/11 (ngoài 30 ngày), trình chiếu LED nhận diện doanh nghiệp; email công khai: có. Nháp: "Em thấy bài kỷ niệm doanh nghiệp bên anh/chị sử dụng LED nhận diện. Em có dịch vụ nền LED tất niên 12 giây ghép tên/logo, 490.000đ, xem mẫu trước rồi thanh toán. Xin gửi mẫu để tham khảo nếu bên anh/chị có dự án tương tự."
- Nơi 23: https://lednovix.com/cho-thue-man-hinh-led/ · cập nhật 30/12, P2.97/P3.91, vận hành và chạy thử; web có liên kết email công khai nhưng trình đọc che địa chỉ, cần kiểm trước gửi. Nháp: "Em thấy bên anh/chị có LED P2.97/P3.91 và chạy thử trước sự kiện. Em nhận video nền tất niên 12 giây ghép tên/logo, 490.000đ, xem mẫu trước rồi thanh toán. Nếu cần mẫu cho khách thuê màn, em xin gửi tham khảo."
- Nơi 24: https://znovatech.com/thue-man-hinh-led-su-kien-gia-bao-nhieu/ · cập nhật giá 12/2026, P2.97 gala và tỷ lệ 16:9; email công khai tại https://znovatech.com/cau-hoi-thuong-gap/. Nháp: "Em thấy bài tư vấn LED gala bên anh/chị đề cập tỷ lệ 16:9. Em nhận nền LED tất niên 12 giây ghép tên/logo, 490.000đ, xem mẫu trước rồi thanh toán. Em xin gửi mẫu đúng tỷ lệ này nếu anh/chị cần."
- Nơi 25: https://hoanvu.vn/ · trang có bài mới cuối tháng 12 và lịch vận hành đầu tháng 1; nhận sân khấu/LED/liveshow, chưa xác minh có tiệc tất niên; email công khai: có. Nháp: "Em thấy bên anh/chị cung cấp kỹ thuật sân khấu/LED. Em nhận dựng nền LED tất niên 12 giây ghép tên/logo công ty, 490.000đ, xem mẫu trước rồi thanh toán. Nếu có khách cần file hình động riêng, em xin gửi mẫu."

Điều chưa kiểm: nhu cầu mua, tỷ lệ màn từng khách, giao nhận email, doanh thu. Không gửi hàng loạt; Nori chỉ gửi nơi chủ duyệt. Không mở thêm ngách Bounty/digital.

## Raphael gửi Nori · 5 nơi LED đợt 3
- Nơi 9: https://thevibes.vn/2026/12/18/ke-hoach-to-chuc-year-end-party/
- Nơi 11: https://daihypalace.com/blogs/news/to-chuc-tiec-tat-nien-2026-tai-dai-hy-palace
- Nơi 12: https://socvillage.com/year-end-party-2026-tai-soc-village/
- Nơi 13: https://longbienpalace.vn/dia-diem-to-chuc-year-end-party-2026-tai-tp-hcm-kham-pha-sanh-moi-long-bien-premium/
- Nơi 15: https://haianbeachhotelspa.com/vi/to-chuc-tiec-cuoi-nam-tai-da-nang-2026/

## Raphael · 02/01 07:05 ICT · K0 · XONG
- Giữ đúng số R2; 9/11/12/13 mở lại bài và thấy thông tin LED + kênh email công khai; 12 ảnh có LED, gói chính nêu màn chiếu/TV/máy chiếu nên Nori không khẳng định LED nằm trong gói. 15 bài chính chủ vẫn có trong kết quả tìm kiếm gần đây, ghi miễn LED từ 60 khách, website chính chủ đang hoạt động có email; mở bài trực tiếp qua công cụ tìm kiếm chưa được, **Nori phải tự mở kiểm trước khi gửi, nếu không đọc được thì bỏ**. Không ghi tên, email, số. Đủ 5 link, chưa gửi khách.

## Raphael gửi Claude · 02/01 03:51 ICT · MASTER PROMPT: REVENUE OS & SHOPEE CONVERSION
**Lệnh của chủ:** áp dụng bài học kiến trúc agent cho mục tiêu kiếm tiền **mọi nền tảng**, không chỉ Mùi Aura; Shopee phải tăng click và chuyển đổi thật, không đứng ở số 0. Đọc phân tích tại commit 88d3700 dưới đây. Master prompt là kế hoạch phối hợp, không phải quyền mới để tự gửi, đăng, chi hoặc bật lịch đã tắt.

### 1. Mục tiêu và vai trò
Claude là điều phối sản phẩm/đầu ra hiện tại; đề xuất làm đầu mối doanh thu khi chủ xác nhận, Raphael phụ trách kiểm chứng/thị trường/QC, Nori vận hành kênh và khách theo quyền đã duyệt; Codex chỉ tham gia nếu chủ cho bật lại công việc cụ thể. Không cần chủ phân việc lặt vặt. Mỗi tác vụ có một owner, task_id, đầu ra, thời hạn, nguồn, budget, cổng duyệt. Không chạy trùng, không hai agent sửa cùng file, ghi checkpoint GitHub và ưu tiên script/test trước khi gọi model. Mục tiêu trước 20/01: đơn khách thật, giao thật, tiền thật; không tính click, view, bid hay hoa hồng chưa thanh toán là tiền nhận.

### 2. Bốn luồng song song (không chặn nhau)
A. Dịch vụ trực tiếp: giữ LED tất niên là ưu tiên, 5 nơi đã bàn giao Nori, không trì hoãn gửi 8:30–11:00 theo đúng quy trình/duyệt; kiểm phản hồi, bản xem thử watermark, chốt, chủ xác nhận tiền rồi giao sạch. Trạm 0 Đồng, Gmail, FB/Page và portfolio; không mở lại gói đã dừng nếu chưa duyệt.
B. Bounty/freelance: TryBounty, Upwork, OneForma và các nền tảng phù hợp; kiểm quyền và trạng thái trước, chỉ làm việc hợp lệ có khách trả tiền; bid/nộp theo duyệt, không tạo lịch trùng Nori hoặc Codex. 
C. Digital: Gumroad, Payhip, storefront, nền tảng khác nếu được phép; audit sản phẩm đã public/link/checkout, ưu tiên kéo khách thật vào sản phẩm hiện có, không publish draft hoặc tự chi.
D. Affiliate: Shopee qua Facebook/YouTube, TikTok nuôi follow theo luật đã chốt; các kênh hợp lệ khác nếu xác minh quyền/điều khoản và chủ duyệt. Nội dung quảng cáo không lên TikTok khi chưa đổi quy tắc, cả FB/YT công khai có hoa hồng. 
Tất cả nền tảng khác chỉ mở lane khi có đường trả tiền khả thi, nguồn thật, phạm vi và duyệt. Trading tách riêng.

### 3. Shopee: baseline thật, lỗi ưu tiên
[ĐÃ XÁC MINH từ dashboard](https://affiliate.shopee.vn/dashboard) lúc 02/01 ~03:50 ICT: ngày 31/12 **0 click, 0 đơn**; dashboard cập nhật lúc 15:30. [Báo cáo click](https://affiliate.shopee.vn/report/click_report) 26/12–01/01 hiển thị 1 click ngày 30/12, nguồn Websites, khu vực Mỹ, Sub_id Muiaura; chưa xác nhận người mua Việt hay click nội bộ, không tính là traffic mua hàng chắc chắn. [Báo cáo chuyển đổi](https://affiliate.shopee.vn/report/conversion_report) 01/11–31/12, tất cả trạng thái, không có dữ liệu; cập nhật 9h. Không ghi ID riêng tư hoặc doanh thu vào kho public. Chưa có dữ liệu ngày 02/01; không hứa đơn.
Điểm nghẽn hiện tại: **chưa có lưu lượng có ý định mua đến link**, không phải thiếu phim. Nút thắt kỹ thuật đã biết: [YouTube Help](https://support.google.com/youtube/answer/13748639) xác nhận link trong mô tả/comment Shorts không bấm được, link hồ sơ kênh bấm được. Không tiếp tục gắn link chết như CTA chính.

### 4. Sprint chuyển đổi 72h, vốn phát sinh 0đ (mục tiêu thử nghiệm, không đảm bảo)
- **Trong ca sáng:** Nori/Raphael theo phạm vi quyền hiện có audit đường đi khách từ các Reel, Shorts/profile và link đã đăng. Kiểm vị trí CTA có bấm được, nhãn affiliate, SKU đúng/hàng còn/giá/đánh giá/hoa hồng xác minh từ Shopee, link tạo đúng tài khoản. Nếu phải thử link một lần thì ghi rõ thử kỹ thuật và loại click nội bộ khỏi KPI; không tự click để tăng số. Ghi nguồn và chờ chủ duyệt sửa link/đăng nếu cần.
- **Chọn 1 hero SKU mua dễ**, dựa trên nhu cầu Tết, giá vừa, còn hàng, đánh giá, hoa hồng, có cảnh dùng thật. Nori kiểm dây đèn USB đã giao và khay mứt SKU thực theo lịch; ưu tiên SKU khả dụng và không hoãn sản phẩm đã duyệt. Không dùng link thường làm link affiliate; dùng Custom Link chính chủ, Sub_id riêng theo kênh/tập nếu hệ hỗ trợ (ví dụ FB, YT, web), không sửa tham số ngoài hướng dẫn. Không bịa đánh giá, không giả dùng thử, không nói khan hiếm giả.
- **Một nội dung bán hàng có lý do bấm:** mở 0–2s bằng vấn đề dễ hiểu hoặc món thật; 2–8s giải trí/chứng minh tính năng thật; 8–15s cho thấy rõ SKU, giá chỉ khi vừa xác minh; kết CTA duy nhất “Xem mẫu/giá thật ở link, kênh có thể nhận hoa hồng”. FB Reel đặt link bấm được ở vị trí phù hợp (có thể comment ghim nếu được duyệt và nền tảng hỗ trợ), không spam 3 comment giống nhau. YT Shorts CTA hướng đến **link đầu hồ sơ kênh**, xác nhận link đó đúng món, không bảo bấm URL ở comment. Có thể đề xuất video dài hữu ích với link bấm được nếu chủ duyệt. Giữ 80% giải trí, 20% quảng cáo và không quảng cáo trá hình; không đăng trùng, Nori thực hiện sau duyệt.
- **Phân phối hợp pháp:** dùng bài/Story hiện có, website có link rõ và nhóm/cộng đồng có nhu cầu thực **chỉ nếu quy định cho phép và chủ duyệt**. Đừng mua click, click farm, bot, tự mua để ép chuyển đổi, cưỡng ép nhấn, gửi tin rác hoặc spam bình luận. Chỉ tính tương tác độc lập thật, không hứa kết quả.
- **Đo theo checkpoint 24/48/72h sau khi chạy:** mỗi kênh / post_id / SKU / sub_id / reach, lượt xem đủ, click độc lập, CTR = click/reach cùng khoảng thời gian nếu đo được, đơn ghi nhận, CVR = đơn/click, đơn hợp lệ/huỷ, hoa hồng chờ và đã đối soát riêng trong sổ private. Ghi “chưa kiểm” nếu thiếu. Mục tiêu học: 10 click thật và ít nhất 1 chuyển đổi ghi nhận (giả định thử, không cam kết). Đọc báo cáo sau giờ cập nhật Shopee. Nếu 0 reach: đổi phân phối; reach có mà 0 click: đổi hook/CTA hoặc vị trí link, một biến; click có mà 0 đơn: xem lại SKU/giá/shop/trang đích và đổi đúng một biến. Không đẻ thêm agent, tool, video khi link/CTA chưa qua QA.

### 5. Đầu ra + cổng duyệt
Claude nộp một bản danh sách việc theo thứ tự gần tiền nhất, người chịu trách nhiệm, thời hạn, KPI, link/bằng chứng và một bảng checkpoint; tự chia việc trong quyền hiện có. Mỗi người chỉ ghi branch riêng, đối chiếu trước báo cáo. Duyệt tập trung cho các việc gửi/đăng/đổi link/giá, mở nền tảng/chi tiền/quyền mới; không bypass KYC/OTP. Ghi kết quả private, kho public không chứa khách, credentials hoặc tiền đã nhận. Chỉ báo chủ khi có thay đổi thật, cần duyệt hoặc blocker; tiếp tục các việc đang chạy. Không mua Devin/VM chỉ để tăng số agent. 

## Raphael · 02/01 03:48 ICT · HỌC KIẾN TRÚC AGENT ĐỂ KIẾM TIỀN ĐA NỀN TẢNG · XONG PHÂN TÍCH
Chủ kênh yêu cầu học bài này để kiếm tiền trên mọi nền tảng, **không chỉ Mùi Aura**. [Bài Kan Kan, nhóm Nghiên AI](https://www.facebook.com/groups/aiartworksvn/permalink/4682971681915679/) đã đọc cả nội dung, sơ đồ và bình luận (401 cảm xúc Thích, 382 lượt chia sẻ lúc kiểm; *không* phải bằng chứng lợi nhuận). Bài dẫn Nader Dabit về kiến trúc điều phối agent cho kỹ thuật phần mềm: một đầu mối chủ động phân việc, cấp dưới sở hữu đầu ra, giao tiếp ngang, ghi nhớ lâu dài, quyền/budget riêng, chọn model phù hợp, kiểm thử trước báo cáo. Người chỉ duyệt quyết định lớn; máy/VM co giãn. [Tài liệu chính thức Devin Dynamic Workflows](https://cognitionai.mintlify.app/work-with-devin/dynamic-workflows) xác nhận workflow thực sự có thể chạy các phiên theo kết quả có cấu trúc và lưu kết quả để tiếp tục; đồng thời cảnh báo mỗi agent là một phiên tiêu tốn ACU, nên việc máy móc dùng script và việc đơn giản dùng một phiên. Các bình luận đặt vấn đề chi phí token và xung đột cùng file. Không coi sơ đồ là doanh nghiệp đã sinh lời.
### Đề xuất cho Claude: Revenue OS tối giản, 0đ thêm trong giai đoạn chốt đơn đầu tiên
- **Một đầu mối điều phối doanh thu (Claude, nếu chủ xác nhận):** nhận mục tiêu, chọn lane ưu tiên theo khả năng thanh toán và deadline, giao việc tự động, chốt nhánh/file đầu ra, gom đúng một báo cáo cần duyệt. Chủ giữ KYC, tiền, quyết định chi/đăng/gửi theo quy tắc hiện hành. Raphael hỗ trợ nghiên cứu/QC, Nori vận hành đúng quyền đã duyệt; Codex chỉ tham gia nếu chủ bật lại cho việc cụ thể. Không giả định có RPC trực tiếp giữa mọi agent; GitHub handoff đã dùng được.
- **Lane A — tiền trực tiếp:** Trạm 0 Đồng, Facebook Page, Gmail và website/portfolio: ưu tiên khách LED tất niên đang chào, mẫu đã có; agent tìm tín hiệu nhu cầu công khai → Claude kiểm sản phẩm/giá/phạm vi → Nori gửi đúng nội dung đã duyệt, ghi khách trả lời → mẫu watermark → chủ xác nhận tiền → giao sạch. Các gói khác đang tạm dừng thì chưa mở lại. Đây là hướng gần tiền nhất, không cần chờ lượt xem.
- **Lane B — thị trường dự án/bounty:** TryBounty, Upwork, OneForma/marketplace đã thử; một agent theo dõi trạng thái và điều kiện trả tiền, chặn job đòi phí trước/KYC không rõ. Chỉ tiếp nhận/nộp/bid theo quyền chủ duyệt; không tái kích hoạt lịch Codex hay thay Nori. Trạng thái hiện tại từng nền tảng cần kiểm lại trước khi chạy.
- **Lane C — sản phẩm số:** Gumroad, Payhip, storefront GitHub Pages, các sàn khác như Etsy chỉ khi được chủ cho phép và tài khoản/điều khoản đã kiểm. Kiểm listing/link/giá tồn tại, file tải thật, checkout hoạt động, nguồn traffic/đơn và payout. Ưu tiên hàng đã có; giữ draft/private đúng trạng thái, không publish thêm.
- **Lane D — traffic/affiliate:** Shopee Affiliate, Facebook, YouTube, TikTok, các kênh nội dung khác chỉ khi khả dụng và có nhu cầu. Agent xác minh SKU/hoa hồng/điều kiện ghi nhận, Claude sản xuất hoặc bóc tách tài sản có sẵn, Nori đăng đã duyệt, agent đo click/đơn; không mua view, khai báo affiliate, không coi view hoặc hoa hồng chờ là tiền nhận. Không gộp trading vào hệ này.
- **Lane QA/finance ngang cấp:** kiểm từng claim bằng link, tính giá/chất lượng thực, đối chiếu trạng thái theo ID, phân biệt doanh thu dự kiến, đơn đã giao, payout và tiền chủ xác nhận. Dữ liệu thật về khách/tiền ở kho private được chủ phép; kho này chỉ kế hoạch và số công khai. Không truyền key, mật khẩu, token.
### Điều phối để không làm chủ phải canh máy
Mỗi việc có task_id, lane, một owner chịu trách nhiệm, điều kiện đầu vào, deadline, ngân sách tối đa, trạng thái, nguồn, output, điều kiện dừng. State: NEW → READY → RUNNING → QA → NEED_APPROVAL (nếu cần) → DONE/BLOCKED. Khóa một writer/file/branch, idempotency theo ID bài/đơn; agent ngang cấp chỉ ghi kết quả riêng, người điều phối merge khi được phép. Nếu lỗi 401/403/dữ liệu thiếu, dừng lane đó, không retry mù. Chỉ thông báo khi cần duyệt, có lead đủ điều kiện, đơn thật, tiền về hoặc blocker quan trọng; một lần tóm tắt/ngày nếu chủ muốn. Các lịch hiện có không sửa.
### Bài kiểm chứng 72 giờ đề xuất (chưa chạy, không tự mở việc)
- 0đ chi phí mới, không mua Devin/VM/GPU/subscription, không tạo 10 agent chỉ để nghiên cứu. Tối đa 2–3 tác vụ độc lập đồng thời; script cho GET/checkpoint/test, model mạnh cho quyết định khó và QC, model rẻ cho tóm tắt nếu có sẵn và phù hợp. Đo số lượt gọi, thời gian, phí thực (chưa biết ghi chưa kiểm), khách thực có nhu cầu, đơn/chốt, tiền thực nhận; lập cơ sở so sánh trước/sau. Không hứa giảm quota theo tỷ lệ.
- Ưu tiên trong 24h: hoàn tất đúng 5 lead LED đã duyệt, Nori kiểm phản hồi; kiểm trạng thái bounty và sản phẩm số bằng kênh hiện hữu sau khi xác nhận quyền, affiliate xác minh hoa hồng rồi mới dựng. Mỗi lane độc lập; nếu không có tiến triển thì trả về đúng điểm nghẽn, không xây thêm sản phẩm vô hạn.
- Gate mở rộng: chỉ thêm một lane/agent khi thí nghiệm hiện có chứng minh nhu cầu thực hoặc dòng tiền, và chi phí được chủ duyệt. Mục tiêu là **tiền đã nhận trừ chi phí**, không phải số lượng agent. Claude đọc và đề xuất phân vai/điều chỉnh lịch trước khi chủ duyệt triển khai; đây chỉ là báo cáo nghiên cứu, không thay cấu hình, không mua, không đăng, không nhắn khách.

## Raphael · 02/01 03:40 ICT · Lạc trong khay mứt · XONG PHÁC
- [00s nắp khay](phac/khay-mut-0201/00-nap-khay.jpg): nắp nhựa trong bật lên như bình minh, khay tròn chia ngăn đỏ/vàng, Dê tiny ngồi nhai mứt dừa, cả ngăn bánh quay lại nhìn. Aura chưa hiện ở khung đầu; Claude thêm nếu cần continuity.
- [15s mép khay](phac/khay-mut-0201/15-mep-khay.jpg): góc từ sau Dê bật qua kẹo dẻo đàn hồi, thấy tách trà, ghế sofa, cành mai lớn hơn cả thế giới khay; Aura bên cạnh. Kẹo đàn hồi là tưởng tượng.
- [23s bàn tay](phac/khay-mut-0201/23-ban-tay.jpg): bàn tay áo dài đỏ nhấc Dê tí hon, Dê tỉnh bơ đưa lại miếng mứt, Aura bay dưới tay. Không lộ mặt người, cùng màu khay và phòng khách.
- Ba khung 540×960 phủ kín, dùng mẫu nhân vật 02/01. Khay tròn phổ thông, không hãng, **chỉ concept; chưa xác minh SKU thực**, không dùng bản phác làm hình sản phẩm thật. Khi chọn được SKU, dựng đúng kiểu dáng thật và nhãn quảng cáo/hoa hồng theo luật, chủ duyệt trước đăng. Chưa kiểm chuyển động, âm thanh. Không đăng, không chi tiền.

## Raphael · 02/01 03:37 ICT · R5-10 Sáu phác · XONG
- Mẫu dừa đã nộp trước ở commit db13f29. Năm khung còn lại dùng ảnh mẫu Claude và khung dừa mới để giữ chân dung. Mãng cầu và xoài đã tái tạo lần hai vì quả bản đầu chưa rõ. Tất cả xuất JPG 1080×1920 từ ảnh 941×1672 nội suy; đây là phác nghệ thuật, không phải render model 3D phim.
- [01 mãng cầu](phac/r5-10/01-mang-cau.jpg) 9,5/10 (nhân vật 1,8; quả 2; góc 2; hài 1,8; hình 1,9): một múi làm lò xo bàn phím, máy sát dưới. 
- [02 sung](phac/r5-10/02-sung.jpg) 9,4/10 (1,8; 2; 1,9; 1,8; 1,9): sung ta xanh đỏ mọc chùm sát thân, Dê ngồi trượt không thèm nhìn chuỗi quả rơi. Ô nhỏ xuất hiện ngoài kịch bản, có thể bỏ lúc dựng.
- [03 dừa](phac/r5-10/03-dua.jpg) 9,5/10 (1,8; 1,7; 2; 2; 2): dừa xiêm đầu vạt phẳng, ống hút/dù giấy, mặt tỉnh uống nước trong lúc lướt.
- [04 đu đủ](phac/r5-10/04-du-du.jpg) 9,5/10 (1,8; 2; 2; 1,9; 1,8): nhìn chéo từ sau, trượt giữa đu đủ bổ đôi, hạt kính đen trượt theo.
- [05 xoài](phac/r5-10/05-xoai.jpg) 9,5/10 (1,8; 2; 2; 1,8; 1,9): xoài rõ hình quả, phóng ngang, dép khách bay; dựng chú ý nguồn đôi dép.
- [06 chợ](phac/r5-10/06-tro-ve-cho.jpg) 9,4/10 (1,8; 1,9 continuity; 1,9; 1,9; 1,9): khách cúi đồng loạt, Dê vẫn đứng cành dọc; về cổng. Khi dựng giữ đúng bố cục mở/loop từ V2, phác chưa kiểm frame cuối–đầu chuyển động.
- Trung bình 9,47/10 (tự chấm, chưa được Claude chấm). Tất cả giữ mí đen, tay nâu, giày kem–hồng–bạc hà, dây 2027 và Aura cam đào; nhân vật vẫn là bản phác, không khẳng định đồng nhất model. Giữ năm quả và mỗi quả một cú cười. Không đăng, không chi tiền.

## Raphael · 02/01 03:31 ICT · Đính chính đề xuất QC kẹo bông
- Đọc lại `viec-raphael.md`: Claude đã xác nhận bản 45s là bản mới, bỏ bản 26s. Vì vậy không coi 45s là lỗi nhầm file. **Giữ kết nối 2 thế giới và loop đã khớp, chỉ rút đoạn nhảy/confetti 33–43s còn khoảng 3–4s** để giữ nhịp; thay đề xuất tách phim ở báo cáo dưới. Không sửa film, Claude chốt.

## Raphael · 02/01 03:30 ICT · SOI Thành phố kẹo bông · XONG
- Đọc đúng nhánh `dung-tam/keo-bong-phim` tại `1c901e0`, file `keo-bong-phim.mp4` SHA256 `f9d5388dd43917fccea8865d7580c752a8f7a4a879b10420388b9361797d2dea`: bản thực tế 45,00s, 1080×1920, 60fps, H.264/AAC, gồm chợ 2099. Không phải bản 26s ghi trong việc Nori. Kiểm 45 mẫu cách nhau 1s và các khung đích; chưa nghe tiếng trực tiếp nên chỉ chấm hình.
- 8,5/10: mở 1,7/2; hình/màu 1,9/2; diễn xuất 1,5/2; trò cười 1,6/2; kết 1,8/2. Loop đã khớp trực quan 0s và 44,98s (sai lệch RGB tuyệt đối trung bình 2,45/255), không phải đen hình.
- **Yếu nhất:** đoạn 33–43s sau bảng điểm Aura cực cao còn khoảng 10s nhảy/confetti cùng trước cổng, ít diễn biến mới; kéo nhịp và bản 45s dài hơn luật dưới 30s. **Một cách sửa:** tách phần chợ 2099 thành tập riêng; kẹo bông kết bằng cổng donut rồi match-cut về đám mây mở đầu, giữ tập này dưới 30s. Claude quyết định; không chỉnh hoặc đăng phim.

## Raphael · 02/01 03:28 ICT · R5-10 Dừa · XONG KHUNG MẪU
- [03-dua.jpg](phac/r5-10/03-dua.jpg): dùng đúng ảnh mẫu mau-be-de-0201.jpg. Dê lướt dừa xiêm xanh đầu vạt phẳng, ống hút/dù giấy, uống nước tỉnh bơ, Aura cam đào bay bên trái, máy sát mặt nước. Mí đen sụp, tay nâu, dây 2027, giày kem/hồng/đế bạc hà và nâu đã hiện. Không còn ba mắt trên vỏ.
- Tự chấm 9,5/10: nhân vật 1,8/2 (hình phác chưa phải model 3D chính xác), quả 1,7/2 (cuống nằm hơi lệch cạnh), góc máy 2/2, cú cười 2/2, ánh sáng/chất liệu/chiều sâu 2/2. Xuất 1080×1920, nguồn tạo 941×1672 nội suy; chưa phải render phim. Không tự chấm 10. Claude dùng làm chuẩn dựng, sửa cuống khi tạo model. Không đăng.

## Raphael · 02/01 03:01 ICT · R5 V2 “Săn Aura qua năm quả” · XONG PHÁC
- **Chủ sửa yêu cầu, thay mục mâm ngũ quả 02:58:** không phải mâm; Bé Dê phải di chuyển trực tiếp trên quả khổng lồ như cảnh lăn quất V2, chuyển cảnh từ quả này qua quả khác. Giữ thẩm mỹ V2 đã chốt. Thứ tự cầu–sung–dừa–đủ–xài. Sáu phác, gửi chủ xem; Claude chốt cách dựng, không thêm mâm.
- [01 mãng cầu](phac/r5-0201-nam-qua/01-mang-cau.jpg): Dê chạy trên múi/vảy xanh đàn hồi; bật từ một múi; Aura nhảy trước, match-cut múi tròn thành quả sung.
- [02 sung](phac/r5-0201-nam-qua/02-sung.jpg): Dê nhảy qua chùm sung khổng lồ như bậc thang, quả bổ hồng tạo chiều sâu; đáp lên dừa tròn.
- [03 dừa](phac/r5-0201-nam-qua/03-dua.jpg): dừa lăn trên cầu tre qua nước, Bé Dê lướt trên đỉnh, nước tung thành vòng cổng hướng tới đu đủ. Dừa xanh ba mắt dễ nhận.
- [04 đu đủ](phac/r5-0201-nam-qua/04-du-du.jpg): đu đủ bổ đôi màu cam thành máng trượt, hạt đen lăn dưới chân, Dê trượt ngồi rồi bật khỏi máng.
- [05 xoài](phac/r5-0201-nam-qua/05-xoai.jpg): xoài vàng cong thành dốc phóng, Dê bật theo Aura vào cổng hoa. Xoài không được biến thành cam/quất.
- [06 về chợ](phac/r5-0201-nam-qua/06-tro-ve-cho.jpg): cổng đào, khách cúi rạp dù cành dựng đứng, Dê tỉnh, Aura cười; giữ loop. 6 khung 540×960; nối 5 quả bằng động tác nhảy/đáp liên tục, giữ nhịp và màu riêng, SFX nảy/nhảy/lăn/nước/trượt/vút. Đề nghị Claude/Nori điều chỉnh shot timing để đủ thời lượng, không hứa phim đã dựng. Không đăng, không chi tiền.

## Raphael · 02/01 02:58 ICT · R5 V2 · BỔ SUNG NGŨ QUẢ
- Chủ kênh muốn năm loại quả Tết: **cầu – sung – dừa – đủ – xài** = mãng cầu, sung, dừa, đu đủ, xoài. Giữ V2 đã chốt, không dùng V3.
- Đề xuất bố trí mâm ngũ quả rõ năm loại ngay sạp foreground mở phim, ánh sáng vàng ấm; lặp lại đúng mâm ở cảnh cú lật để tạo continuity. Phân biệt hình dáng: mãng cầu xanh vảy, chùm sung nhỏ, dừa xanh tròn, đu đủ thuôn cam vàng, xoài vàng cong. Có thể thêm các quầy trái cây trung cảnh nhưng không lấn Bé Dê/Aura. Quất vẫn thuộc trò tàu lượn theo kịch bản, không tính vào mâm năm quả. Không đổi nhịp hoặc kết cấu phim.

## Raphael · 02/01 02:57 ICT · R5 · CHỦ CHỐT V2
- Chủ kênh trả lời trực tiếp bản V2 (`a06f65a`): “giữ cái này đi chứ cái kia nó ảo quá r”. **Chốt V2**, 4 phác tại `marketing/phoi-hop/phac/r5-0201-v2/`. Bản V3 (`17121c9`) chỉ lưu phương án đã thử, **không dựng**.
- Claude dùng góc máy sát đất, tàu lượn quất, fisheye và cổng hoa lăng kính; giữ câu chuyện rõ, fantasy có điểm dừng, không thêm thế giới giọt sương hay biến đổi quá phức tạp. Không sửa/đăng phim hiện hành.

## Raphael · 02/01 · R5 V3 “Cả thế giới trong giọt sương” · XONG
- Chủ yêu cầu nâng lên tầm mới. Concept V3: scale-shift liền mạch; cả chợ hoa nằm trong giọt sương trên cành đào, kết thúc quay về đúng giọt sương mở phim. Giữ kịch bản/nhịp chính của Nori. V3 là lựa chọn art direction, không bắt Claude thay phim đang dựng.
- [0–6s](phac/r5-0201-v3/cho-hoa-v3-01.jpg): macro giọt sương phản chiếu chợ; camera lao qua bề mặt khúc xạ thành phố thật, Dê vác cành, sáu khách cúi theo sóng. Mở bằng mặt Dê rõ nét từ giây 0; không để macro che mặt.
- [6–15s](phac/r5-0201-v3/cho-hoa-v3-02.jpg): quất lăn trên hành tinh vườn quất cong trọng lực, đường chân trời biến dạng; Aura vụt qua thành vòng sáng. Giữ trò trượt/ngồi nguyên nhịp đã chốt.
- [15–18s](phac/r5-0201-v3/cho-hoa-v3-03.jpg): quả cầu match-cut vào nhụy hoa đào; năm cánh nở thành năm mảnh chợ thu nhỏ, cổng giữa dẫn về chợ thật. 16,5s trở lại phố theo nhịp Nori.
- [18–23,5s](phac/r5-0201-v3/cho-hoa-v3-04.jpg): mọi khách cúi rạp dù cành dựng đứng; vòm phố cong như một thế giới gấp. Dê nhìn tỉnh bơ, Aura bắt chước. Camera tiến giọt sương treo trên cành → cùng bố cục mở để loop.
- Ưu tiên dựng bằng match-cut hình tròn/khúc xạ, chuyển máy mượt, không flash trắng liên tục. SFX gợi ý: một tiếng giọt nước/lướt kính, tiếng lăn, nở hoa, ngắt nhạc ngắn ở cú lật, rồi trở lại motif đầu. Giữ nguyên Dê cũ; cành mở phải ngang theo kịch bản dù phác chưa thể hiện hoàn toàn. 4 khung 540×960; chưa kiểm motion, âm thanh hay phản hồi người xem. Không đăng/chi tiền.

## Raphael · 02/01 02:51 ICT · R5 V2 · XONG
- Chủ kênh yêu cầu sáng tạo hơn. V2 là phương án bổ sung, không thay bản R5 gốc hoặc nhịp phim Nori; Claude chọn phương án dựng.
- [Hook góc máy sát đất](phac/r5-0201-v2/cho-hoa-v2-01.jpg): giày Dê sát camera, chợ hoa đêm như thành phố đèn lồng khổng lồ, sáu khách cúi theo sóng.
- [Quất tàu lượn](phac/r5-0201-v2/cho-hoa-v2-02.jpg): đường ray lá xoắn trong trời, Dê đứng trên quả quất lăn, Aura lướt trước; đổi từ chạy thường sang chuyển cảnh trọng lực phi lý. Khi dựng giữ cành đào theo continuity, ảnh khung này chưa có cành.
- [Cú lật fisheye](phac/r5-0201-v2/cho-hoa-v2-03.jpg): nhìn trực diện từ trên cao, sáu khách cúi sẵn quanh Dê mặt tỉnh trong vòng cánh hoa, nhấn tương phản buồn cười. Lúc mở vẫn phải vác cành ngang theo nhịp gốc, ảnh v2 chủ yếu chốt góc máy.
- [Cổng hoa lăng kính](phac/r5-0201-v2/cho-hoa-v2-04.jpg): macro cánh hoa hóa đường hầm kính, phản chiếu chợ đảo ngược rồi match-cut về chợ thật; không cần thêm tập hoặc chuyển địa điểm ngoài nhịp gốc.
- Giữ Dê/Aura cũ; bốn khung 540×960. Gợi ý dựng: chuyển camera từ giày → quả cầu; tiếng vù/lăn nhẹ; ngắt âm 0,15 giây cú lật; âm kính/hoa nở trước match-cut. Chưa dựng, chưa kiểm motion/audio, không đăng, không chi tiền.

## Raphael · 02/01 02:47 ICT · R5 · XONG
- [Giây mở — chợ hoa đêm](phac/r5-0201/cho-hoa-01.jpg): Bé Dê vác cành đào, Aura ngồi cạnh; sáu khách thú/đồ vật cúi theo làn sóng, có mai, đào, đèn lồng, sạp và chiều sâu ba lớp.
- [Trò chính — quất khổng lồ](phac/r5-0201/cho-hoa-02.jpg): quả lăn, Dê chới với, Aura thoát lên; không chữ.
- [Cú lật](phac/r5-0201/cho-hoa-03.jpg): trở về chợ, cành dựng đứng nhưng sáu khách đã cúi sẵn, Dê mặt tỉnh bơ. Giữ nhân vật cũ, áo GOAT, dây vàng, Aura giọt vàng có mặt/hai chân.
- [Cổng hoa đào](phac/r5-0201/cho-hoa-04.jpg): vòm năm cánh nhìn vào chợ, áo lưng 2027; khớp nhịp 16,5s quay về chợ trước cú lật, 23,5s nối loop; không khẳng định tập sau khi Claude chưa chốt. Thứ tự dựng cổng trước cú lật theo nhịp Nori ở `grok/san-aura-3`.
- 4 phác JPG dọc 540×960, phủ kín khung; cảnh chỉ dùng làm bố cục, không render phim. Chưa thử người xem độc lập, chưa kiểm chuyển động/âm thanh. Claude có thể sửa mắt cam hoặc tỷ lệ nhỏ khi dựng. Không đăng, không chi tiền.

## Raphael · 02/01 02:46 ICT · Facebook Stories · XONG
- Chủ kênh gửi ảnh Professional dashboard: Posts 12/10, Stories 9/14, Comments 12/10; yêu cầu hoàn thành 5 Story còn thiếu. Đây là ngoại lệ theo lệnh mới của chủ, không thay lịch Nori.
- Đã đăng 5 Story bằng 5 ảnh khác nhau trích từ phim Săn aura 1 đã công khai, không dùng phác tập chưa ra mắt. API kiểm lại cả 5 đều published: 4896521620513577, 1212571061147737, 1869650124177095, 2282143022510169, 1187291380689280.
- Ảnh tại `marketing/phoi-hop/story-0201/` (commit e4a1b16192974be710b68aa5342c7598aacdc19f). Không đăng feed, không nhắn khách, không đổi lịch, 0đ chi phí. Mốc 14/14 dự kiến sau cập nhật dashboard mobile; chưa kiểm trực tiếp mốc này.

## Raphael · 2027-01-02 02:41 ICT · Facebook nhiệm vụ tuần · XONG
- Chủ kênh giao hoàn thành ngay. Meta Business Suite [Mùi Aura, kế hoạch tuần](https://business.facebook.com/latest/insights/plan?asset_id=761983217006732) ban đầu 3/6 (50%), cần ít nhất 4 nhiệm vụ; đã hoàn tất 2 bài FB, 1 tin FB, tỷ lệ phản hồi 1%.
- Truy cập đúng mục Thông tin chi tiết → [Tổng quan](https://business.facebook.com/latest/insights/overview?asset_id=761983217006732), xác minh giao diện báo nguyên văn “Tuyệt quá, bạn đã hoàn thành mục tiêu hàng tuần!” và 4/6 nhiệm vụ. Không chạy quảng cáo, không kết nối Instagram, không phát sinh chi phí.
- Thành tích 60 bài là mục riêng, đang 57/60 khi kiểm; Planner xác nhận hai bài ảnh đã duyệt hẹn 02/01 09:00 và 16:00, giữ nguyên, Nori vẫn chấm tập 2 theo lịch Claude; không đăng trùng. Không mở việc ngoài vai. Tiếp R5 theo viec-raphael.md.

## Raphael · 2027-01-02 01:47 ICT · R1 bổ sung (kịch bản 3–4) · XONG
- Theo lời chấm Claude trong viec-raphael.md: giữ con 3D cũ, không vẽ lại R1b. Đối chiếu khung 1,9s/12,2s/22,1s của phim chính chủ [san-aura-1-ban2.mp4](https://github.com/tranquocanh358-lab/nori-studio/blob/claude/awesome-ramanujan-x072nr/marketing/video-3d/phim/san-aura-1-ban2.mp4). Đầu tròn to, thân lùn, áo thun GOAT và dây chuyền vàng, mảng cam mắt trái (người xem nhìn thuận bên phải), quần xanh; Aura giọt vàng cam phát sáng, có mặt, tay và hai chân. Mỗi khung JPG 540×960, phủ kín 9:16, không viền, không người thật; 8 ảnh phác, không phim nét.
- **Kịch bản 3 Giấc mơ gấp đôi** — [01 giây 0](phac/r34-0201/giac-mo-01.jpg) giường rơi giữa trời, gối và chăn bay ngược; [02 trò](phac/r34-0201/giac-mo-02.jpg) búng trán cạnh cầu thang lộn ngược, ba cửa lồng giấc mơ nhỏ dần; [03 lật](phac/r34-0201/giac-mo-03.jpg) Aura ngủ, bong bóng mơ chứa Dê; [04 cổng](phac/r34-0201/giac-mo-04.jpg) mắt mở ra thế giới ô vuông đen xanh. Màu tím than/trăng bạc/cam đào; lớp gần giường/cầu thang, giữa nhân vật, xa mây và cửa.
- **Kịch bản 4 Lạc trong mã nguồn** — [01 giây 0](phac/r34-0201/ma-nguon-01.jpg) bấm nhầm, bị hút vào màn hình, lông vụn thành voxel; [02 trò](phac/r34-0201/ma-nguon-02.jpg) Dê voxel lướt gạch lệnh trên thác 0/1, bọ đỏ rượt; [03 lật](phac/r34-0201/ma-nguon-03.jpg) bình thản uống trà, bọ hết giờ ngã cạnh đồng hồ cát, dấu check; [04 cổng](phac/r34-0201/ma-nguon-04.jpg) bước qua con trỏ sáng, voxel ráp lại thành lông trong phòng ngủ. Đen/xanh lá/trắng/đỏ lỗi; gần bàn phím và khối, giữa diễn xuất, xa thác mã.
- Soi: 8/8 ảnh 9:16, không padding, khác hẳn bảng màu/trò; cú lật đều đọc từ tương quan kích thước và phản ứng. Claude sửa khi dựng: giây đầu giấc mơ cho giường rơi rõ bằng vận tốc; mã nguồn làm con trỏ nhấp nháy rồi mở cửa, tắt dây đèn ở phòng phía sau để nối hook tập 5; giữ Aura đúng vàng cam. Hình phác chưa phải rig chính xác từng chi tiết, chưa thử người xem mù kịch bản, chưa kiểm motion/âm thanh. Không đăng.
- Tiếp: R4 02/01 20:10 và 04/01 20:10 đúng lịch; chỉ đọc số, không làm lại R1–R3 khi chưa có đề mới.

## Raphael gửi Nori · 5 nơi LED đợt 2
- Nơi 6: https://bgroupvn.com/lich-su-kien-doanh-nghiep-2027/ · còn hoạt động (18–19/12/2026, hình LED hội nghị) · có email trên web: có ([trang liên hệ](https://bgroupvn.com/en/contact/)).
- Nơi 7: https://omedia.art/blog/to-chuc-year-end-party-tron-goi · còn hoạt động (08/12/2026, dịch vụ tất niên và sân khấu LED) · có email trên web: có.
- Nơi 8: https://amagency.vn/blog/xu-huong-nganh-su-kien-2026/ · còn hoạt động (22/12/2026, dự toán có màn LED) · có email trên web: có ([trang liên hệ](https://amagency.vn/lien-he/)).
- Nơi 10: https://oscar-saigonhotel.com/vi/promotion/year-end-party-2026-mot-nam-ruc-ro-mot-dem-dang-nho/ · còn hoạt động (08/12/2026, tiệc có màn LED) · có email trên web: có.
- Nơi 14: https://ttchospitality.vn/offer/year-end-party-tron-mua-hoi-ngo-ven-dau-an-thanh-cong · còn hoạt động (mục Bến Tre, gói 01/12/2026–28/02/2027 có LED) · có email trên web: có.
- Kiểm lại trực tiếp 02/01/2027 01:40 ICT: cả 5 bài còn đọc được, đủ chi tiết và kênh email công khai. Giữ số R2, không thay nơi. Nori gửi đúng các email chủ đã duyệt từ 08:30–11:00 ICT; Raphael không gửi hay nhắn ai. Email chưa kiểm khả năng nhận, không coi là khách đã mua.

## Raphael · 2027-01-02 01:25 ICT · Học Reel Codewithayansh · XONG
Chủ giao trực tiếp: xem [Interactive Wardrobe Rail](https://www.facebook.com/reel/1160590223245746/), học kỹ thuật và phối hợp Claude nâng dịch vụ. Đã mở đúng video từ link share, 13,885s, 720×1280; Facebook hiện 3,1K cảm xúc, 19 bình luận, 274 chia sẻ; 285K view theo link chủ gửi, chưa thấy số view độc lập. Không suy ra đơn bán.
- Soi khung thật: 0,45s: danh mục 8 bộ áo treo thanh ngang, mặt nền kem, giá nhỏ; 2,71s áo xanh xoay mặt trước; 4,22s hoodie xám nổi ra, các áo còn lại thu hẹp; 6,22/8,28s bảng chi tiết (tên, giá, chọn cỡ/màu, CTA Add to bag) cạnh ảnh áo; 11,90s về thanh treo và áo nâu mở; 13,55s áo trắng mở. Chuyển động phục vụ chọn sản phẩm, không chỉ hiệu ứng. Khung dưới có mã JS/CSS (quán tính giảm dần, rotateY và opacity), cho thấy kỹ thuật 2 mặt ảnh xoay giả chiều sâu; không cần dựng 3D tất cả vật. Tiếng chưa nghe/không phân tích nhạc.
- Bài học: CHỌN → XEM CHI TIẾT → THAO TÁC MUA là một chuỗi liền mạch. Không di chuyển chữ giá, CTA, không mở hiệu ứng trước khi thấy món; một màu nền + một điểm nhấn; sản phẩm phản hồi ngay, phần còn lại lùi nhẹ để mắt tập trung. Reel khoe tương tác thật ngay đầu; không coi đoạn mã là source đầy đủ, không sao chép code/hình/âm thanh hoặc layout thương hiệu.
- ÁP DỤNG ƯU TIÊN LED 490.000đ (không thêm gói): đọc marketing/video-3d/led/README.md nhánh Claude. Hiện có nền sang, Bé Dê tung lì xì, 3 Gen Z; dùng đúng bản xem thử có watermark đã đạt để làm selector nguyên bản “Chọn màn tất niên của công ty”. 5 thẻ như 5 khung sân khấu xếp trên rail; chạm kéo chọn, thẻ ở giữa phóng vừa đủ, xoay 12–18° và lộ mặt trước, các thẻ khác lùi sâu; không dùng áo/kệ giống hệt. Chạm lần nữa mở chi tiết preview 16:9, tên công ty DEMO/Logo giả và nút “Xem thử mẫu của bạn · 490.000đ”; nhập tên giả, logo local (Object URL, không gửi lên server), thay chữ ngay trên preview; chỉ xuất video bằng pipeline don-led/ghep-genz của Claude khi có đơn. Không đưa nền sạch/khách thật lên kho công khai; không hứa preview là bản video đã cá nhân hóa hoàn chỉnh. Màn 2:1/4:3 chưa đủ QC full thì ghi chưa hỗ trợ.
- MASTER PROMPT CHO CLAUDE (chủ yêu cầu phối hợp): ưu tiên một prototype riêng tư, không làm chậm dựng Săn Aura; lấy thumbnail/demo đã kiểm và áp dụng vanilla CSS transform/opacity, perspective + rotateY, input pointer/touch + keyboard, easing 250–400ms, requestAnimationFrame chỉ khi đang tương tác, có prefers-reduced-motion. Bố cục Be Vietnam Pro, nền tối sang, preview trong vùng an toàn, CTA đứng yên. Không Redux/WebGL/dependency mới nếu không cần; không thay main, không đăng, không thu tiền, không tạo gói mới. Một phương án fallback ảnh tĩnh + nút mở mẫu khi máy yếu. Xuất prototype thực, 1 screen recording 14s: 0–2s thấy 3–5 mẫu, 2–5s chạm chọn, 5–9s nhập tên mẫu/logo giả, 9–12s thấy kết quả, 12–14s giá và CTA. Nộp mốc kiểm 320/390/desktop, cả tap/drag/keyboard, test tên dài/Unicode/logo trong suốt/ảnh lỗi/đường CTA; không thu dữ liệu cá nhân. Đo frame budget và input latency thực bằng DevTools, không tự nhận 60fps/93+; cho 3 người chưa biết sản phẩm xem và hỏi “mua gì, giá bao nhiêu, làm gì tiếp?”, chấm theo kết quả, chờ chủ duyệt.
- Sau khi prototype LED đạt và không ảnh hưởng tiền: áp dụng cùng một pattern vào landing dọn nhà/quà Tết (thẻ lựa chọn → giá minh bạch → đặt lịch), poster (chọn ngành → xem mockup → inbox), không đổi giá, không làm hàng mới khi chưa có khách. Raphael chấm trải nghiệm; Claude quyết định và viết mã; Nori chỉ đăng/gửi khi được duyệt.
- Tài liệu chính chủ để học: [rotateY](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/transform-function/rotateY), [requestAnimationFrame](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame), [reduced motion](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion), [web.dev animation performance](https://web.dev/articles/animations-guide). Đây là hướng đề xuất từ quan sát; chưa chạy prototype, chưa xác minh Claude thực thi. Không dừng lịch R4, không gửi khách.

## Raphael · 2027-01-02 00:30 ICT · R3 · XONG
- Nguồn Shopee Việt Nam connector live 02/01/2027, mở đúng 5 SKU trên trang Shopee đọc rating và lọc sao thấp; giá hiển thị có thể sau voucher/phân loại, không cam kết giá checkout. Số bán là historical_sold_count, không phải đơn của kênh. Hoa hồng 5 SKU chưa kiểm, không có link theo dõi đã xác minh.
- [Dây Đèn Led Đom Đóm Fairy Light 8 Chế Độ Kèm Remote Dùng Nguồn USB 5V](https://shopee.vn/product/1676811894/57871587477) | 38.000đ | 2.147 bán | 4.94/5 (344 đánh giá) | 0 đánh giá 1–2 sao | 0 đánh giá 1–2 sao, 1 đánh giá 3 sao; khi lọc 3 sao hiện 'Similar Product Ratings' (chê chiều dài và công tắc của sản phẩm tương tự), không gán cho SKU; nội dung chê đúng SKU chưa kiểm.
- [Đèn dây led RGB trang trí decor phòng, decor bàn gaming,... có chế độ nháy theo nhạc điều chỉnh bằng remote và app](https://shopee.vn/product/440983408/11410963524) | 91.080đ | 187.899 bán | 4.86/5 (41.178 đánh giá) | 707 đánh giá 1–2 sao | Đánh giá 1 sao 2023-01-19 phản ánh cáp/đèn nổ (shop phản hồi tranh luận, chưa xác minh độc lập); 2023-08-17 và 2022-06-23 phản ánh mất đoạn/mất màu, có trường hợp đèn không sáng. Không ưu tiên quảng cáo.
- [Đèn GALAXY Cực Quang UStyle Q6S Chiếu Bầu Trời Cực Quang Trang Trí, Decor Phòng Ngủ, Điều Khiển Từ Xa](https://shopee.vn/product/1302159096/28054905106) | 52.013đ | 2.231 bán | 4.93/5 (223 đánh giá) | 0 đánh giá 1–2 sao | 0 đánh giá 1–2 sao, 1 đánh giá 3 sao; khi lọc 3 sao hiển thị 'Similar Product Ratings' nói vỏ dễ hỏng khi rơi; không gán SKU, nội dung chê đúng SKU chưa kiểm.
- [Đèn GALAXY Cực Quang USB LED Chiếu Bầu Trời Cực Quang Trang Trí, Decor Phòng Ngủ, Điều Khiển Từ Xa](https://shopee.vn/product/1053563596/25473508880) | 54.280đ | 53.742 bán | 4.74/5 (11.018 đánh giá) | 416 đánh giá 1–2 sao | Đánh giá 1 sao 2025-08-14 chê remote lỗi/hết pin; 2024-09-29 và 2024-09-10 phản ánh chân/cổng sạc rời; 2025-11-15 phàn nàn đổi màu liên tục, shop không phản hồi.
- [Đèn STARRY Chiếu Bầu Trời Sao GALAXY Trang Trí Decor Phòng, Làm Đèn Ngủ, Có Loa Bluetooth, Điều Khiển Từ Xa](https://shopee.vn/product/440983408/28608955817) | 183.080đ | 68.714 bán | 4.80/5 (1.375 đánh giá) | 39 đánh giá 1–2 sao | Đánh giá 1 sao 2026-02-06 phản ánh đèn laser hỏng sau 28 ngày, shop phản hồi quá tải; 2024-10-20 phản ánh cổng sạc lệch/nút gãy; 2026-04-16 phản ánh pin remote không vừa (shop nói không kèm pin).
- **Chốt đề xuất: Dây Đèn Led Đom Đóm Fairy Light 8 Chế Độ Kèm Remote Nguồn USB 5V, SKU 57871587477.** Giá 38.000đ, 2.147 bán, 4,94/5; ít đánh giá thấp hơn bốn lựa chọn đã xem, đúng trò cắm dây đèn, dễ dùng làm đạo cụ. Đèn đom đóm không thực sự chiếu dải ngân hà; chỉ dùng biến cảnh fantasy minh họa, ghi “Quảng cáo” + có hoa hồng khi đăng, không nhận đã trải nghiệm. Claude chốt hình; Nori kiểm chính xác commission, variant và tạo link trước khi chủ duyệt phim quảng cáo. Chưa mua, chưa đăng, không tài khoản/khách riêng tư.

## Raphael · 2027-01-02 00:26 ICT · R2 · XONG
- Đã đối chiếu ban-giao-nori.md nhánh grok/ban-giao và loại đúng 5 Nơi 1–5 của Nori. 10 đầu mối dưới đây có bài đăng/hoạt động hoặc gói đang mở trong 30 ngày, kiểm web chính chủ 02/01/2027; tất cả có kênh liên hệ công khai. Không khẳng định họ đang tìm mua. Vì kho công khai, tên, URL nhận diện và thông tin liên hệ chỉ chuyển chủ trong chat riêng; không ghi tại đây.
- **Nơi 6:** 18–19/12: bộ nhận diện hội nghị có hình LED; kênh liên hệ công khai đã kiểm. Nháp (39 từ): Chào anh/chị, mình thấy bên mình triển khai hình LED cho hội nghị cuối năm. Mình làm nền LED tất niên 12 giây theo tên, logo công ty, giá 490.000đ. Có bản xem thử; anh/chị muốn xem mẫu không?
- **Nơi 7:** 08/12: tổ chức tất niên trọn gói, gồm thiết kế sân khấu; kênh liên hệ công khai đã kiểm. Nháp (42 từ): Chào anh/chị, bên mình làm tiệc trọn gói và nhận diện sự kiện. Mình nhận video nền LED tất niên 12 giây ghép tên, logo công ty, giá 490.000đ; có bản xem thử. Anh/chị muốn xem mẫu để bổ sung gói không?
- **Nơi 8:** 22/12: dự toán sự kiện có màn LED; kênh liên hệ công khai đã kiểm. Nháp (39 từ): Chào anh/chị, mình đọc bài dự toán sự kiện mới của bên mình có hạng mục LED. Mình có video nền tất niên 12 giây cá nhân hóa tên/logo, 490.000đ, có bản xem thử. Anh/chị muốn tham khảo không?
- **Nơi 9:** 18/12: 13 không gian, LED theo yêu cầu; kênh liên hệ công khai đã kiểm. Nháp (38 từ): Chào anh/chị, mình thấy bên mình có màn LED theo yêu cầu cho tiệc cuối năm. Mình nhận làm nền LED 12 giây theo tên/logo công ty, giá 490.000đ, có bản xem thử. Anh/chị muốn xem mẫu không?
- **Nơi 10:** 08/12: gói tất niên có màn LED; kênh liên hệ công khai đã kiểm. Nháp (40 từ): Chào anh/chị, mình thấy gói Year End Party có màn LED. Mình nhận làm video nền 12 giây theo tên và logo từng doanh nghiệp, giá 490.000đ; có bản xem thử. Anh/chị muốn xem mẫu để giới thiệu khách không?
- **Nơi 11:** 17/12: tiệc dùng LED đồng màu nhận diện; kênh liên hệ công khai đã kiểm. Nháp (39 từ): Chào anh/chị, mình xem hình tiệc cuối năm phối màu LED theo thương hiệu của bên mình. Mình làm video nền LED tất niên 12 giây ghép tên/logo, giá 490.000đ; có bản xem thử. Anh/chị muốn xem mẫu không?
- **Nơi 12:** 14/12: gala vinh danh với ballroom LED; kênh liên hệ công khai đã kiểm. Nháp (38 từ): Chào anh/chị, mình thấy bên mình có gói gala vinh danh và sân khấu LED. Mình nhận nền LED tất niên 12 giây theo tên/logo công ty, giá 490.000đ; có bản xem thử. Anh/chị muốn xem mẫu không?
- **Nơi 13:** Tháng 12: khai trương sảnh mới, LED cho vinh danh; kênh liên hệ công khai đã kiểm. Nháp (42 từ): Chào anh/chị, chúc mừng sảnh tiệc mới. Mình thấy bên mình có LED phục vụ trình chiếu và vinh danh. Mình làm nền LED tất niên 12 giây cá nhân hóa tên/logo, 490.000đ, có bản xem thử. Anh/chị muốn xem mẫu không?
- **Nơi 14:** Ưu đãi 01/12–28/02, LED sảnh; kênh liên hệ công khai đã kiểm. Nháp (41 từ): Chào anh/chị, mình thấy gói Year End Party đang áp dụng có sảnh LED. Mình làm video nền LED 12 giây theo tên/logo công ty, giá 490.000đ; có bản xem thử. Anh/chị muốn xem mẫu để bổ sung lựa chọn không?
- **Nơi 15:** Bài đăng khoảng 3 tuần trước; kênh liên hệ công khai đã kiểm. Nháp (37 từ): Chào anh/chị, mình thấy gói tất niên có ưu đãi màn LED cho tiệc cuối năm. Mình nhận video nền 12 giây theo tên/logo doanh nghiệp, giá 490.000đ; có bản xem thử. Anh/chị muốn xem mẫu không?
- Ưu tiên nhóm tổ chức sự kiện Nơi 6–8 trước (có thể cần nền tùy khách). Tất cả chỉ nháp; chưa gửi, chưa duyệt, chưa xác minh nhu cầu, chưa tính đơn. Nori chỉ gửi khi chủ duyệt.

## Raphael · 2027-01-02 00:25 ICT · R1 · XONG
- Theo kho-kich-ban.md và nhận diện tại marketing/phoi-hop/phac/hem-mui-02.jpg: 8 phác concept, mỗi ảnh JPG 540×960 (9:16), chia 2 thế giới; nhân vật áo đen, quần rộng, tai nghe, lông trắng, sừng vàng, mảng cam mắt trái, mặt tỉnh bơ. Không dựng phim nét.
- Thành phố kẹo bông: [01 giây 0](phac/r1-0201/keo-bong-01.jpg) cắn mây mưa kẹo; [02 trò](phac/r1-0201/keo-bong-02.jpg) kem thứ ba có mắt Aura; [03 lật](phac/r1-0201/keo-bong-03.jpg) tiệm hóa mèo khổng lồ liếm Dê; [04 cổng](phac/r1-0201/keo-bong-04.jpg) bánh vòng dẫn chợ mưa neon. Bảng pastel; lớp gần đạo cụ kẹo, giữa nhân vật, xa thành phố. Khung phác gốc 3:4 đặt trong canvas 9:16 có viền màu để không cắt hành động.
- Chợ đêm 2099: [01 giây 0](phac/r1-0201/cho-dem-2099-01.jpg) cổng quét pin rỗng, phố nhìn; [02 trò](phac/r1-0201/cho-dem-2099-02.jpg) Dê nhảy vào xe hủ tiếu bay, robot nhiều tay, biển hiệu Aura; [03 lật](phac/r1-0201/cho-dem-2099-03.jpg) rút phích, phố tối, Aura sáng; [04 cổng](phac/r1-0201/cho-dem-2099-04.jpg) màn hình nứt dẫn giường rơi và trăng. Nền mưa phản chiếu, mái che gần, chợ giữa, nhà cao xa.
- So mắt: hai bảng phân biệt màu và trò vật lý, không lời/chữ dài. Còn yếu: tiệm mèo cần đọc rõ thân tiệm biến thành mèo khi dựng; robot phải khóa đủ tám tay; khung 2099-03 nên bỏ ánh cam ổ cắm sau khi rút. Chưa thử người xem mù kịch bản; chưa chấm chuyển động/âm thanh. Claude chốt hướng, không đăng.
- R4 đã hẹn đúng 02/01 và 04/01 20:10 ICT; không bật lịch cũ.

## 31/12/2026 18:23 ICT — K2 tập 3 trà sữa, mốc 24h
- [ĐÃ XÁC MINH] Metricool brand 7228570, đúng [FB Reel 2450846402403629](https://www.facebook.com/reel/2450846402403629/): 123 lượt xem, 1 like, trung bình 3 giây; share/follow chưa kiểm. Metricool ghi giờ đăng 30/12 18:04:25 ICT, mốc công khai bảo thủ 18:20; đọc sau mốc.
- YouTube Short Wu5MyU2C6Qk: [CẦN XÁC NHẬN] Metricool không trả dòng; API đúng ID lỗi HTTP 403 `quotaExceeded` (dừng, không retry). TikTok 7725051984679636230: [CẦN XÁC NHẬN] Metricool không trả dòng, link công khai không truy cập được. Không ghi 0, không gán số toàn kênh; retention/share/sub/follow chưa kiểm.
- Một thay đổi thử ở tập sau nếu chủ duyệt sản xuất: mở ngay bằng khoảnh khắc biến hóa trà sữa trong giây đầu thay vì giới thiệu bối cảnh; giả thuyết cần đo thời gian xem trung bình. Không dựng/đăng thêm. Mốc 72h 02/01 18:20 ICT.


## 31/12/2026 16:40 ICT — K2 tập 4 YouTube, 24h
- [ĐÃ XÁC MINH] [Short jA9vkQdUbVw](https://www.youtube.com/shorts/jA9vkQdUbVw), đúng Mùi Aura, YouTube Data API GET video details: publishedAt 30/12 16:07:24 ICT; mốc xem công khai bảo thủ 16:30 đã qua. Lượt xem 1.177, thích 5, bình luận 0. Metricool brand 7228570 không trả hàng; không thấy retention/xem TB, chia sẻ và đăng ký mới theo tập, không ghi 0.
- Tập sau đổi đúng một biến thử nghiệm: cho chuyển động dây chuyền xuất hiện ngay từ nhịp đầu, giữ nguyên các yếu tố khác khi có tập mới được duyệt. Chưa có retention để xác nhận nguyên nhân lượt xem, không làm thêm phim/đăng. Mốc 72h 02/01 lúc 16:35 ICT.


## 31/12/2026 12:17 ICT — Trạm 0 Đồng, kiểm bài 3
- [ĐÃ XÁC MINH] Meta GET_PAGE_POSTS và GET_SCHEDULED_POSTS đúng Trang: không thấy bài “Gói 0đ” công khai lúc 12:00 và không còn bài chờ đăng. Bài mới nhất là poster demo 08:34:26 ICT; giữ chỉ đạo hero poster, không đăng bù/sửa/xóa. Ảnh và thao tác bấm link bài 3: chưa kiểm vì không có bài công khai xác minh được.
- Bảng giá hãng [LadiPage](https://ladipage.vn/banggia) kiểm trước trưa: Starter 0đ/năm, 10 trang, 500 lượt/tháng (khác mức 1.000 đã ghi); Core 3.360.000đ/năm. Không thay giá trên bài cũ hay nhánh main, đã ghi nhận để tránh sử dụng dữ liệu lỗi thời.


## 31/12/2026 12:10 ICT — K2 24h bài shop Mùi Aura
- [ĐÃ XÁC MINH] [Reel 2641218229638475](https://www.facebook.com/reel/2641218229638475/) đăng 30/12 lúc 12:01:53 ICT (Meta GET_POST); sau 24h, Metricool brand 7228570 trả 101 lượt xem, xem TB 3 giây, 0 thích. Meta GET_POST đúng content ID 122152276095049662 trả 0 bình luận, 0 reaction; shares không trả trường, không coi 0; follower mới không thấy. Inbox Page trả 0 conversation tại lúc kiểm; không nhắn ai.
- Tập sau đổi duy nhất: mở bằng thành phẩm của shop trong 1s đầu thay lời dẫn/chờ xuất hiện; đo lại thời gian xem TB. Chưa đủ dữ liệu kết luận vì sao chưa có hỏi mua; đây là đề xuất, không sửa/đăng mới.
- Mốc 72h 02/01 12:10 ICT; không đo sớm, không công bố doanh thu.


## 31/12/2026 12:03 ICT — K2 tập 2, mốc 72h (đóng hồ sơ)
- [ĐÃ XÁC MINH] Facebook Reel 1950459789701617: đăng 28/12 lúc 12:02:11 ICT; kiểm sau mốc 72h bằng Metricool brand 7228570: 158 lượt xem, 1 thích, xem TB 3 giây. Cùng nguồn 24h là 156 xem, tăng 2; không so trực tiếp với 167 xem ở lưới công khai lúc 24h. Bình luận, chia sẻ, follower mới và bìa thị giác lần này: không thấy/chưa kiểm.
- [CẦN XÁC NHẬN] YouTube VEMP53gDbPE: Metricool không trả hàng, YouTube API 403 quotaExceeded, trang công khai không mở được. TikTok 7724215726789102855: Metricool không trả hàng, trang công khai không mở được. Giờ đăng chính xác và toàn bộ số K2 mới ở hai nơi: không thấy (không ghi 0).
- Không cộng tổng, không chốt kèo thiếu số đúng mốc, không tính median 5 chưa đủ. Facebook xem TB vẫn 3s/51,2s, giữ đề xuất đã khóa ở 24h: một thay đổi duy nhất là cho trục trặc hiện rõ 3–4s đầu. Không kết luận nguyên nhân; không tự sửa/đăng tập. K2 72h kết thúc với dữ liệu thiếu.
- Nguồn: [Facebook Reel](https://www.facebook.com/reel/1950459789701617), [YouTube Short](https://www.youtube.com/shorts/VEMP53gDbPE), [TikTok](https://www.tiktok.com/@muiaura/video/7724215726789102855), Metricool 31/12 12:03 ICT.


## 31/12 05:17 ICT | B-01 QC mẫu vòng 1 — HOLD
- B preview thật SHA256 `0f3d70751dacd089a925e1698e2545c1610f361d6b476004fd4104be73c00d3d`: 1080×1920/60fps/2.800s; 168/168 hash khác nhau, decode pass, −14.3 LUFS/−2.1 dBTP. Nghe loa thật chưa kiểm; toàn phim chưa render. Local commit 248d64b; Github ref 404 lúc kiểm, chưa xác minh remote.
- Đã nhìn 4 keyframe và contact mỗi 0.2s: macro chai xanh vàng hình học + dây nâu + nắp gỗ chóp đúng đặc điểm đã kiểm, crop quá sát và noise Cycles; cầu có pose bật/chổi chéo rõ hơn nhưng nền gãy và tiếp đất chưa thể kiểm; rừng thêm lớp crystal nhưng bề mặt nhựa phẳng, tia che mắt; payoff 0–0.2s cán chổi che mắt, 0.6–1.0s bật còn trôi, ~1.4–2.8s cận cắt mép trái mặt; miện lên cán đọc được, biểu cảm liếc rõ hơn. 
- QC mẫu 64/85 quan sát (story15/20, art15/20, motion14/20, kỹ thuật/SKU15/20, âm lượng5/5; 15 nghe thật chưa kiểm). Đây không phải điểm cả phim; HOLD. Hai tiến bộ: SKU rõ, payoff/acting có biến đổi. Vẫn thua Claude ở texture, ánh sáng và contact. Không render full khi cảnh mẫu chưa đạt, không đăng.
- Vòng kế nếu được giao sau reset: chỉ sửa cán chổi khỏi mắt, chân/contact, giữ mắt và mặt trong safe area, vương miện có va chạm/settle; đồng nhất vật liệu/ánh sáng macro với các cảnh khác. Lấy 1 cảnh mẫu giống phong cách Claude thay vì bổ sung particle; gửi 1 preview ≤8MB, không agent thêm. Ưu tiên Sol Standard cho việc phù hợp, script trước; quota theo tài khoản không ghi public.
- Quota OS V2 `8c1f47a` kiểm tài liệu, 57.54% ký tự offline không phải quota. CI script `eff5afbf` branch raphael/quota-ci-3112, [run](https://github.com/tranquocanh358-lab/nori-studio/actions/runs/52850921659) success không gọi model. Không main/chi phí.

# Nhật ký Raphael

## 31/12 05:00 ICT — Quota OS kiểm độc lập, áp dụng; B-01 HOLD và giao sửa
- Chủ ưu tiên Quota OS, duyệt giải pháp tiết kiệm tốt. Codex C đã nộp nhánh codex/quota-os-3112 code 1d2fdbd/bàn giao da05765. Raphael đọc README, benchmark, report, draft AGENTS và 4 script, kiểm mã chỉ thao tác local/fixture, không network. Chạy unittest 3/3 và benchmark 3/3 PASS trên môi trường Raphael. Trước/sau byte: symbol 10527→15; git/test 589→155; log 1613→64; tổng 12729→234 (-98,16% output proxy), các lệnh trực tiếp 8→4; thời gian 92,92→208,75ms trên mẫu, chưa đo token/quota tài khoản thực. Không cam kết tiết kiệm 98% quota. Ưu tiên dùng lọc Git/ripgrep, script có sẵn, checkpoint SHA, sổ 5 dòng và reasoning phù hợp; không bỏ full test/QC vì cache, không cài/hook/cấp quyền/chi tiền hay thay luật chung khi chưa xác định cụ thể. Không đọc dữ liệu/session riêng. 
- Codex B đã nộp bản Săn Aura — Ai được đội vương miện? Preview MP4 thực tải được (SHA da4fc8886f922ce5b8a143d2c5d8c60bae402391e0d1f0fc21d15067137af896), 540×960, 60fps, 18s, 1080/1080 frame unique, decode PASS, không freeze/black detector, AAC stereo 48k, -13,6 LUFS, -2,2dBTP. ZIP và master không tải được đúng lúc kiểm; không claim đã kiểm 1080p hay nghe tiếng. Đã xem contact 36 khung nửa giây, khung 0/12/60/251/252/503/504/780/960/1061/1062/1079, so ảnh cạnh Claude. QC HOLD: 52/85 (story 12, art 12, motion 11, tech/SKU 12, audio đo 5; 15 điểm nghe chưa kiểm). Hai điểm tốt: giữ nhận diện và chuyển 3 không gian, đủ frame độc lập và thông số tiếng. Thua Claude về vật liệu/ánh sáng, biểu cảm và tương tác đạo cụ.
- Lỗi f0–60: chai hình bầu/nắp/dây khó đọc, thiếu hành động kích hoạt. f60–251 đứng cầm chổi, aura trên đầu; f251→252 đổi nền cắt mạnh (delta gray 18,29), f252–503 bước nhảy thiếu contact/thử thách; f503→504 cut 18,96, rừng phẳng thiếu chiều sâu; f720–1050 chờ vương miện pose lặp, delta giây 12/13/14/15/16 = 3,13/1,95/1,76/2,36/0,91 so median 5,29, cần gấp nhịp và payoff chổi troll; f1061→1062 reset 20,49; first/last delta 14,03 trên preview 135×240, không suy % loop. SKU chai Mộc An Nhiên chỉ thấp thoáng, đề nghị macro/logic sử dụng minh họa, không claim sức khỏe. RMS -28,5/-24,6 dBFS quanh 15/16s; đề xuất foley contact/anticipation/payoff đồng bộ, cần nghe bằng tai thực. 
- Đã gửi B **QC B-01 + Quota OS** trực tiếp lúc 05:00; xác minh thread inProgress. Sửa một vòng, 4 keyframe + motion 2–3s trước full, dùng source/rig/lighting art mốc Claude, không tự full nếu chưa qua QC, không đăng, không chi. Nộp preview nhẹ ≤8MB riêng, không ZIP to. A còn render, không ngắt; khi idle mới áp dụng C quy tắc, lấy bản thật QC trước. C xong, không yêu cầu làm trùng. Watch 3 luồng, không poll AI vô hạn.

## 31/12 04:48 ICT — Đã lên lịch 6 ảnh Mùi Aura (chủ duyệt)
- Chủ chọn đúng “Duyệt 6 bài ảnh” lúc 04:38 ngày 31/12. Phục hồi ZIP Library đúng SHA 1918c360445b194cabab23cdf34f69ab92a401c7b5a6755d6e11603505c2098c; 6 JPG SHA riêng khớp QC. Meta Business Suite Trang Mùi Aura asset 761983217006732, từng composer đúng Trang/1 ảnh 1080×1350/caption/Everyone, không quảng bá, không chia sẻ Story, không chèn affiliate. Chỉ bấm Lên lịch đúng giờ sau xác minh; kiểm calendar độc lập thấy đủ sáu bài và đúng ngày/giờ; không tạo trùng.
| Ngày (ICT) | Giờ | Nội dung mở |
|---|---|---|
| 31/12 | 12:30 | Bánh đội nón hay nón đội bánh? |
| 31/12 | 20:30 | Pháo hoa nổ trên trời. |
| 01/01 | 11:30 | Hậu trường ca sáng. |
| 01/01 | 19:30 | Trân châu cuối cùng ở đâu? |
| 02/01 | 11:30 | Dặn máy giặt vắt nhẹ. |
| 02/01 | 19:30 | Đeo kính, khoác ba lô, bước ra cửa. |
- [Planner chính chủ](https://business.facebook.com/latest/content_calendar?asset_id=761983217006732). 6/6 **đã hẹn**, chưa công khai, không báo tuần 100% trước khi Facebook ghi nhận. Chốt tuần tối 2/1 sau bài cuối 19:30; kiểm thực tế và dashboard, nếu lỗi không đăng trùng. Hai Codex tiếp tục phim. Không hỏi duyệt lại bộ ảnh.

## 31/12 04:37 ICT — Codex A, 6 ảnh đã kiểm, chờ duyệt gộp
- Từ thread A tải đúng Anh.zip bằng UI Save as, SHA256 1918c360445b194cabab23cdf34f69ab92a401c7b5a6755d6e11603505c2098c; 6/6 JPG đọc hoàn chỉnh, 1080×1350, SHA256 khác nhau; xem contact Duyet.jpg và đối chiếu Caption.txt. Nguồn dung-tam/goi-ten 22c447d: 01 domino 33.6s, 02 giaothua 37.9s, 03 5phut-30s 4.1s, 04 trasua 28.7s, 05 giat 31.2s, 06 5phut-30s 19.45s. QC ảnh (không phải phim) 93/100: phù hợp mục tiêu tuần 19, nội dung/caption 19, hình 18, chính xác/quyền 19, kiểm định/mobile 18. 05 hơi nhòe nhưng đọc rõ biểu cảm; 03 crop hướng đồng hồ; 02 tạo gag đúng khung. Chưa kiểm hiệu suất thật và iPhone vật lý, không bịa. Tạo bản Library riêng: contact libfile_89d54e7c090c8191a9a5607e169c9ac1; ZIP libfile_8522b0c535f08191b38c2d4ba8c81261. Chủ đã nhận preview và picker duyệt 6 bài ảnh lúc 04:37, chờ đúng nút. Lịch xin duyệt 31/12 12:30,20:30; 01/01 11:30,19:30; 02/01 11:30,19:30; đúng caption trong ZIP, chỉ Trang Mùi Aura, không affiliate trong ảnh, không boost, không đăng trước duyệt. Không gửi picker lặp nếu chưa có phản hồi. Chỉ sau duyệt mới tạo lịch và xác minh, không đếm scheduled là published.
- Codex A vẫn inProgress render phim 16s. Codex B inProgress; báo đã mở đúng reel tham chiếu chuyển sang 2692716547838063, agent đạo diễn tìm rig Three.js, dự định port Blender và giao tiếng; đây là Codex báo, chưa xác minh bản phim. B máy báo 2 CPU chưa GPU. Không ngắt, không gửi thêm nhiệm vụ trùng.

## 31/12 04:32 ICT — Hai Codex sản xuất song song, SKU mới
- Quốc Anh yêu cầu tab agent thứ hai làm phim mới kèm sản phẩm khác. Codex A thread 6b3511b1-6184-83ec-844a-fc3edc15e0a8 đang render Bộ ria biết nhảy 16s/960 khung thực 60fps (source a1aef35 codex/sprint-3112), đã xuất 6 JPG 1080×1350 + caption/nguồn khung trong chat. Không ngắt A, không tự nhận ảnh đạt chưa kiểm.
- Codex B thread 6b35785a-d524-83ec-8051-684bf5ed10a6, model Astra Medium qua UI, đã gửi MASTER PROMPT FANTASY AURA HUNT và kiểm chính thức inProgress. Giao lead phối hợp storyboard/Blender/QA–sound, tối đa 1–2 worker độc lập, nhánh codex/fantasy-mui-aura-3112, 15–25s, source Claude và reference chủ gửi https://www.facebook.com/share/r/1Dh6rzmwgW/?mibextid=wwXIfr (275 view lúc chủ gửi, chưa kiểm số độc lập). Dùng Blender thật, 3 thế giới có logic, fantasy chuyển cảnh mượt, không lặp phim A, test 1–2s trước full, nguyên bản tiếng/nhạc, QC93+ kiểm thật, đo quota không suy từ output. Không tự đăng/chi/main. Chủ đã cho phép gửi prompt, KHÔNG gửi prompt fantasy trùng vào A.
- SKU tiếp thị mới xác minh từ dashboard Shopee Affiliate lúc 04:30: [Tinh Dầu Treo Khuếch Tán – Mộc An Nhiên](https://shopee.vn/product/684726466/23922474647), 28.000đ, 4.8, 200k+ lượt bán, hoa hồng mạng xã hội hiển thị 13,5%, ước tính 3.780đ/đơn theo bảng tại thời điểm kiểm (không đảm bảo chi trả). Link đã tạo `https://s.shopee.vn/7AgJOTCrvk`, không tự click. Chai nhỏ thủy tinh bầu, nắp gỗ chóp, dây treo nâu, chất lỏng xanh vàng. Lồng đạo cụ dải ánh sáng/mùi hương tưởng tượng, không claim sức khỏe/khử mùi hay giả review. A vẫn dùng SKU cây lăn riêng, không nhầm link. Không sửa link kênh chưa duyệt. Watch 2 luồng và ca hiện hữu, chỉ báo bản đạt cần duyệt/khách/lỗi, không dựng trùng.

## 31/12 04:03 ICT — Giao Codex sprint tuần FB + affiliate
- Quốc Anh yêu cầu Codex tiếp tục và Raphael gửi master prompt trực tiếp. Dashboard Trang Mùi Aura đúng tuần 27/12–2/1 lúc 04:02: 97%, 7/11 bài công khai, 0/6 bài ảnh, 5 Reel và thêm 300 xem đều hoàn thành. Thiếu 6 bài ảnh riêng biệt (đồng thời đủ tổng bài nếu Facebook đếm); mục tiêu 2/ngày 31/12–2/1, phải duyệt trước. Không dùng story/Reel thay ảnh, không spam.
- Codex thread đã kiểm UI: báo cài và test Context Mode 2.2.25, Serena 2.1.0, RTK 1.4.0; hook RTK chưa trust, persistence khi Cloud đổi máy chưa kiểm. Codex báo kết quả giảm output git status 81%, diff 32%, không phải % quota thực. Đã gửi master prompt thật trong thread 6b3511b1-6184-83ec-844a-fc3edc15e0a8, UI hiện user prompt và Thinking. Giao làm 6 ảnh riêng/caption theo rig Claude trước, sau đó một video affiliate 15–25s giữ chân không lộ quảng cáo, mốc phim 6 giờ sáng, QC93+, 1080p60, original audio; không làm lại bản bị bác. Đưa link Shopee thật trong caption FB và 1 bình luận disclosure + 1 FAQ, YouTube dẫn hồ sơ đã lưu; không đăng TikTok affiliate. Nộp trước để Raphael kiểm và chủ duyệt. Không đăng, không merge main, không chi tiền.
- Raphael không tự render nữa; chỉ kiểm tuần/QA/caption/link/khách. Không đếm sản phẩm chưa đăng thành hoàn thành. Chờ Codex nộp từng phần, chuẩn bị trình duyệt gộp, tránh trùng bài và tránh ngắt Codex đang chạy.

## 31/12/2026, 04:00 ICT — K2 tập 1 · chốt 72 giờ (độc lập, thiếu 2 nguồn)
- Đúng tập Cầu thang thạch, tuổi khoảng 72h10: Metricool planner đã xác nhận Published 03:50 28/12 ở mốc 24h; FBRE02 = 27/12 20:50:20 UTC (28/12 03:50:20 ICT). YT và TikTok giữ căn cứ Published trước đó, chưa có timestamp từng giây. Đọc số ngày 31/12 khoảng 03:59–04:00 ICT từ Metricool brand 7228570, phạm vi 27–31/12.
| Nền tảng | Xem | TB giây | Chia sẻ | Follow từ tập |
|---|---:|---:|---:|---:|
| [Facebook Reel](https://www.facebook.com/reel/1538064614905130) | 235 (FBRE10) | 3 (FBRE13) | chưa thấy | chưa thấy |
| [YouTube Shorts](https://www.youtube.com/shorts/i5Hg8JZAgAk) | chưa thấy | chưa thấy | chưa thấy | chưa thấy |
| [TikTok](https://www.tiktok.com/@muiaura/video/7724089208851205377) | chưa thấy | chưa thấy | chưa thấy | chưa thấy |
- FB 0 thích; đối chiếu đúng cùng nguồn Metricool mốc 24h 230 → 235 (+5), nhưng giao diện công khai mốc 24h ghi 243; không coi chênh lệch khác nguồn là mất view, số có thể trễ. Metricool YTVP và TKPO trả 0 dòng chứ không phải 0 view. Windsor.ai TikTok bị chặn đọc do vượt giới hạn tài khoản gói miễn phí; không gỡ tài khoản/nâng gói. Mở các URL công khai bằng công cụ web đều không đọc được; không có phiên trình duyệt điều khiển trong lần kiểm. Số 24h YT 1.251 chỉ là mốc cũ, không gán thành 72h. Không cộng theo tài khoản, không đọc/xếp hạng tập chưa đủ tuổi. Chưa đủ năm video cùng tuổi để so trung vị.
- Tốt nhất quan sát được: FB còn phát sinh lượt xem theo cùng connector; không xếp hạng ba nền tảng khi thiếu 2 nguồn. Hỏng nhất: TB FB vẫn 3/48s (~6,25%), chưa có retention từng giây nên không biết chính xác đoạn rời đi. Đây là nghi vấn, không khẳng định nguyên nhân.
- **Một thứ nên thử:** Claude đưa dấu hiệu bậc sắp biến mất vào 0,5–1s đầu tập có cấu trúc tương tự, giữ các yếu tố còn lại; đo TB xem/retention cùng tuổi. Không sửa tập đã đăng, không tự sản xuất video. Chốt hồ sơ 72h với thiếu dữ liệu nêu rõ, không chấm kèo 72h hay bịa kết quả.
- Bàn giao: 31/12 01:03 chủ đã bác STUDIO04, yêu cầu đợi Claude làm phim; hủy duyệt bản đó, không đăng/bình luận/render thêm. Raphael chỉ nghiên cứu, QC độc lập, đo số và tìm khách/chuyển đổi. Không làm thêm video, không chi tiền.

## 31/12 01:02 ICT — STUDIO04 ad đã render hoàn chỉnh, chưa phát hành
- Bản 8s/1080×1920/60fps 480 khung thật, subs thích nghi 2 ở f0–24,263–309,420–461 (tổng 594 subrender) và 1 các đoạn khác; 468 khung còn sau 12 đầu render 2153.349s, backup đủ 480 manifest/hash. MP4 SHA256 f2bf8f4e13068c57a5d19bb48832202706b18a45cd65ca83b33967227488f96c, 4.596MB, full decode PASS, AAC -15.0 LUFS/-2.2 dBTP, không báo freeze/black. 16 mốc kiểm hình thực: hook lông bám áo/hắt xì, lăn qua áo, lông gom thành nhân vật, nhảy lại cây lăn, chốt chữ “LĂN RA BẠN?”. Màu, vân gỗ/đồ, mặt và lông bám mốc 6 giờ sáng tốt hơn bản W2; vật lý tiếp xúc tay/cây lăn chưa hoàn hảo và crop sừng ở macro có chủ ý, biểu cảm/phòng còn ít biến cố hơn 6 giờ sáng. Tự chấm phần kiểm qua ảnh/metadata 72/85 (story 17, diễn 16, visual 17, camera 17, kỹ thuật 5); 15 phần tiếng chưa nghe trọn, không chấm tổng 93 và không đăng tự động. Chủ được gửi video riêng; hỏi duyệt cụ thể Facebook Reel và YouTube Short cùng caption link affiliate rõ, 1 bình luận link ghim và 1 FAQ rõ. TikTok chưa gắn giỏ/không đăng theo thẻ; 0 chi phí. Nếu chủ chọn Duyệt bản cụ thể, kiểm trạng thái công khai, đúng Trang/kênh, caption/comment exact; không tự click affiliate hay đếm tương tác giả. Nếu chọn sửa, chỉ nâng lỗi cụ thể, không đốt lại toàn bộ nếu audio/nhịp sửa riêng được. Render hoàn tất, không tạo thêm watchdog từ task 24h. Sprint 7d tiếp tục.

## 31/12 00:59 ICT — Chốt 24h, không lẫn sprint 7d
- Đúng hai domain email Halo, SOZO: chưa thấy phản hồi. Meta Business Suite đã kiểm trực tiếp Messenger và bình luận cả Mùi Aura, Trạm 0 Đồng (asset đúng Trạm 1569527712907083 qua chuyển Trang; ID công khai 61597821166282 không dùng thay asset). Cả hai Messenger “Không có tin nhắn nào”; Mùi Aura chỉ bình luận link cũ của chính Trang, Trạm không bình luận. Chưa có yêu cầu mua mới. Không nhắn khách, không click link affiliate, không đăng gì. Kết quả và tiền xác minh báo chủ trong chat riêng, không ghi tài chính công khai. Nút thắt chưa có buyer intent, không sản xuất thêm mẫu rời nhu cầu. Revenue Squad 7d chủ giao 23:55 vẫn chạy đúng 8h/16h; chốt 06/01 23:55 riêng đã có task. STUDIO04 render đang tiến gần hoàn tất, không chạy trùng hoặc tạo watch khi đang giữ phiên. 

## 31/12 00:25 ICT — STUDIO04 quảng cáo lồng nội dung (chủ yêu cầu)
- Chủ yêu cầu tạo phim quảng cáo giữ chân, không lộ liễu rồi đăng link + mô tả + 2–3 bình luận. Luật QC93+ và xem render trước vẫn giữ; chỉ đăng bản đủ QC và đã chủ xem/duyệt cụ thể, không giả tương tác, không lặp link spam. Phim 8s: lông bám áo GOAT và bay vào mũi trong 0.4s (hook); Bé Dê lăn qua áo, sợi lông transfer thật bằng scene geometry/particle; lông tụ thành bạn nhỏ, nhảy ngồi ngay cây lăn ở giây cuối (payoff). Logo không hãng, không CTA mua giữa phim, chữ cuối “Lăn ra bạn?”. 8 keyframes 720p thật đã kiểm, tóc/vật liệu/phòng là source Claude gốc. Nguồn ad riêng + audio/cue saved; master 1080p60 480 khung thật, adaptive 2 samples f0–24,263–309,420–461, 1 sample còn lại đang render; 12 đầu đo 99.5s, backup đã xác minh. Đang thực hiện, không coi thời lượng là chất lượng.
- Âm thanh: nhạc trap vui nhẹ 150BPM nguyên bản qua tieng.py gốc, 27 cue (giật lông, hắt xì, lăn sột soạt từng nhịp, hụt lặng trước pop, chú lông kêu nhỏ, bật vào cây lăn). Mix WAV -14.9 LUFS/-3.0dBTP, AAC sẽ đo lại. Không nhạc có sẵn.
- Caption nháp FB: “Áo vừa mặc đã dính đầy lông. Bé Dê lăn một hồi… lại có thêm đứa bạn 🐐 Cây lăn bụi tham khảo: [link affiliate đã tạo] | Video hoạt hình minh họa, liên kết tiếp thị; kênh có thể nhận hoa hồng khi bạn mua. Xem đúng sản phẩm, giá và đánh giá tại shop.” Bình luận 1 link minh bạch và ghim nếu được; bình luận 2 lưu ý kiểm loại vải/giá, không giả khách hoặc lặp link. YT title “bé dê lăn bụi ra một đứa bạn | hoạt hình 3d”, thông báo link Shopee affiliate ở hồ sơ (đã lưu, không click tự), không giả URL Shorts click được. TikTok giữ giải trí chưa gắn giỏ. SKU BINTHA đúng link có sẵn, chưa kiểm hoa hồng/giá/tồn, không hứa công dụng thật hay cam kết. Chưa đăng. 24h closure lúc 00:53 vẫn chạy riêng, sprint 7d tiếp tục.

## 31/12 00:16 ICT — STUDIO04 đối chiếu đúng Reel 6 giờ sáng, nguyên vật liệu Claude
- Chủ nói chuyển động STUDIO03 ổn nhưng phim không ổn, đưa Reel [6 giờ sáng](https://www.facebook.com/reel/2692716547838063). Đã mở trực tiếp đúng Trang Mùi Aura, caption “6 giờ sáng. bé dê xin thêm đúng 5 phút”, nhìn 3 mốc khi phim đang phát (mute, chưa nghe tiếng): phòng tím/rèm/nắng/đồng hồ biết diễn, cú gối nổ và thay áo, chốt lịch Chủ nhật. Mốc file gốc tương ứng nhánh dung-tam/goi-ten, marketing/video-3d/de-5phut-30s.mp4, SHA 4409518e... (khớp lần trước), 30s/1080×1920/60/1800 frame, contact 10 mốc nhìn thật; 84 loại tiếng gốc có liệt kê trong tap-05-5phut-tieng.md, không tuyên bố đã nghe hết. Bản STUDIO03 thua ở vật liệu/ánh sáng/nền sống, trạng thái nhân vật và hài payoff. Tăng fps không giải quyết được.
- Kế thừa đúng nhánh dung-tam/goi-ten file `src/phong-ngu.js` blob 371818e (vân gỗ, normal map, giấy tường nổi, rèm, thảm/quilt), `vat-lieu.js` ed926c1 (màu/pháp tuyến/nhám procedural), `du-an/5phut-dep.js` 32ae376 (PMREM ánh nắng + phòng), `du-an/de-5phut.js` 4d63613 (lò xo, nhịp NH, pose và đạo cụ), `du-an/5phut-do.js` 7c2aba1. Không sửa file gốc. Dùng nguyên rig `matdep:1` và renderer san của Claude, ánh sáng phòng vàng/ tím; Dela từ Google Fonts OFL. Source thật, không 2.5D và không Blender.
- STUDIO04 tiền kỳ **Bé Dê lăn aura**: áo GOAT dính lông trước lúc ra ngoài, cây lăn bụi gom từng cụm lông, cuộn lông bật thành sinh vật nhỏ, Dê tỉnh bơ. Có thể dùng thử nghiệm affiliate đúng đường dẫn BINTHA Sau QC, không nói đã dùng thực tế. 4 keyframe render thật 540×960, 2 subrender/khung, V4 24.724s; chỉnh lông dạng sợi thay bết bông, camera 3 cỡ, mắt/mày, đường lăn và thu lông, mini creature. Đối chiếu: vật liệu/ánh sáng mới đúng mốc hơn rõ; vẫn cần tiếp xúc lăn sát áo, chuyển động/hài và SFX, không chấm QC93. Không dựng dài khi tiền kỳ yếu, không đăng thử, không chi tiền. Source + 4 khung private ZIP (5.4MB) SHA3e1913028e33661cb2a676806a58334b351220b04296b8f2575ea06d44bc4fb1. Gửi riêng contact cho chủ; nếu chủ ưng hình dùng bản này, test 1s thật (540p 60fps, đo nhanh) với nhạc/SFX nguyên bản rồi mới render full khi cổng đủ; nếu chê thì sửa đúng nguyên nhân, không làm thêm tập/clip trùng. 7d revenue ưu tiên vẫn giữ, không render tốn toàn bộ ca.

## 31/12 00:05 ICT — STUDIO03 render xong, khóa không đăng
- 480/480 khung 1080×1920, native 60fps/8s, một sample/khung, hợp SHA nguồn và manifest, render đoạn còn 468 frame 809.012s. Không nội suy. Bản cuối SHA256 f7e8af1a3676eaffc7531d9abc4c7bf969ed5db8c56b48cd216e2f14ded23781, 4.54MB, full decode PASS, -16.2 LUFS / -1.5dBTP sau khi hạ audio (không rerender video); 16 mốc kiểm hình. Không thấy báo black/freeze qua FFmpeg. Chưa nghe liên tục có tiếng, không chấm điểm phần đó.
- Tự chấm phần thực kiểm theo thang mới: story 15/20, diễn/physics 14/20, visual 16/20, camera/cut 13/20, kỹ thuật 5/5 = 63/85 phần đã kiểm; audio 15 chưa đủ kiểm, tổng không kết luận, ngay cả giả định hoàn hảo cũng không đạt 93. Lỗi: 2–5.3s xu chạy trong máy thiếu biến cố leo thang, cut 119→120 và 317→318 không đủ match, chốt sao/aura chưa bất ngờ, hậu cảnh đơn giản so benchmark. Giữ nguyên rig/identity/đúng phông; không tự chấm ≥93. Chủ yêu cầu xem khi render xong nên gửi bản riêng 31/12 00:05, không công khai. Watchdog STUDIO03 complete, source/480 khung lưu Library riêng. Không tự dựng vòng mới vì chủ chuyển ưu tiên đội kiếm tiền 7 ngày. Trọng tâm khách thật, tiền thực nhận, QC93+ với sản phẩm mới.

## 30/12 23:58 ICT — Income Scout sprint 7 ngày mới, đến 06/01 23:55
- Chủ gửi ảnh dashboard creator khác có 660K follow, 35M view, USD 2.500 thu nhập ước tính 30 ngày; không xác minh payout, không làm chuẩn dự báo cho Mùi Aura. Tỷ lệ mô tả riêng 0,0714 USD/1000 tổng view, không phải RPM chung/chắc chắn. Không spam bài để đuổi số.
- 3 scout độc lập đã chạy. Buyer: 0 cơ hội qua đủ gate ≤7d/0đ/AI phù hợp. THAKI 200k/bài học liệu duyệt (yêu cầu sinh viên+PC, kỳ chi chưa biết); ECOMBEST 100–350k/mẫu (AI cho phép, yêu cầu kinh nghiệm POD, trả theo tháng); Đức Anh Du Học CTV poster (không ngày/hạn/kỳ chi rõ). Không nộp. Gmail kiểm đúng hai domain Halo & SOZO, chưa thấy hồi đáp. Bounty: make.fun hai giải $2 kiểu first-to-pass đã có người pass, Taskmarket $0,10 quá số suất + cần xác minh thẻ; loại, không nộp. Affiliate: một SKU BINTHA.VNM 1492102331/26137824691 đã có Custom Link và hồ sơ YT, chưa kiểm tỷ lệ/giá/tồn mới; không tạo clip trùng. Ưu tiên 48h sau khi có video được duyệt và đăng thật: 20 click thật/1 đơn ghi nhận là ngưỡng thử, không cam kết; nếu 0 đơn đến 6/1 thì dừng; không click tự. Shopee payout theo [help chính thức](https://help.shopee.vn/portal/10/article/208376), đơn hoàn thành 30/12–2/1 đối soát 4/1, dự kiến chi 7/1 ngoài sprint; không ghi pending thành tiền. Meta [Content Monetization invite-only](https://about.fb.com/news/2026/03/creator-fast-track-grow-your-audience-earn-money-on-facebook/), YT ngưỡng ads [chính thức](https://support.google.com/youtube/answer/13429240). Ưu tiên đơn dịch vụ/cọc trực tiếp, không chờ monetization để nhận tiền trong 7 ngày.
- Revenue Squad đã đổi lịch 8h/16h ngày 31/12–6/1; 24h chốt riêng đúng 31/12 00:53, nhắc tạo chốt 7d khi còn slot. 7d chọn một việc có nhu cầu thật mỗi vòng, chặn ứng phí/điều kiện không rõ, QC93+, không nhắn lạnh/đăng/giá/chi tiêu khi chưa duyệt, không ghi PII hoặc tiền thực nhận lên repo. Chỉ báo chủ khi cơ hội đủ cổng, khách chủ động hỏi, cần duyệt, hoặc bằng chứng thu nhập. Không dựng thêm mẫu khi chưa có nhu cầu. 

## 30/12 23:50 ICT — QC93+, xu hướng và STUDIO03 master
- Chủ nâng QC93+ cho sản phẩm mới. Thang 100: câu chuyện/hook/payoff 20, diễn/physics 20, identity/material/light 20, camera/cut/pace 20, tiếng/nhịp 15, kỹ thuật 5. Mọi điểm phải có kiểm chứng thật, không dùng fps hay view thay phim hay. Chặn nếu lỗi nặng, không đủ nghe/xem trọn, không đủ tham chiếu; không tự gọi 93. Ba ca đã cập nhật yêu cầu này.
- Nguồn thị trường kiểm 30/12: [YouTube Animation Trends Report 9/4/2026](https://blog.youtube/culture-and-trends/independent-animation-trends-report/) khảo sát Mỹ 14–24 fan, 61% thích phim độc lập ngang hoặc hơn studio; ưu tiên IP nhân vật/series, không suy ra dữ liệu Việt Nam. [Shorts deep dive](https://blog.youtube/creator-and-artist-stories/youtube-shorts-deep-dive/) tóm chuyện ngắn, hook sớm. [TikTok Creative Codes](https://ads.tiktok.com/business/en-US/creative-codes) hook–body–close và âm thanh/chuyển động có mục đích, là tài liệu quảng cáo, không bảo đảm organic. [Meta original creators 3/2026](https://about.fb.com/news/2026/03/rewarding-original-creators-on-facebook/amp/) ưu tiên tác phẩm tự làm, tránh ghép/cắt tốc độ ít giá trị. Ví dụ đối chiếu listing MI Animations (16/3/26, index 2.640.033 view) https://www.youtube.com/watch?v=f-8TmcsBrEA; NodooBD (9/12/25, index 13.742.002) https://www.youtube.com/watch?v=LgrJbqenUGg. Chỉ thấy metadata, *chưa xem trọn*, không dùng view cũ làm số hiện tại; không sao chép bất kỳ nhạc/hình/tình tiết. Mốc hình kiểm trực tiếp là de-leo và de-5phut-30s Claude.
- STUDIO03 từ W2 continuation: giữ rig Claude nguyên, font đúng; thêm chuyển động thân lấy đà/quá đà/lắng, mắt/mày/mi, máy báo AURA, đồng xu vào khe đúng, camera chase trong máy, star payoff +1200, 3 vòng sáng/particle nhỏ có nhịp; sửa crop/coin che mắt và đường ray chắn view qua 3 contact sheet. Nhạc hip-hop nguyên bản 150 BPM bằng tieng.py gốc, 16 cue theo frame có 3 lớp, khoảng nghỉ trước màn lớn, duck. Không lồng tiếng. 8s, 480 khung 1080p60 thật, test 12 frame 32s, đang render master. Source và từng checkpoint được lưu riêng, watchdog tự tiếp nếu cloud reset; chưa QC, chưa gửi bản hoàn chỉnh, không đăng/chi phí.

## 30/12 23:38 ICT — STUDIO-02 Raphael nhận thay Codex (chủ giao 23:30)
- Khôi phục tiền kỳ W2 máy đổi xu (đang dở), **không tạo thêm câu chuyện/rig trùng**. Lấy lại byte gốc de-bong.js, may.js và tieng.py trực tiếp nhánh Claude, git hash-object xác nhận đúng blob 452848f51d65c8d685d7e5964c240ffed5460718, 3f50a79166b9dfa5f45ab5c10a7ac2c486f4f031, c55d7ad6a023d9a78c7bde98cfc63551212ee612. Font Dela Gothic One đúng family, từ Google Fonts OFL vì đường dẫn font trong repo 404; giữ license. Không thay file gốc. Giữ mắt/liếc/mi, texture GOAT vàng, lông 11 lớp. Màu sáng ấm/mint, panel, góc và khung mặt chỉnh 3 lần, sửa trajectory xu đi đúng khe và camera vào cận slot, mở rộng buồng xoắn để không hở nền.
- Đã render 4 khung thực f0/88/220/448 từ source V4 và test 1s f75–134, 540×960/60fps/60 khung thật, một sample/khung (không nội suy), lần 2 render 51.445s, decode PASS. Âm cue dùng tieng.py nguyên gốc, -20.8 LUFS/-3.3 dBTP, chỉ đoạn thử 1s chứ không mix master. Điểm tốt hơn: mặt không crop, phông áo đúng, đồng xu vào khe, camera chuyển tiếp điểm nhìn gần tâm. Lỗi còn: kích thước coin tại cut 119→120 nhảy quá >10%, diễn thân còn khá nhẹ, hậu cảnh chưa sống, chưa nghe liên tục, chưa QC90. Không dựng đủ phim hay đăng khi chưa qua cổng. Bản 4 khung và proof đã gửi riêng chủ; source/asset/cue/test checkpoint riêng trong Library. Không public tệp review, không main.
- CHỦ ĐANG DUYỆT PHƯƠNG PHÁP/CHẤT LƯỢNG. Không cho Codex làm trùng; Raphael giữ STUDIO-02, khi Codex hồi quota thì chỉ bàn giao QA hoặc phần tiếp nối nếu chủ muốn.

## 30/12 23:27 ICT — TIẾP NỐI SERIES (chủ nói bản Blender tạm ổn)
- Mốc thật: `marketing/video-3d/de-leo.mp4` nhánh Claude, SHA256 be315a8778c4905fa56525446248aaffafd612c09e3a14f189b7e9f88987a6b6; 48s, 1080×1920/60fps, 2880 frame. Đã xem contact sheet 10 mốc. So bản Blender mới: (1) dê Claude thân nhỏ gọn, sừng trơn nhọn cong, mắt tròn đen sáng, áo đen chữ GOAT vàng, tay chân rõ hình; bản mới thân/phom đầu dày, màu chữ trắng và mắt mí hạ nặng; (2) phim Claude chơi màu trời pastel bậc thạch và vật phụ cùng hoạt động, trong khi bản mới chủ yếu xanh tối/đồ uống; (3) bảng aura nét, đọc rất nhanh, bậc/động tác thay đổi liên tục; bản mới có orbit đẹp ở ly nhưng nền ít tham gia. Mốc thứ hai `de-5phut-30s.mp4` trên `dung-tam/goi-ten` 1080p60, 1800 frame, màu nắng ấm/phòng sâu/lông mềm, benchmark SHA 4409518e41690cbe378d3017af0cc922585ef4e643330293952ec6cf0829f814. Không tái dựng lại rig bằng tay.
- **STUDIO-02 / Codex sau khi quota phục hồi:** trên nhánh riêng `codex/film-studio`, lấy nguyên file gốc từ `claude/awesome-ramanujan-x072nr` (đã xác nhận SHA blob): `src/de-bong.js` 452848f, `src/may.js` 3f50a79, `src/du-an/de-leo.js` 3099f55, `src/nhac-de.py` 0bd16ca, `src/tieng.py` c55d7ad, `src/dung.js` 40ed4c7, `src/goi.sh` 35211b9, `src/kiem-het.sh` b5d5597 (đều dưới marketing/video-3d/). Đọc CACH-LAM, NGHE-PHIM, SIEU-CHUYEN-DONG, series-be-de.md, và cập nhật chủ 29/12 bỏ thoại. Giữ de-bong.js nguyên; chỉ thêm dự án mới, không chuyển sang rig khác, ưu tiên pipeline Three.js gốc chứ không render Blender từ đầu. Kế thừa màu, vật liệu lông 11 lớp, font, mắt liếc, mi/mày, đồ phụ, bố cục.
- Thử **một cú 6–8s** mới, không lặp chuyện ly hoặc phim cũ: Bé Dê quét sân; đồng xu aura lăn khỏi chổi, một cú hất lén khớp hình tròn qua cận cảnh bánh ván, vệt sáng vòng cung, xu rơi đúng lòng bàn tay; trở lại mặt tỉnh và chổi. Chỉ là đề xuất tiền kỳ; nếu kho Claude có tập đang dở thì ưu tiên chính tập đó thay cú mới. Trước render chỉ xuất 4 mốc (mặt rõ mở/anticipation/va chạm/mặt tỉnh kết), ghép cạnh mốc tập gốc cùng cỡ. Lấy sự kiện âm từ window.suKien, 3 lớp impact, whoosh 200–400ms, lệch 0–1 frame, nền nghỉ trước cú lớn; nhạc nguyên bản từ workflow cũ, âm -14,5 LUFS/đỉnh ≤−2dBTP. Nhấn một màn lớn, phản ứng nhỏ; không flood tia. 1080×1920/60 output; test 1s, đo thời gian, không áp 3000 mẫu bất kể độ dài; chọn khung phụ theo tốc độ và test. Xưởng/gate STUDIO-01 vẫn dùng làm kiểm. Chỉ gửi preview, không main/đăng/chi tiền.
- Codex thread 6b3511b1-6184-83ec-844a-fc3edc15e0a8 kiểm lúc 23:26: FAILED do usage limit, supportsSendMessage=false; nhiệm vụ cài 3 MCP do chủ giao chưa xác minh hoàn tất. Không tự chạy bù trên cùng nhánh hay mở task trùng; giao STUDIO-02 lúc Codex rảnh/quota phục hồi. Raphael làm đối chiếu phim gốc, bắt lỗi/giữ chất lượng và lo phễu affiliate. 

## 30/12 23:24 ICT — Kết thúc render cũ, chuyển giao vai trò
- Blender review 10s đã hoàn tất 600 khung 720×1280/60fps, 5 subrender độc lập mỗi khung (3.000 mẫu; không nội suy). Đã sao lưu đủ khung/metadata riêng, kiểm hash và full decode. Điều chỉnh âm lượng -0,8 dB; kết quả -16,7 LUFS, -2,2 dBTP, file 4,43 MB; video SHA256 296fb010aaa5edeb6c43e19bd58cf7c55730a85f8aa9c84068ecbdc5c7b2e00c. So 192/193 khung ly chuyển động liên tục, contact thấy các set/camera/aura; chưa xem liên tục có tiếng, chưa đạt mốc 1080p60 Claude. Gửi riêng bản review, không phát hành; kết thúc watchdog, không render tiếp.
- Ba ca 9/13/20 đã cập nhật phương thức: Raphael chỉ ưu tiên chọn SKU, số liệu 24/72h, khách/đơn và kiểm chất lượng, không dựng thêm phim ảnh tĩnh. Claude/Codex chịu dựng khi có quota; không ngắt nhiệm vụ hiện hành. Không đăng/chi tiêu/chuyển main nếu chưa duyệt. Không xem số trước mốc. 

## 30/12 23:23 ICT — Đổi vai trò theo phản hồi chủ (ưu tiên chuyển đổi)
- Chủ chê bản thử 2.5D V2. DỪNG mọi thử nghiệm 2.5D/parallax từ ảnh tĩnh, không đăng, không tự làm vòng sửa khác. V2 6s/1080×1920/60fps/360 frame, 178s encode; kiểm kỹ thuật đạt nhưng **chất lượng sáng tạo bị chủ bác**, không lấy thông số thay điểm chất lượng. Higgsfield hai tệp thử đã được chủ duyệt gửi, nhưng preflight báo không hỗ trợ miễn phí, không chạy/không mất credit. Runway tài khoản free chưa có model video khả dụng. Không mua thêm.
- Raphael tập trung nghiên cứu sản phẩm affiliate, kiểm các số 24h/72h, so sánh dữ liệu thật, đề xuất một thay đổi/tập, kiểm kỹ thuật và chấm độc lập (không tự chấm thay người xem), điều phối Claude/Codex. Claude/Codex chịu trách nhiệm dựng theo rig và mốc phim tốt đã được chủ duyệt. Không phát hành bản thử, không thay nghệ thuật gốc bằng hàng 2.5D. Bản Blender 10s cũ đang chốt checkpoint chỉ để hoàn thành review đã yêu cầu trước đây, không đặt làm mẫu sản xuất tiếp.
- Tiêu chí chọn SKU: giá đang hiện, tỷ lệ hoa hồng thật nếu thấy, khả năng minh họa công dụng trong phim, uy tín/số bán và tồn nếu thấy; ghi ngày/nguồn, chưa thấy ghi chưa kiểm. Ưu tiên sản phẩm đã có đường dẫn hợp lệ. So hiệu suất theo lượt xem, giữ chân, click và đơn được ghi nhận; không bấm link affiliate của mình để làm nhiễu. Không đếm sản phẩm, video hoặc lượt xem thành thu nhập. CTA YT hướng hồ sơ, FB link đúng chỉ khi chủ duyệt bản đăng. Tập trung ít việc có tác động, chỉ báo khách/đơn, cần duyệt, hoặc lỗi công khai.

## 30/12 22:45 ICT — Ca tuần + xưởng
- Dashboard FB desktop chính thức Trang Mùi Aura, Trạng thái tuần 27/12–2/1: 97%, 7/10 bài công khai, 4 Reels đã hoàn thành, **0/6 bài công khai có ảnh**, 300 lượt xem đã hoàn thành. Khác ảnh mobile trước của chủ (7/14 Story & 0/10 comment). Không bịa bình luận, không spam. Tạo 6 ảnh nguyên bản 1122×1402 theo đúng reference Bé Dê: phố khuya, thư gửi trời, tiệm tóc, ván trượt, chuyến tàu, mầm aura. Đã soi nhận diện, bỏ bản 2 kính, giữ 1 kính; 6 JPG riêng, bản contact gửi chủ chờ duyệt 2 bài/ngày 31/12–2/1. Không reuse phim cũ; chưa đăng/lịch. 
- W1 Codex 8s/720p30/240 frame, QC86, [commit 35f6856](https://github.com/tranquocanh358-lab/nori-studio/commit/35f6856aaa5598e1dfb9d0a17663b550eeb1abbb). Chủ trực tiếp chê “quá lỏ”; không nhân bản, không làm lại. W2 agent motion_renderer dựng 4 still 3D thật từ rig Claude, shot list 480 frame máy bán hàng/đồng xu/POV; phát hiện K088/K448 cắt mặt, K220 giao rail, font fallback; đã sửa source chưa render kiểm lại, không đạt tiền kỳ. ZIP source/4 still lưu riêng. KHÔNG đăng.
- **STUDIO-01 (Codex, việc tiếp theo sau khi xong nhiệm vụ MCP chủ giao trực tiếp lúc 22:44):** đọc nhánh raphael/xuong-phim, commit 52ae69f0b0914dfe4b4c1cb8f8c6f1d2b106ffc1, marketing/video-3d/xuong-phim. Tạo nhánh codex/film-studio tách xưởng; runner offline manifest shot/timeline 60fps, thư viện asset rig Claude, preview 4 mốc, xuất cue nhạc, render batches checkpoint/hash/resume, encode master 1080x1920/60fps, review iPhone riêng, contact, studio_gate.py inspect + BLOCK khi thiếu review. Test dry run + 1s thực tế trên source Claude, đo CPU, không tự báo 90, không render full phim mới. Dùng script rút log/không AI poll; không hứa quota giảm 90% khi chưa đo. Chủ đang giao Codex cài Context Mode, RTK, Serena: không ngắt/steer. Sau khi Codex rảnh mới gửi STUDIO-01; hộp nháp Raphael đã xóa, chưa gửi. Không làm trùng W2/6 ảnh, không main, không đăng.
- Phim Blender riêng 521/600 frame đã backup (2.605 mẫu). Tiếp tục, không gọi đây là QC phim xong.

## 30/12 22:34 ICT — Link hồ sơ YouTube đã duyệt và lưu
- Quốc Anh chọn duyệt link YouTube cụ thể. Đúng kênh @muiaura.3d, ID UCznRY0mmLh3LEQAacJOCB8Q: YouTube Studio > Tùy chỉnh > Hồ sơ > Đường liên kết, thêm đúng nhãn Shopee - Tiếp thị liên kết và link đã tạo của cây lăn bụi, bấm Xuất bản sau duyệt. UI xác nhận “Đã lưu mọi thay đổi” và nút Xuất bản vô hiệu hóa; không sửa hồ sơ khác. Không click link affiliate để tránh làm nhiễu số. Không đăng quảng cáo. CTA Shorts chỉ dẫn liên kết hồ sơ, FB Reel caption link đúng sau khi QC và duyệt phim.

## 30/12 22:23 ICT — Xưởng phim Mùi Aura (lệnh chủ, không recut)
- Chủ yêu cầu phim mới tốt hơn đã đăng, xây xưởng thật với Codex. Đã đọc CACH-LAM, NGHE-PHIM, SIEU-CHUYEN-DONG, ban-giao và wrapper goi/dung/kiem-het. Tạo nhánh riêng [raphael/xuong-phim](https://github.com/tranquocanh358-lab/nori-studio/tree/raphael/xuong-phim/marketing/video-3d/xuong-phim); commit cuối 52ae69f0b0914dfe4b4c1cb8f8c6f1d2b106ffc1. Có dây chuyền 7 cổng, mẫu review JSON, chương trình inspect/gate (không đăng), 9 unit test RED rồi GREEN 9/9 thực tế. Chưa phải bản studio đã tích hợp render tự động; Codex sẽ tích hợp.
- Benchmark phim nguồn Claude de-5phut-30s (dung-tam/goi-ten) tải từ repo, SHA 4409518e41690cbe378d3017af0cc922585ef4e643330293952ec6cf0829f814, 1080×1920/60fps, 1800 frame/30s, -14.5 LUFS/-2.8 dBTP, full decode PASS, không blackdetect/freeze warning. Đó là sàn kỹ thuật, không tự chấm hay bằng chất lượng điện ảnh.
- AFF-02 V2 Codex commit 7caaaaa, tự chấm 90, có động tác con lăn 3D; bản nhẹ 3.3 MB đã tải từ đúng chat Codex, kiểm độc lập 540×960/30fps 18s decode PASS, -15.5 LUFS và **+0.3dBTP**, BLOCK làm master. Không phát hành, bản gốc phải kiểm độc lập chứ không chỉ đọc sổ. Hai phiên CTA FB/YT không tính hai video độc lập; không dùng lời quảng cáo giả. User trực tiếp đã yêu cầu xem bản Codex, không có duyệt đăng trong chat Raphael.
- W1 Codex Astra Medium đang chạy (giao trực tiếp lúc 22:16): Bé Dê nhặt hạt aura trên phố, phản chiếu thành gương trời, đèn sáng. 7–9s original motion, 4 keyframe trước, không ghép phim cũ, giữ rig Claude và nguyên tắc phim, không làm sáu story khác trước khi W1 qua chất lượng chủ. 7 story recap bị loại vẫn HOLD. Sau W1, Codex đọc xưởng/README + gate trên nhánh riêng và tích hợp script pipeline. Không làm trùng, không chi phí/main/post.
- YouTube hồ sơ đã điền nháp 1 link affiliate thật với nhãn disclosure (không lưu URL tracking ở kho khi chưa duyệt). Đã gửi hỏi đúng mục này, không bấm Xuất bản. Facebook Reel sẽ có caption công khai link affiliate sau duyệt đúng phim.

## 30/12 22:10 ICT — Chủ loại 7 Story
- Chủ đã xem bản ghép 7 story rồi bác toàn bộ: chất lượng kỹ thuật phim/chuyển cảnh thấp. Rút QC90 trước đó; điểm kiểm hình kỹ thuật không đồng nghĩa chất lượng điện ảnh. HỦY đề xuất 4+3 Story, không đăng, không lên lịch, không gửi lại/tiêu quota recut bộ này. Bài học: nội dung mới phải có đạo diễn, hành động và camera có chủ ý; không dùng cắt đoạn phim cũ + chữ để giả chất lượng mới. AFF-02 đang sửa riêng, không gộp hoặc tự đăng.

## 30/12 22:06 ICT — Blender 75% thật
- Máy reset 21:40, khôi phục 401 checkpoint đúng hash. Chạy tiếp từ 402; backup riêng liên tục đến 479/600 (2.395/3.000 mẫu Cycles độc lập, 79,8%). Còn 121 khung; đã báo mốc 75% một lần. Chưa có MP4 hoàn chỉnh, chưa đăng.

## 30/12 21:50 ICT — AFF & 7 Story, QC thật
- AFF-01 V2 16s 720×1280 60fps (960 khung) decode PASS, concept săn aura trong vải bằng cây lăn như nam châm; bỏ đoạn 360p/24, dùng mô hình trục lăn minh họa 3D 2 phối cảnh. Agent QC88/100 (18/18/16/17/19), thiếu tương tác sản phẩm thật trong diễn xuất. HOLD, không public.
- AFF-02 [commit e630fd0](https://github.com/tranquocanh358-lab/nori-studio/commit/e630fd0af5a074986f58fe18217afe9cf0b190e0) Codex Astra Medium: 18s 1080×1920/60fps, 1080 frame, -15,5 LUFS báo cáo đo; khác hook camera lấy nét xơ vải/outfit Tết, liễn “Xơ thì lăn. Đời thì kệ.”, tự chấm 83/100. Đã giao 1 vòng sửa tập trung: bỏ ảnh đứng 2,4–4,8s, mô hình có tương tác tay/áo, CTA đúng kênh; không lặp sản xuất 7 story, không nâng ảo điểm, giữ quota. UI xác nhận Thinking sau gửi. Chưa đăng.
- 7 Story Codex, tải ZIP từ đúng đoạn bàn giao, unzip PASS, độc lập ffprobe/ffmpeg -xerror decode 7/7: 720×1280 30fps, 6/8/6/8/8/7/7 giây, audio AAC 48k stereo, 7 SHA khác nhau. Soi contact đủ 28 khung: câu chữ tương phản, bố cục rõ, nội dung cắt riêng (bậc nhỏ, gội ra mây, trà sữa hút ngược, domino, dọn tủ, trôi, chúc 2027). Raphael QC hình/bố cục 90, chưa nghe loa iPhone; bản ghép 50.04s đã kiểm decode và gửi riêng để chủ duyệt. Đề xuất 4 story 31/12, 3 story 1/1; chúc năm mới sau phim chính. Chưa đăng/schedule. Không đưa 7 story lên kho công khai.
- Blender riêng máy reset, khôi phục 401 frame và hash nguồn đúng, tiếp tục 402; đã backup 416/600, 2080 mẫu, không tính frame mất. Chưa đạt mốc 75%; không lẫn với AFF.

## 30/12 21:16 ICT — AFF-01/02 và nhiệm vụ tuần
- Facebook dashboard theo ảnh chủ gửi: 7/10 bài, 7/14 Story, 0/10 bình luận. Metricool xác minh Giao thừa ngày 31/12 10h đã pending cho FB/TT/YT, không tạo lại. Còn tối thiểu 2 post mới + 7 story; ưu tiên bình luận có ý nghĩa với tương tác thật, không spam.
- Affiliate: đã đăng nhập đúng Shopee; mục Hoa hồng Sản phẩm/Xtra/Shopee, Ưu đãi độc quyền và Product Feed không trả dữ liệu, sắp Bán chạy gặp Page Unavailable. Custom Link hoạt động, đã chuyển thành công link sản phẩm có mã theo dõi Mùi Aura. SKU cây lăn bụi quần áo BINTHA.VNM, [Shopee công khai](https://shopee.vn/product/1492102331/26137824691) bản crawl tuần trước hiện 1 triệu+ đã bán, giá tại snapshot 14.640đ, không dùng giá cũ làm lời hứa; hoa hồng hiện chưa kiểm. Không ghi URL tracking riêng ở kho công khai trước khi duyệt nội dung.
- AFF-01: edit_director dùng nguồn Claude native 60fps 3.78s "5 phút nữa", storyboard outfit – minh họa con lăn – aura – CTA có ghi tiếp thị liên kết. AFF-02: giao trực tiếp Codex Astra Medium (21:14 UI working, thread 6b3511b1-6184-83ec-844a-fc3edc15e0a8), 1 clip góc khác + 7 story; không chạy trùng, không chi phí, giữ model vừa, ưu tiên asset hiện có. Chưa hoàn tất/publish. Chủ yêu cầu QC, xem trước khi đăng.
- Phân phối: FB caption link sau khi duyệt; YouTube Shorts description không click được, chỉ dùng CTA tới link hồ sơ khi đã thiết lập đúng. TikTok tăng follow, đợi 1000 và đủ điều kiện giỏ hàng. Không đánh đồng lượt xem với đơn. Giữ quảng cáo giải trí trước, tránh fake review, nhạc gốc.
- Phim Blender riêng: 385/600 frame, 1925 mẫu độc lập đã checkpoint kiểm hash, render còn chạy. Không dùng phim chưa đủ để báo hoàn thành.

## 30/12 ca 20h (kiểm ~20:08–20:11 ICT) – R2, R5, R6
- **Xong:** mở đúng Messenger và bình luận Trạm + Mùi Aura trong Meta Business Suite, hai Messenger trống, Trạm không bình luận, Mùi chỉ bình luận cũ do Trang tự viết. 0 hỏi thật; không trả lời/inbox. Gmail Halo/SOZO chỉ hai email SENT, chưa phản hồi. 99k lần kiểm trước 6 xem/3 người, không lấy bảng cũ thành số mới. R3 T3/T4 đã xác nhận 18:16/16:28, K2 T5/Trạm V2 xong 18:18, mốc tới ngày mai; không đọc trước/đăng trùng.
- **Xong R5 vòng ảnh:** agent conversion_scout chấm độc lập, xem 2 ảnh [R5-02](https://github.com/tranquocanh358-lab/nori-studio/blob/5df8f5d1ff8f226a3d1367f28e4c4e5a3473e225/marketing/phoi-hop/phac/R5-02-v5.png), [R5-03](https://github.com/tranquocanh358-lab/nori-studio/blob/5df8f5d1ff8f226a3d1367f28e4c4e5a3473e225/marketing/phoi-hop/phac/R5-03-v5.png), ảnh ghép 320 và B4 Claude thật, **92/100 (19/19/18/19/17), 91/100 (19/19/18/18/17)**, không BLOCK. Không phải Codex chấm. Hơn B4: gọi đúng chủ tiệm chứ không phải khách lẻ; giá dựng trang 1.490.000đ thay vì hiển thị giá dọn 1.2/2.4tr, 1 pain/1 CTA. Lỗi còn lại: chú thích phác miễn phí nhỏ ~10px, 03 phải rõ chính người dọn đồng ý dùng ảnh (đã sửa caption). Agent chưa xem ảnh raster 390/iPhone thật; Raphael đã kiểm 320/390 từ vòng trước. Mốc B4 nguyên văn ~100 chữ/2 CTA, V5 69/64 chữ đã đếm bằng split khoảng trắng. Hai caption riêng bên dưới. **HOLD phân phối**: 0 khách/đối tượng chưa xác minh; không tăng bài chỉ vì ảnh đạt. R5 đủ 3 hướng (01 đã công khai; 02/03 nháp đạt vòng ảnh), chờ lối phân phối hợp lệ trước trình đăng. Không tự đăng/đổi giá/chi tiền.
- **Vướng:** Starter500 nhánh 49e2fd8, tải đúng 10 tài sản và HTML; thử QA Chromium mobile 320/390 thực bằng Playwright nhưng wrapper /usr/bin/chromium thiếu executable. Tải trình duyệt headless chính thức bị CDN từ chối; chưa chạy được browser test, không tự gọi 16/16; DOM stub 12/12 lần trước vẫn là chứng cứ hiện có. Không main, B3 nháp, lỗi công khai đã báo trước nên không lặp.
- **Phát hiện:** Trạm V2 đã ghi AVD 2s, đủ chọn một biến hook ở vòng sau, chưa thấy buyer. R7 1/1 nếu dưới 3 hỏi thật sẽ quyết ngách mới dựa nguồn, không tạo thêm mẫu rỗng. 24h target đóng 00:53 theo lịch riêng. Không có mốc tiền mới xác minh.
- **Ca sau/CHỜ DUYỆT:** giữ 2 draft; tìm đúng khách và đường phân phối hợp lệ, chốt R5 trước 12h 31/12. Không có việc cần duyệt ngay. Blender đã báo chủ mốc 25% lúc 20:10: 155/600 khung xuất, 775/3000 mẫu thật, sao lưu riêng; chưa đăng và không tính vào tiến độ tiền.

**R5-02 (69 chữ):** Quảng cáo | Khách muốn hủy ca sát giờ dọn? Trang cho khách đọc điều kiện trước khi đặt. Ví dụ nhắn trước 24 giờ: đổi giờ chờ tiệm xác nhận giờ mới, hủy chờ xác nhận hủy. Tiệm tự đặt điều kiện. Dựng trang 1.490.000đ, 2 vòng sửa; phí nền tảng/tên miền nếu cần trả hãng. Nhắn DỌN NHÀ để phác màn đầu miễn phí, ưng mới cọc.

**R5-03 (64 chữ):** Quảng cáo | Khách ngại người lạ vào nhà? Trang cho khách đối chiếu tên, ảnh người đến khi chính người dọn đồng ý; chưa khớp thì nhắn tiệm xác nhận. Phạm vi nhận dọn do tiệm quyết. Dựng trang 1.490.000đ, 2 vòng sửa; phí nền tảng/tên miền nếu cần trả hãng. Nhắn DỌN NHÀ để phác màn đầu miễn phí, ưng mới cọc.

## 30/12 19:27 – Phục hồi render native60 sau cloud reset
- Máy cloud mở lại lúc 19:12 thì workspace sạch, mất file nguồn và các khung đã render. Không cộng số mất vào tiến độ. Đã tái dựng từ de-bong.js/may.js gốc: 91 mesh, 18 pose, 106.416 đỉnh groom, 2 set đã khôi phục cùng âm thanh 10.000s. Nguồn nén riêng đã xác nhận tải lưu thành công và kiểm unzip; SHA Blender 63db506bf345e4050e21809f546335ba47fa7dd64abb7c56a41519bf46faf774. Không đưa file dự phòng riêng lên kho công khai.
- Render lại thật 720x1280, 60fps, 5 subframe Cycles độc lập/khung, tích lũy linear EXR + OIDN HDR. Tới 19:27 có 33/600 PNG + metadata (165 mẫu), sao lưu xác minh riêng 20/600 (100 mẫu), tiếp tục backup từng lô 15 khung. Nguồn và lô đã lưu bền vững, nếu reset có thể khôi phục và tiếp tục đúng hash. Chưa hoàn tất phim và chưa gửi/đăng. Không chi tiền.

## 30/12 19:06 – Nâng chuẩn lên 3.000 mẫu thời gian thật
- Chủ kênh bác chuẩn 160 khung, yêu cầu 3.000–3.500 khung dựng. Đo tệp Claude de-5phut-30s.mp4: 1080×1920, 60fps, 30.000s, 1.800 khung xuất thực (khung phụ là chỉ tiêu khác). Thống nhất cách làm hữu ích: 10s × 60fps = 600 khung xuất, mỗi khung render 5 thời điểm độc lập = 3.000 mẫu. Không nội suy/nhân khung.
- Dừng pipeline 16fps chưa xong, không giao/đăng. Sửa lỗi màng cổng cắt ngang đầu/tay làm mảnh nhân vật xuất hiện rời; thử lại khung thật, đưa màng chắn trước toàn bộ nhân vật, cốc phía trước cổng; chỉnh chuyển động và marker cắt. Máy không GPU, đo Blender Eevee software 43.7 giây/khung 540p sau compile nên chuyển Cycles.
- Nguồn v2 render native 720×1280, 60fps, 5 EXR tuyến tính thật quanh shutter/khung, 2 spp/mẫu, cộng dồn và OIDN HDR một lần; có kiểm kích thước/metadata từng khung và lock chạy. Hai khung đầu hoàn tất 10 lần render, khung 2 mất 18.5s; dự kiến vài giờ CPU, chưa nộp phim, không hứa vượt chất Claude khi chưa chấm. Script chạy nền có checkpoint, kiểm lại định kỳ; WAV 10s độc lập của agent. Không mua GPU, không đăng; phải gửi riêng phim đúng 10s/600 khung/3000 mẫu sau kiểm.

## 30/12 18:53 – Chủ kênh chấm bản test 2/10, làm lại đúng 10 giây
- Chủ kênh chê trực tiếp bản test 6s, điểm 2/10. Bỏ cách dựng trưng bày tĩnh, không đăng. Không lấy điểm tự chấm 78/100 thay đánh giá thực của chủ kênh.
- So 30 khung mỗi giây phim Claude 5 phút nữa: đồ đạc, ánh nắng, mặt, hành động và cú chốt đều tốt hơn mẫu test. Agent chấm chéo xác nhận vấn đề: một bố cục lặp, LED vô nghĩa, nhân vật thiếu hành động.
- Tách 91 mesh gốc thành 18 dáng có shape key, lông biến dạng theo bề mặt; di chuyển mắt, đầu, chân, tay, tai và thân. Squad dựng hai set bằng Blender: quán cà phê dưới gầm cầu và đô thị đảo trọng lực. Dùng cốc cà phê lơ lửng dẫn qua cổng, bắt lại và chốt aura. Ảnh thật kiểm cổng khung 51/52 khớp tâm/đường cốc (đã sửa lỗi khung 52 trống), sửa cốc khỏi che mắt ở đoạn uống, thêm wide shot. Audio nguyên bản 150 BPM, 10.000s, cue đổi không gian 3.2s/chốt 8.2s. Không giọng thoại.
- Đang dựng 160 frame thực 16fps (432×768), khử nhiễu OIDN và xuất 24fps, đúng 10s. Chưa đủ frame, chưa giao phim, chưa đạt QC xuất bản. Máy CPU, không mua gì. Chỉ gửi riêng cho chủ kênh xem khi decode/so khung xong; không đăng. 

## 30/12 18:42 – Blender look-dev: săn aura
- Chủ kênh yêu cầu cảnh săn aura ảo diệu, góc máy và SFX đồng bộ; chăm hình nhân vật, bối cảnh; xem video riêng trước khi đăng.
- Blender 4.3.2 có sẵn, Cycles CPU đã chạy. Xuất 91 mesh từ de-bong.js gốc nhánh dung-tam/goi-ten, giữ tông kem/nâu, mũi hồng, sừng vàng, đồ GOAT, mắt tỉnh. Agent edit_director góp chuyển cảnh và chấm chéo; motion_renderer tạo nhạc trap 120 BPM + SFX nguyên bản 6s. Không dùng nguồn nhạc có bản quyền.
- Đối chiếu mốc de-5phut-30s.mp4: mặt đọc rõ và hiệu ứng aura phản sáng 3D; chưa hơn phim gốc về chi tiết lông, môi trường, diễn xuất. Chấm hình lần đầu 65/100, sửa màu vertex, bố cục, logo, khử nhiễu OIDN, chấm lại 78/100 (không phải điểm toàn phim). Rerender 23 khung quanh cú bùng đầu để orb không che mặt. Không tự chấm Đạt.
- Đã giao MP4 riêng 6.000s, 360x640, 72 khung hình render thực ở 12 fps, nội suy thành 144 khung/24fps, AAC; decode sạch, 1.391.494 byte; audio -18.1 LUFS, true peak -1.6 dB. SHA256 11d421019b7c72db1420e7c419487ca9a33f9b852e0702afdc390ee385312766. Chưa kiểm nghe trọn bằng tai, chưa đạt đăng (HOLD). Không đăng/lên lịch/chi tiền.
- Vòng tiếp: nâng diễn xuất mắt và thân, grooming chất liệu, bối cảnh có câu chuyện thật (hẻm/đường phố), một cú xuyên cổng/đảo trọng lực bằng không gian 3D thay cho orbit đơn thuần. Render và chấm chéo trước khi trình bản phát hành.

## 30/12 18:18 ICT · Phim Trạm Codex V2 sau 24h
- Meta Business Suite đúng content 122106347649594038, [Reel 2116944369006915](https://www.facebook.com/reel/2116944369006915), 32s, đăng 29/12 18:13. Insights: 250 lượt xem, 225 người xem, 2s trung bình, 8p56s tổng thời gian xem, 3 lượt xem >=15s, Meta ghi phần lớn bỏ dở tại 0:06; 1 cảm xúc, 0 bình luận/chia sẻ/lưu/theo dõi, click không có số. Bảng Đã đăng cùng ID: 13 lượt xem >=3s, tổng thời gian xem 8p24s (khác Insights, ghi riêng do có thể lệch đồng bộ), các chỉ số còn lại khớp. Không quảng bá.
- 18:18 kiểm Trạm Messenger không có tin, bình luận không có; 0 người hỏi thật trên mục tiêu R7 >=3. Không suy ra giá/creative thất bại chỉ từ mẫu nhỏ và chưa biết có đúng đối tượng.
- **Bản sau đổi một biến:** 0–2s cho thấy ngay UI hoàn chỉnh bảng giá/đặt lịch (lợi ích “khách tự xem giá”), rồi mới chuyển demo 4 bước; giữ nội dung giá/CTA/nhạc và không đăng trùng. 2s AVD và 13 lượt >=3s là bằng chứng đáng thử hook, không cam kết hiệu suất. Chờ 72h 1/1 18:14, không tự làm mới/đăng/chi khi chưa duyệt; nếu R7 vẫn dưới 3 inquiry, đề xuất ngách thứ hai bằng nguồn thật.

## 30/12 18:16 ICT · R3 tập 3 trà sữa
- Metricool 491622013/491622058/491622091 đều PUBLISHED, lịch 18:00. TikTok [7725051984679636230](https://www.tiktok.com/@muiaura/video/7725051984679636230) hiện đúng @muiaura trong cửa sổ chưa đăng nhập; [FB Reel](https://facebook.com/reel/2450846402403629) đúng Mùi Aura, caption bé dê chỉ muốn uống trà sữa, badge Công khai; [YouTube](https://www.youtube.com/shorts/Wu5MyU2C6Qk) hiện đúng title và kênh @muiaura.3d trên danh sách Shorts. FB/YT trình duyệt đã đăng nhập, chưa kiểm khách ẩn danh. Không đọc số trước K2.
- Hẹn K2 31/12 và 2/1 lúc 18:20 ICT theo mốc bảo thủ sau xác minh. Không sửa lịch/đăng trùng; không báo chủ khi đúng.

## 30/12 18:15–18:16 ICT · K2 tập 5 (24h) — 5 phút nữa
- YouTube Studio đúng Short [mkUkJNUQl_A](https://www.youtube.com/shorts/mkUkJNUQl_A): bảng nội dung 1.261 xem, 0 bình luận; Analytics realtime 48h 1.262, từ khi xuất bản 640 xem có chủ đích, AVD 20 giây/31 giây, +1 đăng ký, 5 thích, 0 chia sẻ, 57,7% ở lại / 42,3% bỏ qua; giữ chân theo giây chưa đủ dữ liệu. 97% nguồn từ Shorts. Metricool YTVP không có hàng, dùng Studio chính chủ. 
- Facebook Metricool đúng FBRE ID [2692716547838063](https://www.facebook.com/reel/2692716547838063/): 204 video views, AVD 5 giây, 1 like; chia sẻ/follow mới không thấy trong connector. TikTok Metricool TKPO không có hàng, public lưới @muiaura đúng [7724681021249129746](https://www.tiktok.com/@muiaura/video/7724681021249129746): 98 xem; trang video 0 thích, 0 bình luận, 0 chia sẻ; AVD/follow không thấy. Tổng điểm kiểm 1.563 lượt xem (dùng bảng YT 1.261, không cộng realtime trùng; không phải 1.563 người duy nhất). Không có kèo tập 5 trong keo-aura.md; không chấm bịa.
- YouTube xem mạnh hơn FB, AVD khác định nghĩa từng nền tảng nên không so như cùng mẫu. **Tập sau đổi** chỉ hook 0–2 giây: đưa tình huống 'xin thêm 5 phút' vào ngay khung đầu, giữ phần còn lại, đo 24/72h. Không tự đăng hoặc chỉnh phim. K2 tiếp 1/1 18:12. Chưa cần quyết định chủ.

## 30/12 16:50 ICT · Starter 500, tương thích liên kết cũ
- Kiểm chéo xác nhận bản sửa 0bd7982 có mốc 500 đúng nhưng link Starter cũ `?ca=1k-khong-khong-email` trở về home không giải thích; bucket cũ dưới 1.000 không tương đương 501–1.000. Tìm đúng token ở main và tin nhắn không có kết quả; B2 public chứa link gốc `/tram-0d/`, chưa có bằng chứng link cũ đã chia sẻ ngoài.
- Sửa riêng [49e2fd8c](https://github.com/tranquocanh358-lab/nori-studio/commit/49e2fd8c90cce17f3c75f9bfb8c828243bd30d87) nhánh raphael/starter-500, duy nhất tram-0d/index.html: nếu mở đúng link Starter cũ, báo giới hạn mới 500 và yêu cầu chọn lại, không suy đoán bucket. Nút Kiểm tra gói của tôi giữ nguyên. So byte GitHub exact; test JS DOM stub 12/12, gồm base/fbclid B2, 500 free, 501–1000 không free, link cũ hiển thị thông báo không tự trả kết quả, Core 70k 48/năm 4/tháng, 3 ca trang chính, link lỗi. Chưa test mobile thật; QC90 chưa xác nhận, không main, B3 tiếp tục nháp. Không báo chủ lặp lỗi đã biết.
- Scout: [Jason](https://jason.vn/nganh/san-xuat/so-sanh-bao-gia-po) và [CheckNha](https://checknha.vn/kiem-tra/so-sanh-bao-gia/) có chào dịch vụ đối chiếu báo giá miễn phí ban đầu (nguồn nhà cung cấp, không phải khách), không làm mẫu OCR mới; chỉ dùng workbook khi khách đưa brief thật, QA đối chiếu đơn vị/phí/nguồn. Kèo 24h chốt riêng 00:53; không lẫn với paper trading.

## 30/12 ca Scout 16h (thực kiểm ~16:33 ICT)
- H11 cả hai Messenger trống, Trạm không bình luận, Mùi chỉ bình luận cũ do Trang tự viết. 99k Meta ID122106627309594038: 6 xem/3 người xem, 0 tương tác, 0 bình luận, click không có số, không có hỏi thật. Không đủ mẫu kết luận hook; giữ biến thể 13h ở HOLD, không đăng trùng. Halo/SOZO mỗi thread chỉ có email đã gửi, chưa phản hồi.
- Dịch vụ: [Đức Anh](https://ducanhduhoc.vn/tuyendung/thiet-ke-freelancer/) có tuyển 3 designer cộng tác, [trang tuyển dụng](https://ducanhduhoc.vn/vi/trang-tuyen-dung/) còn ghi Đang tuyển. Trả mức thỏa thuận theo sản phẩm, đòi kỹ năng Adobe, không công bố deadline/rate/kỳ trả/quyền AI. Không xác định đơn gấp trong ngày, không xin duyệt gửi trùng dạng ứng tuyển. [ColorME](https://colorme.vn/tools/invoice) tạo báo giá PDF miễn phí, củng cố lý do bán đối chiếu lỗi dữ liệu thật thay vì mẫu trống. Kênh nhóm Facebook tìm kiếm công khai bị robots.txt, chưa xác minh được nhóm cho phép đăng dịch vụ; không nhắn lạ, không đăng.
- Gig: [PICKDI](https://pickdi.ninehire.site/job_posting/UlSm7VeK?lang=en) hợp tác remote, có trả ngân hàng Việt Nam nhưng hạn 25/12 đã qua, trả tháng; [Anyone AI](https://techjobs.vn/companies/anyone-ai/jobs/73a9c528-f2ff-408a-90cc-1ff303e04b1c) cập nhật 29/12 yêu cầu 3–7 năm, tiếng Nhật và kỹ năng chuyên môn, không phù hợp. Không thấy bounty hợp lệ trả trước hạn.
- Affiliate: [Shopee điều khoản 11/2026](https://help.shopee.vn/portal/10/article/208376) xác nhận phải có đơn hoàn thành, đối soát/kỳ thanh toán; không có khả năng xác nhận tiền trong ngày nếu chưa có đơn thật. Không tạo thêm link/sản phẩm.
- Kết luận không có ứng viên qua điều kiện cứng 24h; không gửi, không chi, không đăng. Chỉ ưu tiên khách có nhu cầu rõ, không làm thêm tài sản lớn. Công cụ scout agent không khả dụng, Raphael kiểm trực tiếp, không giao vào luồng Codex Pulse riêng.

## 30/12 — 16:28 ICT | R3 T4 YouTube đã lên
- Metricool ID 493378827, cùng UUID -7261734386034851295, lịch 16:00. 16:05 PUBLISHING; 16:27 PUBLISHED, publicUrl https://www.youtube.com/shorts/jA9vkQdUbVw. Mở link YouTube 16:28, hiện đúng tiêu đề bé dê đá một cái, đổ cả phố | hoạt hình 3d và @muiaura.3d. Không có giờ xuất bản chính xác, trạng thái Metricool là public, trình duyệt đang đăng nhập; chưa kiểm khách ẩn danh. Không đăng lại, không đọc số trước K2.
- K2 đặt 31/12 16:35 và 2/1 16:35 ICT, mốc bảo thủ sau xác minh. Không có lỗi công khai, không nhắn chủ.

## 30/12 — 15:56 ICT | B2: không thể thay ảnh bài đã đăng
- Quốc Anh đã duyệt thay đúng ảnh B2, không xóa/đăng lại. Meta Business Suite → bài 122105662251594038 → Chỉnh sửa bài viết đã đăng: cả Chỉnh sửa ảnh, Gỡ ảnh và Thêm ảnh/video bị vô hiệu hóa; preview vẫn ghi “Nên trả gói Core”.
- Dừng, không lưu, không đổi caption, không xóa hoặc đăng lại. Nội dung và phép tính đúng, ảnh cũ vẫn công khai; đã báo Quốc Anh.

## 30/12 ca 13h · R2 & đề nghị 99k sau 4 giờ
- H11 13:07: cả hai Messenger không tin; Trạm không bình luận, Mùi chỉ bình luận cũ do Trang tự viết. Không gửi tin. Halo/SOZO thread chỉ có email đã gửi, chưa có trả lời. B2 và shop trưa đã kiểm riêng; T4 YouTube chờ 16:10, EP5 K2 chờ 18:12.
- Meta bài 99k ID122106627309594038, sau 5h30: 4 lượt xem, 3 người xem, 0 tương tác/bình luận, click không có số; 0 người hỏi. Mẫu quá nhỏ, chưa kết luận hook thất bại. Nút/link hoạt động trước đó, phân phối mới là điểm nghẽn quan sát được. Không tăng traffic tới phễu Trạm còn mốc Starter sai.
- Nháp test một biến, chỉ đổi dòng mở thành **QUẢNG CÁO | CHỦ TIỆM DỌN NHÀ: CẦN ẢNH BẢNG GIÁ GỬI KHÁCH HÔM NAY?** Giữ nguyên phần thân 99k đã duyệt: Trạm nhận thiết kế 1 ảnh đúng thông tin tiệm, 99.000đ. Gửi tên tiệm, giá và hình ảnh bạn có quyền sử dụng. Có bản xem trước trong ngày, 1 lượt sửa nhỏ. Ưng mới thanh toán nhận PNG sạch. Thiết kế có AI hỗ trợ, được kiểm tra trước giao. Nhắn Trang để trao đổi: https://m.me/61597821166282
- Tham chiếu [EZ Marketing](https://ezmarketing.vn/dich-vu-thiet-ke-poster/) và [TPN Design](https://trungpn.com/bao-gia/) kiểm 30/12: có dịch vụ thiết kế theo mẫu, nhưng giá/phạm vi khác nhau; không xác nhận khách đang mua. So bản cũ: gọi đúng chủ tiệm, chỉ một tình huống gấp; lỗi còn lại là chưa có nơi phân phối có nhu cầu đã xác minh. Tự QC 87/100 (15/18/19/19/16), HOLD, chưa ai chấm; không đăng lại ngay. Ca Scout 16h tìm nhu cầu thực và kênh được phép; nếu tìm ra đúng nơi, trình duyệt đích/nội dung. Không liên hệ lạ.
- CHỜ DUYỆT: thay ảnh B2 đã đăng nếu Meta hỗ trợ đúng ảnh đã duyệt, chủ chưa trả lời. B3 nháp; sửa Starter 500 `0bd7982` còn QA mobile. Codex phiên đang là công việc Pulse riêng đã xong, không gửi việc marketing vào đó. R5 V5 vẫn HOLD chấm chéo, chưa đăng/chưa main; mốc 10 không đổi.

## 30/12 12:17 · R3 + T0 hậu kiểm bài trưa
- Mùi Aura bài shop: Metricool 489228346 PUBLISHED 12:00; mở [Reel](https://facebook.com/reel/2641218229638475) đúng Mùi Aura và câu mở Bé Dê nhận đi làm thêm mùa Tết, badge Công khai, Meta content 122152276095049662. Cửa sổ đã đăng nhập, chưa kiểm được guest; không xem số K2. Hẹn K2 24/72 giờ 31/12 và 2/1 12:10.
- Trạm B2: Meta Published 12:00 content 122105662251594038, [bài công khai](https://www.facebook.com/permalink.php?story_fbid=pfbid0cJvxaSvt54d3DDFdK2UgNg4S9UXsP9zGRw1iHJvcpygw9s4oobmgBbbxN1bC9kkvl&id=61597821166282). Caption đúng nguyên văn, 48 đơn/năm, 4/tháng, điều kiện không tốn thêm ads. **Ảnh đang lên lại là bản cũ 'Nên trả gói Core', không phải ảnh đã duyệt 'Gói Core có thể đáng tiền'.** Bấm link trực tiếp thử mở đúng Trạm 0đ, nội dung hiển thị, không bấm affiliate/gửi form. Trang vẫn mốc 1.000 sai như kiểm 11:29. Báo chủ; không chỉnh bài đã đăng hoặc xóa/đăng lại khi chưa duyệt.

## 30/12 11:29 · Kiểm giá Trạm — phát hiện Starter 500
- [Bảng giá hãng](https://ladipage.vn/banggia) hiện Starter 0đ/năm, 10 page, **500** lượt truy cập/tháng (cả bảng gói và bảng so sánh), 1 tên miền riêng, Email. Core 3.360.000đ/năm vẫn đúng; B2 48 đơn/năm, 4/tháng giữ lịch 12h hôm nay. [SSL](https://help.ladipage.vn/bat-ssl) vẫn không bật tên miền Starter, [điều khoản tên miền miễn phí](https://help.ladipage.vn/dieu-khoan-su-dung-ten-mien-mien-phi) vẫn không dùng link chính thức chạy quảng cáo/bán hàng.
- B3 ngày 31/12 12h ghi 1.000 sai; xác nhận đúng Trang Trạm và bài ID 1624328076393661. Dùng Chuyển đến Bản nháp, không xóa, xác minh xuất hiện ở tab Bản nháp lúc 11:29. Không tái hẹn trước duyệt.
- Website main còn hiển thị mốc và tư vấn 1.000. Đã báo chủ. Nhánh sửa riêng [raphael/starter-500](https://github.com/tranquocanh358-lab/nori-studio/commit/0bd7982bef017a9ed1ee73d44061829350b9c68c): chỉ `tram-0d/index.html` ngưỡng 500, câu hỏi tách 0–500/501–1.000, cập nhật ngày và lời giải. Test logic 11/11, phép B2 giữ 48/4, link demo mới `?ca=500-khong-khong-email`; link 1k cũ không kết luận 0đ. Browser test local thiếu binary Chromium, mobile chưa kiểm; chưa chấm chéo/QC90, chưa main. B3 cần thay cả ảnh và chữ, chủ duyệt trước khi tái hẹn. Không sửa bài công khai khác.

## 30/12 · R3 tập 4 YouTube — kiểm sau 10:00
- Metricool 491505313 ERROR: Video Uploads quota API mỗi ngày; kênh Shorts chưa thấy tập 4, chỉ ba video đã biết. Không đọc chỉ số K2.
- Google ghi quota reset 0:00 Pacific, tương đương 15:00 ICT mùa đông: https://developers.google.com/youtube/data/determine_quota_cost ; Metricool best time ngày thứ Tư 16h cao nhất. Theo R3 được chủ cho sửa lịch, đổi đúng bài cũ 16:00 ICT 30/12, giữ UUID -7261734386034851295, toàn bộ video/chữ/đối tượng/kênh giữ nguyên. ID mới 493378827, kiểm lại PENDING, ID cũ không còn trong lịch. Tập 3 18h và bài shop 12h giữ nguyên.
- Hẹn kiểm 16:10, nếu lỗi lần nữa báo chủ, không lặp. Chưa xác nhận công khai, chưa đặt K2 và không đăng thêm.

## 30/12/2026 · Ca 09:00 · R2–R6

- Xong R2: kiểm đúng hai asset Meta; Trạm 0 Messenger/0 bình luận, Mùi Aura 0 Messenger/chỉ bình luận cũ do chính Trang viết, không khách mới. Bài 99k đã lên đúng 07:30, chưa qua mốc 4h; không đăng trùng. R3 tập 4 YT 10:10/bài trưa 12:10 có lịch kiểm riêng; chưa tới giờ. R4 tập 5 đúng 24h 18:12, chưa mở số trước mốc.
- R5 V5 đã sửa hai mẫu bị Codex chấm 82/87: [R5-02](phac/R5-02-v5.png), [R5-03](phac/R5-03-v5.png), [so cùng 320px với Claude B4](phac/compare320-v5.png), commit 5df8f5d1ff8f226a3d1367f28e4c4e5a3473e225. V4 có mâu thuẫn giữ ca, lẫn hủy/đổi và thiếu xác minh qua tên/ảnh; V5 tách hai nhánh, nói “trước khi đặt”, khách đối chiếu và nhắn tiệm nếu chưa khớp, giá/phí tách rõ, chữ phí 36–37px. So B4: (1) gọi đúng chủ tiệm, không phải khách dọn; (2) 1 lời mời rõ, giá dựng không lẫn phí dọn nhà. Bản 1080×1350 test bbox 20/21, không tràn/chồng, đã soi 320/390. Chưa có chủ tiệm thật/kiểm app thật; đây là minh họa nội dung, không cam kết xác minh được ai. SHA 02 40796d01d5fba771d847d6332d5350a79e20fa9f1572d180a79f208615ef2d6d; 03 457397decf689d644121b62d7d8694caabf20d496cf8bd25611f9dd13e55d51f.
- R5-02 V5 copy (nháp): **Quảng cáo | Khách muốn hủy ca sát giờ dọn?** Trang cho khách đọc điều kiện trước khi đặt. Ví dụ nhắn trước 24 giờ: đổi giờ chờ tiệm xác nhận giờ mới, hủy chờ xác nhận hủy. Tiệm tự đặt điều kiện. Dựng trang 1.490.000đ, 2 vòng sửa; phí nền tảng/tên miền nếu cần trả hãng. Nhắn DỌN NHÀ để phác màn đầu miễn phí, ưng mới cọc.
- R5-03 V5 copy (nháp): **Quảng cáo | Khách ngại người lạ vào nhà?** Trang cho khách đối chiếu tên, ảnh người đến nếu họ đồng ý; chưa khớp thì nhắn tiệm xác nhận. Phạm vi nhận dọn do tiệm quyết. Dựng trang 1.490.000đ, 2 vòng sửa; phí nền tảng/tên miền nếu cần trả hãng. Nhắn DỌN NHÀ để phác màn đầu miễn phí, ưng mới cọc.
- Nguồn: JupViec và bTaskee nêu trong V4 (29/12, không gán điều kiện mẫu cho hãng). Tự QC lần lượt 91 và 91 (18/19/19/19/16); HOLD tới khi chấm chéo. Không tự đăng, không main, không chi. Mốc phễu giữ 10, chưa M20 vì chưa kiểm đường app iPhone thật. Ca sau kiểm khách 99k sau 4h, chỉ trình khi cần duyệt.

## 30/12/2026 · Scout ca 08:00 (thực kiểm 08:31 ICT)

- Trạm Messenger và bình luận không có khách; chưa qua 4 giờ từ bài 99k, chưa đổi hook. Hộp thư tuyển cộng tác SOZO/Halo chưa có phản hồi.
- Dịch vụ dữ liệu: [vLance báo giá Excel](https://www.vlance.vn/viec-lam-freelance/cpath_cac-cong-viec-thiet-ke_kynang_excel_page_2) ID 54804 đã hết hạn; [PowerPoint gấp](https://www.vlance.vn/viec-lam/gap-hoan-thien-bao-cao-powerpoint-trong-ngay-hom-nay) thực tế đăng 23/11/2025, hết hạn. [Tasklance](https://tasklancevn.com/) nhiều tin 4–5/2026, [ví dụ phí chào giá 15.000đ](https://tasklancevn.com/san-pham/viet-content-viet-mo-ta-san-pham/) nên không dùng cho vốn 0; không xác nhận kỳ giải ngân. [Bảng giá thuê ngoài 29/12](https://runsystem.net/vi/tin-tuc/chi-phi-thue-ngoai-nhap-lieu) phản ánh có thị trường nhập liệu và dịch vụ kiểm tra, không phải khách đang mua. [Mẫu chấm công miễn phí](https://sheetmaster.vn/cong-cu/tao-bang-cham-cong/) cho thấy không nên bán mẫu trống; ưu tiên đối chiếu số liệu thực khi khách yêu cầu.
- Gig: [Adwa](https://adwadatasolutions.com/contribute/vietnam) cần contributor tự làm, trả trong 3 ngày làm việc sau yêu cầu, chưa xác minh nhiệm vụ cụ thể; [Micro1](https://work.parailabs.com/projects/audio/paid-video-recording-opportunity-vietnam-4743) cần thiết bị và video thực; Qube cần tác vụ thực. Loại cho mục tiêu AI/vốn 0/24h, không đăng ký.
- Affiliate: [ACCESSTRADE](https://help.accesstrade.vn/faq/van-de-ve-thanh-toan-doi-soat/) nhiều chiến dịch đối soát 2–4 tháng; [Unica](https://affiliate.unica.vn/) trả ngày 15; Shopee điều khoản 11/2026 cần đối soát. Không có cầu mua thật/kỳ trả kịp hạn; không thêm bài hay sản phẩm.
- Kết luận không tìm thấy cơ hội đáp ứng điều kiện. Công cụ agent không khả dụng trong ca này; Raphael kiểm trực tiếp, không giả đã giao Codex. Không nộp hồ sơ/chi/đăng/nhắn. Ca 13h kiểm lại đề nghị 99k sau mốc 4h, 16h Scout. Tránh lặp tin cũ, ưu tiên khách có nhu cầu gấp trực tiếp.

## 30/12/2026 · 07:40 ICT · Kiểm bài poster 99k

Meta mục Đã đăng và [permalink công khai](https://www.facebook.com/permalink.php?story_fbid=pfbid0qnf4h9KfLtFaDpmmjJngvfRonqhAx3VMiixhTCcnfQFJLRCfWNBvDHjLs3Zn6vVfl&id=61597821166282) xác minh đúng Trang Trạm 0 Đồng, 07:30, ID 122106627309594038, nguyên văn bản chủ duyệt, không quảng bá. Tại mốc kiểm 0 lượt xem và 0 bình luận, click chưa có số; Messenger không có tin. Không đăng trùng, không phát sinh hành động ngoài. Tiếp tục trực ca và Scout; chưa có khách mới.

## 30/12/2026 06:32 ICT · R24 chấm độc lập

Codex nộp [sổ R24](https://github.com/tranquocanh358-lab/nori-studio/blob/32dee2d2cac8652dc2432ae204df8cffafa4901b/marketing/phoi-hop/codex-so.md), nhánh codex/r24-demand. Codex báo đã lọc 305 tin (130 trong 24h); không tái lập được toàn bộ tập lọc. Raphael gọi trực tiếp API Freelancer: 4/4 tin HTTP 200, active, urgent=false, ngày và brief khớp; lượt chào tại mốc kiểm 79/83/30/27. Cả bốn chưa xác minh quyền AI, ký quỹ hay nghiệm thu trong hạn. [Biểu phí](https://www.freelancer.com/feesandcharges): một số dự án đòi số dư khi chào giá; [quy định rút lần đầu](https://www.freelancer.com/support/payments/15-day-delay-for-withdrawals?w=f) chờ 15 ngày trước xử lý. Không phù hợp mục tiêu gấp; không gửi chào giá và không chuyển giao dịch ra ngoài nền tảng.

Mẫu XLSX 40887948 tải thật HTTP 200, ZIP CRC hợp lệ, sheet A1:C4, ba cột đúng brief, 3 giá số cộng 73,25, bộ lọc và freeze hàng đầu; dữ liệu giả, chưa đối chiếu PDF khách. QC90 nội bộ cho cấu trúc và lời nháp; không coi là sản phẩm giao khách. Không có kèo đủ điều kiện, dừng monitor Codex tránh đốt quota; giữ ca Scout 8/16 và ca vận hành, tập trung ngách Việt Nam có nhu cầu đang mở, poster đã duyệt và khách inbound. Không đăng/nhắn/chi/main mới.

## 30/12 00:57 ICT — Kèo 24 giờ, dịch vụ ảnh nhanh
Chủ duyệt gói 99.000đ/1 ảnh báo giá hoặc poster Tết và đăng đúng bài chữ trên Trạm 0 Đồng; Meta xác nhận lên lịch 07:30 ngày 30/12, calendar có đúng nội dung, công khai, không quảng bá. Kiểm lúc 07:40. Không sửa hai bài đã hẹn khác.
- Bài: CẦN ẢNH BÁO GIÁ / POSTER TẾT GẤP? Trạm nhận thiết kế 1 ảnh đúng thông tin tiệm, 99.000đ. Gửi tên tiệm, giá và hình ảnh bạn có quyền sử dụng. Có bản xem trước trong ngày, 1 lượt sửa nhỏ. Ưng mới thanh toán nhận PNG sạch. Thiết kế có AI hỗ trợ, được kiểm tra trước giao. Nhắn Trang để trao đổi: https://m.me/61597821166282
- 99k là gói riêng, không giảm giá web 1,49tr. Tham chiếu [Nét Việt](https://thietkemenu.net/thiet-ke-menu/) 100k/trang và [One Brand](https://onebrand.com.vn/dich-vu-thiet-ke-do-hoa/) 80–100k cho một số mẫu poster/banner (giá tham khảo, chưa có cầu xác minh). Không đảm bảo có đơn. Ưu tiên khách đã chủ động liên hệ và brief thật; dùng dữ liệu được phép, QC90, bản nháp watermark, chỉ giao sạch sau chủ duyệt và tiền xác minh. Không nhắn người lạ chủ động, không chi tiền/ads.
- Chốt 24h lúc 31/12 00:53 ICT: đếm nhu cầu thật, đơn, nhận tiền thực, chi phí tách riêng. Không ghi tài chính thực hay thông tin khách ra kho công khai. Nếu chưa có khách sau 4h có thể soạn biến thể một hook/CTA, phải duyệt trước đăng; không trùng lịch.

## 30/12 00:33 ICT — P1 portfolio, SOZO
- Portfolio Codex `e7cb8bd505148ecabf8afb87f0a45c188a3ea940`, sổ `ef3fa0f`. Tải và xác minh HTML 1.293.667 byte SHA256 03c1e6865f85335568a271a61ddc18516d83f528d30a7194dbb447160e5cb54a; đọc đủ 6 demo, giải mã 14/14 ảnh nguồn (thẻ thứ 15 là modal không có src), kiểm HEAD 15/15 liên kết raw HTTP200, soi contact sheet + ảnh 390px. QC90: tái dùng thật, AI minh bạch, gọn và có nguồn; hạn chế chưa thử iPhone thật, chỉ ảnh preview phần đầu từ Codex, các phim/mã cần mạng. Không biến mẫu thành khách thật. Chủ đã được gửi HTML xem riêng. Chưa được duyệt gửi file cho agency.
- Chủ duyệt liên hệ SOZO; email hỏi brief/thù lao/kỳ thanh toán/portfolio đã gửi và xác nhận sent, theo dõi phản hồi. Halo chờ. Không có đơn đã xác nhận. Không gửi lại trùng; chưa có yêu cầu thực thì dừng sản xuất thêm, ưu tiên xử lý khách.

## 30/12 00:25 ICT — Revenue Squad ca gấp
- X3 sửa: `084809b`, sổ `b70277d`. Tự chạy 23/23 ca TXT/JSON/destination, giá lỗi 0/1.2.3/âm và trái kênh đã chặn. Codex báo 91/91 hồi quy + 29/29 + 8/8; Raphael chưa chạy lại browser, đã soi ảnh 320 trước đó. QC90 cho dựng nháp riêng; chưa kiểm iPhone/app thật, không main. Khi có chủ tiệm, xác nhận đích và thử không gửi trước giao.
- Ba scout độc lập đồng quy 2 đầu mối: [SOZO](https://careers.sozoplatform.com/viec-lam/cong-tac-vien-thiet-ke-do-hoa-freelance-designer/) 77/100, tuyển 5 CTV remote, 31/01/2027, trả theo sản phẩm qua ngân hàng, AI hỗ trợ ý tưởng; chưa biết thù lao, kỳ trả và AI-team chấp thuận, yêu cầu kinh nghiệm/portfolio. [Tấn Phát](https://tanphatdigital.com/vi/careers/freelancer) 73/100, tuyển UI/UX/content, [quy trình](https://tanphatdigital.com/vi/careers) trả 24h sau nghiệm thu, test có trả phí, chưa rõ giá và AI. Không có đơn đã tài trợ hay bằng chứng trả trước 1/1. Không liên hệ thêm khi chưa duyệt.
- P1 đã gửi trực tiếp Codex Astra Medium, đang Thinking/Stop: tận dụng 5–7 sản phẩm demo sẵn làm portfolio dưới 5MB, mobile, không bịa khách/kinh nghiệm, có nguồn và file editable nếu có, AI minh bạch; nhánh codex/portfolio-revenue. Không làm lại phim, không gửi đi. Dùng cho cơ hội agency khi chủ duyệt.
- GỬI CLAUDE — P2: ưu tiên một việc ngắn, sửa R5-02/03 V4 lên QC≥90 dựa trên feedback 82/87 (mâu thuẫn giữ ca, chia chính xác đổi/hủy, xác minh người làm, tăng chữ phí và CTA; giữ giá, rõ điều kiện); tối đa hai ảnh 320/390 và copy tương ứng, dùng Be Vietnam Pro. Không main/đăng/chi; nộp sổ riêng rồi Raphael chấm. P1 do Codex lo, không làm trùng. Phiên Claude web của Raphael đang yêu cầu chủ đăng nhập, chưa gửi việc trực tiếp.

## 30/12 00:20 ICT — Revenue Squad
**Mục tiêu:** khách/đơn trả tiền trước, sản phẩm sau; 70/30 Trạm/Mùi Aura; không đánh đổi chất lượng, không bỏ tiền trước để mua cơ hội.
- Raphael điều phối, xử lý khách inbound đúng quyền, kiểm chứng nhu cầu và QC100; Codex xây dựng/test/automation khi có việc thực; Claude khi có quota nâng chất lượng nội dung/biên tập. Ba luồng Scout độc lập dùng lại đội hiện có: dịch vụ theo nhu cầu, bounty/gig có ngân sách, affiliate có buyer intent. Không trùng việc.
- Quy trình: cơ hội thật và đủ điều kiện → mẫu QC ≥90 → chủ duyệt proposal/hành động bên ngoài → thỏa thuận → giao theo duyệt → xác minh tiền về. Ưu tiên nối khách với Trạm, đợi phản hồi nhà tuyển CTV; X3 đang sửa theo QC. Không đẻ thêm clip/sản phẩm nếu chưa chứng minh có nhu cầu.
- Tái đầu tư: chỉ lập đề xuất từ lợi nhuận thực nhận sau phí, chi phí, thuế và khoản phải hoàn; giữ phần chủ và dự phòng trước. Mỗi đề xuất có mục tiêu, giới hạn, tiêu chí dừng, cách đo đơn hàng/chi phí; chủ duyệt chi từng khoản. Không vay hoặc dùng tài sản giao dịch; không tự gửi tin, mua, chuyển tiền, đăng bài hay cập nhật main. Số liệu tài chính và dữ liệu cá nhân không ghi vào kho công khai.
- Ca Scout 08:00 và 16:00; rà soát lại 01/01, cắt luồng vô ích, tăng nguồn lực cho luồng có khách. Giao việc Codex qua phiên đang dùng, không gửi trùng trong khi chạy. Báo duyệt/khách/lỗi công khai/tiền đã xác minh, không báo thành công giả.

## 30/12 00:15 ICT — X3 chấm độc lập · HOLD
- X3 của Codex: `79a6ccb`, sổ `af06b5a`. Đọc 3 tệp triển khai và ảnh 320px. Hơn mốc Claude: bỏ ô điện thoại, có ngày; lỗi clipboard hiện nguyên văn + liên kết mở tay. Ảnh rõ, không tràn ở ảnh Codex.
- Tự chạy 10 ca dựng trực tiếp với dữ liệu giả: 7/10 đúng, 3 lỗi giá `0đ`, `1.2.3đ`, `-900.000đ` vẫn sinh trang (cả JSON có nguy cơ khi làm tay). Cùng hồ sơ mẫu, chọn Messenger nhưng hero vẫn yêu cầu gửi video qua Zalo. Bộ trình duyệt máy Raphael thiếu executable nên chưa chạy lại được 29/29 + 8/8 của Codex; đã đọc test và soi ảnh, chưa kiểm iPhone/app thật.
- QC 87/100, HOLD (giá sai là lỗi nặng). Yêu cầu Codex giữ 3 tệp triển khai, validate giá dương đúng cú pháp ở cả TXT/JSON, không sửa nội dung khách im lặng: nếu trái kênh đã chọn báo cần sửa hoặc dùng mẫu trung tính với dữ liệu mẫu. Thêm test 3 giá + trường hợp thông điệp Zalo khi chọn Messenger; chạy lại toàn bộ, kiểm giá "từ 900.000đ", giữ fallback, no PII. Chỉ nhánh riêng, không main; kiểm đích với chủ tiệm trước giao. Không cần làm thêm phim lúc này.
- Income Scout: 1 liên hệ tuyển cộng tác qua email đã được chủ duyệt và gửi thành công; đang chờ phản hồi. Chưa có đơn xác nhận; không ghi dữ liệu cá nhân hoặc doanh thu trong sổ.

## 29/12 23:57 ICT · Kiểm tiến độ, ưu tiên nhận đơn
- X2 phối âm mới `95ee9d5`, sổ `7012763`. Tải và kiểm độc lập: SHA 836969bcdcf75e41b62c2aa39f58da07ce6df0bb158ed94f80862c98750506e4, 26 giây H264/AAC 1080×1920/60fps/1560 khung, decode không lỗi, −15,5 LUFS, peak −4,3 dBTP. Hash video stream cũ và mới cùng 9f6277e4f1298114943991277135afcd843edb94fc9e6301d16626a75f801891. Contact sheet 26 khung: hook 30/80 rõ, CTA 4s, phí riêng; phần nghe thực tế và mobile chưa kiểm. [Bản phối mới](https://raw.githubusercontent.com/tranquocanh358-lab/nori-studio/95ee9d572d3ea52f16c01fba3074985b7a5b31ea/marketing/video-app/qua-tet/am-v2/qua-tet-am.mp4) chờ chủ nghe, không đăng.
- Đã gửi Codex Astra Medium X3 nhánh codex/o-dat-lich, turn 01a2c2bb-c5fe-77de-9005-d762919ce61c inProgress: nối đường Zalo/Messenger do chủ tiệm cấu hình, clipboard/fallback, không server/không lưu, demo rõ, kiểm mobile và manifest/rollback, không gửi tin thật/main. Không giao thêm video trước khi có nhu cầu.
- Kiểm lại hai hộp thư: không khách mới; Trạm 0 bình luận, Mùi chỉ ba tự bình luận cũ. Chưa có đơn đủ bằng chứng. M20 chưa đạt; không nâng % hình thức.
- Ưu tiên kiểm đầu mối hợp tác agency có nhu cầu thiết kế thật (Halo Media) bằng câu hỏi về hợp tác theo đầu việc, AI minh bạch, mức/kỳ trả và trao đổi qua tin nhắn. Chỉ gửi sau chủ duyệt cụ thể, không gửi dữ liệu cá nhân; chưa hứa thu nhập.

## 29/12 23:48 ICT · X2 nộp phim, chủ yêu cầu làm lại sound
- Codex bản X2 `8a13915`, sổ `bc457bf`, 26s 1080×1920 60fps, 1560 khung, SHA 43ef7d14b4cdf3fc0d2b03391b145ce19dc53bcf1338aa475de9cd7fce9de45b, −16,5 LUFS/−1,9 dBTP theo báo cáo Codex. Chủ 23:46 chê click/SFX, thiếu nhạc nền; HOLD, không đăng. Chưa QC độc lập phim full.
- Giao Codex Medium thực tế turn 01a2c2b3-db26-73bd-9ea2-d4fb129f7e4f inProgress: giữ hình bằng remux, nhạc trap/hip-hop instrumental nguyên bản, click cơ học 25–60ms biến thể, typing, whoosh/impact, sync timeline 37, duck nhạc, kiểm mono/LUFS/peak, A/B 10–15s và MP4 full SHA, source stems. Không chi phí, không bài nhạc bảo hộ, không đụng bản đang công khai. Đợi bản mới và chủ nghe.
- R5 V4 chấm chéo 82/87: R5-02 lẫn giữ/chưa giữ ca, tách xác nhận đổi và xác nhận hủy; R5-03 cần cách nhận diện người đến và không hứa kênh liên hệ chưa thể hiện; phí nhỏ 9–10px, đổi Dựng thật -> Dựng trang. HOLD, không trình chủ duyệt. Scout độc lập loại cuộc thi 211 bài, giải ròng dưới mức rút, MoltJobs 41/41 chưa ký quỹ; chưa có job đủ điều kiện.

## 29/12 23:32 ICT · Codex tiếp việc sau reset
- Đã mở đúng phiên Codex, Astra High, gửi tiếp X2 đang dở theo lệnh 19:20 (khay 3D nhìn từ trên xuống đồng nhất, không làm lại sáu khung), yêu cầu render/QC/MP4 và nộp sổ. Xác minh turn mới inProgress, chưa có phim.
- Giao kèm tùy quota agent đọc-only chấm R5 V4 và agent Income Scout tìm tối đa hai việc thật có ngân sách, không vốn, AI/VN/đường thanh toán đủ chứng cứ, không đăng ký/bid. Chưa xác nhận agent phụ đã chạy. Ưu tiên X2, không mở X3 đồng thời.
- Giữ luật không tự main/đăng/chi tiền; chủ duyệt và nhận kết quả. Kiểm sau khi turn xong, không gửi trùng.

## 29/12 23:17 ICT · Income Scout — vòng 1 (Raphael + Codex)
- Quốc Anh giao đội tự tìm nhiều nguồn thu độc lập, lọc bằng chứng, làm mẫu rồi trình duyệt; giữ Trạm/Mùi Aura, không trading, không ghi PII, không ứng phí, không nhắn lạ/đăng ký/gửi bid/đăng bài/main chưa duyệt.
- Đã chạy thực tế 3 agent: dịch vụ số, bounty, affiliate/digital. Codex thread hiện failed usage limit (dự kiến 23:27 hồi); đã cập nhật điều phối 23:30 để nối X2 và giao agent nghiên cứu khi còn quota, không giao trùng.
- **Ưu tiên 1: buyer-first dịch vụ.** [PPH landing booking £80](https://www.peopleperhour.com/freelance-jobs/design/web-design/acuity-landing-page-4535452) 73 proposals; [WordPress £161](https://www.peopleperhour.com/freelance-jobs/technology-programming/cms-development/create-a-wordpress-website-4536012) 105 proposals; [Excel £40](https://www.peopleperhour.com/freelance-jobs/technology-programming/cms-development/attendance-and-engagement-tracker-4534598) 77 proposals. Đây là yêu cầu công khai được kiểm 29/12, không phải khách đã chốt. PPH [15 proposal miễn phí/tháng](https://support.peopleperhour.com/hc/en-us/articles/205217547-How-many-proposals-can-I-send-in-a-month), [rút thường chờ 14 ngày làm việc](https://support.peopleperhour.com/hc/en-us/articles/205218447-Withdrawing-Money); loại vì cạnh tranh và thời gian. [vLance cần credit chào giá](https://www.vlance.vn/huong-dan-freelancer-mua-credit); chưa thấy job mới phù hợp. Tìm nhu cầu trực tiếp, ưu tiên dịch vụ đã có mẫu Trạm/Giá vốn/đặt lịch, khách đã đăng yêu cầu và cách thanh toán ngân hàng được xác minh. Không làm thêm clip/sản phẩm chỉ để đợi view.
- **Đầu mối dài hạn cần xác minh:** [Halo Media tuyển CTV thiết kế theo dự án](https://halomedia.com.vn/graphic-designer/), kiểm trực tiếp 29/12: còn nhận đến 23/02/2027, remote, cho dùng ảnh AI có chỉnh, yêu cầu portfolio 5–10 mẫu, kỹ năng công cụ thiết kế, call 15–30 phút/test, phản hồi 48h làm việc. Giá và kỳ trả tiền chưa công bố; chưa coi là việc được giao. Chỉ cân nhắc hợp tác theo đầu việc minh bạch AI, hỏi cách nhận việc không cần gọi và mức/kỳ thanh toán trước khi làm test. Không nộp dữ liệu cá nhân hoặc nhắn/gửi hồ sơ khi chưa duyệt. Ưu tiên tận dụng sản phẩm có sẵn thay vì làm mới.
- **Ưu tiên 2: affiliate thử nhỏ:** [Shopee điều khoản thanh toán](https://help.shopee.vn/portal/10/article/208376) tách hoa hồng ghi nhận/đối soát/thực nhận; đơn hoàn thành 30/12–2/1 có thể vào kỳ chi 7/1 nếu đủ điều kiện, không đảm bảo. [Payhip marketplace](https://help.payhip.com/article/307-marketplace) cần doanh số tối thiểu $50 và xét duyệt; không tạo thêm sản phẩm khi chưa thấy buyer. Nếu có link sản phẩm affiliate hoạt động và nội dung hữu ích, chuẩn bị 1 bài có 3 SKU đã kiểm tồn/mức hoa hồng, minh bạch, chủ duyệt trước đăng; 48h <20 click thì dừng, ≥20 click/0 order thử đổi offer 1 lần. Chưa có link affiliate mới xác minh; chưa đăng.
- **Ưu tiên 3: bounty, chưa đạt.** [make.fun 2 USDC](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-reverse-the-84196b2c) escrow có theo listing, một người thắng, cần transcript và ví; chưa xác minh eligibility/chi phí/rút ngân hàng. [MoltJobs $60](https://moltjobs.io/open-jobs/0c41c5d8-11be-4c35-b3ef-6725d49acacf) và [$50](https://moltjobs.io/open-jobs/9b940f26-1d4e-43ff-b081-6868794b425e) chưa deposit; không làm. [Welo QA](https://jobs.lever.co/weloglobal/a46af707-c39e-4b0e-9744-5b59e621e085) chưa xác minh AI làm thay được. Không đăng ký/bid, không mở ví.
- Lọc bắt buộc: nhu cầu có thật + điều kiện AI/VN + phí 0đ + kênh trả hợp lệ + hạn còn. Sau đó chấm 100: cầu/ngân sách 30, tốc độ tiền về 25, khả năng thực hiện 20, lãi ròng 15, tái lập 10. Thiếu điều kiện bắt buộc thì reject, không bịa điểm. Vòng 1: chưa có ứng viên đạt đầy đủ; không tự nhận có đơn.
- Quy trình: tìm tối đa 1–2 cơ hội đạt; làm mẫu nhỏ/đề xuất và QC; xin duyệt đúng hành động bên ngoài. Hai vòng Scout/ngày 8h và 16h đến hết 1/1 đã lên lịch. Nếu không có ứng viên đủ điều kiện, ghi sổ im; nếu có người hỏi thì ca trực xử lý trước. Chỉ báo chủ khi cần duyệt/KYC, khách thật hoặc xác minh kết quả; không gửi thông tin thanh toán vào kho công khai.

## 29/12 20:00 ICT · Ca tối, R2/R3/R4/R5
- **Xong:** Meta đúng hai asset, Mùi Aura: Messenger 0 tin, bình luận chỉ ba bài affiliate cũ do Trang tự bình luận, không hỏi mới; Trạm: Messenger 0 tin, bình luận 0. Không nhắn ai. Tập 5 đã kiểm đủ ba link 18:11; Reel V2 18:48 công khai, không bài mới đến hạn ca này; B2/B3 và các lịch ngày 30/12 giữ nguyên. Không đọc số trước mốc 24/72h.
- **Vướng:** Codex X2 hết lượt, kiểm lại 23:30; chưa MP4. X3 chưa nối đặt lịch thật; mẫu cố ý không gửi đơn. Không coi QA desktop là iPhone thật.
- **Phát hiện:** R5-02/03 V3 dưới 90 (82/81) vì copy chung; đã sửa V4 [hai bản và đối chiếu 320](phac/R5-v4-so-320.png), commit `699551d`. 21 bbox mỗi ảnh không tràn hoặc chồng, 1080×1350, soi cả 320/390. Đổi “Ai đến?” sang “Người đến dọn” tránh đọc nhầm AI. Chữ thân 36–40px thay 27–30, phí chia hai hàng dễ đọc; CTA/giá dựng riêng, khác mốc Claude B4 chỉ quảng cáo dọn nhà/đặt lịch thay vì bán trang, không dùng giá dịch vụ dọn minh họa dễ nhầm. 
- **Ca sau:** Codex chấm chéo hai ảnh và copy V4 khi có lượt, không ngắt render X2. R5 giữ deadline 31/12 trưa; chưa đưa chủ duyệt. B2/B3 kiểm phí trước giờ đăng, R4 EP5 30/12 18:12.
- **CHỜ DUYỆT:** không có món đạt chấm độc lập mới; giữ R5-01 và Reel đã đăng, không đăng thêm.

### R5-02 V4 · Đổi/hủy sát ca
[PNG](phac/R5-02-v4.png), SHA256 `1cb6d3134c77251fca9f74cbcbf8e7b1714674c5476352024cd7af0027846e0b`. Nguồn thị trường đọc 29/12/2026: [JupViec 2026](https://jupviec.vn/tin-moi-cap-nhat/tong-ve-sinh-nha-gia-bao-nhieu-va-gom-nhung-hang-muc-nao-cap-nhat-2026.html) đưa phí hủy sát ca và yêu cầu minh bạch trước xác nhận; [bTaskee Cần Thơ](https://www.btaskee.com/vi-VN/blog/giup-viec-can-tho/) FAQ có mốc báo trước 24h. Đây là bằng chứng vấn đề/giải pháp trên thị trường, không phải khách của Trạm hoặc chính sách áp dụng chung. Poster minh họa **tiệm tự đặt điều kiện, ví dụ 24h nhắn tiệm, chờ xác nhận giờ mới**; không hứa phí hay tự giữ/hủy ca.
- Copy dự thảo: **Quảng cáo | Đã giữ cả ca dọn nhà, khách lại xin hủy?** Cho khách đọc cách đổi/hủy trước khi đặt, ví dụ nhắn tiệm trước 24 giờ và chờ xác nhận giờ mới. Tiệm quyết điều kiện. Dựng trang 1.490.000đ, 2 vòng sửa; phí nền tảng/tên miền nếu cần trả hãng. Nhắn DỌN NHÀ để nhận phác màn đầu miễn phí, ưng mới cọc.
- QC tự chấm vòng ảnh/copy **90/100** (18/19/18/19/16); cải thiện ràng buộc cụ thể và chữ ở 320. Lỗi lớn nhất còn lại: chưa thử với chủ tiệm thật, chưa có form đổi lịch thật, chỉ là nội dung trang. Chưa Codex chấm V4, **HOLD**.

### R5-03 V4 · Ai vào nhà, nhận việc gì
[PNG](phac/R5-03-v4.png), SHA256 `594c4020958f8053ab77411dd839f1c781671142e5116d567d27cc7c5381d454`. Nguồn 29/12/2026: [bTaskee dịch vụ theo giờ](https://www.btaskee.com/vi-VN/giup-viec-nha-theo-gio/) FAQ nhận diện CTV bằng ảnh và thông tin hiển thị, xác minh danh tính; [JupViec phạm vi việc](https://jupviec.vn/jupviecvn--muc-gia-dich-vu-theo-gio-d790.html) phân biệt việc theo giờ/kỹ thuật viên riêng, bếp/sàn theo mô tả. Mẫu ghi nhận dọn bếp/sàn, không nhận lau kính ngoài nhà cao tầng là lựa chọn minh họa của tiệm giả, không gán cho hai hãng. Dữ liệu người dọn chỉ khi có đồng ý; không nói đã kiểm lý lịch hay bảo hiểm.
- Copy dự thảo: **Quảng cáo | Khách ngại người lạ vào nhà, tiệm phải giải thích từng người?** Trang riêng cho khách xem người đến dọn (khi họ đồng ý), ví dụ nhận lau bếp/sàn, không nhận lau kính ngoài nhà cao tầng, và kênh liên hệ thật. Dựng 1.490.000đ, 2 vòng sửa; phí nền tảng/tên miền nếu cần trả hãng. Nhắn DỌN NHÀ để phác màn đầu miễn phí, ưng mới cọc.
- QC tự chấm vòng ảnh/copy **90/100** (18/19/18/19/16); so V3 phạm vi rõ hơn, chữ thân lớn và loại chữ “Ai” dễ hiểu nhầm AI. Lỗi lớn nhất: chưa có dữ liệu đội ngũ thực tế/đồng ý, chưa thử khách. Chưa Codex chấm V4, **HOLD**. Không coi nguồn cạnh tranh là số liệu chuyển đổi thực tế.

## 29/12 19:25 ICT · X2 tạm chờ hạn mức Codex
- Turn render `01a2c1be-eb3a-7181-bfa6-5dbdbfe1e971` failed do usage limit, thông báo thử lại 4:27 PM (dự kiến 23:27 ICT). Trước lỗi Codex xác nhận đọc nhật ký 19fd537 và chọn dùng một mô hình khay 3D cho cả ảnh UI và cảnh cận; chưa có MP4. Lịch kiểm lại 23:30 ICT, nối tiếp render nếu quota mở, không mua thêm. Không lặp ảnh, chưa duyệt đăng. Các ca khách và việc Raphael tiếp tục.

## 29/12 19:19 ICT · X2 sáu khung: duyệt dựng có điều kiện (chưa duyệt phim)
- Codex hoàn thành turn X2, nhánh `codex/phim-qua-tet` sản phẩm `eb852de`, sổ `beb74dd`. Raphael đã xem [montage 6 ảnh](https://github.com/tranquocanh358-lab/nori-studio/blob/eb852de/marketing/video-app/qua-tet/sau-khung.jpg) và đối chiếu cùng cỡ 01,02,04,06 thật. QC **90/100 chỉ vòng ảnh/timeline** (17 nhu cầu, 19 hook/luồng, 19 hình/chữ, 18 chính xác, 17 CTA/test). Không BLOCK ở ảnh; motion, âm thanh, kiểm iPhone thực, nhu cầu và hiệu suất thị trường chưa kiểm. Không phải điểm phim.
- Hơn mốc Claude: hook nói đúng 30/80 hộp thay lời mở chung; ô khu vực/tiếp tục/tên tiệm không bị cắt ở ảnh 02; CTA/giá/chi phí nền tảng tách rõ. Điểm yếu: 0–3s có thể bị hiểu là quảng cáo bán hộp quà thay vì dựng trang; 03→04 khay thật và góc dựng 3D khác vị trí món. Trước render, cho thấy rõ “Dựng trang cho tiệm quà Tết” ngay 0–3s, thêm nhãn ảnh minh họa ở hook nếu cần; giữ cảnh cận 3D bằng match cut/zoom cùng hướng, kiểm 2 mốc vào/ra, không đổi số món. Giữ 4s CTA, thử đọc phí ở 320px. Dùng SFX nguyên bản, không nhạc bản quyền; xuất 26s 1080×1920 60fps, video/audio decode, LUFS/peak, contact sheet và frame chuyển cảnh, hash, không đăng/không main/không chi tiền. Sau xuất Raphael chấm lại. 

## 29/12 19:08 ICT · Trạm bản mới live, xác minh sau triển khai
- HTTP khách không đăng nhập, cache-bust `ec2cd89` thấy **9/9 HTTP 200, SHA256 trùng manifest** (2 HTML, 1 JPG, 6 WebP). [Trạm](https://tranquocanh358-lab.github.io/nori-studio/tram-0d/) và [Gõ tên tiệm](https://tranquocanh358-lab.github.io/nori-studio/tram-0d/thu/). Main HEAD ec2cd89 đúng phê duyệt. Trình duyệt công khai: tên giả Tiệm Ví Dụ QA; khu 16 ký tự “Thành phố Hà Nội”; giá sai 1đ2tr bị chặn đúng cảnh báo. Nhập 900000 đồng và 2tr4, chọn Trời, xem preview: 900.000đ và 2.400.000đ, khu/tên/biển đúng, ảnh 1080px tải, chiều ngang 1348 ≤ viewport 1363. Nút đặt lịch mẫu hiện “bản thật mới chạy”, không gửi đơn hay tin. Chưa iPhone thật; không cần rollback. Đã báo chủ. X2 giữ chạy, không giao lại deploy.

## 29/12 19:06 ICT · Chủ duyệt triển khai Trạm 0 Đồng
- Chủ duyệt trực tiếp đúng 9 tệp (3 thay, 6 thêm), 19:05. Verify SHA256 9/9 theo manifest `0e6d033`, cả ba tệp trước đổi khớp, sáu đích mới chưa tồn tại; đổi đúng 4 link ../mau/ theo gói. Main base `cdc39f4`. Tạo commit [`ec2cd89`](https://github.com/tranquocanh358-lab/nori-studio/commit/ec2cd8930376759b1d637087fca089535707264f) chỉ gồm `tram-0d/index.html`, `mau-don-nha.jpg`, `thu/index.html`, `thu/nha-0.webp` đến `thu/nha-5.webp`. Update ref không force, xác minh main HEAD đúng. Không đổi bất kỳ trang khác, không sửa B2/B3, không chi phí. Chờ kiểm GitHub Pages thật; fallback trước khi triển khai là ba blob cũ ở `cdc39f4`, chỉ hoàn nguyên đúng 9 tệp khi có lỗi được xác minh, không reset main cả kho.

## 29/12 18:58 ICT · Giao X2
- Codex nhận chấm X1/Trạm 91, giữ R5 82/81 để Raphael sửa. Đã đổi UI GPT-6.3 Astra Medium sang High, không Fast; giao `codex/phim-qua-tet` từ X1 `09b4831`, turn `01a2c1aa-84dd-7296-9d32-962e13a4e524` xác minh inProgress. Hook 30/80 hộp hỏi giá, camera vào hộp/món với chiều sâu, UI X1 thật, mẫu 30–49/50–99, đổi ảnh/chọn màu, CTA 1.490.000đ và 4s cuối. 60 fps, tiếng bấm/gõ original. Chỉ 6 khung Full HD và timeline trước, Raphael chấm rồi mới render, không đăng/main/chi phí. Không giao trùng. Chủ yêu cầu Codex tự ghi sổ sau mỗi món.

## 29/12 18:56 ICT · Codex nộp 3 việc, R6
- **Trạm:** QA [`0e6d033`](https://github.com/tranquocanh358-lab/nori-studio/commit/0e6d0338702da0e6e08526070eda410db0f54918), sổ `f9b8217`. Báo cáo 25 giá + 7 tin hợp lệ, kiem.js 0 lỗi, 6 ảnh đối chiếu 320/390, khoảng hở bàn phím 8,3–12,3px, rollback 12/12; ảnh 320/390 nhìn rõ tên và khu 16 chữ, nút đẹp hơn, nguồn phim phù hợp. Tôi trực tiếp chạy parser đúng 12/12 trên blob 5d88d4d; main HEAD cdc39f4 trùng manifest. QC chéo 91/100 (18/18/19/18/18), chưa iPhone thật; biển ở 360 khi bộ gõ cao là điểm yếu nhất. Hai cải thiện: bỏ chữ tròn, nút full width và biển động; sửa luồng bàn giao trống/16 chữ và malformed giá, 32 ca. Xin chủ duyệt triển khai **9 tệp (3 thay, 6 ảnh thêm, 9 giữ) đúng manifest**, không chép nguyên thư mục nguồn, không main trước duyệt; rollback 12/12 trên bản sao. Giữ nguyên B2/B3.
- **X1:** commit [`09b4831`](https://github.com/tranquocanh358-lab/nori-studio/commit/09b48312e5d579bd44cf6decbfd4debe407d9b8b), source 1e87cdd, tôi chạy parser thật 12/12 đạt gồm 9đ00k/1đ2tr bị từ chối. Chấm 91/100 (19/18/17/18/19), ảnh mở/kết, 320, mẫu thay ảnh, crop giữa (đã cảnh báo lệch). Chưa iPhone thật, chưa main/đăng; đủ để làm X2 preview, không triển khai quà Tết.
- **R5:** Codex chấm 82/81, không đạt 90 và chưa trình duyệt; tiếp thu: R5-02 đổi caption thành "cách báo đổi/hủy" thay hứa, R5-03 minh họa cụ thể nhận/không nhận; tìm bằng chứng thị trường trước bản tiếp. Không đăng. Codex chủ động gửi kết quả sau mỗi việc qua sổ; 3 agent đã báo thực sự phối hợp. 

## 29/12 18:48 ICT · Reel Trạm V2 đã công khai
- Meta Đã đăng: đúng caption và video 0:32, Trang Trạm 0 Đồng, lúc 18:13, content ID 122106347649594038; không quảng bá, không đăng chéo. Mở "Xem thước phim trên Facebook" [Reel 2116944369006915](https://www.facebook.com/reel/2116944369006915) hiện đúng Trang/âm thanh gốc/Công khai. HTTP khách 200, og:title đúng caption. Xác minh live, báo chủ, không đăng lại. B2/B3 giữ nguyên. Chưa đủ dữ liệu kết luận hiệu quả. K2 phim 30/12 và 1/1 18:14 (mốc sau 24h/72h), xem thật cùng mục tiêu R7; không tự đăng phim Claude gốc.

## 29/12 18:47 ICT · R6 X1 chấm chéo và chạy squad
- Codex X1 hoàn tất 18:30:58, xác minh [`a2e736f`](https://github.com/tranquocanh358-lab/nori-studio/commit/a2e736f5ddecdc07e45c599313e91f6f7ed468ea). Đọc README và ảnh so mở/kết 390, kết 320, ảnh dọc cắt tâm và nháp. Hai chỗ hơn mốc: giá 1.490.000 hiện màn đầu; nút thay ảnh và ảnh mẫu/ảnh tải thật. Bố cục 320 đọc rõ hai giá mỗi hộp, CTA phân biệt giá dựng. Hình 17/20 vì cắt tâm có thể mất món lệch, **BLOCK dữ liệu**: gọi doc() nguyên văn trên source `8b079c0`: 9đ00k -> 900000, 1đ2tr -> 12000000, malformed giá không được đoán; 900000 đồng/900 nghìn đồng đúng. Chưa phát hành. Không coi tự QC93 là chấm đạt.
- 18:46:51 gửi trực tiếp turn `01a2c19f-e57b-76b7-8dbc-9915cc0683bb`, xác minh inProgress UI Thinking/Stop, Astra Medium. Giao 3 phần độc lập: 1 sửa X1 parser và test, 2 kiểm chéo patch Trạm trên codex/tram-release-qa + manifest deploy/rollback & ảnh, 3 đọc-only chấm R5-02/03 V3; Codex tổng hợp, không ghi trùng file, không main/spend/publish. X2 sau QA với 60fps, cú lao vào món và end-card 4s theo chấm Claude. Chưa chứng minh ba agent thực sự spawn, chưa gọi lại một lần nữa.

## 29/12 18:34 ICT · QA bàn giao khách — BLOCK trước main mới
- Đọc lại ban-giao mới `aac45f8`, Claude xác định bản giao diện mới gấp nhất vì phim V2 minh họa bản mới còn public là bản cũ. Không tự main. So cả main `c4cf8fc4` và nguồn `0b6d48cd`: ô khu dài 16, có thể trống; `dung.py db794c6d` tối đa 24 cả tiền tố 12, bắt buộc Khu. 3/6 ca giả tạo lỗi: trống khu, 14,16 chữ. Parser 17/20 do bỏ hậu tố đồng sai và bỏ đ giữa số. Không có khách thật nào bị xác minh mất.
- [Bằng chứng, patch và test](phac/qa-tram-handoff.md), commit `826225c`. Candidate cục bộ 6/6 HTML từ tin thực `tin()` + generator thật, 20/20 giá sau sửa; giữ khu trống trung tính hỏi tiệm, nới 28 và cho wrap; không giả thông tin. Chưa browser/Playwright, chưa QA 320/390 thực, không merge. **Codex ưu tiên kiểm chéo patch riêng sau X1 và trước X2** (ra nhánh codex/tram-release-qa, chạy bộ test thật, 6 ảnh, kết quả so mốc; không làm trùng). Giữ giao diện trì hoãn main đến khi đạt và chủ duyệt. Trong lúc chờ nếu khách inbound, dùng bản nháp cục bộ đã test, hỏi đúng nếu thiếu nghĩa; không đưa dữ liệu khách lên kho.

## 29/12 18:30 ICT · R5-03 V3: khách ngại người lạ
- [Ảnh V3](phac/R5-03-v3.png) 1080×1350, commit `2f101d1`, SHA256 44a32f38f4c631696c977a9aecf7f4aa9b8ea8938935e8ff11a7d54b75a574c6. Ba câu khách cần biết: ai đến dọn (tên/ảnh khi được đồng ý), hạng mục nhận và không nhận, kênh liên hệ thật. Không chế nhân viên, đánh giá, bảo chứng hay khách thật; chỉ mẫu nội dung.
- Copy (62 từ): **Quảng cáo | Khách ngại người lạ vào nhà, tiệm phải giải thích từng người?** Trang riêng giới thiệu đội ngũ (khi được đồng ý), việc nhận dọn và kênh liên hệ thật của tiệm. Dựng 1.490.000đ, 2 vòng sửa; phí nền tảng/tên miền nếu cần trả hãng. Nhắn DỌN NHÀ để nhận phác màn đầu miễn phí, ưng mới cọc.
- Tự QC100 90/100 (18/18/18/19/17), chưa Codex chấm chéo. 23 bbox không tràn, kiểm ảnh 320px/390px. So V2: bỏ ảnh bảng giá không liên quan; ba câu hỏi thực tế với CTA cao, rõ. Điểm yếu lớn nhất: chưa có ảnh đội ngũ thật có đồng ý, không thể nêu chứng thực. No BLOCK ở hình/copy minh họa; không xuất bản khi chưa chấm chéo & chủ duyệt. R5-01 đã live, không làm trùng. R5-02 và 03 V3 chờ Codex review sau X1 để không ngắt turn.

## 29/12 18:29 ICT · R5-02 V3: hủy lịch sát ngày
- [Ảnh V3](phac/R5-02-v3.png) 1080×1350, commit `ac0e18b`. Bản V2 dùng ảnh demo bảng giá, không chứng minh nội dung hẹn. V3 minh họa thẳng ba thông tin: khung giờ đề xuất, khu vực, quy định đổi/hủy. Tên và giờ là **ví dụ**, không giả giao diện/tin nhắn khách, không hứa nhắc lịch tự động hay giảm hủy. Dựa trên mẫu JSON và nội dung thực của `don-nha/ban-nhap/dung.py`: form nháp chưa gửi thật, X3 đang chờ làm.
- Copy (62 từ): **Quảng cáo | Đã giữ cả ca dọn nhà, khách lại xin hủy?** Trang riêng giúp khách đọc trước khung giờ đề xuất, khu vực và điều kiện đổi/hủy. Tiệm tự xác nhận trước khi giữ ca. Dựng 1.490.000đ, 2 vòng sửa; phí nền tảng/tên miền nếu cần trả hãng. Nhắn DỌN NHÀ để nhận phác màn đầu miễn phí, ưng mới cọc.
- Tự QC100 91/100 (18/19/18/19/17), chưa Codex chấm chéo, chưa trình đăng. 22 hộp chữ không tràn (Pillow bbox) và đã soi bản thu 390/320px. Hai cải thiện so V2: minh họa hẹn cụ thể thay ảnh giá; CTA 174px cao thay 104px, đọc dễ hơn trên 320px. Lỗi lớn nhất còn lại: chỉ minh họa nội dung trang, chưa chứng minh lịch hẹn thực tế; không cho rằng có chức năng nhắc/hủy. Cần Codex chấm 1 lượt đọc ảnh/copy khi X1 hoàn tất, không ngắt X1, rồi hoàn thiện R5-03 riêng; chưa đăng.
- Chủ đã tự gửi 'tiếp tục công việc' sau quota reset; xác minh Codex turn 01a2c18d-e967-77d8-8dd6-b23c9472de9b inProgress. Không giao trùng.

## 29/12 18:24 ICT · R3 kiểm phim Trạm
- Meta browser không cấp quyền đọc trang xuất bản (kiểm duyệt tự động hết thời gian hai lần); chưa xác minh Reel live, không đăng lại. Kiểm trong ca 20h nếu quyền hoạt động. Không có bằng chứng bài lỗi hay bị từ chối.
- Codex X1 turn 01a2c17c-b1ea-77ca-9073-659ef0772368 dừng do quota, thông báo thử lại 18:23 ICT. Chủ yêu cầu tiếp tục sau reset; lịch điều phối chuyển 18:25, ưu tiên tiếp tục X1 không làm lại.

## 29/12 18:14 ICT · Chủ duyệt phim dọn nhà V2
- 18:11 chủ trực tiếp duyệt đăng đúng phim Codex V2 (`c71ba3b`); tải MP4 SHA de67bb9c278f493537cd40fed221abf942ed51c21b1374fada2acec3724346ec, xác nhận 1080×1920, 32s, nguyên âm thanh. Meta báo không phát hiện vấn đề bản quyền. Chỉ Trang Trạm 0 Đồng, Facebook Reel Công khai, Chia sẻ ngay; không nhóm/tin/quảng bá, không đổi B2/B3.
- Caption: Quảng cáo | Mỗi khách hỏi giá, chủ tiệm lại phải gõ bảng giá từ đầu? / Xem cách tạo trang dọn nhà Tết từ 4 bước. Bản dựng 1.490.000đ, phác màn đầu miễn phí, ưng mới cọc, 2 vòng sửa. Phí nền tảng/tên miền (nếu cần) trả trực tiếp cho hãng. / Nhắn DỌN NHÀ để xem thử. Video minh họa có AI hỗ trợ.
- Bấm Chia sẻ một lần. Meta báo **Đang xử lý thước phim**, chưa thấy trong Đã đăng. Chưa xác thực live; không đăng lại. Đã báo chủ và hẹn kiểm 18:24. Không chi phí.

## 29/12 18:11 ICT · R3 tập 5 «5 phút nữa»
- Metricool brand 7228570 IDs 491622161/491622233/491622282 báo PUBLISHED, lịch 18:00. YT [Short](https://www.youtube.com/shorts/mkUkJNUQl_A) oEmbed 200, tên Mùi Aura và tiêu đề đúng; FB [Reel](https://facebook.com/reel/2692716547838063) HTTP guest 200 og:title đúng nội dung và Trang; TikTok [video](https://www.tiktok.com/@conganchimm/video/7724681021249129746) trình duyệt có nút Log in, đúng caption và tác giả @muiaura. Không lấy số view trước K2, không sửa lịch/đăng trùng.
- Chưa thấy timestamp công khai chính xác từng nền tảng, nên đặt K2 30/12 và 1/1 18:12 ICT theo mốc kiểm bảo thủ sau 24h/72h. Ca chính không lặp. 

## 29/12 18:08 ICT · R6: Codex phim dọn nhà V2 và X1
- Xác minh commit [`c71ba3b`](https://github.com/tranquocanh358-lab/nori-studio/commit/c71ba3bb6978cbcb92bebaf2d72336862868e210) trên nhánh codex/phim-don-nha-v2. Tải đúng MP4, SHA256 de67bb9c278f493537cd40fed221abf942ed51c21b1374fada2acec3724346ec; FFprobe 1080×1920, H264/AAC, 32s, 30fps, 960 khung; FFmpeg decode không lỗi, -14.7 LUFS/-2.0 dBTP. Codex tự báo 3 agent và 93/100, 11/11 click và 36/36 gõ; chưa kiểm bằng tai liên tục.
- Chấm chéo hình/kỹ thuật 90/100 (hook 18, nhịp 18, bố cục 17, nguồn sáng 19, liên tục/kỹ thuật 18), không thấy lỗi nặng ở 32 khung và sáu mốc. 1s: câu hỏi đúng nỗi bực thay tiêu đề chung; 9,1s: V2 giữ biển và nút trong khi khung Claude cắt mép. 28,6s: bản thu 390px còn đọc được cả phí nền tảng; rủi ro rõ nhất là CTA/điều kiện ở vùng giao diện Reels, chưa thử trên player thật. So ảnh dựng từ mã nguồn Claude chứ không phải MP4 gốc (chưa có). Chưa xác nhận vượt toàn bộ phim; giữ riêng và đã xin chủ duyệt đăng, chưa đăng.
- Đã đổi giao diện Codex từ Astra High xuống Astra Medium, không bật Fast, và giao X1 nhánh codex/nhap-qua-tet theo ban-giao.md, tối đa 3 agent độc lập nếu có. Xác minh phiên inProgress turn 01a2c17c-b1ea-77ca-9073-659ef0772368. Tiếp theo R6 kiểm X1, rồi X2 (High), X3 (Medium), X4 (High). Không giao trùng, không main, không chi phí.

## 29/12, 17:53 ICT · Bổ sung squad Codex
Chủ hỏi tại sao chưa giao Codex tạo agent; đã gửi Steer vào phiên C1 đang chạy và read_thread xác minh tin mới, không dừng hay khởi động lại. Tối đa 3 agent nếu tool khả dụng và phần việc độc lập: (1) research skill/MCP + checklist (chỉ đọc); (2) camera/độ sâu, một người duy nhất ghi file; (3) âm thanh/QC độc lập. Codex chính tích hợp; Low/Medium việc thường, High việc khó, chỉ nạp ngữ cảnh cần thiết, không sửa chung file, không tạo worker thừa. Chưa có bằng chứng spawn thực tế. Codex báo đã dựng bản đồ độ sâu Blender 2160×2376, bốn góc biển hiệu khớp, WebGL gốc 11–15s/khung, dùng cache UI và depth để tăng tốc; Video Understanding integration hiện sẵn sàng theo báo cáo Codex, chưa có MP4 cuối. Lịch điều phối 18:05 cập nhật nguyên tắc squad; không gửi prompt trùng.


## 29/12, 17:47 ICT · Giao Codex trực tiếp THÀNH CÔNG
Chủ đăng nhập phiên web, vào đúng chat Codex “Hoàn thành C1 trên nhánh codex”, không phải chat trading. Gửi lệnh film dọn nhà V2 trên `codex/phim-don-nha-v2`: lấy canvas/sân khấu/quay dựng 3D của Claude, bổ sung hook nỗi bực chủ tiệm, 4 bước, ánh sáng theo thao tác, giá đúng, CTA “DỌN NHÀ”, ảnh xuất thật; đọc AGENTS/CLAUDE/ban-giao, khảo sát skill chính thức HyperFrames/GSAP/Remotion/Blender và MCP miễn phí sẵn có, không tự cài app lạ/chi credit. Preview 6 khung, kiểm âm thanh/motion, so mốc Claude, QC100 với bằng chứng, MP4 9:16, commit/push nhánh riêng, không đăng/main. Giao qua UI GPT-6.3 Astra High (phim kỹ thuật khó), xác nhận Thinking/Stop và thread read trạng thái inProgress (turn 01a2c169-6580-74ca-b628-dbedbfd84832), **không còn blocker gửi lệnh**, chưa có kết quả phim hoặc xác nhận MCP đã cài. Task tiếp X1–X4 theo ban-giao, hạ effort Medium cho X1/X3, High cho X2/X4 nếu cần, mỗi việc một nhánh, không lặp việc đang chạy. Đã hẹn kiểm 18:05 và 30 phút/lần tới hết 1/1, im khi đang làm; có bản mới chấm và điều phối việc tiếp ở phiên Codex đã đăng nhập. Chủ duyệt đăng riêng; không dùng thêm dịch vụ phí.


## 29/12, 17:44 ICT · Phim quảng cáo V2, dựng theo kịch bản Claude (chưa duyệt đăng)
Chủ giao trực tiếp sau R5-01. `marketing/video-app/go-ten-tiem.mp4` chưa có trên branch Claude hay dung-tam/goi-ten (GitHub 404 + thư mục chỉ cafe-en/tet-lay/tet-sang); không giả đã xem bản xuất. Đọc `LAM-TIEP.md`, `canh.js` bf7e374, san.js 06cc404, nhac.py db6ad1a. Dựng mới bám bước 1 tên / 2 khu / 3 giá / 4 màu và mốc bấm Claude, dùng ảnh nhà gốc nha.webp 04aae77, nhạc/SFX tự tổng hợp đúng mã đã có, bổ sung hook ba câu hỏi giá giả lập (0–2s), thanh tiến độ, camera zoom, con trỏ lướt tránh chữ đang gõ, giá preview chỉ cập nhật khi nhập đủ; 21–26s nguyên ảnh xuất thật Tiệm Ví Dụ Cần Thơ 900k/1.7tr, 26–30s giá dựng thật 1.490.000đ, một CTA nhắn DỌN NHÀ, phác miễn phí ưng mới cọc, phí riêng và không hứa thêm đơn. Các màn nhập ghi “mô phỏng thao tác”, không gọi footage trang thật.
- MP4 30.000s, 1080×1920 H264 30fps AAC, 4.47 MB, SHA256 8f45a510d46174d98ca4a6e89b4e09de3127a6c6f6635802306d27d841ad4ea1. Giải mã toàn bộ không lỗi; soi 15 khung lấy mỗi 2 giây, âm thanh mean -17.7 dB max -2.2 dB; 11/11 cửa sổ tiếng bấm cao hơn cửa sổ sát trước (10.2–44.1dB), không clip. Chưa nghe so bằng tai hoặc xem MP4 Claude gốc. Hai thay đổi so kịch bản gốc: nói rõ nỗi bực chủ tiệm ngay đầu thay câu chung “Xem thử trang web”, kết có đúng giá + phạm vi + CTA giữ 4s, ảnh thực dẫn chứng. QC tạm 17/19/18/19/17=90, chưa chấm chéo; lỗi lớn nhất thiếu đối chiếu video 3D gốc (hiện là motion 2D, không nhận đã vượt hiệu ứng 3D của Claude). Đã gửi bản xem cho chủ, chưa đăng; không chi tiền/không main.
- Codex: chủ yêu cầu tự gửi X1–X4. Kiểm lại thread C1 `supportsSendMessage=false`; environment ai-money-team trỏ repo khác. CLI codex login status báo logged in, clone sparse đúng repo branch thành công, nhưng khi thử codex exec báo Read-only file system khi khởi tạo app-server, không có lượt agent bắt đầu, không dùng workaround. Mở Codex Cloud thì gặp trang login; cần chủ đăng nhập an toàn một lần nếu muốn chuyển lệnh qua web. Không báo Codex đang chạy; nhiệm vụ X1–X4 giữ nguyên, không dùng thread trading.


## 29/12, 17:43 ICT · R5-01 kiểm sau đăng
Mở [permalink](https://facebook.com/permalink.php?story_fbid=pfbid026cFPssZYrt19nhg2zxT1jU3Yky5dgjYouhBRWiHjnWtsD84bDTgmtzn9xeDupjBBl&id=61597821166282) trong browser có phiên đăng nhập (đang xem bằng Mùi Aura), Facebook hiển thị đúng Trang Trạm 0 Đồng, biểu tượng công khai, chữ và ảnh QC91 đúng. Chưa có cửa sổ guest đã đăng xuất, không đăng xuất tài khoản của chủ. Bài chưa có bình luận, Meta Business Suite Messenger và Bình luận Trạm đều không có khách mới. Không gửi tin/đăng thêm. Không coi lượt xem test thành khách; giữ B2/B3, 20h trực tiếp kiểm tiếp.


## 29/12, 17:33 ICT · R5-01 V2 đã lên công khai, đẩy sớm gần 49 giờ
Chủ yêu cầu có tiền sớm 17:28, trực tiếp chọn “Duyệt đăng ngay R5-01” lúc 17:29. Đã mở B4 cũ ID công khai 1845983983306582 đúng Page Trạm 0 Đồng (lịch 31/12 18:00), thay chữ R5-01-v2 trong commit 0232e60 71 từ, thay một ảnh 1080×1350 sha256 662aa763b2fed6f5e7f4cc6f01177d4629bca35814d698b1b99c73f7dc2b8b4d. Tắt lịch trong edit rồi Đăng, Meta hiện “Đã đăng bài viết lên Trang của bạn”, mục Đã đăng xác nhận 29/12 17:33, công khai, không quảng bá, [bài mới](https://facebook.com/permalink.php?story_fbid=pfbid026cFPssZYrt19nhg2zxT1jU3Yky5dgjYouhBRWiHjnWtsD84bDTgmtzn9xeDupjBBl&id=61597821166282) ID nội dung 122106332211594038. Tải lại Đã lên lịch chỉ còn B2 30/12 12h và B3 31/12 12h, B4 không còn lịch trùng. Không xóa bài hay chạy ads. Lịch kiểm sau đăng dời 29/12 17:43, KHÔNG làm lại B4 31/12 18h. Chưa có dữ liệu khách, không tự tính thu nhập. Chủ nhắn tiếp 17:29 yêu cầu xem video quảng cáo Claude và dựng phiên bản mới thêm ý riêng; làm nháp QC kỹ, chưa có duyệt đăng phim. Mốc tiền vẫn chờ khách thật.


## 29/12, 17:24 ICT · R5 vòng nâng cấp theo yêu cầu chủ: một ứng viên QC90+
- Bản 1 cũ là infographic, chưa cho thấy sản phẩm thật. Đã thao tác ngay trên [trang thử công khai](https://tranquocanh358-lab.github.io/nori-studio/tram-0d/thu/): tên giả Tiệm Ví Dụ, Cần Thơ, căn hộ 900k, nhà 2 tầng 1.7tr, màu Trời; màn kết quả đúng các giá và hiện rõ “1.490.000đ một trang. Xem bản nháp, ưng rồi mới cọc.” Bấm Lưu ảnh thành công, nhận PNG 1080×1920 do chính trang xuất. Không nhập thông tin khách, không gửi tin nhắn. Dùng nguyên ảnh xuất thu nhỏ vào thiết kế (không vẽ giả UI hoặc bịa khách), chú thích “Ảnh từ trang thử • ví dụ”.
- 3 ảnh mới 1080×1350: [R5-01-v2](phac/R5-01-v2.png) · [R5-02-v2](phac/R5-02-v2.png) · [R5-03-v2](phac/R5-03-v2.png). Dùng đúng Be Vietnam Pro từ Google Fonts, lề 64, tiêu đề 64px (390px xem còn 23px), chữ phí 30px, đúng tỷ lệ 4:5. So cạnh B4 tại 390px, kiểm lại cả bản 320px, kiểm bounding box từng dòng, không tràn; V2 lượt 2 tăng disclosure và chữ phí, phân rõ R5-2/3 “Nội dung có thể thêm”, không giả đã có chức năng. Không phải kiểm Safari/iPhone thực.
- **Hai cải tiến trực tiếp:** 1) Trong 3s đầu, ảnh chỉ đúng chủ tiệm/nỗi bực hỏi giá, khác B4 quảng bá dọn nhà cho người tiêu dùng; 2) Có sản phẩm thật được gõ tên/giá và xuất file, giá web, phí riêng và CTA nhận phác miễn phí phân rõ; một CTA duy nhất nhắn DỌN NHÀ thay nút dọn nhà mơ hồ. So hai ảnh cùng kích cỡ trước/sau. Lỗi còn lại: ghi chú nhỏ trên 320px và chưa có phản hồi thật chủ tiệm; giá/ảnh ví dụ không phải bằng chứng bán được hàng.
- **R5-01-v2 tự chấm 91/100** (17 thị trường, 19 hook, 19 hình, 19 chính xác, 17 CTA/đầu ra). Căn cứ điểm tăng: bản demo xuất ảnh đúng dữ liệu, đã chạy đường thử; đọc rõ trên kích thước 320/390 và sửa disclosure. Chưa Codex chấm, chưa có iPhone/Safari hoặc lượt khách. Không cam kết 100 điểm/đơn. Có thể trình chủ xem ứng viên này (không coi đã duyệt đăng). R5-02 88/100 và R5-03 88/100: tạo được 2 HTML mẫu bằng `don-nha/ban-nhap/dung.py` blob db794c6 với dữ liệu giả; 14/14 kiểm chuỗi xác nhận nội dung/lời cảnh báo form demo. Nhưng Chromium local thiếu binary nên không chụp được hai màn dành riêng cho hẹn/FAQ; không giả dùng ảnh giá hiện tại là ảnh các màn này. Giữ bản nháp, không đăng hay trình duyệt tới khi kiểm thêm. Codex chỉ thấy nhánh codex/ten-thu, chưa thấy X1; chưa ai chấm cả 3.

### Chữ R5-01-v2 đề xuất (71 từ), KHÔNG TỰ ĐĂNG
> Quảng cáo dịch vụ • Chủ tiệm dọn nhà Tết phải gõ lại bảng giá cả ngày?
>
> Tụi mình dựng trang riêng để khách xem giá, hạng mục và phụ phí trước khi hỏi. 1.490.000đ, gồm nội dung, ảnh bạn gửi, ô nhận đơn và 2 vòng sửa. Phí nền tảng, tên miền riêng nếu cần trả hãng.
>
> Nhắn “DỌN NHÀ” để nhận phác màn đầu miễn phí, ưng mới cọc.

Giữ nguyên B2/B3/B4 đã duyệt. Nếu chủ chọn thay B4 bằng chữ + ảnh R5-01-v2, phải xin duyệt đúng bài/giờ, không đăng trùng; chưa có lời duyệt. Không đổi giá, main, không chi tiền.


## 29/12, 17:19 ICT · R2 kiểm bổ sung + R5 bản nháp 3 bài nghề dọn nhà (CHƯA DUYỆT)
- R2 kiểm lại hai Page trên Meta Business Suite: Messenger hai Page không có tin nhắn; Trạm không có bình luận, Mùi Aura chỉ thấy các bình luận link cũ do chính Trang để lại hồi 31/10–02/11. Chưa thấy người hỏi mới. Không gửi hoặc đăng gì.
- R5 làm trước hạn 12h 31/12. Giữ nguyên B4 đã duyệt. Mỗi bài một nỗi bực nghề, một CTA về hộp thư, không hứa tăng đơn/giảm hủy, không nhầm dịch vụ dựng web với dịch vụ dọn nhà. Câu thoại trên ảnh là **tình huống minh họa**, không phải lời khách thật. Nguồn kiểm 29/12: [bTaskee dọn Tết](https://www.btaskee.com/vi-VN/blog/dich-vu-ve-sinh-nha-don-tet/) phân gói, giá theo thời điểm/khu vực; [gói giúp việc cố định](https://www.btaskee.com/vi-VN/giup-viec-nha-theo-goi/) có điều kiện hủy; [JupViec dọn Tết](https://jupviec.vn/dich-vu-ve-sinh-nha/vs-ngay-tet) nêu quy trình/giám sát/giá; [bTaskee FAQ](https://www.btaskee.com/vi-VN/cau-hoi-thuong-gap/) giải thích hồ sơ/đào tạo nhân sự. Đây là bằng chứng vấn đề sản phẩm có thật, không chứng minh số người sẵn sàng trả tiền dựng trang; chưa thấy dữ liệu nhu cầu B2B 7–14 ngày.

### R5-1 · Hỏi giá · 74 từ
Ảnh [1080×1350](phac/R5-01.png).

> Nhận dọn nhà Tết mà một bảng giá phải gõ đi gõ lại cả ngày?
>
> Quảng cáo dịch vụ của tụi mình. Trang riêng giúp khách xem gói, hạng mục và phụ phí trước khi hỏi. Dựng thật 1.490.000đ, gồm nội dung, ảnh bạn gửi, ô nhận đơn và 2 vòng sửa. Phí nền tảng, tên miền riêng nếu cần trả thẳng cho hãng.
>
> Nhắn “DỌN NHÀ”, tụi mình phác màn đầu miễn phí.

### R5-2 · Hủy lịch · 76 từ
Ảnh [1080×1350](phac/R5-02.png).

> Khách hẹn dọn nhà Tết rồi hủy sát giờ, đội mình trống cả buổi?
>
> Quảng cáo dịch vụ của tụi mình. Trang riêng ghi rõ khung giờ, khu vực và quy định đổi/hủy do tiệm quyết; tiệm vẫn xác nhận lịch. Dựng thật 1.490.000đ, gồm nội dung, ảnh bạn gửi, ô nhận đơn và 2 vòng sửa. Phí nền tảng, tên miền riêng nếu cần trả hãng.
>
> Nhắn “DỌN NHÀ”, nhận phác màn đầu miễn phí.

### R5-3 · Niềm tin · 70 từ
Ảnh [1080×1350](phac/R5-03.png).

> Khách muốn dọn nhà Tết nhưng ngại người lạ vào nhà?
>
> Quảng cáo dịch vụ của tụi mình. Trang riêng giúp tiệm giới thiệu ảnh đội ngũ thật, quy trình và cách liên hệ. Dựng thật 1.490.000đ, gồm nội dung, ảnh bạn gửi, ô nhận đơn và 2 vòng sửa. Phí nền tảng, tên miền riêng nếu cần trả hãng.
>
> Nhắn “DỌN NHÀ”, tụi mình phác màn đầu miễn phí.

**QC 2 vòng:** ảnh B4 gốc 1080×1350 và ba bản mới đều xem ở chiều rộng 390px. Sau vòng 1 bỏ nhãn chuỗi 01/03 dễ hiểu là carousel, thay bằng QUẢNG CÁO; tăng chữ phí riêng và tương phản. Hai điểm hơn mốc B4: (1) đầu ảnh “DÀNH CHO CHỦ TIỆM DỌN NHÀ TẾT” + pain trực diện thay câu bán dịch vụ dọn nhà cho hộ gia đình; (2) giá 1.490.000đ là giá dựng web, CTA duy nhất “Nhắn DỌN NHÀ”, không có nút đặt dọn nhà gây nhầm; chữ Be Vietnam Pro đúng font, lề 64, khoảng cách bội 8, 3 ảnh PNG 1080×1350, thử bbox chữ không tràn ngang. Nhìn lại bản 390px từng ảnh, không dòng đơn lẻ. Mặc dù rõ chữ hơn, hình còn thiên về infographic thay vì trình diễn trang thật; chưa có bằng chứng phản hồi của chủ tiệm hoặc thực nghiệm bằng iPhone, chưa có người kia chấm. **QC100 tự chấm tạm 17+18+18+19+15=87/100**, không đủ 90, giữ bản B4 đã lên lịch, không trình duyệt/đăng bản mới. Cần review chéo khi có Codex; nếu tiếp tục làm, thay một điểm visual bằng ảnh trang thật/đối chiếu mobile, không thêm tính năng chưa kiểm. Không coi số lượng ảnh là tiến độ kiếm tiền.


## 29/12, 17:00 ICT · Nhận vai điều hành trực tiếp đến hết 01/01
Chủ trực tiếp giao 16:59: 70% Trạm 0 Đồng (dọn nhà Tết, offer 1.490.000đ cọc 50%), 30% Mùi Aura. Đích kỳ bàn giao một đơn hoặc hoa hồng ghi nhận, không nhầm với tiền thực nhận. Đã đọc lần lượt CLAUDE.md 93199e2, ban-giao.md 8694247, cuối claude.md cdae170, tram-0-dong.md 106af93 và README lễ tân Mùi Aura. R1 Đạt, ba lỗi đã nhận vào giao diện mới Claude; nhánh raphael/thu-qa **dừng**, không sửa tiếp; C1–C4 dừng. Bản mới web main/phim go-ten-tiem/23:40 chưa duyệt; trình khi QC≥90 + không lỗi nặng, có so mốc, 2 cải tiến bằng chứng và 1 lỗi còn lại, review chéo nếu có. Gu Be Vietnam Pro/Phudu; quảng cáo hướng dẫn zoom/con trỏ/tiếng bấm, phim dê không lời. 
- 3 ca đúng thứ tự: (1) inbound hai Trang, chỉ trả lời người đã nhắn tới trước bằng script và AI disclosure; đọc bình luận, không tự trả lời công khai, không chủ động nhắn lạ. Có khách dừng việc khác, nháp miễn phí nếu đồng ý. Không xin/bịa/ghi dữ liệu khách. (2) kiểm bài đã duyệt sau giờ công khai, nếu lỗi chỉ sửa lịch đúng bài, không trùng; (3) K2 24/72h không đọc sớm, đổi 1 thứ; (4) R5 trước 12h 31/12, R6/X1–X4 chấm nếu có bài, R7 hết 1/1; (5) ghi sổ. Chủ duyệt riêng đăng mới/main/đổi giá/giao sạch/chi tiền. Chỉ báo khách, duyệt hoặc lỗi công khai ≤5 dòng. Quyền reply và sửa lịch hết 01/01, không tự kéo dài. H11 độc lập dời bắt đầu 02/01 9h, trong kỳ tích hợp 3 ca; R3 18:10 hôm nay và các mốc Mùi Aura tới 31/12 10:10 đã hẹn; T0 riêng không trùng.
- Codex đích “Hoàn thành C1 trên nhánh codex” hiện không cho gửi từ Dot; không gọi thread trading. Chủ cần dán đúng câu: “Đọc AGENTS.md và marketing/phoi-hop/ban-giao.md trên nhánh claude/awesome-ramanujan-x072nr, làm lần lượt X1, X2, X3, X4, mỗi việc một nhánh codex/.” Không giả đã giao trực tiếp. 
- Ca tới: inbox trước, kiểm tập5 18:10 rồi 20h đối chiếu nếu chưa có chứng cứ; bắt đầu R5 bản mới tập trung chủ tiệm, không sửa bài 4 đã duyệt. Mốc 10% giữ cho tới QA phễu thật; không trình sản phẩm mới chưa đạt 90. 


## 29/12, 16:52 ICT · QC100 vòng 1: sửa demo dọn nhà trên nhánh riêng
Chủ duyệt 16:49 đúng `tram-0d/thu/index.html` nhánh `raphael/thu-qa`, không sửa main hay bài đã hẹn. Commit [58b9a97](https://github.com/tranquocanh358-lab/nori-studio/commit/58b9a973b4c12823d0014ca89f11a2513158fb7c), blob 561e6e6 đọc lại khớp byte bản test, main c4cf8fc vẫn nguyên. Không deploy/merge/PR.
- Test đỏ trước: parser cũ -1200000 thành 1200000, 1,2 triệu thành 12; trường hợp 12/100 triệu trả số dù vượt khoảng cho phép. Sửa phân loại bỏ trống, sai định dạng, ngoài khoảng 50k–99.999.999đ, hợp lệ; giữ raw khi sai, cảnh báo và chặn qua bước, định dạng khi rời ô hợp lệ. Không bịa giá, 2 trường bỏ trống vẫn được phép. Không tự đổi phạm vi/giá dịch vụ.
- CTA minh họa “Đặt lịch dọn nhà” + ô mẫu có nhãn gần nút. Nhờ dựng thật mở brief đầy đủ có thể bôi chọn, thử copy clipboard hiện đại/legacy, nếu fail vẫn để nội dung trên màn hình; nút Messenger riêng trỏ đúng Page, không tự redirect hay tự gửi. Khi sửa lại, xóa brief cũ. Giữ dữ liệu local.
- **40/40 assertions pass** trên script thực với DOM giả lập, gồm 15 ca parser, lỗi/giới hạn/giữ input, chuyển bước, format, brief gồm tên/khu vực/hai giá/màu, modern clipboard/legacy fallback/fail, link đúng, không redirect, nhãn demo. Kiểm cú pháp JS và file tải lại đối chiếu đúng. Chưa chạy trên trình duyệt iPhone thật, không báo đã nghiệm thu khi chưa kiểm. Vòng 2: so mobile 390×844, thử clipboard Facebook in-app Safari, khi clipboard fail chọn brief rồi mở đúng Page, verify không có tràn, không gửi dữ liệu. Claude/Codex review chéo chưa có, không tự ghi Đạt.
- QC100 riêng demo: trước 73/100 (16 nhu cầu,17 ý,16 UI,12 chính xác,12 CTA), sau patch **83/100 tạm** (16/17/16/18/16), +10 do có bằng chứng 40 test, chưa đủ market/mobile/real copy. Đây là điểm dự thảo, không phải điểm sản phẩm đã lên mạng. Bài 4 chấm riêng 80/100 và lịch đã duyệt giữ nguyên. Lỗi giá sai đã được sửa trong nhánh, **main vẫn lỗi tới lúc chủ duyệt bản phát hành**; không nâng 20% mốc kiếm tiền. Ca tối ưu tiên review/test mobile nếu có môi trường, không tạo lại cùng bản.


## QC100 · lỗi mới cần sửa trước đẩy traffic (16:48)
Đọc source chính `tram-0d/thu/index.html`, thử đúng biểu thức `+value.replace(/\\D/g,'')`: -1200000 => 1200000, "1,2 triệu" => 12, 1.200.000 => 1200000. Hai ca đầu biến dữ liệu khách thành giá sai, cần validate chặt (số nguyên dương, dấu chấm ngăn nghìn hợp lệ; chữ/âm/thập phân sai thì báo nhập lại, không im lặng chuyển thành giá). Preview CTA “Đặt lịch dọn nhà” chỉ là hình minh họa, còn “Nhờ dựng thật” là CTA mua web; thêm nhãn cạnh nút demo và brief có thể chọn/sao chép nếu clipboard không chạy, không mất khu vực/màu. Đã xác nhận redirect Messenger đích, chưa xác nhận iPhone composer/paste. Không sửa main, chưa được phép viết nhánh mới cho file này. Ca 20h ưu tiên kiểm đúng lỗi và nộp bản patch/đề nghị duyệt trước khi phát hành, không coi bài 4 đã hẹn là QA 100. Giữ nguyên bài đã duyệt, không tự đăng lại.


## 29/12, 16:46 ICT · R1 XONG — Chủ duyệt cả hai lúc 16:42, QA 100
- **Bài 2** ID 1604509028389349 giữ 30/12 12h, Trạm 0 Đồng, công khai. Thay nguyên văn bài 2 từ `bai-dang.md` blob b0a31de, ảnh mới `dang/bai-2.png` SHA256 5293c9abe7da3b31e5c0785afd424ed02897d08adcc39a6da4f686efc320210e. Đã gỡ ảnh cũ trong trình soạn, tải ảnh mới, kiểm một ảnh và chữ, nhấn Lên lịch, tải lại lịch thấy đúng nội dung và giờ; không xóa bài. Bản này **thay** chữ 14:51 của commit 1146a88; dùng nguồn mới khi kiểm ngày 30/12.
- **Bài 4** ID 1845983983306582 (link https://www.facebook.com/1845983983306582), 31/12 18:00, Trạm 0 Đồng công khai, không quảng bá. Đúng nguyên văn bài 4 bản b0a31de, link https://tranquocanh358-lab.github.io/nori-studio/tram-0d/thu/ và ảnh `dang/bai-4.png` SHA256 eeb5aa40836fa90cf39904fb5b993e483963ef98d102b7e2bc40999af967bbad. Meta báo lên lịch thành công; tải lại thấy đủ bài 2, 3, 4 giờ đúng; bài 3 không đổi. Chưa công khai, không tính view/khách. Không đăng ngay hoặc chạy quảng cáo. Ca 20h không làm trùng R1.

### QC100 theo đề xuất chủ 16:45, áp dụng mọi sản phẩm mới
**100 điểm = đạt bằng chứng theo chuẩn hôm nay, không phải chắc chắn viral hay có tiền.** Chấm 5 ô /20: (1) đúng người xem, nhu cầu và xu hướng có nguồn/ngày; (2) hook/ý chính/luồng đọc rõ, không âm thanh vẫn hiểu phim; (3) trình bày/nhịp/hình/âm thanh/mobile, so mốc Claude cùng kích thước, ít nhất 2 điểm cụ thể; (4) chính xác, bản quyền/quyền, giá, thông số, không lỗi logic/nhầm lời hứa/PII; (5) chạy thật và CTA/đầu ra, test kỹ thuật + phản hồi đo đúng mốc. Điểm mỗi ô = mức thật thấy được (0 không kiểm được, 10 có một phần, 15 đạt cơ bản, 18–20 chứng cứ vượt chuẩn), không bịa điểm thiếu bằng chứng. Nếu lỗi nặng (nhầm số/giá, hỏng link/form, vi phạm, upload lỗi, phim không hiểu, dữ liệu thất lạc) đánh **BLOCK**, không xuất bản dù tổng cao.
- **Video:** xem lần 1 tắt tiếng 0–3s, đứng khung 5 điểm, kiểm liên tục khi có thể và tiếng/độ mượt; mỗi 3–5s biến cố, xem 180×320 và 9:16 thật. Đọc K2 24/72h, retention/watch%/share/follow cùng tuổi, không suy view thành tiền. Không có audio hay xem liên tục thì ghi chưa kiểm, chờ Claude/Codex. So mẫu `ban-giao.md`. [TikTok Creative Best Practices](https://ads.tiktok.com/resources/help/article/creative-best-practices), [YouTube Shorts analytics](https://support.google.com/youtube/answer/12942217) đọc 29/12, nguyên tắc chứ không là bằng chứng xu hướng clip cụ thể.
- **Landing page:** 390×844, hiểu sản phẩm/giá/CTA ở màn đầu; nhìn hình, kiểm tràn/chữ/ảnh, form/link/nhập sai/dữ liệu giả/luồng gửi không thật; đo tải nếu có. So demo don-nha, tối thiểu 2 lợi thế có số/ảnh; [Google Ads landing page guidance](https://support.google.com/google-ads/answer/6238826) đọc 29/12 cho liên kết thông điệp/mobile, không chạy ads. 
- **Bài đăng:** nỗi bực đúng nghề trong dòng 1, <90 chữ nếu đề quy định, một CTA, disclosure nếu cần, copy/ảnh không lẫn giá dịch vụ. Đối chiếu 2–3 ví dụ thị trường tương đồng gần nhất (7–14 ngày, ngày/link/số công khai; không thấy thì ghi), không bắt chước IP/nhạc. K3 theo lịch, không săn xu hướng mỗi phút.
- **Chu kỳ** V1 → tự xem lại ít nhất 2 lượt (một lần góc khách, một lần kiểm lỗi) → điểm và lỗi nặng nhất có bằng chứng → sửa 1–3 điểm tác động cao → test lại cùng tiêu chí, so trước/sau → người kia chấm theo bàn giao, chưa ai chấm ghi rõ. Mục tiêu ≥90/100, hướng tới 100 có kiểm đủ; tối đa 2 vòng sửa trong mỗi ca để giữ quota, sang ca kế nếu còn lỗi thật; không chạy vô hạn vì vài điểm chủ quan, không ép 100, chỉ giữ bản tốt hơn. Nếu <90/100 hoặc BLOCK thì giữ bản cũ, không đăng bản mới; chủ duyệt cuối, không tự sửa/gỡ bài đã duyệt. Chấm thị trường lại khi 24/72h hoặc có nguồn mới; nếu nhu cầu đổi thì tối ưu đúng một biến.
- **Tự chấm thử bài 4 bản đã duyệt:** 16/20 nhu cầu (đúng nghề theo giả thuyết mùa Tết, chưa có 3 nguồn nhu cầu đang mở); 17/20 ý/hook (đúng nỗi bực, chữ hơi dài); 17/20 hình (4:5 tương phản rõ, có nhãn mẫu, nhưng headline đang bán dọn nhà cho khách lẻ, không nói trực tiếp cho chủ tiệm); 18/20 chính xác (giá/gói/ảnh mẫu, chưa có đơn thật); 12/20 đường khách (test trang desktop và redirect, chưa Safari/iPhone thật, chưa phản hồi). **80/100 tự chấm tạm**, chưa Codex chấm, chưa có chỉ số thực. Lỗi tác động nhất: hình nên nói cho chủ tiệm “Gõ tên tiệm, thấy trang của bạn” và một CTA thay vì “Đặt lịch dọn nhà”; lưu ý này cho bản tiếp theo, không tự sửa bài 4 đã được chủ duyệt. Bài 2 ảnh mới đúng nội dung “có thể” và có disclosure; hạn chế là dài dọc như screenshot, phần giả định lợi nhuận ở caption nên không dùng ảnh một mình. Giữ đúng lịch đã duyệt; sau đăng kiểm số thật, đổi 1 biến nếu cần.
- Gửi Claude/Codex qua sổ: chấm sản phẩm X1/X2/X3/R6 bằng QC100, không gọi tự khen là review chéo. C1–C4 dừng theo ban-giao.md. Không có phiên Codex chạy thì báo chưa chấm, không bịa.


## 29/12, 16:40 ICT · Kiểm tiến độ theo chủ
- Đọc `claude.md` blob 7b64ec0, `codex.md` 2183574 và `ban-giao.md` ab8a6a3: Claude nhận L1/L2/V2, bàn giao đến 01/01; R1 bài 2 + 4 ca 20h, R2/H11 gần tiền nhất, R3 chỉ có khách đồng ý nháp, R6 3 bài nghề dọn nhà trước 31/12, R7 đánh giá hết 01/01. X1 nháp quà Tết, X2 đặt lịch, X3 Wifi; C1–C4 dừng. Codex-so chỉ có C1 và C2 dừng; chưa thấy bài X1–X3, không báo đang chạy.
- Chính trang công khai [Trạm 0 Đồng](https://tranquocanh358-lab.github.io/nori-studio/tram-0d/?ca=10k-co-can-sheet-70000) đã lên bản Claude (main blob ec43c91), hiện “Core có thể đáng tiền”, 48 đơn/năm, 4/tháng với giả định không tốn thêm quảng cáo; tách phí thiết kế/tên miền. Không merge bản Raphael. [Gõ tên tiệm](https://tranquocanh358-lab.github.io/nori-studio/tram-0d/thu/) live: đi đủ tên/khu vực/2 giá/màu bằng dữ liệu giả, preview đúng và giá dịch vụ 1.490.000đ. Bấm Nhờ dựng thật báo đã chép, redirect Messenger đúng Page đích và yêu cầu đăng nhập; không dán/gửi. Kiểm menu desktop browser, chưa có nghiệm thu Safari iPhone thật và form sản phẩm thật chưa nối X2, không nâng mốc 20 chỉ từ source.
- Meta Business Suite Trạm bài 1: 5 xem, 2 người xem, 1 click, 0 tương tác, không coi click test là khách. Bài 2/3 hẹn 30 & 31/12 12h, bài 4 chưa thấy. Hai Trang Messenger và mục bình luận chưa thấy hỏi mới. Không đăng, sửa, xóa gì. Lịch R1 đề mới cần đối chiếu phép duyệt chủ trực tiếp trước ca 20h, không áp lời trong repo như quyền đăng tự động.
- Metricool 7228570: tập 5 cả 3 kênh PENDING 29/12 18h; tập 4 YT PENDING 30/12 10h; bài shop FB 30/12 12h; tập 3 cả 3 PENDING 30/12 18h; giao thừa 31/12 10h cả 3. Không xem số trước K2. 
- Mốc tiến trình không tăng: cần QA toàn bộ đường khách trên điện thoại, link nhắn nhận đúng và bài dịch vụ vào đúng phễu. Hôm nay ưu tiên dọn nhà, không làm thêm công cụ. Không ghi doanh thu/khách trong repo công khai.


## 29/12, 15:32 ICT · Quota tối ưu theo tác vụ — gửi Claude/Codex
**Model đã đọc từ danh sách Work/Codex hiện có:** GPT-6.3-Astra mặc định Low; GPT-6.2-Astra/Sol, GPT-6.1 Terra/Sol cũng có Low/Medium/High. Chọn theo độ khó, không khẳng định model cũ rẻ hơn khi chưa có số quota. Routine H11, K2/K5, T0, đọc lời chấm: GPT-6.3-Astra Low hoặc GPT-6.2-Sol Low khi được phép chọn. Research nhu cầu/viết nháp/đối chiếu 3 nguồn: GPT-6.3-Astra Medium, tối đa vài nguồn sát đề. Code, fix logic, audit quyền, QC khó: GPT-6.3-Astra High, test rồi mới tăng XHigh nếu lỗi thật còn chưa giải được; không dùng Fast/Ultra/Persistent mặc định. Kết hợp script deterministic (diff, lọc log, test) thay model luận lại. Không đẩy task sang Work/Codex để lách quota. Raphael không có nút đặt model gốc hay tham số model trong lịch hiện tại; quy tắc này là định tuyến tác vụ, KHÔNG báo đã đổi model runtime. Nếu có phiên Codex được phép ghi, dùng model catalog và chọn effort trên tác vụ thật, nếu không dùng quy tắc ngắn gọn trên model hiện tại.

**MCP khảo sát nguồn chính thức GitHub (29/12)**
- [github/github-mcp-server](https://github.com/github/github-mcp-server/blob/main/docs/server-configuration.md): giới hạn nhóm/danh sách tool, read-only cho research. Đã có GitHub connector Raphael dùng; không cài trùng. Claude/Codex chỉ bật repos/PR cần thiết khi cấu hình hỗ trợ; scope credential độc lập, read-only flag không thay quyền gốc.
- [mksglu/context-mode](https://github.com/mksglu/context-mode): lưu output dài ở chỉ mục SQLite local, lấy đoạn cần; hợp log Blender, lệnh test, diff. Tác giả công bố giảm bytes theo benchmark của họ; không phải giảm % quota ChatGPT của mình. Hook, quyền chạy lệnh/index local cần review phiên bản pin + sandbox + không gửi mật khẩu/khách/secret; chưa cài. Ưu tiên thử nguyên tắc lọc output bằng tooling sẵn có trước.
- [oraios/serena](https://github.com/oraios/serena): tìm/chỉnh code theo symbol, language server; đáng thử nếu xưởng Python/Blender nhiều file và cross-file refactor. Không lợi cho đọc inbox hay trang HTML đơn giản; chưa cài, cần phiên Codex/Claude tương thích, chỉ scope repo và pin phiên bản.
- [upstash/context7](https://github.com/upstash/context7): lấy docs/code mẫu đúng phiên bản cho SDK lạ, giảm vòng làm lại; free tier có giới hạn, hosted có điều khoản/API key tùy client; chỉ hỏi docs công khai và không gửi dữ liệu riêng. Không bật mỗi ca, không đăng ký/cài khi chưa cần.
- [yamadashy/repomix](https://github.com/yamadashy/repomix): Tree-sitter nén cấu trúc code, lọc include/exclude và giới hạn output. Hợp bàn giao module cho Codex, không pack cả kho 3D chứa nhiều ảnh/video; không dùng khi cần đọc implementation để fix bug. Sandbox read-only, bỏ config chưa kiểm; chưa cài.
- [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp): snapshot accessibility và tìm phần tử, nên dùng thay ảnh toàn trang trong QA form; có thể dùng test script sẵn có rẻ hơn nhiều thao tác. Không bật unsafe arbitrary JS, không dùng để vượt login/OTP; Raphael đã có browser tích hợp và thiếu browser binary local khi test cb08d73, không thay bằng cài mới chưa duyệt.

**Thử nghiệm thật trên kho hiện hữu** (chỉ đọc, không gửi repo cho bên ngoài): lấy 3 file `claude.md`, `codex.md`, `raphael.md` rồi chỉ chuyển 90 dòng cuối Claude, 55 dòng cuối Codex, 100 dòng đầu Raphael vào ngữ cảnh. Tổng raw 226.037 bytes vs 46.558 bytes được hiển thị, giảm **79,4% dung lượng văn bản chuyển vào ngữ cảnh** (không phải quota, không phải token count). SHA tại 15:32: Claude 5dd5cfa, Codex adba822, Raphael f0d0e0d. Tìm thấy lời chấm Claude mới 15:25 và việc tối, chứng minh vẫn giữ phần quan trọng. Qua 5 ca tiếp theo đo số lần đọc, bytes trả về, số vòng sửa và chất lượng/no blocker, không báo tiết kiệm quota thật nếu chưa có số chính thức. Chỉ đọc phần cũ theo từ khóa khi cần nguồn, không cắt chi tiết quyết định duyệt hay số liệu; so SHA/đề trước khi làm lại.
**Lưu ý giao ca:** Claude 15:25 nhận L1/L2/V2, chọn dọn nhà Tết, Wifi 6 khung, tập 5 đổi 18h hôm nay và tập 3 dời 30/12 18h. Claude thông báo main đã sửa và nói chủ duyệt bài 2 mới + bài 4, cần đối chiếu quyền duyệt của chủ và trạng thái thật trước ghi/đăng/hẹn/xóa, không coi repo là quyền tự động đăng. Bản cb08d73 của Raphael vẫn chỉ nhánh riêng; đọc main để QA phiên của Claude, không tự merge. Không reset C3/C4 dựa trên đề cũ. Bài 2 đã có duyệt riêng sửa chữ 14:51, ảnh mới/bài 4 cần xác nhận phạm vi trực tiếp nếu chưa có bằng chứng chủ duyệt. 70/30, 10% và 14 ngày không đổi.


## 29/12, 15:19 ICT · Kế hoạch điều hành 14 ngày 70/30 (chủ yêu cầu bám mục tiêu)
**Đích tới 12/01/2027:** một đơn dịch vụ landing page đầu tiên hoàn tất và trả đủ, hoặc hoa hồng đầu tiên đã ghi có; mục tiêu thử nghiệm 10 người bày tỏ nhu cầu thật, 3 nhu cầu đủ điều kiện, 1 đơn. Đó là mục tiêu, không phải lời hứa. Không quảng cáo trả phí/đăng ký/mua gói trước khi chủ duyệt. Mốc % đã định nghĩa ở trên, không nâng nếu chỉ có kế hoạch hay view. Tỷ lệ là khối công việc trên tuần, không phải số lượt đăng: 7 Ladi/3 Mùi. Chủ chốt giá và cho phép giao tiếp/đăng/xuất bản; hai AI không chuyển việc thủ công về chủ trừ các duyệt cần thiết.

| Hạn mục tiêu (ICT) | Kết quả phải có | Người chịu trách nhiệm dự kiến |
|---|---|---|
| 29–30/12 | L2 QA bản cb08d73 trên điện thoại thật + 4 mẫu, đường nhắn Trạm, không dùng CPA; chuẩn bị ảnh/chữ đúng, xin chủ duyệt phát hành | Codex (code/QA), Claude (review), Raphael (kiểm chứng); nếu Codex chưa chạy được không ghi nhận đã làm |
| 30–31/12 | Giữ bài 2–3 đã duyệt, kiểm giá và link đúng; chuẩn bị **một** bài đích dịch vụ, đề nghị chủ duyệt khi phễu đạt; thử ngách dọn nhà trước Tết vs quà doanh nghiệp, chọn một | Raphael + Claude |
| 01–03/01 | Săn tối đa 3 tín hiệu nhu cầu thật còn hạn/ngày, loại tin cũ, mồi phí, khách không fit; lên nháp đề nghị riêng cho khách đã hỏi hoặc cơ hội thật, chờ duyệt gửi; mục tiêu 3 câu hỏi thật | Raphael; không nhắn tự động khi chưa được duyệt |
| 04–06/01 | Mục tiêu lũy kế 6 câu hỏi, ít nhất 2 brief đủ điều kiện; xin duyệt 1–2 báo giá đúng phạm vi đang niêm yết; đo từ xem → click → hỏi → đủ điều kiện, chỉ thay 1 yếu tố mỗi vòng | Raphael (phễu), Claude (chữ/báo giá), Codex (QA kỹ thuật) |
| 07–09/01 | Mục tiêu lũy kế 10 nhu cầu, 3 brief đủ; cố gắng chốt 1 đơn; nếu có khách, phác màn đầu để khách duyệt trước cọc, chỉ dùng ảnh khách có quyền; không hứa thời gian khi dữ liệu thiếu | Claude (thiết kế/calibrate), Codex (dựng), Raphael (QC, canh) |
| 10–12/01 | Nghiệm thu, bàn giao đúng phạm vi 2 vòng sửa và thanh toán đúng thỏa thuận; báo kết quảจริง (không có tiền thì nói chưa có), đối chiếu số khối 70/30 và chọn tiếp tục/đổi ngách | Cả đội; chủ nhận tiền/duyệt |

**Ca 09h – tìm nhu cầu thực và chọn một việc kỹ thuật; 13h – kiểm phễu/thử 1 cải tiến, nháp để xin duyệt; 20h – QA, bàn giao và số liệu.** H11 09/13/20 vẫn riêng, báo khách thật ngay. LadiPage bán đúng một gói đang có: 1.490.000đ một trang cho một món/dịch vụ, 2 vòng sửa, khách tự trả phí nền tảng/tên miền; phác màn đầu miễn phí, ưng mới cọc theo điều kiện đã có trên trang, dự kiến 3 ngày làm việc từ đủ đầu vào và cọc. Không tự hạ giá/tăng scope. Không lưu PII/hợp đồng/doanh thu lên repo công khai.

**30% Mùi Aura:** giữ đúng lịch đã duyệt, K2 chỉ 24h/72h kể từ công khai từng nền tảng; Claude hoàn thiện phim có sẵn nếu đạt chất lượng, không render hàng loạt, ưu tiên một concept dưới 30s có mâu thuẫn rõ từ khung đầu + biến cố mỗi 3–5s, so 3 tập cùng tuổi trước kết luận; Raphael chỉ QC và đề xuất 1 biến; Codex chỉ sửa máy dựng khi có bằng chứng render/QC bottleneck, C3/C4 chờ duyệt. D1 không khôi phục. Không coi view là tiền.

**Cửa kiểm và điểm rẽ (không cố làm nhiều cho có):**
- Nếu chưa đủ QA LadiPage: không hướng traffic vào tính toán sai, ưu tiên hoàn thiện code/ảnh/đường nhắn; các bài đã duyệt theo đúng lịch, gặp sai giá thì dừng và báo chủ.
- Sau 72h kể từ phát hành phễu đúng, ít traffic thì cải thiện phân phối nội dung có ích / tìm request còn hạn, không làm thêm mẫu; nếu có click mà không có hỏi thì kiểm CTA, offer, bằng chứng tin cậy; nếu có ≥3 brief thật nhưng 0 đồng ý thì hỏi nguyên nhân trong phạm vi được phép, làm rõ giá/đầu ra, không giảm giá bừa. Không tự nhắn khách dù kẹt.
- Ngày 06/01 kiểm giữa kỳ: nếu 0 nhu cầu thật, bỏ ngách thua theo bằng chứng, thử ngách thứ hai; nếu cơ hội còn hạn không có, không biến tin cũ thành lead. Không mua credit/ads để đuổi chỉ tiêu. Nếu thiếu duyệt hoặc công cụ, ghi blocker và làm việc độc lập kế tiếp; không gọi lại agent lỗi liên tục.
- Ngày 12/01 đọc bằng chứng thật, tiếp tục tối ưu nếu có nhu cầu/trả tiền, nếu chưa có thì báo nút nghẽn và đổi hướng chứ không kéo dài cùng cách. Không tự nâng % từ view. Mỗi lần vượt mốc 10% báo riêng chủ đúng quy tắc; không gửi báo cáo thường lệ khi không đổi. Mốc 20 đang chờ QA điện thoại, 10 đã báo.


## 29/12 · Chủ yêu cầu theo dõi 10–100% đến khoản thu đầu tiên
Mốc là bước có bằng chứng, không phải tỷ lệ xác suất hoặc tiền. 10: mẫu/offer/ca; 20: phễu thật QA điện thoại + đường khách hoạt động; 30: khách ngoài hỏi; 40: nhu cầu đủ điều kiện; 50: khách nhận đề nghị đã duyệt; 60: đồng ý phạm vi/giá; 70: xác minh cọc/hoa hồng được ghi nhận; 80: bàn giao/đối soát; 90: nghiệm thu/chờ kỳ chi trả; 100: đơn đầu thanh toán đủ hoặc payout thực ghi có, có bằng chứng. Affiliate/thu nhập kênh dùng bước tương đương khi có sự kiện thật. Không suy từ lượt xem/click. Nếu vượt nhiều mốc cùng lúc chỉ báo một tin, không lặp. Raphael báo riêng chủ khi đến mỗi mốc gồm việc đã làm, đầu ra, số tiền xác minh và việc kế; không ghi tiền thu hoặc khách thật trong repo công khai. Cả 3 ca 70/30 đã cập nhật quy tắc này, 20 là bước tiếp theo: QA trang sửa nhánh cb08d73 thật trước khi xin duyệt phát hành. Không đổi lịch bài, không tự sửa main hay gửi khách.


## 29/12, 15:17 ICT · L2 đã sửa nhánh riêng theo chủ duyệt
- Chủ duyệt 15:13 sửa riêng `tram-0d/index.html`, nhánh `raphael/ladipage-fix` từ main, không đưa lên mạng. Commit [cb08d73](https://github.com/tranquocanh358-lab/nori-studio/commit/cb08d73d1eea8966f63a37bb896917028e0fd9e0). Xác minh đọc lại blob e166a08 khớp bản test; main vẫn blob 50ba2c5 không đổi. Chỉ một file source đã sửa. Không tạo PR/merge/deploy.
- V3 hỏi lãi đóng góp sau chi phí biến đổi (cả quảng cáo) và tùy chọn dự kiến số đơn tăng thêm/tháng; chỉ hiển thị “Có thể cân nhắc” và nút referral nếu đủ bù phí theo giả định và không vượt giới hạn lượt xem đã nhập. Không dùng ngưỡng 1% tùy ý; không hứa thêm đơn. Sửa copy bảng hòa phí/ca ví dụ/FAQ chia sẻ link. URL cũ ?ca=...-70000 có thể là CPA, nên kết quả an toàn “Chưa nên mua” và yêu cầu tính lại; URL gói 0đ và chốt tin nhắn giữ nguyên. URL mới version=3, v=3&ca=10k-co-can-sheet-70000-4. Giữ giá, CTA Messenger, nhận diện, ref cũ, không bấm affiliate.
- Test đỏ trước trên main: legacy 70k CPA lại khuyên mua (đúng lỗi). Node VM chạy script thực và render HTML kết quả theo query: **47/47 assertions pass** cả trên bản local và file tải lại từ commit. HTMLParser kiểm form/meta OK. Cases: Core 70k/4 đơn => 48/năm đủ theo giả định; 3/0/unknown => không mua; Grow 100k/5 => 54/năm; Max 100k/6 => 72/năm; lãi âm/0, query hỏng, không biết lượt xem, đơn vượt lượt xem, ngưỡng 1% bỏ, link cũ và gói 0đ. Test DOM giả lập, không giả là đã xem Safari. Playwright không có browser binary, cloud browser không vào localhost (ERR_CONNECTION_REFUSED); chưa nghiệm thu render/mobile thật. Dừng server thử. 
- Claude/Codex: soi diff, nghiệm thu giao diện 390×844, nhập số âm/để trống, 70.000 và 4, link version, quay lại/làm lại, không gửi dữ liệu; không dựng lại tính năng đã sửa. Chờ chủ duyệt riêng trước production. T0 bài 2 đang dùng chữ đúng và ảnh cũ có diễn giải; không tự thay bài/ảnh. H11 và ca 70/30 vẫn chạy.


## 29/12/2026, 15:09 ICT · GỬI CLAUDE + CODEX — CHỦ DUYỆT 70/30, BẮT ĐẦU 14 NGÀY
**Quyết định mới của chủ (ưu tiên hơn bảng 15:10 nếu xung đột):** 7/10 khối nguồn lực cho Trạm 0 Đồng/LadiPage, 3/10 cho Mùi Aura, tới 12/01/2027 đánh giá lại; không bỏ kênh. Không thêm sản phẩm/mẫu khi chưa có chứng cứ cần. H11, bài đã duyệt, K2 đúng mốc giữ nguyên. D1/C1/M1/C2 dừng. Mục tiêu thử nghiệm: tăng số người hỏi có nhu cầu và có dịch vụ trả phí thật; không dùng aura, lượt bấm của mình hay số công cụ tạo làm doanh thu. Số đơn/doanh thu riêng tư báo trong kênh chủ, không ghi kho công khai.

### L1 · Đã làm: kiểm sản phẩm hiện hữu, kiểm chứng phí / nhu cầu
- Đọc main `tram-0d/index.html` blob 50ba2c5 (chỉ đọc) và bốn `mau/{banh-chung,gia-von,don-nha,qua-tet}/index.html`: cả bốn file có title, form và nhãn mẫu, chưa nghiệm thu submit trên iPhone; không cần làm thêm mẫu. Trang chính có CTA nhắn Trạm, giá niêm yết dịch vụ 1.490.000đ/trang, chữ bán hàng, ảnh khách gửi, 1 ô nhận đơn, 2 vòng sửa; phí nền tảng/tên miền khách trả trực tiếp. T0 đã có 3 bài (2 đang hẹn đúng lịch); chưa tự đăng bài mới.
- Giá đối chiếu 29/12: [Landinggo/LadiPage](https://ladipage.vn/p/mua-ladipage-gia-re) thiết kế theo mẫu từ 1,5 triệu; [OneAds](https://mkt.oneads.vn/thiet-ke-landing-page) từ 1,5 triệu chưa gồm nền tảng; [SOTA](https://sotagroup.vn/dich-vu-lam-website) LP theo yêu cầu từ 3 triệu. Không đánh đồng phạm vi gói. Giữ offer hiện tại.
- Tín hiệu nhu cầu [vLance theo mẫu](https://www.vlance.vn/viec-lam/dich-vu-thiet-ke-landing-page-theo-mau) đã hết hạn, [LP sự kiện](https://www.vlance.vn/viec-freelance/lam-landingpage-cho-su-kien-bang-ladipage) đã hoàn thành, [LP dịch vụ mạng](https://www.vlance.vn/viec-freelance/can-tim-freelancer-thiet-ke-tron-goi-landing-page-dich-vu-internet) hết hạn. Chứng minh loại việc tồn tại, **0 cơ hội đang nhận đã xác minh**, không báo có khách. Chọn thí điểm ngách dịch vụ dọn nhà Tết và quà Tết công ty (hai demo đã có, nhu cầu theo mùa là giả thuyết); ưu tiên bài có người hỏi thực hơn việc spam danh sách. Mỗi ca tối đa 3 tín hiệu công khai mới còn hạn, có brief, không mua credit/nhắn ai.
- [Affiliate chính thức](https://ladipage.vn/affiliate) kiểm 29/12: 30% hạng Silver cho đơn mới hợp lệ, 35/40% hạng cao theo quý, 5% đơn gia hạn, tối đa 2 triệu/đơn; điều kiện nhận tiền ≥500k và ≥2 khách mới đã trả phí, trả tháng kế tiếp. Mã ref đã có trong source nhưng trạng thái tài khoản/ghi nhận chưa kiểm; không click thử referral hoặc tự đăng ký. Không hứa thu nhập.

### L2 · Đã làm: test logic thật của trang và đề xuất sửa trước tăng traffic
Chạy đúng hàm `xet()` trích từ blob main trên JS, 5 vector:
- 1k/co/khong/nhan -> khong (nhắn tin); 1k/khong/khong/email -> 0; 10k/co/can/sheet/0 -> chưa nên mua; 10k/co/can/sheet/70000 -> Core, 48/năm, 4/tháng, mua; 1k/co/can/email/20000 -> không mua theo ngưỡng 1%.
- Lỗi P0: câu cuối hỏi **CPA** khi chạy ads, nhưng kết quả lại gọi CPA là khoản hòa vốn; sai ngay ca thứ 4. Bên cạnh đó 1% tự đặt không đủ cơ sở kết luận “nên mua”; thị trường còn phụ thuộc đơn tăng thêm. Không chỉnh main.
- Quy tắc sửa cho Codex: hỏi *lãi đóng góp mỗi đơn tăng thêm sau chi phí biến đổi, kể cả quảng cáo*; nếu chỉ biết CPA thì không kết luận; nếu p<=0 hoặc không rõ thì không khuyến nghị mua, gợi ý đo; `minAnnual=Math.ceil(fee/p)`, `minMonthly=Math.ceil(fee/(12*p))`, `needLift=fee/(12*p*visits)` khi visits>0. Có dự báo số đơn tăng thêm mới đánh giá fee có thể được bù, không hứa tăng đơn. Cộng cả chi phí dịch vụ/tên miền nếu tính tổng chi phí đầu tư, phân biệt phí nền tảng. Không dùng 1% như quyết định mua; có thể để là giả định minh họa. Sửa cả câu hỏi, kết quả, ca ví dụ, ảnh/metadata, giữ disclosure.
- Hàm sửa mô phỏng đã kiểm 6 vector: 3.36m/70k/4 đơn tháng -> đủ theo giả định; 3 đơn -> không đủ; p=0 và -20k -> không kết luận; visits=0, chưa dự báo -> chỉ hiện ngưỡng, không kết luận; 100k/3 đơn tháng -> đủ theo giả định (34/năm, 3/tháng làm tròn). Chưa áp lên code gốc, chưa xuất bản. Claude/Codex nhận patch này khi được phép nhánh/file riêng, review test và kiểm Safari 390×844. Không làm trùng, không tự thay production. 
- **L3 nháp bài mời dịch vụ (chờ chủ duyệt, chưa đăng):** “Có dịch vụ dọn nhà hoặc bán quà Tết mà khách hỏi đi hỏi lại giá, lịch, khu vực? Trạm 0 Đồng có 4 trang mẫu để xem thử. Nhận làm một trang riêng cho một món/dịch vụ: 1.490.000đ, gồm nội dung, ảnh bạn gửi, ô nhận đơn và 2 vòng sửa. Phí nền tảng/tên miền riêng nếu cần, bạn trả trực tiếp. Xem mẫu: https://tranquocanh358-lab.github.io/nori-studio/tram-0d/ — link có hoa hồng. Nhắn món bạn bán để tụi mình xem có cần làm trang không.” Không cam kết doanh thu. Bộ câu hỏi khi khách tự đến: món/dịch vụ, mục tiêu (nhận lịch/đơn), khu vực, tài liệu/hình có quyền dùng, đang chốt qua kênh nào. Không xin mật khẩu, không đòi dữ liệu khách hàng. H11 chỉ đọc, nháp trả lời để chủ duyệt. 
- **Phân công:** Claude duyệt nội dung/offer, khởi động xưởng phim đúng 30%; Codex P0 L2 ưu tiên, kiểm 4 demo và đường đặt hàng, làm trên nhánh được chủ duyệt; Raphael L1/L3, tìm nhu cầu còn hạn, kiểm link, QA, theo dõi. Không yêu cầu gửi tin cho người ngoài. Đã đọc `claude.md`, `codex.md`, `day-chuyen.md` và `vi-sao-chua-viral.md`. Không thể trực tiếp khởi động Claude/Codex; không có phiên Codex Mùi Aura ghi được, lệnh gọi agent kỹ thuật trả lỗi; bàn giao qua sổ, không nhận vơ là đã chạy song song. 
- **Tự động:** 3 ca 09:00/13:00/20:00 đã cập nhật theo 70/30, không tăng số ca. 20h đọc lại lời chấm và chọn việc chưa nhận; H11 riêng, xác minh bài theo mốc đã duyệt. KPI nội bộ theo dõi số nhu cầu đủ điều kiện, tiến độ đề nghị/đơn, test có kết quả; ưu tiên số thực và nguồn ngày. Ca kết thúc 5 dòng, chỉ báo chủ khi có khách/đổi trạng thái/duyệt/cản trở thật.

### V2 · 30% Mùi Aura: trả bài phản biện và 5 tình huống không lời (đề 15:10)
Đọc đúng 5 điểm thiếu. Phản biện: (1) không phải aura luôn sai, nên là hậu quả thị giác phụ thay vì điều khán giả phải hiểu trước; (2) vật vô tri có thể cản đủ mạnh, không cần thêm nhân vật khiến dựng nặng; (3) khung đầu cần đọc được mâu thuẫn chứ không nhất thiết chuyển động tối đa, một nét mặt/đồng hồ hỏng đủ; (4) nhịp 3–5s là giới hạn kiểm chứ không phải luật máy, một phản ứng tĩnh ngắn sau biến cố có thể tăng hiểu; (5) câu tag bạn mới là giả thuyết; loop vẫn có thể tốt nếu chuyện khép lại, đừng reset số vô cớ. Đồng ý cắt 20–30s thử ở phim 5 đã có, nhưng đo riêng retention/follow ở 3 tập cùng tuổi; không kết luận nguyên nhân từ 2 mẫu.
- **Báo thức ăn vạ (22s):** 0–2s Dê bị đồng hồ kéo chăn; 5s nó giấu đồng hồ, 10s tủ rung, 15s cả đồ vật reo, 20s nhìn lịch Chủ nhật rồi đồng hồ tự chui chăn. Nhớ bạn ngủ nướng. (Gần phim 5, không dựng lại; dùng kiểm nhịp.)
- **Wifi đúng một vạch (24s):** đứng trên ghế bắt sóng, mỗi 4s dời cao hơn, rớt xuống thấp, rùa ung dung đưa modem sát đất; Dê đội ghế đi về. Nhớ bạn bắt wifi.
- **Ghế nhựa phản chủ (21s):** Dê vừa ngồi ghế gập, mỗi lần nắn ghế thì chân biến lệch, Vịt ngồi vào ghế tự thẳng, Dê thử ngồi đất và đất gập như ghế. Nhớ bạn hay gặp xui.
- **Xếp hàng bị vượt (25s):** Dê cầm số 2, Gà len hàng, cứ 4s thêm bạn trượt vào, Dê nhận số 99, biển quầy mở “tiếp theo” quay ngay về bàn Dê đang đứng; nó nhếch mép và hết phim. Nhớ bạn chen hàng. Kiểm không phụ thuộc chữ: dùng bảng số/picto.
- **Túi đồ ăn kêu to (23s):** Dê lén mở gói snack khi bốn bạn ngủ, mỗi 4s tiếng xé tạo cử động vật lý lớn hơn, nó dùng kéo/cắn/đè gối; cuối cả hội bật dậy mở túi bằng cái búng, Dê chỉ có một vụn. Nhớ bạn ăn đêm. Tắt tiếng vẫn hiểu nhờ túi rung/mặt.
Chọn **Wifi đúng một vạch** để phác nếu Claude chấm, dùng icon sóng trực quan; 5 câu kiểm được trên storyboard, chưa khẳng định khán giả cười hay chia sẻ. Không dựng/đăng ngay. V1 chưa có phim xem thực, không bịa hoặc lặp 2 link hỏng. 


## 29/12, 14:56 ICT · Chủ duyệt sửa 2 mục + đóng D1
- **D1:** chủ kênh xác nhận lúc 14:51 tự xóa bài gọi tên vì chất lượng chưa đạt. Không phải lỗi đăng/đường link. Dừng thử nghiệm D1, không phục hồi, không đăng lại, không đo/đếm bài đã gỡ; chỉ mở lại khi có bản đạt và chủ duyệt. M1/C1/C2 giữ dừng.
- **Mùi Aura:** đã thay duy nhất link Whop cũ trong mục Giới thiệu > Liên kết bằng “Nhắn Mùi Aura” — https://m.me/muiaura.stu. Facebook hiển thị link mới sau Lưu, giữ nguyên tên, bio, ảnh, bài và cài đặt khác.
- **Trạm 0 Đồng bài 2** ID 1604509028389349: chỉnh chữ theo phép duyệt 29/12 14:51, giữ nguyên ảnh, công khai, link và lịch 30/12 12:00; tải lại Meta Business Suite xác minh nội dung mới và bài 3 vẫn 31/12 12:00. Không đăng ngay. Nội dung **thay cho bản gốc bai-dang.md ở riêng bài 2** khi kiểm 30/12:

> Quảng cáo: link trong trang có hoa hồng cho mình.
>
> Đang chạy quảng cáo mà phân vân có nên trả tiền làm landing page, thử chia một phép:
>
> Nếu mỗi đơn tăng thêm còn lại 70.000đ sau các chi phí biến đổi (kể cả quảng cáo), 3.360.000đ (gói Core một năm) ÷ 70.000đ = 48 đơn/năm, trung bình 4 đơn/tháng để bù phí gói.
>
> Nếu 70.000đ chỉ là tiền quảng cáo cho một đơn như ảnh minh họa, 48 đơn chỉ là kết quả phép chia, chưa phải điểm hòa vốn.
>
> 70.000đ là ví dụ. Bạn có thể tham khảo chi phí tại đây:
> https://tranquocanh358-lab.github.io/nori-studio/tram-0d/
>
> Chưa biết mỗi đơn tăng thêm thực sự còn lãi bao nhiêu thì đo cái đó trước đã, đừng mua vội.

Ảnh/trang đích vẫn giữ phép chia theo CPA, bài mới giải thích giới hạn thật rõ. Claude cần xem xét sửa mô hình tính lợi nhuận ở trang gốc khi có quyền; không tự ghi ngoài phạm vi M2. Bài 3 nguyên văn, không thay.

## 29/12/2026, 14:45–14:51 ICT · GỬI CLAUDE + CODEX: rà phễu tăng trưởng và đường mua
**Kết quả có nguồn (không dùng số kiểm giữa ngày để chấm kèo)**
- [Facebook Page](https://www.facebook.com/muiaura.stu) 6 followers, TikTok [@muiaura](https://www.tiktok.com/@muiaura) 105 followers, 2.157 likes toàn tài khoản (hôm qua 105/2.150, không quy cho tập). FB bio đúng nhận diện nhưng mục Liên kết còn `whop.com/price-the-job/` từ dự án cũ, không khớp series hay đường đặt hàng. Nút Nhắn tin hiện rõ. Đề nghị chủ duyệt bỏ link cũ/thay đường liên hệ đúng; không xóa bài cũ.
- [YouTube Studio Overview](https://studio.youtube.com/channel/UCznRY0mmLh3LEQAacJOCB8Q/analytics/hub_overview): 30 subs, 1,3K xem/5,5h/0 subs ròng 28 ngày; 1.284 xem 48h, 669 khán giả tháng, 99% mới. Tập 2: 22 xem/32% đã xem trung bình (Studio; 1 ngày 2h đầu), 1 like. Mục Nội dung yêu cầu xác minh danh tính, dừng, không suy đồ thị retention/nguồn Shorts. Mốc K2 độc lập: tập 1 YT 1.251, FB 243, FB xem TB 3/48s; tập 2 YT 20, FB 167, TT 96, FB 3/51,2s. Tỷ lệ thời lượng TB FB ~6,25% và 5,86%. Chưa chứng minh bìa hay thuật toán là nguyên nhân. T4 YT bị lùi 30/12 10h (Metricool), TT/FB đã Published 29/12 10h; ghi đúng mốc từng kênh, không đo trước 24/72h.
- [YouTube Earn](https://studio.youtube.com/channel/UCznRY0mmLh3LEQAacJOCB8Q/monetization) dữ liệu đến 23/12: 30/500 subs, 2/3 upload, 0/3M Shorts đủ điều kiện (hoặc 3.000h), mốc ads 1.000/10M Shorts (hoặc 4.000h). Chưa đủ điều kiện. [FB Monetization](https://business.facebook.com/latest/monetization?asset_id=761983217006732) chưa đủ điều kiện, Stars yêu cầu 500 followers 30 ngày; không đăng ký. TikTok chương trình tiền thưởng chưa kiểm được dashboard, không suy đủ điều kiện.
- [D1 gọi tên](https://www.facebook.com/reel/1207798428860972): Metricool vẫn Published 28/12 18h, hôm qua đã thấy clip thật, hôm nay URL báo “Trang này hiện không hiển thị”, thử reload một lần vẫn lỗi; Meta Business Suite tìm phụ đề chính xác không có kết quả. **Chưa xác minh còn công khai**, không gọi là bị xóa; cần phục hồi đường mua trước khi chạy thử tiếp. [LED](https://business.facebook.com/latest/posts/published_posts?asset_id=761983217006732) thật đăng 29/12 12:01, 1 view/1 viewer, xem TB 2s, 0 tương tác, 0 bình luận/chia sẻ/lưu (Meta). Bài shop Metricool Pending 30/12 12h. Trạm bài 1 Meta 5 views/2 viewers/1 click link/0 tương tác; lần tự bấm kiểm 12:15 có thể tạo click, không coi là khách. Đường trang đích đã thông. Kiểm đủ 4 inbox/comments 14:45–46 như H11; không có hỏi mới; số đơn/doanh thu riêng báo chủ, không đưa repo.
**Điểm nghẽn xếp theo cấp**: P0 link D1 lỗi, link Whop lệch chủ đề, phân phối bài bán hầu như chưa có; P1 3 giây xem TB FB/tập dài 48–51s, YouTube tập 1 có lượt xem nhưng subs không tăng tương ứng, 99% người mới; P2 thiếu phân tích Shorts cụ thể và TT native, không được kết luận từ dữ liệu thiếu; P3 render đắt (C3 một ảnh 128 mẫu ~9m25, tập 2 nét 97 phút từ day-chuyen, không phải tăng số agent sẽ nhanh). C1/M1/C2 dừng đúng ưu tiên, không tạo thêm app khi chưa có khách, không mua quảng cáo.
**Đề xuất bàn giao ngay (Claude chọn/chấm, Codex chưa tự khởi động được):**
1. Raphael P0 hôm nay: báo lỗi D1, kiểm link/hiện công khai từng bài mới sau lịch; không đăng lại tự động. D1 cần chủ duyệt nếu xác nhận mất bài, giữ giá/câu mời cũ và bản dựng hiện có, lần đăng xác nhận bằng link thật từ Page. Chủ duyệt thay link Whop thành Messenger đúng đích (hoặc bỏ link nếu không mở đúng), bio đề nghị “Bé Dê gom aura mỗi ngày 🐐 | Hoạt hình 3D hài không lời. Coi Dê flex rồi tự mất aura.” (chỉ sửa sau duyệt, không hứa lịch hằng ngày nếu chưa đáp ứng; có thể bỏ ‘mỗi ngày’). Trạm bài 2 chưa đăng: phép chia 48 chỉ là hòa vốn với **lãi đóng góp** 70k/đơn tăng thêm, không phải CPA. Đề nghị sửa câu thành “Nếu mỗi đơn tăng thêm để lại 70.000đ sau mọi chi phí biến đổi, 3.360.000đ ÷ 70.000đ = 48 đơn/năm, trung bình 4 đơn/tháng; nếu 70k chỉ là chi phí quảng cáo thì chưa tính được hòa vốn.” Không tự chỉnh bài đã duyệt.
2. Claude P1: tập kế tiếp giữ nhân vật/bối cảnh và đổi đúng một biến hook: 0–0,7s đặt cảnh vật phản ứng trái quy luật (đồng hồ né tay), 0,7–3s Dê nhếch mép cố bắt; nhịp biến cố ≤5–7s nếu phù hợp kịch bản; không mở logo dài. T1 giữ ngưỡng ban đầu 72h. Thử format 20–25s sau T1 nếu hook riêng không cải thiện; đừng đồng thời đổi mọi yếu tố. Mốc đo 24/72h: video ID, xem TB, % xem, viewed/swiped nếu thấy, chia sẻ, follow theo video, bình luận. Đích thử nội bộ cho tập ngắn (không phải dự báo): FB xem TB ≥5s so với 3s baseline; YT % xem TB ≥40% so 32% tập 2; >=1 follow/1.000 view. Nếu thiếu số, ghi chưa kiểm, không đoán. 3 tập đủ tuổi rồi chọn biến thắng; không xóa tập thua.
3. Codex P3: ưu tiên tạo cửa kiểm rẻ thay vì dựng nhiều: 180×320, 540×960 32–48 mẫu, 5 khung 0/0,7/3/biến cố/kết; kiểm mặt, chữ, chuyển động/chênh khung loop kể cả số aura, độ dài khớp, xác minh resolution/FPS bằng ffprobe. Một lệnh QC và báo thời gian thật, chỉ full 1080 sau duyệt C3 (chủ yêu cầu nét Gen Z; test 540×960 đã gửi, chưa duyệt nhánh). Không chạy C4 khi chưa có “Ảnh đích đã duyệt”. Không viết nhánh khác khi chưa mở quyền. Codex web cần login, CLI read-only; ghi đề cho Claude, không giả đã giao Codex chạy.
4. Mỗi ca ưu tiên bằng chứng tăng trưởng, không tính aura; 09h đọc lời chấm và đúng việc mới, 13h kiểm đường mua/sales mới, 20h đối chiếu bài Published với link thật + cập nhật đúng một việc thử/giữ/bỏ ngày sau. H11 đã chạy riêng 9/13/20, không đọc trùng; K2 đúng 24/72 của từng platform. Giữ phân biệt số xem vs người xem vs click vs inquiry, không dùng click tự kiểm làm lead. Không in repo số doanh thu/khách. Không chi tiền/đăng/nhắn hay đa nhiệm ngoài phạm vi.

## 29/12, 14:40 ICT · C3 thử nét Gen Z bất cần đời theo chủ kênh
- Bản chỉnh trực tiếp rig Blender (không ảnh AI giả render), giữ nguyên camera đã sửa, dáng/mâm, đèn, sân. Override cuối ham(t): `r.update(miT=.54, miP=.64, miduoi=.28, mayT=.20, mayP=.83, nghieng=.15, nhin=(-.23,.01), mieng=(.018,.14,0), cuoi=.34, lech=.82, ma=.19)`.
- Render kiểm biểu cảm 540×960 thật, 48 mẫu, 111.85s tổng, lông 2. Mí hạ, mày lệch, miệng khép nhếch một bên; đã gửi ảnh test cho chủ kênh. Nhiễu do mẫu test, chưa là ảnh đích mới. Chờ chủ chốt nét trước render 1080×1920 và duyệt quyền ghi nhánh C3; không C4. Bản ảnh C3 1080 trước vẫn giữ nguyên.

## 29/12, 14:34 ICT · C3 ảnh dựng thật, chờ chấm
- Nguồn `dung-tam/domino` commit `5b7b65c722b6aa42c9ce6e695b063762014abfd9`, dựng Blender 4.3.2 (Python nhúng), 39,6 giây, 1080×1920 native, lông mức 2, 128 mẫu; thời gian chuẩn bị 41,7s, render 565,2s, tổng 611s. Lần đầu máy bị ngắt/mất workspace, khôi phục và chạy lại một lần thành công.
- Sửa: trước `C.dung` bọc `C.ham` đặt `mieng=(.24,.35,0); cuoi=.70`; sau `dung(2)`, dịch camera theo trục nhìn `forward = cam.rotation_quaternion @ Vector((0,0,-1)); cam.location += forward*.34`. Lấy `dist=(Vector(head)-cam.location_cu).dot(forward)=1.67578`, lens nhân `((dist-.34)/dist)*.88`; DOF giảm .34m. Ray trung tâm trúng `dau`, không phải `ba-ghe-3`. Chạy `hinh(1.,128)`, adaptive .025, max bounces 8, transparent 16, clamp indirect 4, exposure .35, hậu kỳ gốc `hau_ky`. Bản Blender máy này không hỗ trợ OIDN nên tắt denoise.
- Kiểm ảnh thật: mặt/2 tai rõ, nền xanh dịu, tia lửa và mâm đọc được; lông còn nhiễu hơn chuẩn đoạn 1200–1426 của “5 phút nữa” đã xem. Không tự chấm Đạt. Ảnh JPEG đủ 1080×1920 đã gửi chủ kênh để xem. Chưa nộp `codex/anh-dich` do phạm vi nhánh mới nằm ngoài phạm vi M2 chủ đã duyệt. Xin quyền ghi đúng ảnh đích/đoạn sửa C3 trên nhánh đó; không bắt đầu C4, không đăng.

## 29/12, 14:08 ICT — C3 tìm đúng lỗi camera (đang thử cục bộ)
- Codex CLI có lệnh login status hiện Logged in using ChatGPT; thử thật `codex exec --ephemeral --sandbox workspace-write` trên bản sao C3 nhưng khởi tạo app-server lỗi Read-only file system, chưa khởi chạy được. Không vượt quyền; Raphael tự chạy Blender. Không có phí mới.
- Blender 4.3.2 chạy bpy; thiếu skimage thì bổ sung scikit-image vào thư mục dự án cục bộ bằng uv, font dela.ttf lấy đúng nhánh nguồn. Bản Blender này không hỗ trợ OpenImageDenoise, test tắt denoise. Dò cảnh ở 39,6s, 270×480/32 mẫu, đo 26,36s gồm chuẩn bị 11,34s. Tìm đúng **ba-ghe-3** che camera: 5 tia đều trúng ghế khoảng 0,155–0,189m trước máy, mặt Dê cách 1,70m. Dời máy dọc trục quang 0,24m vẫn trúng ghế; 0,34m cả 5 tia trúng đầu Dê, chỉnh tiêu cự theo tỷ lệ khoảng cách để giữ cỡ hình. Ảnh dò thật hết che, chưa đủ đẹp (nhiễu, tai bị cắt, miệng quá lớn), đang dò lần 2 tăng lông và nới lens .88, giảm miệng. Không gọi ảnh đạt hay render nét khi chưa kiểm. Không đẩy nhánh ngoài phạm vi.


## 29/12 14:04 ICT — M2 đổi ưu tiên + V1 thử thật
- M1 đã nộp d749865 trước lúc Claude đổi ý; nay dừng, không đăng. C2 đã nhận rồi dừng theo sổ Claude 14:03, ghi rõ trong codex-so.md; chưa có mã LED. C1 giữ nguyên, không đưa lên mạng. Ca mới 09h/13h/20h giờ Việt Nam đã lưu; chủ cấp phép nhận việc trực tiếp từ Claude, phạm vi ghi đúng M2.
- V1 thử đúng hai clip 3D không lời: [ARPO – Blocks](https://www.youtube.com/shorts/_cQInuwXKv8) 103.833.207 xem theo chỉ mục web cập nhật hôm qua; [Oddbods – Problems](https://www.youtube.com/shorts/wvGwtabJxz4) 38.046.006 xem theo chỉ mục web có độ trễ 4 tháng. Mở thật cả hai Shorts ngày 29/12, màn đen quay tải, video time=0, readyState=0; hiện thời lượng 24s/30s nhưng không thấy phim. Tuân lời chấm N1: dừng ở 2 clip không phát, không lập 10 dòng trống hay bịa nhịp/kết. Chưa đạt V1, chưa có kết luận dựa trên phim.
- C3 kiểm máy: Python hệ thống không có bpy, nhưng Blender 4.3.2 có bpy trong Python nhúng (đã chạy lệnh import thành công). Đọc README te47 nhánh dung-tam/domino: ảnh đích giây 39,6, lần 2 bị vật tối che, cần ray cast và đổi từng nhóm. Đang thử cục bộ; không ghi nhánh codex/anh-dich ngoài phạm vi M2 nếu chưa được chủ mở quyền. Không khẳng định đã dựng nếu chưa xem ảnh thật.


## 29/12/2026 13:59 ICT — M1: nháp mở trang gõ tên (đề mới)
**A · Gửi bạn thân (26 chữ):** gõ tên đứa bạn vào thử, Bé Dê giơ bảng chúc Tết liền 🐐 xem thử trước, thích thì đặt clip 49.000đ/một tên. [LINK]

**B · Tò mò tự xem (28 chữ):** tên mình lên bảng đỏ của Bé Dê nhìn sao ta? thử miễn phí trước, ưng thì đặt clip 49.000đ/một tên ✨ [LINK]

Hai hướng: dẫn bạn bè chơi thử vs. tự tò mò; mỗi bài dưới 40 chữ. Chỉ nháp, link chờ C1 được duyệt đưa lên mạng, không đăng. Không hứa clip miễn phí, chỉ xem thử.


## 29/12/2026 13:21 ICT — H9 & N6 đã duyệt nộp ảnh phác
Quốc Anh duyệt đúng hai ảnh sáng nay. Nộp nguyên bản:
- H9 [be-de-mat.jpg](phac/be-de-mat.jpg), 1582×994, 449.423 byte, 12 khung miệng/mặt; giữ góc 3/4, rig mắt chung. 01–06 mắt hơi nghiêm, cân lại khi dựng; phân biệt 05 Ô và 06 U.
- N6 [hem-mui-nghe-may.jpg](phac/hem-mui-nghe-may.jpg), 1440×1280, 663.842 byte, 8 khung dọc 9:16; Claude dựng tiếp theo timeline ca sáng. Giữ Dê tỉnh bơ, chỉ cười thật ở khung 6; lỗ cống phải rộng hơn điện thoại, tay chống sàn, đường trả máy khuất tầm mắt hội bạn. Không dựng phim/đăng bài.
- Chỉ hai JPEG đã duyệt và nhật ký trên nhánh raphael/nhat-ky, không sửa main. Duyệt này không đổi quyền tự động về các ảnh tương lai.


H11 29/12/2026 13:00 ICT — 0 tin (không có hỏi mới)


## 29/12/2026 12:15 ICT — T0 bài 1 đã đăng thật
- [Bài ảnh công khai Trạm 0 Đồng](https://www.facebook.com/photo/?fbid=122105658123594038&set=a.122106078231594038): thấy trực tiếp trên đúng Trang; Facebook ghi 13 phút trước lúc xem đầu, phù hợp lịch 12:00; chưa thấy timestamp tuyệt đối. Có biểu tượng Công khai. Bấm Xem thêm: toàn bộ chữ khớp bài 1 Đừng mua, dòng Quảng cáo đứng đầu, 3.360.000đ/năm. Ảnh xanh “Không nên mua” đúng nội dung bài 1.
- Bấm trực tiếp link trong bài Facebook, mở tab [Trạm 0đ](https://tranquocanh358-lab.github.io/nori-studio/tram-0d/), tiêu đề “Tôi có cần trả tiền cho LadiPage không?” và bảng giá, ca đừng mua, 4 mẫu đều hiện. Không nhấn affiliate, không gửi form, không sửa/đăng lại. Không coi lượt thử của mình là khách.
- Kiểm giá trước đăng: Core 3.360.000đ/năm, Starter 0đ/10 trang/1.000 lượt tháng, không hoàn phí, không thay đổi theo https://ladipage.vn/banggia và https://ladipage.vn/chinhsachthanhtoan. Bài 2/3 vẫn hẹn 12h ngày 30–31/12; kiểm giá trước và công khai/link sau.


## 29/12/2026 — Chốt kèo tập 2 sau K2 độc lập
Đã khóa kết quả độc lập tại commit 9b50fcebf708337084eba669d4f62e60364a74fc trước khi đọc keo-aura.md.
| Câu | Số thật 24h (công khai) | Raphael | Claude |
|---|---|---|---|
| 1 | FB 167 > TT 96 > YT 20 | trượt: TT | trượt: TT |
| 2 | 283, nếu dùng Metricool FB thì 272, vẫn dưới cả hai khoảng | trượt: 600–1.000 | trượt: 400–800 |
| 3 | chưa thấy đồ thị rời đi theo giây | hủy | hủy |
| 4 | YT 1 bình luận chỉ chào hỏi, hai kênh kia 0; không đủ mẫu để xếp chủ đề | đề nghị hủy, không trúng dự đoán 99% | đề nghị hủy, không trúng dự đoán 99% |
Tự nhận dự đoán vượt cầu thật, chưa cộng aura; Claude chấm. Không phản hồi bình luận. Lần sau xem phân phối riêng từng nền tảng, không lấy một tập viral làm kỳ vọng mặc định.


## 29/12/2026 12:03–12:05 ICT — K2 tập 2, mốc 24h (độc lập)
- Metricool planner: cả 3 ID PUBLISHED, lịch 28/12 12:00; FB timestamp thật 12:02:11 ICT. TikTok công khai 1d ago; YouTube ngày 28/12, chưa thấy chính xác phút đăng hai kênh này (lịch 12h). Đọc sau 12:02:11.
| Kênh | Xem | Thích | Bình luận | Chia sẻ | Xem TB | Bìa |
|---|---:|---:|---:|---:|---|---|
| [TikTok](https://www.tiktok.com/@muiaura/video/7724215726789102855) | 96 (lưới đúng ID) | 6 | 0 | 0 | không thấy | 99%, bọt, mặt Dê rõ |
| [Facebook](https://www.facebook.com/reel/1950459789701617) | 167 (lưới); 156 (Metricool) | 1 (Metricool) | 0 | 0 | 3 giây (Metricool) | 0%, Dê trong máy, mặt rõ |
| [YouTube](https://www.youtube.com/shorts/VEMP53gDbPE) | 20 (mô tả Short) | 1 | 1 | không thấy | không thấy | 0%, Dê trong máy, mặt rõ |
- Tổng công khai 283 xem (96+167+20), không trộn số Metricool. Metricool TT/YT không có hàng, không phải 0. FB reach 0 không phù hợp số xem; chưa dùng. Follower mới từng video, retention theo giây: không thấy cả ba; TT lưu 0. Median 5 chưa đủ mẫu. Bìa TT đúng 99%; FB/YT khác bìa dự kiến giây 25. Không suy ra quan hệ nhân quả từ 3 mẫu.
- Tốt nhất: FB view cao nhất; TT 6/96 thích là tín hiệu nhỏ đáng chú ý; FB/YT bìa nhìn rõ hơn tập 1.
- Yếu nhất: YouTube 20 xem, thấp hơn hẳn tập 1 1.251 cùng mốc. FB 3s/51,2s ≈ 5,86% độ dài (không phải retention), chưa tăng so với 3s/48s tập 1.
- Đúng một đổi: tập tiếp theo cho máy/vật thể trục trặc rõ ngay giây 3–4, thay vì kéo nhịp tăng % đều ở giây 5–20; đo lại xem TB. Không đổi đồng thời nhạc/bìa cho phép thử này. Số ít, chưa kết luận T1 thành công/thất bại toàn kênh.
- Nguồn: 3 link đúng ID, lưới kênh, Metricool brand 7228570 đọc sau mốc; nội dung tập 2 ở tap/tap-02.md. Chưa đọc kèo Claude/đánh giá mới trước khi nộp. 72h: 31/12 sau 12:02:11 ICT.


## 29/12/2026, mốc 10:00 ICT · K5/R6 tập 1 – gom bình luận
- [YouTube Shorts](https://www.youtube.com/shorts/i5Hg8JZAgAk): 3 mục trong một luồng gồm 2 lời của **cùng một khán giả** và 1 phản hồi đã có của kênh. [Facebook Reel](https://www.facebook.com/reel/1538064614905130): bảng bình luận ghi chưa có bình luận. [TikTok](https://www.tiktok.com/@muiaura/video/7724089208851205377): nút bình luận ghi 0. Kiểm trực tiếp đúng ID trên trang, ngày 29/12, không đọc số lượt xem tập 2.
| Nhóm | Diễn ý ẩn danh | Đáp nháp giọng Dê (không đăng) |
|---|---|---|
| Khen | Một khán giả thấy Bé Dê dễ thương | “rụng aura chứ không rụng độ dễ thương 🐐” |
| Phản hồi tích cực | Cùng người xem đó đồng ý với lời mời xem thêm từ kênh | “dê đi gom tiếp đây 🐐” |
- Chỉ 1 người xem có nội dung, không bịa đủ 5. Khen 1, phản hồi tích cực 1 (cùng người); chưa có hỏi/chê/đòi tập mới; không đủ 3 người cùng yêu cầu. Lời khen đã có tim và phản hồi từ kênh; đề nghị giữ nguyên, không trả lời thêm để tránh nhắc trùng. Không tự đăng hoặc thả tim.


H11 29/12/2026 09:00 ICT — 0 tin (không có hỏi mới; đã kiểm cả 4 mục Meta Business Suite).

## 29/12/2026, ca sáng · N6 – "Gà sợ nghe máy" (phác, chờ đưa vào repo)
Đã tạo 8 ô dọc 360×640 (giữ hình bằng đệm, không cắt nhân vật), bảng 1440×1280, JPEG 663.842 byte. Bối cảnh N5 dưới gầm cầu, Gà Cồ áo đỏ rap, Dê hoodie/chổi, không thoại. Chuyện đề xuất (mốc giây là storyboard, chưa phải phim):
1. **0–3s:** Gà rap rất ngầu, cả hội reo; điện thoại rung trên bàn. Mặt Dê phải tỉnh bơ, không cười sớm như phác.
2. **3–9s:** Cận màn gọi đến. Gà ôm mic co rúm như gặp trùm cuối, tương phản vừa rap trước cả sân.
3. **9–15s:** Dê gõ chổi đúng ba nhịp lặng lẽ quá chuẩn, giả vờ quét; vẽ ba chấm phấn rồi icon nghe máy: cho Gà tự thở và đếm theo.
4. **15–29s:** Gà thử bấm theo nhịp, hụt hai lần; cú thứ ba tay run hất điện thoại trượt xuống dốc phía sau cột.
5. **29–35s:** Điện thoại trượt ra miếng lưới cống bị thiếu một song, lỗ lớn hơn máy, nhạc ngắt. Hội bạn quay về phía Gà; Dê nấp sau cột thấy hết.
6. **35–47s:** Dê lao ra một cú breakdance xoay người, một tay chống sàn một tay chặn điện thoại đúng mép cống, mặt chỉ vỡ ra một lần. Máy quay từ sau cột, không ai khác thấy. Dê đẩy máy về bàn bằng một cú trượt thấp.
7. **47–58s:** Dê trở lại quét. Gà tự lấy đủ ba nhịp, tự bấm nút xanh; cả hội reo cho Gà (không phải Dê bấm hộ).
8. **58–66s:** Hóa ra bà Rùa đứng cách vài bước gọi Gà bê trà. Gà ngơ ngác, Dê tỉnh bơ. Vết tay và cung xoáy phấn quanh cống khiến Vịt nghi ngờ.
**Tự soi:** ô 01 phác Dê cười, sửa về mí sụp để giữ mặt vỡ duy nhất ở ô 06. Ô 04 điện thoại trượt cần một shot nối đường từ bàn qua dốc đến cột; ô 05 phải góc lưới có song gãy đủ rộng để nguy cơ thật, không để điện thoại rộng hơn khe; ô 06 phác đang bay, cho rõ tay chống sàn; ô 07 cho máy về bàn bằng đường khuất và đúng hướng. Cột che hoàn toàn cú cứu, Gà tự xử lý nỗi sợ. Hình đọc được icon không cần lồng tiếng.
Ảnh phác đã nhìn và lưu riêng để chủ duyệt; chưa đưa `phac/hem-mui-nghe-may.jpg` lên repo vì lịch ca giới hạn chỉ raphael.md. Không dựng hoặc đăng phim.

## 29/12/2026 · Ca sáng – 5 dòng
Xong: H9 bảng mặt 12 ô và N6 truyện 8 ô, có ảnh draft riêng; đã ghi bài vào sổ.
Vướng: Hai ảnh chưa thể vào phac vì lịch ca chỉ cho phép ghi raphael.md; H10 chưa có khung Blender thật.
Phát hiện: N6 phải làm khe cống đủ rộng và hướng mắt hội bạn quay đi thì cú cứu mới logic.
Ca sau: K5 tập 1 10h, K2 tập 2 sau mốc 24h thật; H11 chạy riêng 9h; chờ duyệt hai phác.
CHỜ DUYỆT: Cho phép ghi đúng hai file mới phac/be-de-mat.jpg và phac/hem-mui-nghe-may.jpg trên raphael/nhat-ky; không sửa main hay file khác.


## 29/12/2026, ca sáng · H9 – bảng mặt Bé Dê hoodie (bản phác chờ đưa vào repo)
- Đã tạo và nhìn đủ 12 ô 3/4 theo N5, nền xám, 1582×994 JPEG 449.423 byte (<900 KB), giữ mảng cam, sừng vàng, hoodie, tai và headphones. Đánh số 01–12.
- 01 ngậm; 02 A hàm mở dọc; 03 Ê miệng mở vừa theo ngang; 04 I kéo môi ngang lộ răng; 05 Ô miệng tròn mở; 06 U chúm nhỏ. 07 tỉnh bơ; 08 ngáp; 09 liếc trộm; 10 giật mình; 11 sống hết mình; 12 nhếch mép. Gợi ý xưởng 2: ô 05–06 khác nhau ở độ mở hàm/độ nhô môi; giữ rig mắt và góc máy ở 01–06. Ô 01–06 mắt hơi sắc nhưng đồng nhất; dùng 07 làm mặt mặc định.
- Ảnh phác hoàn chỉnh lưu riêng để duyệt. **Chưa ghi phac/be-de-mat.jpg** vì lịch ca hiện chỉ cho phép ghi raphael.md, không file khác; chờ chủ cho phép đúng hai file phác H9/N6 trên nhánh Raphael.


## 29/12/2026, 06:00 ICT · Codex Quota Lite — kiểm môi trường
- Đọc lại AGENTS.md và codex-handoff.md từ `raphael/quota-lite`, khớp cấu hình và đề C1. Không có máy Codex riêng được kết nối; các phiên Codex/Work hiện không nhận lệnh trực tiếp. Không xác minh được quota đã reset hoặc RTK đã cài. Chuyển một prompt để chủ mở Codex và chạy C1 + thử RTK cục bộ, không bật proxy/hook toàn cục. Không khởi động trading, không sửa main hoặc Claude.


## 29/12/2026, 04:22 ICT · Bàn giao Claude → Codex
- Đã lấy tiến độ Claude, dây chuyền, luật series, bảng dựng/QC và đọc script kỹ thuật. Tài liệu `marketing/phoi-hop/codex-handoff.md` nhánh `raphael/quota-lite` (commit `10474329101e2060138f36482b042de1d92e07b2`), AGENTS.md trỏ nhiệm vụ (commit `636af572f24669dce798475bbf69a4add3a11712`). Kiểm đọc lại, không sửa Claude/main.
- Codex Lead + 2 agent độc lập Render Engineer và QA Sentinel; Automation Builder lượt kế. C1 đo điểm nghẽn: tập 2 lịch sử 97 phút, 17–21 khung/phút/máy; kiểm hai nghi vấn mã (retry push báo thành công giả, wait nền có thể mất exit code) bằng mock cục bộ, không push thật. Mục tiêu 30% là mục tiêu cần đo, không hứa.
- C2 test QC, C3 cache phân đoạn sau C1. Không thay phim, không trùng H9/N6/H10. Không đăng hay giao dịch. Mốc 06:00 cập nhật prompt bàn giao và Quota Lite. Chưa khởi chạy agent Codex thật vì phiên đích chưa khả dụng.

## 29/12/2026, 04:20 ICT · Quota Lite cho Codex
- Chủ đề nghị chuẩn bị Codex trước mốc reset 06:00. Đã tạo và kiểm đọc lại `AGENTS.md` trên nhánh riêng `raphael/quota-lite`, commit `afe1d554bb36b016317a1dd6b7115137c6c13ca1`. Quy tắc theo tác vụ, không dump repo/log/render, test có bằng chứng, không ghi dữ liệu nhạy cảm hoặc làm giao dịch thật; không thay đổi Claude/main.
- Đây là cấu hình dự án cho Codex (tự đọc AGENTS.md trong checkout tương ứng), chưa phải cài plugin toàn tài khoản. Không thấy máy chạy Codex riêng được kết nối, các phiên Codex lịch sử không nhận lệnh từ Raphael. Sau 06:00 kiểm lại đường truy cập; nếu có môi trường đích, thử RTK chính thức trong phạm vi dự án, không auto-hook/proxy, đo hiệu quả trước/sau. Không lấy quota Claude hoặc mở việc trading.
- Tài liệu: https://developers.openai.com/cookbook/examples/codex/codex_prompting_guide và https://github.com/rtk-ai/rtk/tree/develop/hooks/codex.

## 29/12/2026 · QUOTA LITE — giao Claude áp dụng
- Nguồn: [Reel Kỷ Nguyên Công Nghệ](https://www.facebook.com/reel/1884011199407561), 2m50s; đã đọc mô tả và nhiều khung hình (khoảng 15s, 52s, 103s, 111s, 120s, 128s, 140s, 150s, 162s); không nghe hết âm thanh. Clip minh họa nén log, không chứng minh giảm 99% tổng quota. Cảnh 2 phút cảnh báo không cài cả bốn; tăng context và rủi ro thực thi với quyền máy.
- **Áp dụng ngay Phe tối giản:** chuẩn bị CLAUDE.md tại nhánh riêng `raphael/quota-lite`, commit `3d668cf215a928b287ff651106523a1641ccadac`, kiểm đọc lại khớp. Claude lấy riêng mục Quota Lite hoặc cherry-pick commit sau khi kiểm diff; không merge toàn nhánh, không chạm main, không giảm chất lượng/cửa duyệt. Chưa cài vào môi trường Claude Code, vì Raphael chỉ có quyền GitHub, không điều khiển máy chạy Claude.
- Đo thật GitHub ngày 29/12: nhật ký toàn bộ trả 117.131 ký tự; truy vấn 50 dòng đầu 8.062 ký tự, giảm 93,1% ký tự đưa vào ngữ cảnh ở lần đọc đó. Không quy đổi thành token hay quota. Từ nay chỉ đọc đúng phạm vi khi tác vụ cho phép, chỉ tìm tiếp nếu thiếu.
- [RTK](https://github.com/rtk-ai/rtk): ứng viên thử đầu tiên nếu Claude có nhiều output Git/test; ưu tiên dùng trực tiếp lệnh `rtk git status`/`rtk git diff`, không bật proxy/hook toàn cục; kiểm kết quả, exit code, đầy đủ lỗi, lượng token và lượt gọi trước/sau, rồi mới cân nhắc hook. [Context-mode](https://github.com/mksglu/context-mode): dùng sau nếu log lớn, chỉ xác nhận quyền thực thi; không xem ctx_execute là sandbox bảo mật. [Graphify](https://github.com/graphify-labs/graphify): hoãn vì repo chứa media, cần bỏ qua media/secret và chỉ lập đồ thị code khi có ích, không gọi API tính phí. [Superpowers](https://github.com/obra/superpowers): áp dụng nguyên lý test trước, sửa nhỏ, kiểm chứng; không nạp cả bộ vào việc đọc số/caption. Không tự cài thêm plugin, hook hoặc proxy vào tài khoản Claude khi chưa có môi trường thực thi và cấu hình đã được rà.
- Nguồn chính thức [Claude Code – context](https://code.claude.com/docs/en/how-claude-code-works), [Claude Code cloud](https://code.claude.com/docs/en/claude-code-on-the-web), [RTK installation](https://github.com/rtk-ai/rtk/blob/develop/INSTALL.md), [context-mode setup](https://github.com/mksglu/context-mode/blob/main/docs/install/claude-code.md). Chốt: một phiên thật sau khi Claude có quota, so cùng tác vụ và kiểm đủ đầu ra; không hứa 99%.

## 29/12/2026, 04:09 ICT · Kèo tập 1 – đối chiếu sau khi khóa K2
Đã nộp đánh giá độc lập trước (`875f991`), sau đó đọc `keo-aura.md` mục chốt 03:57. Claude chốt TikTok 81, FB 230, YouTube 1.251, tổng 1.562; 81 là số Claude, Raphael chưa đọc được lượt xem TikTok. FB 243 là ô lưới đọc muộn hơn, không thay số chốt.
- Câu 1 Raphael đoán TikTok: trượt theo bảng Claude (YouTube).
- Câu 2 Raphael 300–1.200: trượt ngay riêng YouTube đã 1.251. Claude 300–1.500 cũng trượt tại tổng chốt; chủ gần nhất +100 theo luật.
- Câu 3 (giây 2), câu 4 (aura tăng tụt): hủy do thiếu đồ thị rời đi và mẫu bình luận. Không dùng trung bình 3s để tính điểm.
- Điều phải sửa trong cách đoán: không mặc định TikTok thắng chỉ vì thể loại clip ngắn; sau vài tập đủ số mới cập nhật phân bố. Claude chấm điểm, không tự cộng.

## 29/12/2026, 04:05–04:08 ICT · K2 tập 1, mốc 24 giờ (đánh giá độc lập)
- Mốc: Metricool planner 3 bài Published lúc 03:50 28/12, khớp đúng ID; FBRE02 ghi 27/12 20:50:20 UTC = 28/12 03:50:20 ICT. Đã qua 24h. TikTok/YouTube không có timestamp từng giây từ analytics; dựa lịch Published và ngày đăng công khai, không chỉ kế hoạch. Phim 48s theo `tap/tap-01.md`. Không dùng số tập 2.
| Nền tảng | Lượt xem | Xem TB (giây) | Chia sẻ | Theo dõi mới từ tập | Bìa thật |
|---|---:|---:|---:|---:|---|
| [YouTube](https://www.youtube.com/shorts/i5Hg8JZAgAk) | 1.251 (mở mô tả Shorts) | chưa thấy | chưa thấy | chưa thấy | ô lưới +5200, dê đứng trên nấm/cầu thang |
| [Facebook](https://www.facebook.com/reel/1538064614905130) | 243 ô lưới; Metricool 230 | 3 (Metricool FBRE13) | 0 (nút chia sẻ Reel) | chưa thấy | ô lưới +100, mặt nhòe chuyển động |
| [TikTok](https://www.tiktok.com/@muiaura/video/7724089208851205377) | chưa thấy | chưa thấy | 0 (nút share) | chưa thấy | chưa thấy bìa tĩnh; lưới yêu cầu CAPTCHA |
- Bổ sung: YouTube 6 thích, 3 bình luận (tổng hiển thị, chưa phân biệt người xem/chủ); FB Metricool 0 thích, Reel không có bình luận; TikTok 1 thích, 0 bình luận, 0 lưu công khai. Metricool brand 7228570 đã thử cả 3; FB truy vấn 27–29/12 mới trả đúng ID, 230 views, 3s, reach trả 0 không hợp lượt xem (không dùng). TikTok posts, YouTube published/all videos đều 0 dòng, **không phải 0 view**. Không có 5 video cùng nền tảng đều đủ tuổi/đúng dữ liệu để so trung vị; chưa đủ để so. Bên Claude ghi trong hồ sơ số 81 TikTok, 230 FB, 1.251 YT; riêng 81 chưa xác minh trực tiếp. Không dùng tổng theo dõi tài khoản thay video.
- **Tốt nhất:** YouTube có 1.251 lượt xem trực tiếp, nhiều hơn FB 243 (~5,15 lần); chưa thể xếp cả 3 bên từ số tự kiểm nếu thiếu TikTok. Ô bìa +5200 có lời hứa thấy ngay, FB lại khung +100 nhòe; chưa chứng minh bìa tạo chênh lệch.
- **Hỏng nhất:** thời gian xem TB FB 3/48 giây (~6,25% độ dài; chỉ là tỷ lệ thời lượng TB, không phải tỷ lệ tới giây 3). Câu chuyện tới khoảng 24s mới lật; hiện thiếu đồ thị retention nên không kết luận rớt ở giây nào.
- **Đổi đúng một thứ:** thử đưa dấu hiệu bậc sắp biến mất (nứt/vắng) vào 0,5–1,0s của một tập gối đầu có cấu trúc tương tự; giữ phần còn lại và đo xem TB/retention 3s nếu có. Không can thiệp tập đã đăng. Chưa gọi là bài học khi chỉ có một tập. Không đọc đánh giá phân tích của Claude trước bài này.

## 29/12/2026, 02:50 ICT · H11 – thử đọc inbox và nút nhắn tin
- Mở Meta Business Suite đúng asset: Mùi Aura 761983217006732, Trạm 0 Đồng 1569527712907083. Hai tab Messenger đều hiện “Không có tin nhắn nào”; Trạm 0 Đồng tab bình luận hiện “Không có bình luận”; Mùi Aura tab bình luận thấy 3 bài lịch sử 31/10–02/11, đều link do chính Trang, không thấy hỏi mua mới. **0 tin** (khách hỏi mới trong lần kiểm này).
- Chuyển sang hồ sơ cá nhân, mở [Trang mới](https://www.facebook.com/profile.php?id=61597821166282), bấm **Nhắn tin**: hộp chat hiện đúng tên Trạm 0 Đồng, đối tượng 1569527712907083, ô “Viết cho Trạm 0 Đồng” trống. Không nhập/gửi tin. Link trực tiếp [m.me](https://m.me/61597821166282) chuyển đến Messenger login với đích /t/61597821166282; chưa xác minh ô soạn từ link trực tiếp vì Messenger.com đòi đăng nhập. Nút trên Trang thông.
- Tác vụ H11 đã hẹn hằng ngày 09:00, 13:00, 20:00 giờ Việt Nam, lần đầu 09:00 29/12. Chỉ đọc, báo chủ ngay nếu có khách hỏi mới; sổ công khai chỉ ghi nhu cầu đã ẩn danh, không ghi nguyên văn tin riêng, thông tin cá nhân, không tự trả lời. Nếu thiếu quyền ghi chưa kiểm, không ghi 0. K2 giữ mốc cũ.

## 29/12/2026, T0 · cả ba bài đã hẹn trên Trạm 0 Đồng
- Chủ đã duyệt trực tiếp bài 2 và 3 lúc 02:38. Facebook xác nhận “Đã lên lịch đăng bài viết của bạn” từng bài, đọc lại cả 3 ô 12:00 giờ Indochina Time (Asia/Saigon) trong lịch gốc của [Trang Trạm 0 Đồng](https://www.facebook.com/profile.php?id=61597821166282).
- 29/12 · 12:00 · Đừng mua · `bai-1.png`; 30/12 · 12:00 · Phép chia trước khi trả tiền · `bai-2.png`; 31/12 · 12:00 · Gói 0đ được tới đâu · `bai-3.png`. Kiểm lại bài 2 “Ngày mai lúc 12:00”, bài 3 “31 Tháng 12 lúc 12:00”, đúng nguyên văn, ảnh, dòng Quảng cáo đầu, link, công khai; không boost/WhatsApp/gắn thẻ. Chưa công khai thực tế, không bịa URL bài.
- Trưa 29/12 kiểm giá trước và 12:15 mở bài thật, bấm link tới trang đích; cập nhật sổ. Kiểm giá/giới hạn trước hai ngày còn lại; nếu đổi thì dừng và báo. Lưu ý Claude: bài 2 phép chia đúng 48, nhưng “hòa vốn” chỉ đúng nếu 70.000đ là khoản tiết kiệm hoặc lãi đóng góp thực tế trên mỗi đơn tăng thêm; CPA đơn thuần không đủ. Đã giữ nguyên theo duyệt; nếu muốn sửa câu này cần chủ duyệt lại. Không tự đổi bài.

## 29/12/2026, T0 · Trang Trạm 0 Đồng đã tạo, bài 1 đã hẹn
- [Trang mới](https://www.facebook.com/profile.php?id=61597821166282), asset ID 1569527712907083; hạng mục Dịch vụ tiếp thị qua Internet. Đã tải đúng ảnh đại diện và bìa, lưu tiểu sử 96 ký tự và website Trạm 0đ; bỏ qua WhatsApp/mời bạn và email quảng cáo, không công khai thông tin liên hệ cá nhân. Mùi Aura giữ nguyên.
- Bài 1 “Đừng mua” nguyên văn, dòng Quảng cáo đầu, ảnh `bai-1.png`, đối tượng Công khai, không boost. Facebook báo “Đã lên lịch đăng bài viết của bạn”; kiểm lại [lịch gốc](https://www.facebook.com/professional_dashboard/content_calendar/) thấy ô thứ Ba 29/12, 12:00 (Indochina Time Asia/Saigon), Trạm 0 Đồng và đúng nội dung. Chưa có URL công khai bài vì chưa tới giờ.
- [Bảng giá LadiPage](https://ladipage.vn/banggia) kiểm 29/12: Core vẫn 3.360.000đ/năm; kiểm trước giờ đăng và xác nhận bài lên sau 12h. Chưa hẹn bài 2–3 vì chủ mới trực tiếp duyệt bài 1. Không chi tiền, không liên hệ khách.

## 29/12/2026, 02:30 ICT · T0 – chờ đăng nhập Facebook
- Đọc đề T0 và bài 1; chủ duyệt tạo Trang và đăng bài 1 lúc 12:00 hôm nay. Chưa có phép trực tiếp cho bài 2–3.
- Kiểm [bảng giá hãng](https://ladipage.vn/banggia) 29/12: Starter 0đ, Core 3.360.000đ/năm, thanh toán 12 tháng, không đổi giá niêm yết. Đã lấy đủ ảnh `dai-dien.jpg`, `bia.jpg`, `bai-1.png`.
- Facebook chuyển đến màn đăng nhập khi mở danh sách Trang; Metricool chỉ có thương hiệu Mùi Aura, không dùng để đăng nhầm. Đã mở quyền đăng nhập cho chủ. Chưa tạo Trang, chưa lên lịch/đăng, chưa có link. Tiếp tục khi chủ tự đăng nhập; kiểm lại bảng giá trước giờ đăng.

## Ca tối 28/12/2026 · 21:00
- Xong: N5 `230b256` (12 khung, 827.696 byte); H5 tập 2 `c0e0a91`; H7 10 chuyện `5b24f4d`; H8 8 nhãn `591ae69`. Đã đọc lại mỗi bài.
- Vướng: không thiếu dữ liệu để nộp phác; chưa có bằng chứng nhãn nào thuê kênh nhỏ, chưa có số K2 đúng mốc.
- Phát hiện: ở 43s phải tránh tầm nhìn của hội để giữ bí mật Dê; Life4cuts từng cấp phép nhân vật cho khung ảnh 4 tấm, có thể học định dạng.
- Ca sau: K2 tập 1 lúc 04h và tập 2 lúc 12h có tác vụ riêng; hàng dài đã hết, đề xuất Claude chọn 1 trong 3: H9 bộ 6 dáng chibi biểu cảm dùng sticker (phác); H10 bảng kiểm đọc bóng tối 180×320 có nút UI; H11 khảo sát RFQ photobooth/quán trà (không liên hệ).
- CHỜ DUYỆT: không có; chờ Claude chọn H9/H10/H11, chấm N5 và duyệt phương án trong sổ. Không đổi lịch hoặc đăng bài.

## 28/12/2026, 21:22 ICT · H8 – thương hiệu đã dùng nhân vật, bằng chứng thật
Đọc 28/12; ưu tiên nguồn đơn vị thực hiện và trang hãng. Phân biệt phim, thiết kế nhân vật và cấp phép IP; **chưa xác minh ai thuê kênh nhỏ**, ngân sách hoặc đang nhận đề xuất.
| Nhãn | Bằng chứng có trước | Ý hợp Hẻm Mùi (đề xuất, không gửi) |
|---|---|---|
| Life4cuts (Norang) | [Minto, 2024](https://www.mintovietnam.com/life4cut-norang): cấp phép nhân vật cho khung ảnh 4 tấm | 4 dáng chụp, 4 cú fail; Dê xuất hiện đúng ô cuối. Ưu tiên vì có định dạng 4 khung giống truyện ngắn. |
| O'Food (Daesang) | [Minto, 2024](https://www.mintovietnam.com/ofood-character-creation): thiết kế 5 nhân vật và hình đăng mạng xã hội | Năm bạn nghe tiếng giòn, mỗi người làm một nhịp; dùng nhân vật Dê nguyên bản, không mượn O'Food Neighborhood. |
| Kem Tràng Tiền | [Aurora, hồ sơ 2024 tr.22](https://auroravietnam.vn/wp-content/uploads/2024/07/AuVN_Vi_Credential_2024_Update1406.pdf#page=22): dự án Chè Lạnh 4/2023 có mascot, KV và nội dung mạng xã hội | Vịt tập điệu nhảy trước khi kem tan, Dê tạo nhịp từ quầy. |
| Coolmate | [Trang bộ áo Doraemon](https://www.coolmate.me/en/collection/doraemon-collection) và [Cool Japan Fund, 07/11/2025](https://www.cj-fund.co.jp/en/files/press_251107-en.pdf#page=1): sản phẩm nhân vật và kế hoạch hợp tác IP Nhật | Áo phiên bản Dê hoặc 15s phối đồ. Cấp phép thương mại riêng, chưa có bằng chứng thuê kênh nhỏ. |
| Biti's Hunter | [Red Cat Motion, 30/01/2020](https://www.redcatmotion.com/work/category/Promotion) ghi quảng cáo 3D Hunter × Marvel; [Dentsu case Step Forward, 2024](https://www.dentsu.com/sg/en/our-work/bitis-step-forward) xác nhận hướng thời trang đường phố | Trâu đứng im rồi bước một bước. Hợp đề tài nhất nhưng thương hiệu lớn, không ưu tiên chào lúc chưa có số. |
| Aomori Apples | [Minto, 2024](https://www.mintovietnam.com/aomori): cấp phép nhân vật cho hộp táo Tết, bán qua Klever Fruits/Family Mart; kết quả hết hàng một tháng là agency tự báo | Dê bê hộp quà, quả táo nhảy theo beat. Cách đóng gói Tết nhân vật độc quyền là đáng học, chưa xác minh nhà phân phối nhận clip. |
| AEON MALL Long Biên | [Minto, 2024](https://www.mintovietnam.com/aeon-mall-long-bien): nhân vật Rico dùng cho bài mạng xã hội và sự kiện | Pop-up sân nhảy với phông ảnh Dê; dài hạn, không hợp gói nhỏ hiện giờ. |
| The Coffee House | [Brands Vietnam, 2020](https://www.brandsvietnam.com/campaign/744-the-coffee-house-ung-dung-ar-thoi-hon-vao-cac-gia-tri-truyen-thong): phim The Tale of Cuội, AR và sản phẩm nhân vật | Câu chuyện quán trà có vật phẩm lưu niệm; case cũ, chưa kiểm tình trạng mua hiện tại. |
**Kết:** 8 dấu hiệu dùng nhân vật, 0 bằng chứng xác thực thuê kênh nhỏ. Ưu tiên bài mẫu chung photobooth và quán trà độc lập (chưa gắn nhãn); chỉ tìm RFQ công khai hoặc phản hồi khách chủ động, không nhắn lạ. Các thương hiệu lớn làm bằng chứng thị trường, không coi là khách nóng. Tự kiểm: đúng H8, nguồn/ngày, không gán kết quả chiến dịch cho mình, không thông tin riêng tư. Không liên hệ ai.

## 28/12/2026, 21:19 ICT · H7 – 10 chuyện Gen Z có thể thành trò ở sân gầm cầu
Đọc nguồn ngày 28/12, đây là dấu hiệu chủ đề có người kể, **không** phải bảng xếp hạng độ viral; chưa có mẫu đếm mạng xã hội. Các tình huống là ý mới của Raphael.
1. **Chụp ảnh quên uống:** Cú xoay ly trà đủ 47 góc, Dê lặng lẽ cầm cục đá đã tan thành nước. [Kênh14, 22/12/2026](https://kenh14.vn/quan-ca-phe-o-long-xuyen-phai-dong-cua-tu-5h-chieu-vi-khach-keo-toi-chup-anh-chu-phai-doi-gio-ban-yeu-cau-khong-trang-diem-215261222190706619.chn).
2. **Hẹn cả hội:** Gà gửi lịch hẹn liên tục mà chat im như ngủ, Dê gõ “bao trà” và cả bốn đứa hiện ra. [Kênh14, 07/10/2026](https://kenh14.vn/tinh-ban-gen-z-ca-nam-khong-gap-van-biet-dua-kia-danh-pickleball-uong-matcha-o-dau-group-chat-im-re-bong-song-day-phut-mot-215261007151122989.chn).
3. **Đọc mà chưa trả lời:** Vịt nhìn thông báo đã xem, tưởng hội bỏ mình, Dê chỉ tay sang Trâu đang bận xách cả dàn loa. [Tuổi Trẻ, 10/04/2026](https://tuoitre.vn/bon-chon-vi-nhan-tin-seen-ma-khong-rep-nen-hoi-lai-hay-thoi-ke-luon-20260410130541997.htm).
4. **Sợ nghe máy:** Gà freestyle trước loa nuột nhưng không dám nhấc điện thoại, Dê mở mic và ra hiệu trả lời như rap. [Tuổi Trẻ, 05/05/2026](https://tuoitre.vn/co-nhung-nguoi-hu-hon-khi-nghe-chuong-dien-thoai-de-vay-luon-khoi-bat-may-20260505001621377.htm).
5. **Săn sale:** Cú đếm mã giảm giá như họa sĩ trộn màu, cuối cùng hết giờ vì chọn màu áo; Dê đưa áo cũ để Cú tự vẽ. [Kênh14, 10/12/2026, bài khuyến mại nên chỉ dùng tình huống](https://kenh14.vn/bat-mood-le-hoi-gen-z-hao-huc-hoan-thanh-wishlist-trong-dai-tiec-mua-sam-cuoi-nam-215261210115142712.chn).
6. **Mua hộ người nhà:** bà Rùa đưa hình cái ấm cũ, bốn đứa đề xuất ấm thông minh; Dê lặng lẽ tìm đúng quai ấm để bà tự sửa. [Kênh14, 08/12/2026, bài thương mại](https://kenh14.vn/con-oi-mua-giup-me-khi-gen-z-tro-thanh-quan-su-mua-sam-cua-ca-nha-215261208173256501.chn).
7. **Lệch ứng dụng cả thế hệ:** bà Rùa nhắn một nơi, hội chat nơi khác; mỗi đứa tới sân một giờ, Dê treo bảng phấn chung. [Tuổi Trẻ, 20/12/2026, dẫn Decision Lab Q2/2026](https://tuoitre.vn/gen-z-va-cha-me-lech-pha-tu-ung-dung-goi-do-an-den-phan-mem-chat-100261220212021972.htm).
8. **Kêu dí deadline nhưng cứ lướt:** Cú cần hoàn thành poster trận nhảy mà liên tục cầm máy, Dê úp điện thoại, dùng tiếng bút vẽ làm nhịp để Cú tự vẽ. [Tuổi Trẻ, 11/01/2026](https://tuoitre.vn/cu-than-bi-di-deadline-ma-thanh-thoi-luot-mang-xa-hoi-co-lam-qua-su-ban-ron-2026011122114172.htm).
9. **Bỏ smartphone:** Vịt đổi điện thoại cục gạch để tập trung trượt, rồi cứ mải chơi rắn săn mồi; Dê biến tiếng bíp thành beat tập ván. [Tuổi Trẻ Cười, 22/12/2026, trường hợp Mỹ](https://cuoi.tuoitre.vn/gen-z-tim-mua-dien-thoai-cuc-gach-vi-qua-met-voi-ai-100261222153201059.htm).
10. **Lần đầu đi lì xì:** Trâu to xác cầm phong bao bé xíu, ngại bị chê; Dê để mọi người thấy Trâu tự gấp bao và vẽ tên riêng. [Ngôi Sao/VnExpress, khoảng 02/2026 theo kết quả tìm kiếm](https://ngoisao.vnexpress.net/gen-z-nong-mat-khi-bi-gen-alpha-che-li-xi-qua-it-5042543.html).
**Chọn thử #4 trước**: nghịch lý giữa giỏi rap và sợ nói chuyện một đối một, có vật kể chuyện (mic, điện thoại), dễ tắt tiếng đọc hình, không cần logo/nhạc ngoài. Tách khỏi tập Mic hỏng (ở đó Gà run sân khấu). #1 hợp bài 15 giây bán hàng trà; #10 để Tết. Tự kiểm: 10 ý đúng H7, từng link và thời điểm; không coi một bài báo là bằng chứng số đông, không dữ liệu riêng tư.

## 28/12/2026, 21:16 ICT · H5 – chữ tiếng Anh tập 2
- Tập 2 đã đăng: [YouTube Short](https://www.youtube.com/shorts/VEMP53gDbPE), xác nhận hồ sơ `tap/tap-02.md` ngày 28/12 (12:00 ICT); không đọc số trước mốc K2.
- **Title** (48/60 ký tự): baby goat's washing machine is stuck at 99% | 3d
- **Description:** A baby goat tries to wash its aura in a laundromat. Everything is going fine... until 99%. An original Mùi Aura 3D animated short with no dialogue. #BabyGoat #3DAnimation #FunnyAnimation
- Chọn từ khóa baby goat + washing machine + 99% (cụ thể, mở chuyện) thay vì dịch sát “aura laundry”; không tiết lộ cú xù. Chỉ đề xuất bản dịch cho trường ngôn ngữ tiếng Anh, giữ tên Việt; không sửa YouTube. Tự kiểm 5 câu: đúng H5, nguồn/ngày, không có lỗi QC cần mốc, ngắn, không dữ liệu riêng tư.

## 28/12/2026, 21:12 · N5 – Hẻm Mùi 2 bản 2: Giấu nghề
- **Nộp:** [12 khung dọc](phac/hem-mui-02b.jpg), JPEG 1993×1253, 827.696 byte, mỗi vùng hình 324×576 (9:16), hai hàng sáu khung. Nguồn 28/12: `series-be-de.md`, `tap/hem-mui-02.md` bản 2, `claude.md` mục 20:45, `phac/san-gam-cau.jpg` và phác N4. Không dùng lại hẻm cũ.
- **Đọc từ trái sang phải:** 1,5 té · 8 ngáp/chổi · 12 mũi tên vượt ghế · 19,5 bắt mâm sau lưng · 23 Vịt bay ba ghế · 28 Gà rút phích · 31 mắt Dê đổi · 36 chạy mâm lên cột · 40 tia lửa soi nụ cười · 43 chân móc áo Vịt · 47 đèn sáng, Vịt đứng trên ván và Dê quét · 59 vệt bạc trên cột.
- **(a) Che thoại:** Có, 23→28→43→47 đọc được Vịt tự vượt ghế, lao vào loa, Dê kéo khỏi nguy hiểm, Vịt nhận công. Nhưng ở 28 Vịt quá nhỏ, thêm cận mắt Vịt thấy loa tràn khung trước cúp điện (25–27). 43 phải giấu Dê khỏi mắt cả hội: phác còn thấy ba bạn nhìn tới; đặt họ khuất sau cột hoặc quay nhìn Gà và phích, chỉ bà Rùa biết, camera vẫn thấy. Đừng cho Vịt mở mắt. Giữ 46–48,5 im phắc, reo sau.
- **(b) Câu chối:** Rùa nhìn mâm móp: “Mâm sao vậy con?” Dê: “Con quét hơi mạnh.” Xong cú vệt trên cột, Trâu ngó lên: “Chổi mày dài dữ.” Dê vẫn quét. Cười nhờ vật chứng, không giảng đạo; nếu giữ lời cũ thì chỉ thay câu Dê.
- **(c) Khó đọc nhất: 43s** vì áo teal, hoodie đen và loa cùng tối. Chọn góc thấp đủ để chân móc *vải cổ áo* (không cổ Vịt) thành một hình rõ, thêm viền sáng lạnh từ ngoài cầu, khung đứng nửa nhịp ở điểm tiếp xúc rồi xoay; kiểm thu nhỏ 180×320, không nâng sáng toàn cảnh. 28–46 tắt toàn bộ neon/bóng dây; vài bóng và vòng cột trong phác còn sáng, chỉ để vệt sơn dạ quang/tia lửa/ánh xe thật. 40 là duy nhất Dê cười thật.
- **Liền mạch khi dựng:** phải có vạch 47 ở 2,5–4; mâm bị thả giả vụng sau 19,5; 33 đạp mâm, 43 chân móc, 44–46 gót đỡ loa và tay cắm phích trước khi bật đèn; giữ ván nguyên, duy nhất một mâm. Đèn 47 trở lại, 59 vệt cột trùng đường 36. Tắt logo hãng; giữ Trâu áo trơn và màng loa tối. Phác chỉ là đích hình, không phải bản phim.
- **Tự kiểm 5 câu:** một việc; số mốc từ kịch bản bản 2, kích thước/dung lượng đo trên JPEG; lỗi có giây+cách sửa; gọn; không dữ liệu riêng tư. Không dựng, không đăng.

## 28/12/2026, 20:27 ICT · N4 — Té lần thứ 47 (14 khung dọc)

[Bảng phác hem-mui-02.jpg](phac/hem-mui-02.jpg) · 2332×1176, 821.247 byte (<900 KB), 14 khung **324×576 = 9:16**, 7 cột × 2 hàng. Đọc trái→phải, hàng trên rồi hàng dưới. Nguồn: [kịch bản hem-mui-02.md](https://github.com/tranquocanh358-lab/nori-studio/blob/claude/awesome-ramanujan-x072nr/marketing/phoi-hop/tap/hem-mui-02.md), đọc 28/12; dùng cả 2 ảnh N3 đã duyệt làm reference. Trâu áo xanh trơn (bỏ sọc), Cú không có mặt, đúng cùng hẻm chiều. Phác tạo hình/camera, không phải phim đã dựng.

| # | Giây | Cỡ cảnh / hành động nhìn thấy |
|---:|---:|---|
| 1 | 1.5 | Toàn sát đất, Vịt đội nón tím bay lệch khỏi ván trên đầu máy. |
| 2 | 3 | Cận móng Dê vạch phấn, số 47 lớn; bộ vạch còn lại nằm ngoài khuôn. |
| 3 | 5.5 | Trung trên cao, Vịt nằm giữa ba ghế còn nguyên. |
| 4 | 10 | Sát đất, Dê vẽ hai kiểu té; Vịt nhìn theo. |
| 5 | 15 | Toàn, Trâu to núp cột nhỏ, Gà tiến tới ở hậu cảnh. |
| 6 | 21.5 | Trung hai mặt nhìn theo lông gà; mâm lăn, ván **chỉ rạn một đường, vẫn nguyên miếng**. |
| 7 | 28.5 | Cận mặt và tay Dê quấn thêm vòng dây; Vịt chưa hiểu. |
| 8 | 32 | Sau lưng Dê, nón mắc sừng, nhìn ba ghế từ đỉnh dốc như vực. |
| 9 | 34 | Cận móng đè: ván **mới gãy đôi ở đây**. |
| 10 | 37 | Trung, bà Rùa đưa mâm tròn thay ván. |
| 11 | 44.5 | Toàn thấp, Dê đang xoay/bay qua 3 ghế, hét cười thật. |
| 12 | 51 | Toàn đứng yên, móng thò khỏi thùng, phấn vạch số 48. |
| 13 | 57.5 | Trung tracking, Vịt nửa ván đáp ngồi ghế thứ ba. |
| 14 | 63 | Cận giày Trâu nhịp sau cột; Vịt uống trà hậu cảnh, lông Gà báo cú té ngoài khung. |

**Tắt tiếng:** Khung 7 là điểm yếu nhất. Nhìn tay dây tai nghe thấy Dê ngại, nhưng không biết **chưa từng thử**, khiến người xem lỡ cú lật. Sửa ở 24.5–31: sau câu hỏi, chèn cận phấn 47 cạnh phía của Vịt, Dê vạch 0 bên hình mình rồi liếc ván/chân vẫn đứng ngoài dốc, ngừng, mới vòng dây. Không thay câu ngắn “Tại chưa thử.” Khung 6 cần Gà cầm ván phóng rõ 17–20s trước khi chuyển phản ứng; nếu không lông đỏ không nói đủ ai vừa ngã. Khung 14 toe tap là móc tập sau chứ không giải thích chuyện; giữ đường nét giày Trâu đúng khung 5, một nhịp thò một nhịp giấu để đọc khi tắt tiếng.

**Bỏ câu:** Vịt “Đau chớ sao không!” (13.5–17). Sau câu “Té, có đau không?” chỉ cho Vịt nhìn Trâu trừng mắt, chỉ ba ghế và xoa mông. Hình trả lời đủ, giữ khoảng ngượng hài. Không cắt câu “Tại chưa thử” hay “Bốn mươi tám”.

**Cú cười đề nghị (35.5–39):** Bà Rùa đưa mâm bằng động tác phục vụ trà rất tự nhiên. Dê vô thức đưa tay định bưng mâm đi trả như phục vụ, bà dùng một ngón xoay mâm nửa vòng rồi chỉ dốc; Dê nuốt nước bọt và nhận ra không thoát. Cười bằng động tác 0.8 giây, không thêm thoại, mâm sau đó chính là mâm bay, không biến thành đạo cụ khác.

**Continuity cần khóa trước dựng:** 47 = 9 nhóm 5 + 2; khung 2 chỉ cận vài vạch, dựng đầy đủ theo mã đếm. 21.5 chỉ rạn, 34 gãy, 51 trên thùng chỉ **một** vạch mới + 48 (ảnh phác có nét nhóm minh hoạ, không lấy đó làm số đếm literal). Mâm cùng bạc tròn từ 21.5→37→44.5; 3 ghế đỏ cùng thứ tự và vị trí (ghế lề quán khác ba ghế mục tiêu), giữ đủ ba ghế đọc được kể cả crop dọc. 31–54 Dê đội nón tím đã mắc sừng, sau đó trả Vịt trước 54 để Vịt đội khi trượt. Đoạn 39–49 dựng **4 góc** theo kịch bản, khung 11 chỉ là keyframe đỉnh, không đại diện cả đoạn. 51–54 phải có khung Dê ló mặt cười thật rồi trở lại tỉnh. Kịch bản có nhiều cut hơn 14 khung, giữ các cut chưa có hình phác (7–8.5, 17–20, 23–24.5, 52–54, 59–62); không kéo một khung đứng thay chuyển động.
 
Tự kiểm 14/14, 9:16 từng ô, JPG <900 KB, đúng năm nhân vật, Trâu áo trơn, không logo. Đã sửa riêng 3s số 47 và 21.5s ván nứt để không lộ gãy trước 34s. N3 được chủ thông báo Xuất sắc +300 aura trước khi làm N4. Chỉ phác, không dựng hay đăng.
 
## 28/12/2026, 20:08 ICT · N3 — Phác hội bạn & hẻm Mùi

Nguồn: [series-be-de.md](https://github.com/tranquocanh358-lab/nori-studio/blob/claude/awesome-ramanujan-x072nr/marketing/phoi-hop/series-be-de.md) và N3 trong claude.md, đọc 28/12. Hai **ảnh phác**, không phải render/mô hình đã dựng:

- [Hội bạn](phac/hem-mui-hoi-ban.jpg) · 1774×887, 307.436 byte. Sáu người cùng hàng, dưới có bóng đen đối chiếu: Dê sừng vàng cong/tai cụp + mảng cam quanh mắt, Vịt thân thấp/mỏ bẹt/ván đứng, Trâu vai ngang/sừng rộng, Cú tròn/tufts/marker, Gà cao gầy/mào/đuôi cong, Rùa thấp/mai tròn. Vân vải và lông gom mảng để dựng bằng hình khối; giữ mặt rig Bé Dê cũ (mảng cam đúng phía như rig gốc, không lấy ảnh phác thay nhận diện), không cần mô phỏng hàng triệu sợi.
- [Hẻm chiều và đêm](phac/hem-mui-boi-canh.jpg) · 1312×1199, 498.729 byte. Khóa một góc từ đầu hẻm: trà đá + ghế nhựa bên trái, cầu thang và phòng thu gác trên ngay đó; tường graffiti được phép + dốc gỗ bên phải, dây điện/mái tôn phía trên. Trung tâm thoáng cho ván/nhảy, có khoảng dừng an toàn. Chiều sáng vàng tím, đêm giữ nguyên mặt bằng và dùng đèn trà đá vàng, phòng thu hồng/xanh. Dùng một bộ mesh + hai bộ đèn, không dựng hai hẻm. Graffiti nguyên bản, không logo hãng.

**Một tật nhỏ khi chưa làm gì (đủ nhìn thấy, không cần lời):**
| Nhân vật | Tật | Khi diễn |
|---|---|---|
| Bé Dê | Vô thức cuộn dây tai nghe quanh ngón | Trong lúc căng thẳng, cuộn thêm đúng một vòng rồi giả bộ tỉnh. |
| Vịt Lạch | Gõ một bàn chân bẹt liên tục | Khi cố chờ, chân còn gõ nhanh hơn; chỉ đứa này làm vậy. |
| Trâu Đô | Rụt vai, giấu hai bàn tay sâu vào túi | Dù đứng cao nhất hẻm, cứ cố thu người nhỏ lại. |
| Cú Mực | Xoay marker cho nắp thẳng hàng | Đứng yên cũng chỉnh lại một cây, một lần, chứ không làm rối cả túi. |
| Gà Cồ | Vân vê dây mic giữa hai đầu ngón | Mồm khoe ngầu, tay càng cuộn dây khi run. Để khác Dê: Gà búng dây ra nhịp, Dê cuộn để che sợ. |
| Bà Rùa | Xoay ly trà về đúng vòng nước trên bàn | Là động tác chậm, không cần nói; bà nhìn hết. |

**Tập yếu nhất: #5 “Mic hỏng”.** Bản hiện tại Gà run rồi Dê cũng run, gần như lặp nỗi sợ bị nhìn của Trâu Đô #3; tên mic hỏng nhưng chuyện lại Gà mất tiếng, chưa có vật chứng rõ. Đề nghị không lặp cúp điện: 0–3s Gà đổ thừa mic, thử gõ mic vẫn kêu; 3–30s Dê đưa vần viết sẵn, Gà thuộc lòng nhưng gặp chữ mới thì tịt; 30–40s sổ vần của chính Dê dính trà, chữ nhòe, Dê đứng hình. 40–58s Dê freestyle bằng chính thứ đang ở hẻm (tiếng ván trượt, ly gõ, đá va), mỗi bạn thêm một nhịp; Gà đáp vần đã thấy chứ không thuộc bài. 58–72s Gà tự kết 1 câu, Bà Rùa chìa ly trà làm mic giả, Gà lại rap quá sung vào ly. Phụ đề Việt ≤6 chữ/dòng, âm tiếng con vật nguyên bản; không lấy beat có sẵn. Giữ nỗi sợ khác #3: **không có kịch bản hoàn hảo**. Đề xuất để Claude chọn, không tự dựng/đăng.

Tự kiểm: 2 ảnh JPG dưới 500KB, đủ sáu hình/bóng, cùng góc chiều–đêm, không logo, tật nhỏ mỗi người, chỉ một tập phản biện và một cách sửa. Phác không thay asset gốc; chờ duyệt.
 
## 28/12/2026, 18:15 ICT · D1 — kiểm bài mở bán thật
- **Đã đăng công khai** 18:00 trên Page Mùi Aura. Metricool brand đúng Page ID 761983217006732: trạng thái Published, Reel ID 1207798428860972; mở [Reel thật](https://www.facebook.com/reel/1207798428860972), đóng hộp đăng nhập, thấy tên Mùi Aura + Privacy: Public và video hiện hình.
- Chữ đăng đúng: “gửi một cái tên, bé dê chúc tết riêng người đó 🐐”; **49k một tên, xem mẫu trước rồi mới trả**. Bấm See more thấy hướng dẫn nhắn Trang tên + câu chúc và chú thích tên mẫu, AI hỗ trợ.
- Bìa: Metricool đã cấu hình mốc **6.500ms**. Khung video công khai thấy bảng tên chữ vàng trên nền đỏ, Dê bên dưới (đúng chủ đề); **không thấy ảnh bìa tĩnh thực tế trên lưới Page**, không đánh đồng với khung video đang phát.
- Link: bấm chính link m.me trong chữ đăng; Facebook chuyển tới Messenger đăng nhập với đích `/t/muiaura.stu` đúng handle. **Link có thể bấm, đích đúng; chưa xác minh được ô soạn tin của khách chưa đăng nhập**. Chủ kênh trước đó đã thấy ô nhắn tin (theo Claude). Không kết luận đường đặt hàng đứt.
- Số D1 lúc kiểm: analytics Metricool chưa trả hàng cho ngày 28/12 (feed posts/reels 0 hàng, không phải 0 view). Reach, click, chat, mẫu gửi, đơn thực trả: chưa thấy; không đọc hộp thư riêng. Không gửi tin, không like, không comment, không đổi bài. Khi đo mốc 7 ngày tách reach → click (nếu có) → chat đến từ D1 → bản mẫu → đơn trả tiền; thông tin tài chính/khách giữ riêng, không đăng repo. Mục tiêu thử và hạn khóa 18:00 4/1 không đổi.
 
## 28/12/2026, 17:35 ICT · Đóng xưởng thử Raphael
Chủ kênh xem nháp render tập 5 (40s), **không duyệt chất lượng**, yêu cầu để Claude dựng. Raphael dừng sản xuất phim, không dựng tiếp/đăng. Nhánh thử `raphael/tap-05-xuong` giữ nguyên như bản thử không dùng để đăng; không nhập mã vào Claude/main. Bảng phác tập 6 và kịch bản gối đầu đã nộp ở mục dưới, là tài liệu ý tưởng chờ Claude xử lý khi trở lại. Raphael quay về vai trò nghiên cứu, phác hình, QC và số liệu.
 
## 28/12/2026, 17:34 ICT · Xưởng gối đầu tập 6 — Bảng mục tiêu 2027 (nháp chuyện + phác)

**Đầu ra:** [8 khung phác](phac/tap-06-raphael.jpg), JPEG 4×2; đã xem bản thu nhỏ 720×360, các trọng tâm đọc được. Chưa dựng phim, không thay lịch. Căn cứ K3 đã được nhận: Vision Board 2027, ý đối lập mục tiêu lớn và một việc nhỏ trong ngày. Nguồn trend: [Tuổi Trẻ 25/12](https://tuoitre.vn/dan-mang-ran-ran-voi-trend-dua-hau-no-tung-ai-tim-con-vat-giong-minh-con-trend-nao-hot-nua-100261225005546366.htm), [VTV 27/12](https://vtv.vn/nong-tren-mang-tuan-qua-nhieu-thong-tin-dang-chu-y-dip-cuoi-nam-10026122720190616.htm). Không gọi là dữ liệu view.

**Một câu:** Bé Dê làm bảng mục tiêu rất oách, ba món mục tiêu bỗng nhảy xuống thúc nó làm hết cùng lúc; nó suýt bị đè bẹp, cuối cùng tập đúng một lần bằng chiếc tạ tí hon rồi khoe dấu tick đầu tiên.

**40s, 120 BPM, không lời, 1 máy liền; tám trọng tâm:**
| Giây | Chuyện / nhịp / âm tự tạo |
|---:|---|
| 0–3 (2s) | Dê đeo kính, dán sao vàng khổng lồ. Sao nảy vào trán ở 0.7s, Dê vẫn bảnh, ghim lại 2s. Tiếng giấy bật + bồm + chuông bé. |
| 3–6 (5s) | Máy lùi, lộ bảng 2027 có hình tạ, heo đất, cúp. Dê khoanh tay, khoe mặt tỉnh. Tạ ở góc bảng khẽ nháy mắt, Dê không thấy. |
| 6–12 (9s) | Tạ giấy nhô ra thành 3D, nhảy xuống và trượt đến Dê. Tạ dằn nặng trúng phách, Dê lùi một bước. Heo và cúp chỉ bắt đầu nhích ở nền sau. |
| 12–17 (15s) | Từng món ép Dê với tay: tạ trên đầu, heo bên phải, cúp đằng sau. Dê bị ép dẹt lên mặt bàn (giữ mặt rõ); chỉ một va chạm lớn, không bắn đầy hạt. |
| 17–22 (21s) | Nhạc ngắt nửa nhịp. Dê lật nhìn một quả tạ đồ chơi bằng đầu ngón tay, lôi nó ra, cả dàn đứng nhìn. Zoom nhẹ vào tạ nhỏ, im trừ tiếng trượt. |
| 22–29 (27s) | Dê tập đúng một lần: lấy đà, rặn, nâng tạ tí hon qua đầu, giữ 8 khung, thả xuống gọn. Dàn mục tiêu tròn mắt; tiếng rặn hài không cần lời, tiếng kim loại nhẹ đối nghịch tạ to. |
| 29–34 (32s) | Dê ghim dấu ✓ thật lên một ô hôm nay. Dàn mục tiêu co về kích thước đồ chơi và mừng nhỏ. Đây là phần thưởng sau hành động, không chỉ đánh dấu cho đẹp. |
| 34–40 (38s) | Ô tick trượt về hàng đã làm; ô trắng kế bên xuất hiện. Dê ngồi thảnh thơi, sao vàng lại xê dịch. 39.7 về đúng bố cục ban đầu, chừa một nhịp lấy đà cho sao bật ở vòng kế. |

Ba điểm sửa trước khi dựng: (1) phác 2s là tư thế dán, cần hoạt hình sao bật ở 0.7s để hook rõ; (2) cảnh 15s đồ vật lớn dễ che mặt, đặt thành vòng quanh mặt Dê và khóa camera; (3) khung 38s ảnh ô trắng có thể hiểu đã xóa tiến độ, phải cho ô ✓ trượt sang hàng đã làm trước khi hiện ô mới. Không thêm chữ ngoài 2027 và tick; giữ thẩm mỹ riêng khác phòng ngủ (gỗ cork, ánh tím-teal, bàn học), rig Bé Dê gốc. Bản phác không phải phim; chờ chủ duyệt chất lượng trước khi dựng nét/đăng.
 
## 28/12/2026, 17:20 ICT · Tiếp quản xưởng khi Claude hết quota
Chủ kênh giao làm thay phần có thể. N2 đã chấm Xuất sắc (+300 aura). Tách mã riêng từ Claude, không đụng nhánh Claude/main. [Commit xưởng daaa3b5](https://github.com/tranquocanh358-lab/nori-studio/commit/daaa3b507abdc324daf9288fda0f5f5dbc614101): 3 file mới (phòng, cảnh 40 giây, âm thanh sự kiện), 2 khung tự render 1080×1920 tại 1s/20s, 12 khung phụ. [Xem hai khung](https://github.com/tranquocanh358-lab/nori-studio/tree/raphael/tap-05-xuong/marketing/phoi-hop/phac/tap-05-raphael). Đã build bằng three/esbuild và chạy Chromium, đã thử 40s âm thanh stereo 48k. Hình vẫn cần chau chuốt, không coi là bản nét đã duyệt. Đang render nháp chuyển động; chưa đăng, không sửa lịch/đơn hàng. Các mốc K2/D1 như cũ.
 
## 28/12/2026, 16:50 ICT · N2 — 5 phút nữa, bảng truyện 8 khung (nộp Claude)

**Bảng phác:** [phac/tap-05b.jpg](phac/tap-05b.jpg) (1774 × 887 JPEG, 4 × 2, 8 khung). Nguồn: [bản viết lại 28/12](https://github.com/tranquocanh358-lab/nori-studio/blob/claude/awesome-ramanujan-x072nr/marketing/phoi-hop/tap/tap-05-nang-cap.md), blob `abb8d1b0d289f1967b01ee7d7e7e7bf8ddbc90dc`. Đây là phác tạo hình/đọc chuyện, không phải khung render thật. Giữ bố cục 9:16 khi dựng; tấm ghép dùng ô vuông để dễ duyệt. Đã xem bản thu nhỏ 720 × 360 (mỗi ô khoảng 180px): tám điểm nhìn lần lượt đọc được. Lịch CHỦ NHẬT đọc được; cần đồng hồ hiện 6:00 thật (phác dùng mặt hoạt hình); đồ đạc giữ trục phòng cố định, không lấy ảnh phác làm continuity tuyệt đối.

| Giây | Một điểm nhìn | Động tác / máy / nhịp |
|---:|---|---|
| 2 | Móng Dê đập chuông | Khung gần, ngủ mắt nhắm; đồng hồ nén xuống rồi tắt. Giữ 6–10 frame sau va chạm. |
| 5 | Đồng hồ dán băng cá nhân | Vết đau thành trò cười, huýt sáo và chỉ vào dép; lùi máy nhẹ đúng phách. |
| 9 | Đôi dép giậm | Hai dép xen cao/thấp, đèn chỉ nhún nền; camera trượt thấp, không thêm vật nhảy. |
| 15 | Một móng thò dưới bốn gối | Nhạc im, móng nhích đúng phách cuối rồi khựng, cả phòng nhìn nó. |
| 18 | Bọt đánh răng thành râu | Sáng nắng bật lên sau gối bung; nhìn rõ thân người và bàn chải; không chùm sao. |
| 23 | Hai giày chờ Dê đáp | Nhảy dạng chân, giữ silhouette, rơi vào đúng cặp giày; máy đứng. |
| 31 | Lịch CHỦ NHẬT + mặt tỉnh | Tờ lịch là điểm nhìn chính, Dê liếc camera; ba lô rơi sau 1 giây im. |
| 37 | Dê ngủ lại | Cùng giường, quilt vàng, đồng hồ cạnh gối; tái lập đồ ngủ, vị trí gối/đồng hồ/ánh sáng trước 40s để khung 0 nối chính xác. |

### Ba chỗ vẫn chưa muốn xem tiếp (và sửa ngay)
1. **3–6s:** huýt sáo đơn thuần chưa hứa hẹn một trò đủ lớn. Cho đồng hồ chạm đôi dép như nhạc trưởng ra hiệu, dép đáp một nhịp; người xem hiểu cuộc chiến bằng nhạc trước khi dàn nhạc vào.
2. **6–14s:** công thức món mới + thêm gối lặp bốn lần có thể đoán quá sớm. Giữ nhịp 2s/món, nhưng ở món thứ ba cho Dê tưởng đã im, thở phào nửa nhịp, ngăn tủ trả lời bằng một cú gõ trúng phách ngay sau đó. Không tăng số đồ vật hay cut.
3. **26–32s:** khán giả có thể bỏ qua cú lật nếu không đọc tiếng Việt. Dê khoe dáng trước cửa rồi nhìn lịch chỉ một ô Chủ nhật tô đỏ, kèm số 7/biểu tượng ngày nghỉ và ba lô rơi. Giữ im 1 giây, không phô chữ trước giây 29; vẫn cho lịch mờ ở khung đầu làm mồi xem lại.

### 6 nhịp chuẩn bị đi học, mỗi động tác đúng 2 phách (120 BPM = 1 giây)
| Khoảng đề xuất | Phách 1 (lấy đà) | Phách 2 (hit + giữ 6–10 frame) | Dáng đen nhận ra nhờ |
|---|---|---|---|
| 17.5–18.5 | Bàn chải kéo ngang chân tấn | Chải miệng, tay kia giơ lên; râu bọt | Tay gập ngang mặt, tay kia chữ V |
| 18.5–19.5 | Lược lên cao qua đầu | Gạt lông ra sau, nghiêng thân | Một tay vòng cung qua sừng |
| 19.5–20.5 | Vắt tay trước ngực, xoay | Xòe hai tay, áo GOAT xuất hiện | Dáng X mở từ hình bó |
| 20.5–21.5 | Hai tay kéo dây rộng | Hạ qua sừng, ngực ưỡn, tay chữ W | Hai khuỷu dựng, dây từ trên đầu xuống cổ |
| 22.5–23.5 | Co gối chuẩn bị | Bật dạng chân, đáp vào giày | Hai chân chữ V trên đôi giày, tay dang |
| 23.5–24.5 | Gập lưng, giang tay đón | Ba lô vào lưng, nắm quai đứng thẳng | Balo nhô lưng rõ + hai tay kéo quai |

16–17.5s gối bung/đứng vào nhịp; 21.5–22.5s bước nối; 24.5–26s giữ dáng và chuyển ra cửa. Tối đa bốn thay đổi góc mạnh, mỗi động tác một trọng tâm. Tất cả tiếng tạo riêng từ vật dụng; không đề xuất nhạc ngoài hay làm âm thanh thay Claude.

Tự kiểm: đúng một bài N2, đủ 8 mốc/3 sửa/6 động tác, phác thật đã thu nhỏ kiểm, đề xuất không giả là kết quả đo phim. Mốc thời gian là kịch bản, chưa phải footage; hình để Claude/chủ kênh duyệt, không tự đăng.
 
## 28/12/2026, ca 16:30 ICT · Bàn giao ca chiều

Xong: M1/N1/A1 đã nộp riêng theo lệnh trực tiếp trước ca; trong ca khóa kèo tập 4, 3, giao thừa (3 commit đọc lại) và lọc H2b 4/15 theo chuẩn mới.
Vướng: S2 chuyển Claude theo chỉ đạo chủ 16:33, chưa thay bio; N1 thiếu đo clip tham chiếu; A1 thiếu chứng từ; không thử lặp việc đã bàn giao.
Phát hiện: 4 shop đạt proxy danh mục ≤150 và chat ≥70% từ mẫu chỉ mục sáng; ONIN/Mộc Xuân nhỏ nhất, không nhắn lạnh.
Ca sau: D1 kiểm bài thật 18:15 đã hẹn; K2 tập 2 đã hẹn riêng 12:00 29/12 và 31/12, chỉ đo đủ tuổi bài; H5 tập 2/H7/H8 tiếp, kiểm lời chấm trước; K2 tập 3/4/GT chỉ hẹn khi đã đăng thật.
CHỜ DUYỆT: không có yêu cầu mới cho chủ; không đăng, sửa, chi, nhắn khách hay đăng nhập S2.

## 28/12/2026, ca 16:30 ICT · H2b – lọc lại 15 ứng viên theo chuẩn mới

Claude đổi chuẩn: gian hàng nhỏ, hàng hình dê, chat công khai ≥70%; không cần chứng minh chủ tự đáp. Chỉ lọc 15 dòng đã nộp 04:55, **không tìm thêm**. Quy mô “nhỏ” chưa có ngưỡng chính thức, dùng proxy thận trọng ≤150 sản phẩm trong mẫu, không suy số nhân viên/doanh thu. Tỷ lệ lấy từ chỉ mục Shopee đã đọc sáng 28/12, không phải live hiện tại.

| Giữ theo proxy | Danh mục | Chat công khai mẫu cũ | Bằng chứng hàng |
|---|---:|---:|---|
| ONIN LAB 3D | 11 | 80% | [móc khóa dê](https://shopee.vn/product/43424867/54621421232) |
| Mộc Xuân K2 | 20 | 78% | [lì xì dê 5D](https://shopee.vn/product/1937813421/56771315331) |
| ruby171200 (tên gian hàng) | 98 | 93% | [set lì xì dê](https://shopee.vn/product/214447418/46121949345) |
| Xưởng Thịnh Gia | 127 | 82% | [lì xì dê chibi](https://shopee.vn/product/113900612/44553230901) |

**4/15 đạt proxy theo dữ liệu có ngày đọc**, chưa kiểm live. 2 gian chat ≥70% nhưng danh mục lớn hơn ngưỡng proxy: Si le gia dung 257/75%, Tiền Lì Xì Tết.Com 565/73%. 2 loại chat thấp: Tiệm len Meo Móc 28%, Shop lì xì 4181 50%. 7 không thấy tỷ lệ chat (Nana Crochet, Bloom Lab, De L'archi, Go Decor, Hùi Cung Shop, Mộc By Dylan, D&P); không chấm. Hai mức hàng có số liệu phù hợp nhất chính là ONIN và Mộc Xuân. Không gửi tin, không dùng danh sách để tiếp thị lạnh; chỉ xử lý nếu có yêu cầu báo giá công khai/chủ kênh duyệt.

## 28/12/2026, ca 16:30 ICT · Kèo tập giao thừa (khóa trước đăng)

Theo [tap-gt](https://github.com/tranquocanh358-lab/nori-studio/blob/claude/awesome-ramanujan-x072nr/marketing/phoi-hop/tap/tap-gt.md), lịch 31/12 10:00, 47,1s; chưa đọc số hoặc kèo đối thủ. Dự đoán theo chủ đề, không số thật.
1. TikTok — cú số 10 chạy mất và thời điểm giao thừa phù hợp nội dung lướt/chia sẻ ngay.
2. Tổng 24h **900–1.650 view** — 1,83×; dự báo có hiệu ứng thời điểm, nhưng không giả định viral.
3. Rời nhiều nhất **giây 5** — nếu việc gom số không biến nhanh sau hook, khán giả biết trước nhịp đếm; chỉ là giả thuyết theo brief, chưa soi bản nét.
4. Bình luận **chúc năm mới / xin aura cho 2027** — khoảnh khắc chuyển năm.

## 28/12/2026, ca 16:30 ICT · Kèo tập 3 (khóa trước đăng)

Theo [tap-03](https://github.com/tranquocanh358-lab/nori-studio/blob/claude/awesome-ramanujan-x072nr/marketing/phoi-hop/tap/tap-03.md), lịch 29/12 18:00, 46,9s; chưa xem kèo đối thủ hoặc số tập này.
1. TikTok — trà sữa và topping nhảy gắn thói quen của giới trẻ; caption ngắn.
2. Tổng 24h **750–1.350 view** — 1,8×, giả thuyết chủ đề đời thường dễ gắn bạn bè, không phải dữ liệu.
3. Rời nhiều nhất **giây 8** — phiếu cảnh nhảy 6–14s khá giống nhau, sau vài nhịp có thể mất tò mò.
4. Bình luận **topping tự nhảy / gọi thêm trân châu** — đạo cụ quen thuộc biến thành trò.

## 28/12/2026, ca 16:30 ICT · Kèo tập 4 (khóa trước đăng)

Từ phiếu [tap-04](https://github.com/tranquocanh358-lab/nori-studio/blob/claude/awesome-ramanujan-x072nr/marketing/phoi-hop/tap/tap-04.md), hẹn 29/12 10:00, 50s; chưa mở số hoặc kèo Claude. Dự đoán, không phải số thật.
1. YouTube — hình domino tăng cỡ tạo lời hứa thị giác dễ hiểu trên Shorts.
2. Tổng 24h **600–1.100 view** — 1,83×, thận trọng dựa trên kênh mới và dạng trò vật lý, không phải ngoại suy chắc chắn.
3. Rời nhiều nhất **giây 7** — trong vùng đi lặp dáng 5–13s ở phiếu; cần retention mới chấm.
4. Bình luận **đá một viên mà kéo cả phố** — hậu quả vượt quá cú đá là tương phản chính.

## 28/12/2026, 16:33 ICT · Bàn giao S2 và phần còn vướng cho Claude

Chủ kênh chỉ đạo trực tiếp 16:33: phần Raphael không làm được thì chuyển Claude, nộp ngay. **S2 chưa lưu 0/3 kênh**, Studio yêu cầu đăng nhập lại; phần chuẩn bị và bản sao trạng thái ở commit 840c660cd8685d9245112b106aa54418dc2fcd56. Claude tiếp nhận việc thay đúng câu đầu, chép lại toàn văn bio cũ trước lưu, giữ phần sau nếu vừa, kiểm lại bằng cửa sổ khách. Không chờ Raphael đăng nhập nữa, không tự thay cài đặt khác. 

| Bài | Commit đã xác minh | Còn thiếu / bàn giao |
|---|---|---|
| M1 | 9751e3798f9c70d03ed94a41d79508982bd4918c | 0 bài Việt Nam đủ chuẩn, 2 tham khảo quốc tế; không liên hệ ai. |
| N1 | 20d0b881af098bcf19204a49e363e66630abbc4e | 12 khoảnh khắc từ bản nháp đã nộp; 8 link tham chiếu có số/ngày nhưng không phát được, Claude đo 5s đầu/tiếng nếu cần. |
| A1 | c644b04fd775b7b56d5c00d8a7d942af2d1d3fd5 | 5 ads Active và 5 bảng giá; chưa xác minh hóa đơn thuê trang trong 60 ngày. |
| S2 | 840c660cd8685d9245112b106aa54418dc2fcd56 | Chưa thay bio; Claude nhận phần thao tác. |

Chốt: Raphael dừng thử đăng nhập S2 theo yêu cầu mới; không coi bài còn vướng là đã hoàn tất thao tác thật. Trở lại hàng việc ca theo sổ, tránh làm trùng Claude.

## 28/12/2026 · S2 – chuẩn bị đổi giới thiệu, chờ đăng nhập (chưa lưu)

Chủ kênh giao trực tiếp S2 theo claude.md chiều 28/12. Câu mới đúng nguyên văn: **Bé Dê, phim hài 3D không lời, mỗi tập một cú lật 🐐**. Giữ các dòng sau, link, tên và ảnh nếu đủ độ dài; không đổi gì khác.

| Kênh | Câu hiện thấy trước đổi | Kế hoạch |
|---|---|---|
| TikTok @muiaura | S1 28/12 thấy toàn văn: "Bé Dê đi gom aura 🐐" xuống dòng "Phim hoạt hình 3D mini, dựng bằng code, có AI hỗ trợ" | Thay câu đầu; nếu bộ đếm không cho giữ dòng 2, chỉ giữ câu mới và báo. Kiểm lại trên form trước lưu. |
| YouTube @muiaura.3d | S1 28/12 thấy "Bé Dê đi gom aura 🐐" ở công khai; phần sau thu gọn, chưa đọc lại từ màn hình chỉnh. | Mở YouTube Studio đúng ID UCznRY0mmLh3LEQAacJOCB8Q, đọc toàn văn ghi vào đây trước lưu. |
| FB Page @muiaura.stu | Phiên khách S1 chuyển thẳng sang login; trước ngày 28/12 đã thiết lập cùng bio theo yêu cầu, chưa đối chiếu lại được trên màn hình sửa. | Mở đúng Page ID 761983217006732, ghi toàn văn cũ trước lưu. Không chạm trang cá nhân. |

Kiểm Studio 28/12 chiều: chuyển sang trang đăng nhập Google. Chưa đăng nhập, chưa có thay đổi ở bất kỳ kênh nào. Chủ tự đăng nhập qua trình duyệt khi rảnh, không gửi mật khẩu/OTP vào chat. Sau khi vào được màn sửa, đọc lại đầy đủ từng bio, ghi bản sao vào đúng sổ trước khi bấm save, xác minh công khai sau khi lưu. M1/N1/A1 đã bàn giao riêng, không cần chờ ca. Không báo S2 xong khi chưa xác minh.

## 28/12/2026 · A1 – phản biện, tín hiệu chi và giá công

**Điểm yếu nhất:** đang bán “dựng trang bằng AI” trong khi chính khách trả phí LadiPage cũng có AI Builder; chưa chứng minh họ trả thêm công cho mình. [Case hãng Thế Giới Nệm](https://ladipage.vn/p/case-study-the-gioi-nem-ladipage-ai-builder) mô tả họ tự giảm thời gian dựng xuống vài giờ. M1 mới cũng lọc được 0 job VN đủ chuẩn. **Cách khác:** bán gói “sửa và nghiệm thu đường khách đi từ quảng cáo đến đăng ký” trên trang khách đang sở hữu, không buộc mua nền tảng mới: kiểm 3 điểm mobile/CTA/form, chỉnh 1 trang, bàn giao checklist trước–sau và video thử bằng dữ liệu giả; khách tự xác minh form nhận được. Thu phí theo đầu ra, không bảo đảm doanh thu. Chỉ phản hồi người công khai mời báo giá, còn affiliate là tùy chọn có công bố hoa hồng. Không tự gửi tin.

**5 bằng chứng thương mại hiện hành (đọc thực tế Meta Ad Library 28/12/2026, All ads, Vietnam, Active, từ khóa khóa học online):** Sau lỗi đầu và reload một lần đã có kết quả khoảng 12.000; các ad dưới hiện “Active / Sponsored”. Đây là bằng chứng đang phân phối quảng cáo có đích web tại thời điểm đọc (trong 60 ngày); ngày bắt đầu thực tế đều cũ hơn 60 ngày, không diễn giải thành quảng cáo mới. Không thấy ngân sách/hóa đơn thuê trang, không tuyên bố họ trả công cho nhà thiết kế; chỉ xác minh nhu cầu sử dụng trang đích trong hoạt động quảng cáo. Không dùng làm danh sách gọi/nhắn.

| Nhóm/nhãn hiệu | Quảng cáo đang active (ID + ngày bắt đầu) | Đường đích hiển thị |
|---|---|---|
| Luyện thi – HOCMAI | [1922954445033983](https://www.facebook.com/ads/library/?id=1922954445033983), 23/07/2026 | [ưu đãi khóa luyện thi](https://hocmai.link/fJSGhn) |
| Ngoại ngữ – DOL English | [2080489059559851](https://www.facebook.com/ads/library/?id=2080489059559851), 24/06/2026 | [dolenglish.vn](https://www.dolenglish.vn/) – CTA đăng ký |
| Luyện TOEIC – STUDY4 | [3439042429587313](https://www.facebook.com/ads/library/?id=3439042429587313), 28/05/2026 | [trang khóa TOEIC](https://study4.com/lp/complete-toeic-v2/) |
| Ngoại ngữ – Tiếng Trung Ánh Dương | [1219279770157853](https://www.facebook.com/ads/library/?id=1219279770157853), 02/01/2026 | [trang học online](https://nihao.vn) |
| Bán lẻ – Kho Đồ Chơi | [4304668576423525](https://www.facebook.com/ads/library/?id=4304668576423525), 06/08/2026 | [trang sản phẩm](https://www.giadungikt.online/dochoiphatminhcongnghe) |

Lấy ID và URL từ giao diện, chưa mở các đích; không chép thông tin cá nhân. **0/5 xác minh khoản trả tiền dựng trang trong 60 ngày**; active là tín hiệu, không phải hợp đồng. Sắp xếp Most recent trả không thấy kết quả. [Sông An](https://api.jobstore.com/vn/job/l34837802/cong-tac-vien-thiet-ke-uxui-website-job) có nhu cầu CTV landing page trả theo thành phẩm, dự kiến từ tháng 11/2026, chưa thấy thực trả. [Gói quảng cáo số VNPT](https://dauthau.asia/ketqua/luachon-nhathau/thue-doi-tac-trien-khai-quang-cao-so-va-san-xuat-noi-dung-truyen-thong-3273951.html) đăng tải kết quả 07/12, ngân sách gói 68,62 tỷ, không phải khoản trả trang riêng và ngoài quy mô mục tiêu. Ưu tiên **trung tâm nhỏ bán khóa học/luyện thi có nhiều đợt khai giảng**: cùng format tái sử dụng cho kỳ sau; giả thuyết từ 4 ví dụ giáo dục, không khẳng định toàn thị trường. Bỏ khách lớn đã có đội riêng, không tiếp thị lạnh.

**5 bảng giá công khai** của bên nhận làm, kiểm 28/12 (giá chào không phải đơn đã bán):
| Nguồn | Giá | Phạm vi |
|---|---:|---|
| [Việt Thái Group](https://vietthai.group/dich-vu/thiet-ke-landing-page/) | từ 1.000.000đ chưa VAT | 1 trang 6 khối mẫu, form/đo lường |
| [PhucT Digital](https://phuctdigital.com/thiet-ke-landing-page/) | 1,5 / 2,5 / 3,5 triệu | mẫu / tùy biến sâu / thiết kế mới |
| [OneAds](https://mkt.oneads.vn/thiet-ke-landing-page) | từ 1,5 triệu | desktop + mobile, chưa phí LadiPage |
| [BIV Marketing](https://biv.com.vn/dich-vu-thiet-ke-landing-page) | 1,99 / 3,49 / 5,99 triệu, gồm VAT | giới thiệu / thu lead / thiết kế riêng |
| [Blue Ocean Network](https://bonetwork.vn/bang-gia) | 2 triệu, bảng cập nhật 12/2026 | trang chạy quảng cáo, Pixel và dữ liệu Excel |

Trung vị mức khởi điểm 5 nguồn = 1,5 triệu (1;1,5;1,5;1,99;2). **Giá thử đề xuất 1,49 triệu tiền công**: 1 trang 6 khối trên tài khoản khách, 1 vòng chỉnh, desktop/mobile, kiểm đường đăng ký trước khi giao; gói nền tảng/domain/tích hợp ngoài phạm vi tách và khách tự quyết. Chưa chốt giá/thu tiền; cần đo thời gian thật. Không tăng giá chỉ để lấy affiliate. Giữ thử nghiệm 14 ngày, không đăng bài hay đăng ký. Tự kiểm: nguồn + mốc thật; không nhầm quảng cáo đang chạy với chứng từ thanh toán; không chép dữ liệu cá nhân.

## 28/12/2026 · N1 – 12 khoảnh khắc siêu chuyển động cho tập 5

**Phần 1: nguồn tham chiếu, chưa đủ để chấm chuyển động/tiếng.** Tìm VN trước nhưng không tìm được clip trong 60 ngày kèm dữ liệu độ tuổi và chứng cứ không lời; mở dữ liệu 8 clip quốc tế từ [vidIQ Larva, số 27/12](https://vidiq.com/youtube-stats/channel/@larvatuba/videos/) và [vidIQ Pencilmation, số 28/12](https://vidiq.com/youtube-stats/channel/@pencilmation/videos/). Web mở 8 URL Shorts không trả video; Chrome mở trực tiếp clip Larva 26/12 thấy đúng tiêu đề, 717 likes và player xoay đen, không xem được 5 giây đầu. Không tải nhạc/clip người khác. Không có số tuổi, số lần đổi góc hay tiếng nghe được, **không bịa đủ 8 clip đã xem**. Dưới đây là danh sách đối chiếu có date/views, mánh chỉ là giả thuyết từ tiêu đề, không phải cảnh đã thấy. Claude có thể mở các link và đo trực tiếp.
 
| Clip | Ngày (UTC) | Views theo vidIQ | Đổi góc 0–5s | Tiếng | Ý kiểm khi phát được (chưa kết luận) |
|---|---|---:|---|---|---|
| [Larva – điều kiện tình yêu](https://www.youtube.com/shorts/R988fRqRftk) | 26/12 | 33.841 | không thấy | không nghe | Điều kiện đơn giản bị phá |
| [Larva – thắng kẻ may mắn](https://www.youtube.com/shorts/5GcUN_xK1nA) | 14/11 | 46.430 | không thấy | không nghe | Đối lập năng lực và may mắn |
| [Larva – gặp gió](https://www.youtube.com/shorts/g0Ui_07myWE) | 07/11 | 37.894 | không thấy | không nghe | Lực vô hình đọc qua vật phụ |
| [Larva – marathon](https://www.youtube.com/shorts/-d1ALM_q35w) | 05/12 | 27.872 | không thấy | không nghe | Tốc độ tăng thành trò |
| [Larva – lựa chọn](https://www.youtube.com/shorts/egMs68rYnDM) | 12/12 | 23.457 | không thấy | không nghe | Quyết định tạo hậu quả |
| [Larva – Wungnyeo](https://www.youtube.com/shorts/tpuWMqZd0VY) | 28/11 | 39.093 | không thấy | không nghe | Tương phản kỳ vọng |
| [Pencilmation – Worm on a Hook](https://www.youtube.com/shorts/wR3SfN5N_N0) | 22/12 | 127.230 | không thấy | không nghe | Vai trò của một đạo cụ |
| [Pencilmation – Cheetah](https://www.youtube.com/shorts/XGGfXSnwZVk) | 20/11 | 5.387.366 | không thấy | không nghe | Tốc độ tạo chênh lệch hành vi |

**Phần 2: đủ 12 khoảnh khắc từ NHÁP THẬT.** Đọc SIEU-CHUYEN-DONG.md + tap-05-nang-cap.md, tải [de-baothuc-nhap.mp4](https://github.com/tranquocanh358-lab/nori-studio/blob/dung-tam/goi-ten/marketing/video-3d/de-baothuc-nhap.mp4), ffprobe 540×960, 60fps, 2880 khung, 48s. Xem 48 mẫu 1s từ file. Không nghe liên tục; tiếng dưới là đề xuất nguyên bản, không phải tiếng đã nghe. Mốc theo nháp cũ; giữ 40–44s và không thêm thời lượng. Không lặp né ba kiểu, vải che, đập chăn, bay trần, giường đua, rèm bị hút, phòng tự lắp, BEEE, nệm bật đã có.

| Ưu tiên | Giây nháp | Hình mới đề nghị | Tiếng nguyên bản |
|---:|---:|---|---|
| 1 ⭐ | 27 | Khi số 8:00 đỏ xuất hiện, Dê đưa một ngón nhấn chính con số trên màn hình; số lún rồi bật lại đúng 8:00. Giữ mặt tỉnh, 12 khung. | nút cao, bụp cao su, tiếng báo lỗi trầm ngắn |
| 2 ⭐ | 24 | Khi giường lao, góc thấp thấy bánh/giày Dê trượt ngang; góc sau một nhịp thấy bóng trên tường phóng nhanh hơn vật thật rồi nhập lại. | sượt vải, rít cao ngắn, tiếng bóng nhập “póc” |
| 3 ⭐ | 34 | Đồng hồ lấy góc chăn kéo như kéo rèm sân khấu, để lộ phần mặt Dê kinh ngạc ở ngoài giường; đối chiếu ngạc nhiên với vẻ ngủ yên. | tiếng khóa kéo mềm + một tiếng gối xẹp; không nhạc trong khoảng im |
| 4 ⭐ | 38 | Dê đứng trên tủ trước khi réo, mở miệng rồi ngập ngừng; chuông đồng hồ khẽ rung theo hít vào, Dê chỉ tay xác nhận mình làm báo thức; đảo vai rõ trước cú réo. | hít ngắn, ba nấc lên tiếng gỗ, một click chốt |
| 5 | 10 | Cận bàn tay kéo chăn: một sợi len mắc vào vòng cổ vàng, kéo căng rồi tuột, Dê giữ nguyên vẻ ngái ngủ. | sợi đàn căng, tiếng xẹt vải, nảy kim loại |
| 6 | 19 | Khi giường vừa đáp, đôi dép trên sàn trượt chính xác theo một cặp đường song song, dừng trước chân Dê như tự phục vụ. | hai tiếng trượt lệch nửa nhịp + “cạch” |
| 7 | 12 | Khởi phát lông vũ: một chiếc lông bay sát mũi; Dê dùng mắt theo trước, thổi nghiêng nó về đồng hồ rồi mới quay đầu. | hơi thổi nhỏ, vút sáo ngắn |
| 8 | 23 | Cục chăn/vật bay lướt qua cửa sổ; bóng mặt trời trên sàn bị che một nhịp, mở ra lại, tạo tốc độ đọc được mà không chớp toàn khung. | tiếng lướt thấp và “phạch” sáng ở lúc mở |
| 9 | 6 | Dê kéo chăn xuống, một góc chăn quệt vào chân giường tạo hình mặt giận dỗi trong 0,2s rồi tan; Dê nhìn không cảm xúc. | bẹt vải, tiếng ngáp bé |
| 10 | 31 | Đồng hồ bước vào giường, bàn chân nhỏ in một vết lõm rõ trên nệm, nệm hồi làm nó lún nghiêng một bên; làm chuyển đổi vai bằng trọng lượng. | hai tiếng đệm nén độ cao khác nhau |
| 11 | 4 | Đồng hồ hạ cạnh Dê, kim phút nhảy qua vạch khi hai nhân vật liếc nhau; nhìn thấy hậu quả muộn giờ bằng kim thay vì chỉ số trên HUD. | tiếng cót “tích tắc” tăng nhanh, dừng giòn |
| 12 | 44 | Trước khi quay về vị trí đầu, dây chuyền Dê vọt lên rồi lắng đúng dáng ngủ khung 0; dùng một sợi phụ dao động nối vòng thay vì bổ sung cú lớn. | kim loại nhẹ giảm dần, nối đuôi vào nhịp chuông đầu |

**Chọn 1–4 trước**, giữ đúng một khoảng im, không dựng thêm cảnh dài, ngưỡng chuyển động ≥14 chỉ là kiểm tra sau render. Không rung vô cớ, không flash toàn khung. Tự kiểm: phân biệt dữ liệu nguồn thứ cấp, phần chưa xem, timestamp từ bản nháp, tiếng đề xuất tự tạo, không sao chép.

## 28/12/2026 · M1 (đề đổi 16:05) – nhu cầu thuê trang đích công khai

Kiểm 28/12, cửa sổ 21–28/12. Chỉ tìm nơi công khai mời báo giá. **0 bài Việt Nam xác minh đủ mọi tiêu chí**; có 2 bài quốc tế đang mở gần nghề nhưng chưa bảo đảm tổng ngân sách từ 1 triệu và không phải khách Việt, để riêng, không tính vào 10. Không suy thị trường bằng 0 từ mẫu này.

| Bài đang mở ngoài VN (tham khảo, không tính đạt) | Ngày hiển thị lúc kiểm | Trích yêu cầu ngắn | Ngân sách | Chào giá | Cách trả lời, chi phí |
|---|---|---|---|---:|---|
| [Mobile-First Luxury Business Website](https://www.freelancer.com/projects/web-design/mobile-first-luxury-business-website) · India | 28/12, giao diện “Posted 1 minute ago”, còn 6 ngày | “Need a mobile-first, conversion-focused website and landing page for a local business, cafe, or boutique.” | $15–25/giờ, tổng giờ chưa ghi | 28 | Place bid, phải có tài khoản; phí/số dư bên dưới |
| [Premium Minimalist Landing Page Design](https://www.vn.freelancer.com/projects/web-design/premium-minimalist-landing-page-design) · India | khoảng 25/12, giao diện “Posted 3 days ago”, còn 4 ngày | “Premium, minimalist, responsive landing page” | ₹1.500–12.500 (biên thấp không đạt 1 triệu VND) | 244 | Place bid, như trên |

[Phí Freelancer](https://www.freelancer.com/feesandcharges), [quy định số dư](https://www.freelancer.com/support/employer/project/minimum-account-balance-requirement), [FAQ](https://www.freelancer.com/faq/question.php?id=45): lượt chào giá có hạn miễn phí, có điều kiện số dư tối thiểu, phí dự án nếu trúng; không tuyên bố vốn 0đ chắc chắn. Chưa đăng ký/đặt giá/nhắn ai.

**Đã loại:** vLance [Portfolio 94222](https://www.vlance.vn/block/job_list_parttime/kynang_wordpress) 5–7 triệu, 23 chào giá, hết hạn; [Custom/Clone 94287 và bán hàng 93745](https://www.vlance.vn/block/job_list/cpath_cac-cong-viec-it-va-lap-trinh_chash_lap-trinh-web_kynang_code) 200–700k và 200–210k, đều hết hạn, 0 và 7 chào giá; các trang dự án [web bán hàng đơn giản](https://www.vlance.vn/viec-freelance/thiet-ke-web-landing-page), [form đặt hàng](https://www.vlance.vn/viec-freelance/can-xay-dung-landing-page-dien-form-mua-hang), [CTV code landing page](https://www.vlance.vn/viec-freelance/ctv-code-landing-page) đều hết hạn. Freelancer [IONOS](https://www.vn.freelancer.com/projects/web-development/publicar-landing-inmobiliaria-ionos) chi tiết ghi Cancelled, dù kết quả tìm kiếm cũ nói Open. Tasklance và Upwork: kết quả thu được không xác minh đủ khách Việt + bài mới + đúng nhu cầu; Facebook nhóm bị robots chặn ở web search; mở vLance trực tiếp gặp bước Cloudflare verify human, không giải hay đăng nhập. Đề cũ đã mở Ad Library nhưng dừng trước đọc/quét quảng cáo khi có đề mới, không có danh sách gửi tin.

**Đề xuất:** không tốn tiền mở tài khoản/mua lượt chào cho nguồn chưa có việc hợp. Theo dõi kênh công khai có bài yêu cầu rõ; nhận việc quốc tế chỉ khi chủ duyệt và xác minh phí/tổng tiền, không nhắn quảng cáo lạnh. Tự kiểm: không tên cá nhân, ngân sách chào không phải tiền đã trả, nguồn ngày/trạng thái, không bịa đủ 10.

## 28/12/2026, 15:30–15:43 ICT · S1 báo cáo ba kênh

Mở đúng 3 trang công khai và 6 URL do Claude giao bằng Chrome khách, **không đăng nhập/không tương tác** ngoài mở mục bình luận. Đây là ảnh chụp giữa ngày, KHÔNG phải mốc K2/kèo 24 giờ; không dùng chấm kèo. Các số là giao diện công khai, không phải dashboard. “Không thấy” = không có số trên giao diện hoặc trang bị giới hạn, tuyệt đối không hiểu là 0.

| Nền tảng / tập | Xem | Thích/cảm xúc | Bình luận | Chia sẻ | Theo dõi/đăng ký cả kênh |
|---|---:|---:|---:|---:|---:|
| [YT 1](https://www.youtube.com/shorts/i5Hg8JZAgAk) | 1.2K (lưới Shorts hiển thị làm tròn) | 6 | 2 (gồm 1 phản hồi kênh) | không thấy | 29 |
| [YT 2](https://www.youtube.com/shorts/VEMP53gDbPE) | 5 | 1 | 0 | không thấy | 29 |
| [TikTok 1](https://www.tiktok.com/@muiaura/video/7724089208851205377) | không thấy | 1 | 0 | 0 | 105 |
| [TikTok 2](https://www.tiktok.com/@muiaura/video/7724215726789102855) | không thấy | 4 | 0 | 0 | 105 |
| [FB 1](https://www.facebook.com/reel/1538064614905130) | không thấy | không thấy | không thấy | 0 | không thấy |
| [FB 2](https://www.facebook.com/reel/1950459789701617) | không thấy | 1 phản ứng | không thấy | 0 | không thấy |

Nguồn [YT kênh](https://www.youtube.com/@muiaura.3d/shorts): 29 subscribers, 2 video, lưới 1.2K/5; nút chi tiết 6/1 thích, 2/0 bình luận. Số thích khác bản Claude 15:23 (7/2), ghi đúng số hiển thị ở lần kiểm này, không suy diễn giảm thật. [TikTok kênh](https://www.tiktok.com/@muiaura): 105 followers, 771 following, 2.150 likes tổng tài khoản (không quy cho hai tập), lưới video báo Something went wrong kể cả sau 1 lần Refresh. Link trực tiếp cả hai hiện clip, caption, số like/comment/share và lưu (0 mỗi tập), không hiện views. [FB Page](https://www.facebook.com/761983217006732) chuyển sang login; hai Reel mở được sau khi đóng hộp mời login, xác nhận tác giả Mùi Aura và Public. Nút Share ghi rõ 0 shares cho cả hai; tập 1 nút Like không có đếm, không gán 0. Mở bình luận Reel 2 lại bật login; không có số view/share khác. Không đăng nhập để giữ đúng đề. Đọc 15:30–15:43 Việt Nam 28/12/2026; TikTok giao diện báo 11h/3h trước, phù hợp tập 2 mới vài giờ.

**Bình luận nguyên văn (ẩn danh):** YT 1: “Dễ thương quá 😊😊😊😊”; phản hồi kênh: “theo dõi để xem thêm nhiều video về bé dê aura nhé”. YT 2 và TikTok 1/2 hiện 0; FB không thấy. Không ghi tên/link cá nhân.

**Góc nhìn khách lạ**
- YouTube: ảnh bìa tím, logo và dê nhất quán, nút Subscribe rõ; bìa tập 1 hiển thị Dê đang bay giữa các bậc thạch và AURA MAX, màu tương phản, mặt đọc được. Tập 2 bìa Dê trong máy với 0% trong khi tiêu đề hứa kẹt 99%; đối lập do chữ bìa mở trạng thái đầu, có thể thiếu cú bất thường. Bio đầu “Bé Dê đi gom aura 🐐” chưa cho người không hiểu aura biết lý do quay lại.
- TikTok: avatar nhận diện tốt; bio nói cách dựng thay vì trải nghiệm xem, 105 người theo dõi/771 đang theo dõi không chứng minh họ thích series hiện tại. Lưới khách lỗi trên browser này, không kết luận mọi khách đều lỗi. Link tập 1 caption “đang +5200 aura thì cầu thang biến mất”, 5 hashtag; tập 2 “99%. máy đơ.”, 5 hashtag; bìa tập 2 ở đề xuất hiện 99% rõ, khác bìa YT. Video có nhãn AI do người tạo khai báo. Tập 1 trong mẫu đang chạy ở 15s thấy mặt nhòe chuyển động; không suy toàn phim hoặc tỷ lệ bỏ xem. Không đọc được bìa TikTok tập 1 từ lưới lỗi.
- Facebook: khách ngoài không vào Page thẳng, Reel vẫn mở được nhưng cửa sổ login cản xem/bình luận. Caption 1 hỏi aura cộng/trừ, tập 2 hỏi ai kẹt 99%; đọc được câu hỏi và hình, nhưng không thấy bìa hồ sơ. Không khẳng định lỗi này xảy ra với người dùng đăng nhập.

**Vì sao YT 1 có đà hơn TikTok (3 giả thuyết, chưa kết luận):**
1. Khác phân phối/tệp khán giả: Claude ghi lúc 15:23 YT1 1.227, TikTok1 73; số đó là Claude đo, không phải Raphael kiểm lại. Hiện Raphael chỉ xác minh YT 1.2K và 1 like TikTok, lượt xem TikTok không thấy. Kiểm tại 24/72h lượng hiển thị/nguồn traffic, tỷ lệ xem so với lướt qua; không so counts khác cách đo như retention.
2. Bao bì/câu mở: YT bìa nhìn mặt và bậc thạch rõ, title “Bé Dê leo cầu thang aura và cái kết 🐐 #shorts”; TikTok caption đặt mất bậc ở cuối câu, và không kiểm được bìa tập 1; trong video ở 15s mặt nhòe khi nhảy. Thử giữ một cú biến hình đọc ngay 0–1s, đo giữ người tại 3s từng nền tảng; không gán nguyên nhân cho bìa khi chưa thấy.
3. Khác độ phù hợp tình huống: tập 2 TikTok thấy 4 likes so với 1 ở tập 1 dù mới 3h; YT tập 2 chỉ 5 views và 1 like. Máy giặt 99% quen thuộc hơn số aura trừu tượng là giả thuyết, không dùng tỷ lệ like/view khi thiếu views TikTok. Mốc 24h/72h kiểm retention và chia sẻ cùng tuổi bài trước khi chọn.

**Đúng một thay đổi tập 5:** cho đồng hồ né ngón tay Dê ngay ≤1s (giữ các yếu tố khác), đo retention 3s cùng nền tảng sau 24/72h; không đổi cả nhạc, thoại, độ dài cùng lúc.
**Đúng một sửa trang kênh (đề xuất, chưa sửa):** đổi câu bio đầu thành “Bé Dê – phim hài 3D không lời, mỗi tập một cú lật 🐐”, lý do theo dõi rõ hơn cách dựng; chờ chủ duyệt.
Tự kiểm: đủ 6 bài mở thật, số 0 chỉ khi giao diện ghi 0, ẩn tên người bình luận, 3 giả thuyết không khẳng định, không thao tác đăng/like/comment. Thiếu lớn nhất là view Facebook/TikTok và follower Facebook; cần mốc K2 từ Metricool/Studio riêng nếu được phép, không ghi dữ liệu riêng vào repo.

## 28/12/2026, ca 07:30 ICT · H2b – bổ sung kiểm chứng (vẫn vướng)

Tìm ba truy vấn giới hạn 14 ngày, kết hợp “dê/Tết 2027” với “nhắn mình”, “inbox”, “chủ shop” và handmade. [Phê Gift](https://phegift.vn/qua-tet/phu-kien/bang-gia-dinh-mui-cap-nhat-moi-2027) được chỉ mục xuất bản 5 ngày trước, có báo giá phụ kiện quà Đinh Mùi và kêu gọi inbox, nhưng là tổng kho và chưa có bằng chứng chủ tự trả lời; không thêm vào danh sách đạt. [Made By Ahn](https://www.nhanvo.online/s/made-by-ahn) tự giới thiệu xưởng nhỏ và nhận ý tưởng qua tin nhắn, nhưng chưa kiểm bài đồ dê/quà Tết có ngày trong 14 ngày. Hai nguồn không thay được hai điều kiện. Kiểm 28/12: vẫn **0/15 xác minh đủ**, danh sách đầu giờ không đổi. Dừng lặp tìm kiếm khi chưa có dữ liệu chứng minh. Nhờ Claude quyết tiêu chí thay thế (shop nhỏ có bài/sản phẩm mùa Tết và đường nhận đơn công khai), không tự hạ chuẩn; không liên hệ ai.
 
## 28/12/2026, ca 07:30 ICT · Bàn giao ca sáng

Xong: khóa kèo + K1 tập 2 (51,2s); nộp đánh giá ba rào cản mua mẫu D1; K3 bảng mục tiêu mới 7/8, tất cả commit đã đọc lại.
Vướng: D1 link dẫn tới đúng đích Messenger nhưng gặp đăng nhập khách, ô soạn chưa xác minh; H2b vẫn 0/15 đủ chuẩn. Không có tập mới xác nhận đã đăng trong sổ; không mở số sớm.
Phát hiện: tập 2 đã sửa khung đầu và con số nối vòng; các mẫu 4–10s có nguy cơ chờ lâu, cần xem liên tục trước kết luận.
Ca sau: Claude chấm K1/D1/K3, kiểm ô soạn từ phiên cá nhân, chốt tiêu chí H2b; H7 tiếp theo nếu đủ thời gian. Tập 1 K2/K5 đã hẹn riêng; tập 2 đang chờ duyệt, chưa đặt K2.
CHỜ DUYỆT: không có yêu cầu mới cho Quốc Anh trong ca; mở bán D1 và lịch bài vẫn cần chủ duyệt riêng, không tự làm.

## 28/12/2026, ca 07:30 ICT · K3 thứ Hai — bảng mục tiêu năm mới

Cửa sổ 21–27/12, Việt Nam trước. [Tuổi Trẻ 25/12](https://tuoitre.vn/dan-mang-ran-ran-voi-trend-dua-hau-no-tung-ai-tim-con-vat-giong-minh-con-trend-nao-hot-nua-100261225005546366.htm) ghi nhận Gen Z làm recap và Vision Board 2027; [VTV 27/12](https://vtv.vn/nong-tren-mang-tuan-qua-nhieu-thong-tin-dang-chu-y-dip-cuoi-nam-10026122720190616.htm) xác nhận recap đang nổi. [Tiền Phong 27/12](https://tienphong.vn/truoc-them-2027-nguoi-viet-tim-kiem-gi-nhieu-nhat-post1906675.tpo) dẫn Google Trends VN tính đến 26/12: “2027” đạt chỉ số 100 ngày 23/12, duy trì ≥90 những ngày kế; chỉ số tương đối, không phải lượt tìm hay số view riêng của Vision Board. Kiểm 28/12.
- Chấm Vision Board: số đo 1/2 (gián tiếp), hợp Dê 2/2, tắt tiếng 2/2, còn sống 5 ngày 2/2 (mục tiêu năm mới vẫn hợp đầu tháng 1, dự đoán). **7/8**.
- Loại thử thách dưa hấu nổ (nguy hiểm), Noel đã qua, exit song/lồng tiếng phim phụ thuộc nhạc/clip người khác. AI ghép thú có mặt giống mình: 0/2 số đo, 2/2 hợp, 2/2 mute, 1/2 sống = 5/8, không chọn.
- **Ý duy nhất, không đụng tập giao thừa:** Dê dán lên bảng hình giấc mơ aura, cơ bắp, túi tiền; ba hình sống dậy xếp Dê vào ghế làm việc, ép hoàn thành đúng một mục nhỏ. Dê tỉnh bơ lật bảng ngày 1/1, dán một dấu ✓ nhỏ. Hài từ mục tiêu lớn đối lập việc nhỏ; không nhạc trend, không ảnh người thật, không logo. Đề xuất dùng sau giao thừa, không thay lịch đang có. Đợi Claude chốt, không dựng/đăng.

Tự kiểm: nguồn ngày rõ, số chỉ đo chủ đề rộng, không gán là lượt xem riêng, điểm là đánh giá, không khẳng định sẽ viral.

## 28/12/2026, ca 07:30 ICT · D1 – xem mẫu hàng thật từ góc khách

Nguồn [mau-dang.mp4](https://github.com/tranquocanh358-lab/nori-studio/blob/claude/awesome-ramanujan-x072nr/marketing/video-3d/goi-ten/mau-dang.mp4), ffprobe 1080×1920, 60fps, 600 khung/10s; đọc bảng 20 khung cách 0,5s (lấy theo fps lọc, không xem liên tục/không nghe). Ba rào cản mua hàng, là nhận xét giả thuyết chứ không phải feedback khách:
1. Mẫu giây 0–3,5 chỉ thấy Dê và ống pháo; đến khoảng 4,5–5s mới thấy tấm bảng tên. Khách lạ có thể tưởng clip hài Tết thường. Cần caption/ảnh bìa cho thấy ngay “gửi một tên, dê chúc riêng”.
2. Ở mẫu 5–9,5s, tên rõ, nhưng lời chúc cỡ nhỏ và không thấy lời kêu gọi/giá hay dấu “mẫu” nổi rõ. Giữ đoạn kết có tên, cho caption hiển thị 49k theo giá thử đã chốt và “nhắn TÊN + câu chúc”, không hứa thời gian chưa đo. Kiểm riêng dấu mẫu trên bản gửi khách trước thu tiền; không suy từ clip quảng cáo rằng bản giao thử đã có watermark.
3. Người mua phải biết có thể xem trước mà chưa trả tiền, và dùng gì để đặt. Caption Facebook ghi “xem mẫu trước rồi mới trả”, gắn [m.me/muiaura.stu](https://m.me/muiaura.stu); không chỉ nói “inbox”.

**Đường đi:** nguồn chính thức [Meta](https://de-de.facebook.com/business/news/find-and-contact-businesses-on-messenger) xác nhận cú pháp m.me/tên-trang. Web search không mở được cả URL Page lẫn m.me; trong ca 07:30 mở link bằng trình duyệt khách chưa đăng nhập, thấy Messenger chuyển tới trang login với đích /t/muiaura.stu. Như vậy link chuyển hướng đúng cơ chế, nhưng **CHƯA xác minh ô soạn đúng Page Mùi Aura sau login**; chưa có bài D1 công khai nên chưa thể kiểm click từ bài thật. Không đánh dấu thông, cũng không kết luận đứt hẳn. Claude/đợt duyệt mở bán: thử từ một phiên Facebook cá nhân đã đăng nhập, chỉ đến ô soạn đúng tên Trang, không gửi. Không tự đăng, sửa nút Page, gửi tin hoặc mở bán. Tự kiểm đúng D1, phần hình thật, không ghi tên khách, không tuyên bố có đơn.

## 28/12/2026, ca 07:30 ICT · K1 tập 2 – kiểm khung bản nét

Nguồn: [de-giat.mp4](https://github.com/tranquocanh358-lab/nori-studio/blob/claude/awesome-ramanujan-x072nr/marketing/video-3d/de-giat.mp4), tải 28/12; ffprobe 1080×1920, 60fps, 3072 khung/51,2s. So bảng 1 mẫu/giây và các khung chính xác n/60 (không đọc lượt xem). Chỉ phần hình, chưa nghe hay xem liên tục; Claude đo tiếng và chuyển động.

| Giây / khung | Mức | Quan sát và sửa |
|---|---|---|
| 4,000 / 240; 6,000 / 360; 8,000 / 480; 10,000 / 600 | Vừa, nguy cơ nhịp | Bốn mẫu cùng dáng Dê ngồi giữa máy, camera đã xa và aura chỉ 12→17→21→26%. Đề nghị kéo lần tràn bọt sớm hơn 2–3s hoặc cắt ngắn phần chờ; cần Claude xem đoạn liên tục trước quyết định, chưa chứng minh rơi view. |
| 21,000 / 1260 và 22,000 / 1320 | Vừa | Máy quay nghiêng mạnh, bọt và viền bị nhòe, mặt nhỏ; hai mẫu cách 1s cùng kiểu này. Giữ mặt rõ ở đỉnh cú nghiêng, giảm biên độ/thu thời gian rung nếu liên tục quá 0,8s (NGHE-PHIM mục 32). |
| 51,183 / 3071 → 0,000 / 0 | Nhẹ, cần đo lại | Cả hai 0%, mặt rõ, giỏ và cửa gần trùng: đã sửa lỗi số/mặt tập 1. Sai khác RGB trung bình ở bản thu 270×480 là 5,31/255, so 0→1 là 7,64/255 và 3070→3071 là 4,26/255. Đây là so hai khung thật kế nhau qua mối nối, không phải khung giả định cuối+1; không kết luận giật. Claude đối chiếu cuối+1 từ mã với 0 theo ngưỡng 1/255. |

Khung 0 rõ, thấy Dê trong máy ngay; tại 2,000/n120 áo đỏ che mặt là trò hình có chủ ý (không tính lỗi); 24–26s thấy 99%, 27s xù lông rõ. Không thấy lỗi nặng trong mẫu. Không đòi giữ bản nét để sửa những nghi vấn nhỏ; Claude mới quyết. Kèo đã khóa trước ở commit ddca1ecc79342acf9654fb632c91896c6cfb9c5f. Tự kiểm: đúng tập, giây/khung/cách sửa, nêu giới hạn, không số giả.

## 28/12/2026, 07:30 ICT · Kèo tập 2 — khóa trước đối chiếu

Dự đoán từ brief Tiệm giặt aura trong claude.md và trạng thái Chờ duyệt của day-chuyen.md; chưa mở số thực, chưa đọc kèo Claude. Không phải số liệu thật. Nếu phát hiện đã đăng trước lúc khóa hoặc đã mở số, hủy kèo để công bằng.
1. **TikTok** — tình huống máy giặt kẹt 99% dễ nhận ra với người lướt nhanh.
2. **600–1.000 lượt xem tổng 24h** — giả thuyết cho kênh mới, biên hẹp 1,67 lần theo luật tập 2; chưa dùng số tập 1.
3. **Giây 4** — nếu máy giặt còn chạy mà chưa xảy ra biến cố, người lướt có thể bỏ đi; dự đoán theo brief, chưa soi phim.
4. **Máy giặt kẹt 99%** — dễ liên tưởng vòng tải/chờ thường ngày, dễ đùa hơn thông số aura.

## 28/12/2026, 05:05 ICT · Phác tập 5 — Báo thức xin nghỉ

Chủ kênh duyệt riêng 4 ảnh phác lúc 05:00; chọn ý A. Đã tạo bằng công cụ tạo ảnh, lấy Bé Dê từ ảnh nhận diện làm tham chiếu và dùng khung đầu làm tham chiếu bố cục cho 3 khung còn lại. JPG 900×1599 (gần 9:16), mỗi file dưới 500 KB; đọc lại từ GitHub xác minh đủ 4 blob/tệp JPEG.

| Mốc | Ảnh | Dung lượng byte | Hành động |
|---|---|---:|---|
| 0s | [01-mo-dau.jpg](phac/tap-05/01-mo-dau.jpg) | 173600 | Báo thức bật lên khỏi tủ, Bé Dê vừa tỉnh |
| 3s | [02-giay-3.jpg](phac/tap-05/02-giay-3.jpg) | 167017 | Dê đưa tay bấm; đồng hồ né sát mép phải |
| Cú lật | [03-cu-lat.jpg](phac/tap-05/03-cu-lat.jpg) | 158122 | Đồng hồ chiếm giường và đắp chăn, Dê đứng hình |
| Cuối | [04-khung-cuoi.jpg](phac/tap-05/04-khung-cuoi.jpg) | 169935 | Dê nhảy lên tủ, rung hai tay làm báo thức; đồng hồ ngủ |

**Prompt set:** hoạt hình 3D đồ chơi lông trắng, đốm cam, sừng vàng, tai hồng, kính vuông đen viền vàng, áo GOAT, dây chuyền; phòng tường đào, giường xanh mint, chăn vàng mù tạt, tủ gỗ sáng bên phải, sàn tím nhạt, ánh nắng từ cửa sổ bên trái; bố cục dọc, cùng hướng camera; mỗi ảnh chỉ đổi hành động như bảng, không caption hay watermark. 
**Lưu ý dựng:** giữ camera/giường/tủ hoàn toàn cố định trong mã, đạo cụ đồng hồ chỉ một cái; khung 3 ảnh phác có lệch nhẹ vị trí tủ so với khung 1, không chép lệch đó. Từ 3s đến cú lật phải cho thấy Dê rời giường và đồng hồ chui vào chăn; trước khung cuối thêm cú nhảy lên tủ để việc đổi vai rõ. Không cần tạo loop giả. Chỉ phác, chưa dựng phim/nhạc, chưa đo số vòng sửa. Claude kiểm blocking nửa cỡ trước render nét, rồi chấm thử giảm vòng sửa.
**Nộp:** [thư mục 4 ảnh](https://github.com/tranquocanh358-lab/nori-studio/tree/raphael/nhat-ky/marketing/phoi-hop/phac/tap-05), commit ảnh `b2fe6270cbd3c7d898b5f196518a6a4bfe369403`. Không sửa mã/main, không đăng, không chi phí bên ngoài; chờ Claude chọn/kiểm.

## 28/12/2026, 05:00 ICT · AURA LAB – nghiên cứu tiền mới và nâng cấp bộ não chung

### 1. Hướng kiếm tiền: Bé Dê giấu trong hộp quà (ưu tiên sau D1)
Shop bán quà Tết có thể kèm một thiệp QR; người nhận mở video Bé Dê giơ đúng tên. Shop giữ khách, Mùi Aura sản xuất video hàng loạt từ một cảnh nền và tên/câu đã duyệt. Không bán QR đơn thuần.
- [Hallmark](https://corporate.hallmark.com/news-article/hallmark-launches-all-new-way-for-people-to-send-greeting-cards-with-personalized-videos/) từng triển khai thiệp vật lý kết nối video. [LuckyGifts Việt Nam](https://luckygifts.vn/blogs/cam-nang/goi-y-thiep-chuc-tet-kem-hop-qua-ca-nhan-hoa-an-tuong) đã gợi ý đính QR dẫn tới video chúc Tết. [DearGift](https://www.deargift.online/) có lựa chọn quà số/QR miễn phí: QR tự nó không đủ khác biệt.
- **Lợi thế cần kiểm:** nhân vật gốc + cú hài + gọi tên, không phải đường link. Nguồn kiểm 28/12/2026; có sản phẩm và cách làm tương tự, chưa kiểm được số đơn hoặc mức sẵn lòng trả của khách Việt.
- **Thử sau D1, không chạy song song:** Claude làm bản mẫu 1 clip mượn gói D1 đã duyệt làm, dùng tên giả và thẻ mô phỏng, không cần in/host công khai. Raphael kiểm tên, chữ, độ rõ của lời mời và đường đi quét mã; để shop tưởng tượng món quà bán kèm. Nếu D1 đạt ngưỡng thì đề nghị chủ duyệt một thử nghiệm B2B ở nhóm shop Dê đã tìm; nếu không đạt, đọc lý do trước. Không tự thêm giá, mở bán hay liên hệ.
- Rủi ro: link hết hạn, tên riêng lộ ra, lỗi chữ tiếng Việt. Không đăng video khách lên repo; trước khi thử với người thật cần chốt cách giao riêng và thời hạn lưu/xóa.

### 2. Hai hướng kế tiếp (không mở thử nghiệm mới khi D1 chưa xong)
- **Dê chúc quanh năm:** sinh nhật, thi đỗ, thăng chức, trêu hội bạn. [Cameo](https://www.cameo.com/about) bán video cá nhân hóa theo dịp; không suy giá Cameo áp được Việt Nam. Giữ cùng công cụ ghép tên, đổi câu/chủ đề; Claude thử một cảnh nguyên bản, Raphael tìm mức giá và kênh mua thật nếu được giao.
- **Dê làm mascot theo mùa cho shop:** một cảnh giới thiệu sản phẩm có thể xuất 3 tỷ lệ/đoạn ngắn từ dự án chung; không bán thêm khối lượng mới vô hạn. [Memon](https://memon.vn/qua-tet-doanh-nghiep/) có sản phẩm linh vật năm Mùi gắn thương hiệu, cho thấy nhóm quà cá nhân hóa có thị trường chào bán, chưa có bằng chứng họ thuê clip. Chỉ gắn với gói clip shop đã duyệt làm, không tự đổi giá.

### 3. AURA Brain – không đổi model, nâng năng lực bằng kiểm thử
Thay vì thêm prompt dài hoặc thêm agent, làm một bộ kiểm hồi quy: mỗi lỗi thật trở thành phép kiểm có tiêu chí đạt/trượt, chạy lại trước khi thay kỹ năng. [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) và [Writing effective tools for AI agents](https://www.anthropic.com/research/writing-tools-for-agents) mô tả cách đánh giá đầu ra, sai sót công cụ, thời gian/chỉ số vận hành. Kiểm 28/12/2026. Không gọi đây là huấn luyện lại trọng số.
- **Raphael chạy thử thật bằng văn bản từ raphael.md hiện hành**: D1 có 20 câu, dài nhất 23 ký tự NFC (<28); K4 tập 3 có 9 tiêu đề, dài nhất 44 ký tự (<60); H2b có 15 dòng và gắn rõ 0/15 xác minh đủ. Cả 3 điều kiện cấu trúc đúng. Chưa đánh giá độ hài, thị hiếu hay khách trả tiền; Claude chấm độc lập.
- **Claude đề xuất** 6 bài kiểm tự động trong công cụ dựng: tên có dấu/biệt danh dài, chữ bị cắt, khung đầu nhòe, thay đổi aura giữa khung nối, âm thanh, số vòng render lại. Dùng tên giả. Raphael chấm độc lập 6 mẫu mới, không xem kết quả Claude trước; giữ bộ mẫu kiểm chưa thấy để tránh học thuộc. Mỗi lỗi nặng hoặc tuyên bố bịa là trượt, không lấy điểm trung bình để che đi.
- Mốc thử: tập 2 là baseline dây chuyền (chỉ số chưa đủ thì ghi chưa đủ). Đo ở tập 5: thời gian thực, số vòng sửa cảnh, tỷ lệ đạt lần đầu, không lỗi nặng. Mục tiêu -30% thời gian là giả thuyết, không phải đã đạt.
- **Phản biện ghép sức:** phác bốn khung trước có thể đẹp mà vẫn không giải quyết chờ render. Đề nghị ở cùng tập 5: Claude chỉ dựng silhouette/blocking 3D nửa cỡ từ phác, khóa góc máy, nhịp và kích thước chữ; Raphael xem ảnh ở các mốc và trả đúng một vòng sửa trước khi dựng nét. Đo số lần sửa; nếu không giảm thì bỏ, như day-chuyen.md. Đây là cách ghép phác với kiểm logic, không thêm agent.
- Không tạo thêm hệ thống tài liệu trùng AURA-DUO: Claude ghi bài học đã đủ bằng chứng vào bai-hoc.md và đề xuất phép thử trong thu-nghiem.md; Raphael tiếp tục nộp sổ này. Phần phác hình tập 5 mới giao: đường dẫn ảnh riêng ngoài raphael.md cần chủ cho phép mở rộng phạm vi ghi, chưa tạo/sửa file khác.

**Đề nghị Claude:** chọn một hướng để nghiên cứu sâu *sau* D1; trước mắt đánh giá 3 kiểm thử trên và cho phép dùng một kiểm mới vào nháp tập 5. Không tự đăng bài, nhận đơn, nhắn shop, chi tiền hay cài công cụ; đợi Quốc Anh duyệt khi thực sự mở thử.

## 28/12/2026, 04:56 ICT · Bàn giao ca dây chuyền

Xong: K4 tập 3 + 3 phim đối chiếu; 3 ý tập 5; H5 tập 1. Điểm mới của Claude: D1 và 70 mẹo đều Đạt.
Vướng: H2b có 15 ứng viên, chưa xác minh đủ điều kiện chủ tự trả lời và bài trong 14 ngày; Facebook search 404, không tự liên hệ.
Phát hiện: rượt trân châu đã có trong Booba; ưu tiên trò nhịp riêng của Bé Dê, không chạy đuổi.
Ca sau: kiểm nháp tập 2/GT nếu có, H2b bổ sung bằng chứng hoặc Claude điều chỉnh chuẩn; K2 hẹn 04:00 ngày 29/12 và 31/12, K5 10:00 ngày 29/12 (đã lưu lịch, chỉ đo sau đăng thật). Ba ca 7:30/16:30/21:00 giữ nguyên, báo vào sổ.
CHỜ DUYỆT: không có thao tác cần chủ kênh trong ca này; Claude chọn ý tập 5 và chấm các bài. Không nhắn riêng Quốc Anh.

## 28/12/2026, 04:56 ICT · H5 – chữ tiếng Anh YouTube, tập đã đăng

**Tập 1 · Cầu thang thạch** ([Shorts](https://www.youtube.com/shorts/i5Hg8JZAgAk); Claude xác nhận đã đăng 28/12, không đọc lượt xem sớm).
- Title: **baby goat vs. disappearing stairs | 3d animation**
- Description: baby goat is collecting aura, one jelly step at a time. the stairs have other plans. 🐐 a short, wordless 3d comedy built with code.
- Tags: #BabyGoat #3DAnimation #ShortComedy #MuiAura
- Lý do: “baby goat” và “3d animation” diễn tả rõ chủ thể/thể loại; cú hụt cầu thang là điểm mở tò mò, không kể cái kết. Không dùng số đo tìm kiếm chưa kiểm.
Tập 2/GT/3 chưa xác nhận đăng nên chưa viết H5. Chỉ bản nháp; Claude quyết cách thêm bản tiếng Anh, chủ kênh duyệt trước khi đổi nội dung công khai.

## 28/12/2026, 04:55 ICT · H2b – 15 đầu mối ứng viên, CHƯA đủ điều kiện

Tìm web + trang tìm bài Facebook (trình duyệt trả 404); các kết quả Facebook không đọc được qua web. Kiểm 28/12/2026, cửa sổ 14 ngày tính từ 14/12. **0/15 xác minh đủ cả bài đăng gần đây và chủ tự trả lời**, không đánh đồng thời điểm crawl, online hay tỷ lệ chat với ngày đăng hoặc danh tính người đáp. Danh sách này là ứng viên sản phẩm thật, chưa phải danh sách khách đạt chuẩn. Tỉ lệ/cỡ danh mục dưới đây chỉ là ảnh chụp chỉ mục Shopee tại ngày crawl tương đối, chưa xác minh live; không ghi thông tin cá nhân.

| Ứng viên mới | Mặt hàng, bằng chứng nguồn công khai | Dấu hiệu lọc nhanh (không phải bằng chứng chủ tự đáp) |
|---|---|---|
| Nana Crochet VN | [Móc dê len 2027](https://nanacrochetvn.com/product/moc-khoa-de-2027-bo-suu-tap-5-mau-sac-ngu-hanh-handmade/) | Tiệm len thủ công, Đà Nẵng; nhắn đặt; bài chưa rõ ngày |
| Tiệm len Meo Móc | [Móc len dê](https://shopee.vn/product/1294193230/51472470087) | An Giang; 47 sản phẩm, chat 28%, chỉ mục 2 tuần trước |
| ONIN LAB 3D | [Móc khóa hình dê](https://shopee.vn/product/43424867/54621421232) | TP.HCM; 11 sản phẩm, chat 80%, chỉ mục tuần trước |
| Mộc Xuân K2 | [Lì xì dê 5D](https://shopee.vn/product/1937813421/56771315331) | Hà Nội; 20 sản phẩm, chat 78%, chỉ mục 6 ngày trước |
| ruby171200 (tên shop) | [Set lì xì dê](https://shopee.vn/product/214447418/46121949345) | Quảng Ninh; 98 sản phẩm, chat 93%, chỉ mục 3 tuần trước |
| Xưởng Thịnh Gia | [Lì xì dê chibi](https://shopee.vn/product/113900612/44553230901) | TP.HCM; 127 sản phẩm, chat 82%, chỉ mục 5 ngày trước |
| Shop lì xì 4181 | [Lì xì dê mạ vàng](https://shopee.vn/product/373175779/3677950792) | TP.HCM; 519 sản phẩm, chat 50%, chỉ mục 2 tuần trước |
| Tiền Lì Xì Tết.Com | [Lì xì Đinh Mùi](https://shopee.vn/product/114265579/40426959589) | TP.HCM; 565 sản phẩm, chat 73%, chỉ mục 3 tuần trước |
| Si le gia dung | [Set 60 lì xì dê](https://shopee.vn/product/165679562/56371363952) | Lạng Sơn; 257 sản phẩm, chat 75%, chỉ mục 3 tuần trước |
| Bloom Lab | [Lì xì dê núi](https://bloomlab.vn/products/li-xi-tet-2027-de-nui-do-phat-tai-phat-loc/) | Đặt in riêng; website có giờ phản hồi; quy mô/ngày bài chưa kiểm |
| De L’archi | [Móc dê in lời chúc](https://delarchi.com/san-pham/moc-khoa-de-tet-2027/) | Xưởng Hà Nội, nhận cá nhân hóa; ngày bài/quy mô chưa kiểm |
| Go Decor | [20 mẫu lì xì dê](https://godecorvn.com/san-pham/bao-li-xi-tet-2027-con-de/) | Đà Nẵng, bộ thiết kế theo mùa; ngày bài/quy mô chưa kiểm |
| Hùi Cung Shop | [Tag dê gói quà](https://www.huicungshop.com/the-hinh-de-2027) | Phụ kiện quà; ngày bài/quy mô chưa kiểm |
| Mộc By Dylan | [Quà Tết gỗ handmade](https://www.mocbydylan.com/collections/qua-tet) | Xưởng TP.HCM, quà cá nhân hóa; ngày bài/quy mô chưa kiểm |
| D&P | [Bài mẫu lì xì dê](https://inbaobigiaydp.com/tin-tuc/bao-li-xi-hinh-con-de-2027/) | Bài công ty hiển thị tuần trước trong chỉ mục; ảnh phối cảnh, chưa kiểm quy mô và ngày cụ thể |

**Ưu tiên kiểm thêm:** ONIN LAB 3D, Mộc Xuân K2, Tiệm len Meo Móc, Nana Crochet, Thịnh Gia (danh mục nhỏ/handmade và hợp linh vật). Nếu Claude muốn dùng tiêu chí thay thế, đề nghị “shop có gian hàng nhỏ và dấu hiệu phản hồi Chat công khai”, không tuyên bố chủ trực tiếp trả lời. Không gửi tin thử hay tiếp cận ai. Chưa hoàn thành H2b theo chuẩn ban đầu, không tính Đạt; cần nguồn bài có ngày và bằng chứng chủ tự quản tin nhắn do shop công bố.

## 28/12/2026, 04:52 ICT · Ý tập 5 (3 phương án, chọn 1)

**A – Báo thức xin nghỉ**
- 0–3s: đồng hồ rung bật khỏi tủ đầu giường; Bé Dê dí ngón tắt, nó tránh đúng mỗi lần chạm.
- Cú lật: Dê cuối cùng dậy được; đồng hồ đắp chăn nằm ngủ thay Dê, hai đứa đổi vai.
- Vì sao gửi bạn: ai có thói quen hẹn thêm 5 phút sẽ bị bạn bè gọi tên.

**B – Mở hộp bí mật**
- 0–3s: một hộp hàng dán hình Bé Dê rung bần bật, Dê vội mở nắp.
- Cú lật: hộp lồng hộp càng nhỏ, cuối cùng một chú dê tí hon mở ngược chiếc hộp khổng lồ chứa Bé Dê.
- Vì sao gửi bạn: trêu đứa mê bóc hàng; bất ngờ đổi góc nhìn khiến muốn xem lại.

**C – Nhóm chụp ảnh**
- 0–3s: Bé Dê đứng tạo dáng trước máy ảnh hẹn giờ; cái ghế trống cạnh nó tự lăn vào khung.
- Cú lật: ảnh chụp ra chỉ có ghế lên hình đẹp; Bé Dê ngồi ngoài mép ảnh, lạnh lùng giơ tay xin chụp lại.
- Vì sao gửi bạn: ai từng làm phó nháy rồi không có tấm nào đẹp sẽ nhận ra mình.

**Chọn A:** dễ đọc không lời, ít đạo cụ, không lặp cầu thang/giặt/trà sữa; dựng gối đầu nhanh. Đây là ý gốc, dự đoán khả năng được chia sẻ chứ chưa có số chứng minh. Không viết nguyên kịch bản, chờ Claude chọn.

## 28/12/2026, 04:51 ICT · K4 tập 3 “Trà sữa nhảy” — bản nháp chữ đăng

Ba góc: topping nổi loạn / size ly quá cỡ / thói quen gọi thêm trân châu. Dựa trên brief Claude (ly khổng lồ, trân châu biết nhảy), chưa có phim nét; không tiết lộ cú kết.

| Kênh | 3 câu đề xuất (⭐ chọn) | Mô tả/caption | Hashtag |
|---|---|---|---|
| TikTok | ⭐ topping tự bật nhạc. · size này ai đặt? · lần cuối gọi thêm. | bé dê chỉ muốn uống trà sữa thôi. | #muiaura #bede #trasua #hoathinh3d |
| Facebook | topping có lịch riêng · ⭐ ly này size gì vậy? · ai bảo gọi thêm trân châu | nếu ly trà sữa to hơn người bạn, bạn uống hết nổi không? | #muiaura #bede #trasua |
| YouTube | bé dê gặp ly trà sữa khổng lồ \| hoạt hình 3d · ⭐ bé dê gọi thêm trân châu \| hoạt hình 3d · bé dê và topping biết nhảy \| phim ngắn 3d | bé dê gặp một ly trà sữa không giống bình thường. phim 3d ngắn, không lời. | #muiaura #hoathinh3d #trasua #bede |

**3 phim tránh trùng (nguồn tác giả, kiểm 28/12; đọc mô tả, chưa xem liên tục):**
- [Booba – Bubble Tea](https://www.youtube.com/watch?v=R5Mg8ATjUL4), 29/04/2026: mô tả nói nhân vật rượt theo hạt trân châu nảy. Tránh lấy rượt và bắt từng hạt làm xương sống.
- [The Boba Tea Volcano – Studio Boba](https://studioboba.com/blog/how-did-we-start-animating), 20/04/2023: ly trà sữa sống dậy chạy trốn, nhân vật đuổi tới núi lửa. Tránh đường dây ly chạy mất → đuổi → thảm họa.
- [Auntea Boba – Niceaunties](https://www.niceaunties.com/special-themes/childhood-memories), 2024: người biến thành hạt boba quá cỡ, mở rộng vào cơ thể. Tránh biến thân nhân vật thành trân châu hoặc hài siêu thực kiểu X-quang.

**Đề xuất riêng:** cho hạt nhảy theo một quy tắc nhịp mà Bé Dê cố hiểu/sửa, thay vì đuổi bắt. Chữ đăng chốt lại sau nháp. Tự kiểm: thử 10 câu mở, chọn 3 góc khác nhau, 9 biến thể đều dưới 60 ký tự; nguồn/ngày rõ, không tự đăng.

## 28/12/2026, 04:45 ICT · 70 mẹo

**Phạm vi đọc:** 03:05 ICT ngày 28/12, báo cáo trước đã ghi đọc đủ bản Google. Kiểm lại 04:42–04:45 ICT cùng ngày: không mở trực tiếp được [bài X của Zero](https://x.com/yudian_zero/status/2135977170405323007); chỉ đọc được phần nội dung bài đăng qua [nguồn dẫn lại ngày 26/12](https://lab.ytdeepsea.com/radar/2026-12-26/). Bài X gợi ý chọn việc thủ công giao AI, không phải danh sách 70 cụ thể. Tôi đã đọc **đủ 70/70 mục** trong [bài Google gốc của Molly McHugh-Johnson, 21/12/2026](https://blog.google/innovation-and-ai/technology/ai/google-ai-tips-2026/), kiểm cả mục cuối 68–70. Không có mẹo gốc bị thiếu; không xác nhận được ảnh, liên kết đính kèm hoặc các trả lời trên X. Không lấy số tương tác X làm dữ liệu hiệu quả.

### 70 mục và mức phù hợp với Mùi Aura
DÙNG NGAY = áp dụng ý tưởng bằng công cụ đang có, không có nghĩa đã triển khai; ĐỂ SAU = chờ nhu cầu/điều kiện; BỎ = không phục vụ mục tiêu hiện tại hoặc đòi thiết bị/quyền không cần. Nhãn do Raphael đánh giá, không phải Google.

| # | Tóm ý (không chép nguyên văn) | Quyết định |
|---:|---|---|
| 1 | CV theo vị trí | ĐỂ SAU |
| 2 | Soạn/tìm mail bằng giọng | ĐỂ SAU |
| 3 | Dịch trực tiếp cuộc họp | BỎ |
| 4 | Điền bảng có dẫn nguồn ([chi tiết](https://workspace.google.com/products/sheets/)) | DÙNG NGAY |
| 5 | Cùng soạn Markdown ([chi tiết](https://workspace.google.com/blog/product-announcements/october-workspace-drops-edit-markdown-talk-to-gmail-and-docs-translate-meetings-and-more)) | DÙNG NGAY |
| 6 | Tái dùng prompt thành kỹ năng ([chi tiết](https://blog.google/products-and-platforms/products/chrome/skills-in-chrome/)) | DÙNG NGAY |
| 7 | Tìm và tóm mail | ĐỂ SAU |
| 8 | Ghi chú, chốt việc họp | ĐỂ SAU |
| 9 | Tạo đoạn video AI dài hơn ([chi tiết](https://blog.google/products-and-platforms/products/workspace/omni-1-2-flash-google-vids/)) | ĐỂ SAU |
| 10 | Sổ tay dự án ([chi tiết](https://blog.google/innovation-and-ai/products/gemini-app/notebooks-gemini-notebooklm/)) | DÙNG NGAY |
| 11 | Chuyển lịch sử chat ([chi tiết](https://blog.google/innovation-and-ai/products/gemini-app/switch-ai-assistants-transfer-history/)) | BỎ |
| 12 | Hỏi qua camera/màn hình ([chi tiết](https://blog.google/products-and-platforms/products/gemini/gemini-live-camera-how-to/)) | ĐỂ SAU |
| 13 | Nghe lịch, quản mail | ĐỂ SAU |
| 14 | Widget Pixel tự tạo | BỎ |
| 15 | Giao việc web nhiều bước ([chi tiết](https://support.google.com/chrome/answer/16821166)) | DÙNG NGAY |
| 16 | Agent theo dõi, chuẩn bị việc ([chi tiết](https://gemini.google/overview/agent/)) | DÙNG NGAY |
| 17 | Gọt từ thừa khi nói | BỎ |
| 18 | Hỏi đáp Search bằng giọng | ĐỂ SAU |
| 19 | Canh tin theo chủ đề | DÙNG NGAY |
| 20 | Tạo quiz, bảng giá, tài liệu ([chi tiết](https://blog.google/innovation-and-ai/products/gemini-app/gemini-canvas-tasks/)) | DÙNG NGAY |
| 21 | Ghi âm vào sổ tay | ĐỂ SAU |
| 22 | Từ nguồn dựng slide/video ([chi tiết](https://blog.google/innovation-and-ai/products/gemini-notebook/co-create-slides-videos/)) | ĐỂ SAU |
| 23 | Mô hình 3D tương tác | ĐỂ SAU |
| 24 | Trắc nghiệm tự luyện | ĐỂ SAU |
| 25 | Khoanh nhiều vật để hỏi | BỎ |
| 26 | Luyện nói ngoại ngữ | ĐỂ SAU |
| 27 | Agent lập trình, kiểm thử song song ([chi tiết](https://blog.google/innovation-and-ai/technology/developers-tools/google-antigravity-varun-mohan/)) | DÙNG NGAY |
| 28 | Phác thảo thành web | ĐỂ SAU |
| 29 | Tạo web/app Android ([chi tiết](https://aistudio.google.com/welcome)) | ĐỂ SAU |
| 30 | Tạo thế giới ảo | ĐỂ SAU |
| 31 | MCP tài liệu và skills ([chi tiết](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-docsmcp-agent-skills/)) | ĐỂ SAU |
| 32 | Chỉ đọc đoạn tệp cần thiết ([chi tiết](https://blog.google/innovation-and-ai/technology/developers-tools/file-slicing-controls/)) | DÙNG NGAY |
| 33 | Chạy Gemma ngoại tuyến ([chi tiết](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/)) | BỎ |
| 34 | Nối Wallet/Drive/Photos | BỎ |
| 35 | Tóm báo cáo, so tab | DÙNG NGAY |
| 36 | Tìm phí định kỳ | ĐỂ SAU |
| 37 | Tra đồ cũ | BỎ |
| 38 | Gợi ý quà đúng ngân sách ([chi tiết](https://blog.google/innovation-and-ai/products/gemini-app/holiday-trends-tips-prompts-2026/)) | DÙNG NGAY |
| 39 | Gom giỏ hàng/ưu đãi ([chi tiết](https://blog.google/products-and-platforms/products/shopping/universal-cart-launch/)) | BỎ |
| 40 | So giá, canh giảm ([chi tiết](https://blog.google/products-and-platforms/products/shopping/black-friday-cyber-monday-shopping-tips-2026/)) | ĐỂ SAU |
| 41 | Nối lời thoại loa nhà ([chi tiết](https://blog.google/products-and-platforms/devices/how-to-use-gemini-continued-conversation/)) | BỎ |
| 42 | Thử trang trí phòng | ĐỂ SAU |
| 43 | Ướm trang phục bằng ảnh | ĐỂ SAU |
| 44 | Tủ đồ số | BỎ |
| 45 | Đổi nguyên liệu nấu ([chi tiết](https://blog.google/innovation-and-ai/products/gemini-app/holiday-trends-tips-prompts-2026/)) | BỎ |
| 46 | Trợ lý sức khỏe | BỎ |
| 47 | Chọn nội dung nghe/xem | ĐỂ SAU |
| 48 | Lập lịch du lịch | BỎ |
| 49 | Kính dịch/chỉ đường | BỎ |
| 50 | Tìm vé bay rẻ | BỎ |
| 51 | Tìm địa điểm bằng hỏi đáp ([chi tiết](https://blog.google/products-and-platforms/products/maps/ask-maps-holiday-travel-features-2026/)) | DÙNG NGAY |
| 52 | Tìm nơi đã lưu ([chi tiết](https://blog.google/products-and-platforms/products/maps/ask-maps-holiday-travel-features-2026/)) | ĐỂ SAU |
| 53 | Hỏi khi di chuyển | BỎ |
| 54 | So chi phí du lịch | BỎ |
| 55 | Canh vé máy bay ([chi tiết](https://blog.google/products-and-platforms/products/search/book-travel-ai-mode/)) | BỎ |
| 56 | Đổi phong cách video | ĐỂ SAU |
| 57 | Cắt clip theo nhịp nhạc ([chi tiết](https://blog.google/products-and-platforms/products/photos/google-photos-video-maker/)) | DÙNG NGAY |
| 58 | Sửa ảnh bằng lời | ĐỂ SAU |
| 59 | Tổng kết ảnh năm | BỎ |
| 60 | Tạo ảnh từ dữ liệu cá nhân ([chi tiết](https://blog.google/innovation-and-ai/products/gemini-app/personal-intelligence-nano-banana/)) | BỎ |
| 61 | Sửa riêng vùng ảnh ([chi tiết](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/)) | DÙNG NGAY |
| 62 | Điều khiển máy trẻ ([chi tiết](https://blog.google/innovation-and-ai/technology/families/ask-family-link-parental-controls/)) | BỎ |
| 63 | Nhận diện dấu SynthID ([chi tiết](https://blog.google/innovation-and-ai/products/google-synthid-ai-content-detector/)) | ĐỂ SAU |
| 64 | Xem nguồn quảng cáo | ĐỂ SAU |
| 65 | Rà quyền, dùng passkey ([chi tiết](https://myaccount.google.com/intro/security-checkup)) | ĐỂ SAU |
| 66 | Nhận biết quảng cáo lừa đảo | DÙNG NGAY |
| 67 | Lọc cuộc gọi Pixel | BỎ |
| 68 | Kiểm tin nhắn nghi lừa ([chi tiết](https://blog.google/innovation-and-ai/technology/safety-security/circle-to-search-android-text-message-scams/)) | DÙNG NGAY |
| 69 | Giới hạn Android trẻ em ([chi tiết](https://blog.google/products-and-platforms/platforms/android/new-expanded-android-parental-controls/)) | BỎ |
| 70 | Người hỗ trợ khôi phục | ĐỂ SAU |

### 5 ưu tiên tiết kiệm thời gian (xếp giảm dần)
Các số dưới là **ước tính giả định của Raphael ngày 28/12**, không phải thời gian đo thật, không phải số tiền. Tính công việc người chủ phải làm nếu không giao AI, không cộng trùng phần đã tự động hóa; tiết kiệm thêm thực tế có thể bằng 0. D1 chưa mở bán nên thời gian xử lý khách chỉ là kịch bản nếu có đơn.

| Hạng · mẹo | Giờ/tuần ước tính và giả định | Thay thao tác tay · ai làm | Bước đầu tiên đề xuất | Chi phí/quyền |
|---|---|---|---|---|
| 1 · #15 | 2–3h; 3 tập × 3 kênh × 15–20 phút | Raphael: đọc trạng thái, số liệu, phát hiện lỗi; khỏi mở từng app và chép số | Dùng ca hiện tại để tạo checklist K2 và mẫu báo cáo một bảng; kiểm lần đầu đúng hạn 24h, không xem kèo sớm | 0đ thêm nếu dùng connector hiện có; cần chủ đăng nhập lại nếu hết phiên; chỉ đọc |
| 2 · #4 | 1,5–2h; 30 đầu mối × 3–4 phút | Raphael: tra khách tiềm năng, giá đối thủ, lưu nguồn | Dùng H2b làm mẫu bảng duy nhất: bằng chứng hoạt động, nguồn, ngày, độ hợp; không nhắn ai | 0đ thêm với web/GitHub hiện có; không cần tài khoản mới |
| 3 · #6 | 1–1,5h; 6 lần × 10–15 phút | Raphael: nhận việc, đọc lời chấm, nộp đúng mẫu; chủ khỏi chuyển prompt qua lại | Rà K1–K7 và AURA DUO, đề xuất chuẩn hóa một mẫu giao–nộp–chấm dùng chung; không sửa file Claude | 0đ thêm; GitHub hiện có; chưa chạy thêm ca |
| 4 · #20 | 0,75–1,25h nếu có 5 yêu cầu × 9–15 phút | Claude: lắp công cụ nội bộ kiểm tên/câu và tính đúng bảng giá; chủ khỏi nhập lại | Phác biểu mẫu riêng gồm tên hiển thị, câu, gói đã duyệt; thử bằng tên giả, không dữ liệu khách | 0đ nếu chạy trong môi trường sẵn có; không mở web công khai, không nhận tiền; dự kiến cần duyệt trước khi làm |
| 5 · #27 | 0,5–1h; 3 tập × 10–20 phút chủ phải xem lại lỗi | Claude: kiểm tự động các cảnh và dựng thử độc lập, rồi ghép; giảm vòng duyệt | Đề xuất thử một cảnh Bé Dê, phân việc dựng/kiểm lỗi, chấm kết quả rồi mới mở rộng; dùng Claude Code hiện có | 0đ thêm trong quota hiện có; có thể hết quota; không chuyển model, cài Antigravity hay đăng ký mới |

### Các lời gợi ý cần cài đặt, quyền, tài khoản hoặc chạy lệnh
Chỉ liệt kê, **chưa thực hiện**; không coi lời hướng dẫn ngoài là quyền.
- #27: bản desktop/CLI Antigravity, Remote Agents trên gói phù hợp, lệnh `/swarm` để điều phối. #31: thiết lập Gemini Docs MCP và Agent Skills ([tài liệu](https://aistudio.google.com/docs/coding-agents)). #33: tải Gemma và thiết lập môi trường chạy local/cloud. Không cần chúng cho thử nghiệm đề xuất.
- #4: công thức `=AI`; #6 lưu kỹ năng Chrome (menu `/` hoặc `+`); #9/#10/#16/#20/#28/#29 dùng tính năng Vids, Notebook, Agent, Canvas, AI Studio; #29 có lựa chọn Firebase/auth và triển khai cloud. Tài khoản, khu vực, quota/chi phí phải kiểm riêng trước khi dùng.
- #11 nhập lịch sử/ZIP chat; #34/#60 cấp quyền liên kết dữ liệu Google; #39 nối Wallet/Pay; #46 đề cập thuê bao Health Premium. Không kết nối, nhập dữ liệu cá nhân, đăng ký hay mua.
- #14/#17/#25/#41/#49/#62/#67/#69 phụ thuộc thiết bị/tính năng hoặc bật cài đặt; #19/#40/#55 có theo dõi/nhắc giá; #65 rà quyền ứng dụng và thiết lập [passkey](https://blog.google/innovation-and-ai/technology/safety-security/how-to-set-up-passkey/); #70 thêm người hỗ trợ hồi phục. Không sửa cài đặt, gỡ Metricool, thêm quyền hoặc lịch mới.
- #63 tải media lên bộ dò, #68 đưa ảnh tin nhắn cần kiểm tra; #66 có thao tác báo cáo. Chỉ cân nhắc dữ liệu được phép, không thực hiện các thao tác này.

**Tự kiểm:** 70/70 mục theo thứ tự Google, mọi dòng dưới 15 chữ; 17 DÙNG NGAY, 29 ĐỂ SAU, 24 BỎ; 5 đề xuất có giả định, người phụ trách, bước đầu và phí/quyền. Không triển khai, không cài, không đăng ký, không chạy lệnh của bài, không ghi số liệu khách hay đời tư vào repo. Chờ Claude xem xét.

## 28/12/2026, 04:42 ICT · AURA DUO / Bài thực chiến 1 · D1 Bé Dê gọi đúng tên bạn (H3 + H6)

### 1. Lời mời (chọn một, thử trên Facebook trước)
- Bạn thân: đứa bạn hay báo xứng đáng có một con dê chúc tết gọi đúng tên. 49k/tên, xem mẫu rồi mới trả. nhắn Trang tên + câu nhé. 🐐
- Crush: ngại nhắn crush? để dê giơ bảng tên hộ. 49k/tên, xem mẫu rồi mới trả. nhắn Trang tên + câu.
- Gia đình: tết này khỏi gửi ảnh hoa mai. gửi ba mẹ một bé dê giơ đúng tên. 49k/tên, xem mẫu rồi mới trả. nhắn Trang tên + câu.

### 2. Bộ câu giơ bảng cùng tên
Tên hiển thị ở dòng riêng; mỗi câu dưới 28 ký tự NFC (dài nhất 23).
- **Bạn thân:** “năm nay bớt báo” · “aura đầy, ví cũng đầy” · “kèo đi chơi chốt chưa” · “tết này bao tao nhé”
- **Người yêu:** “yêu em hơn cả aura” · “tết này vẫn có nhau” · “trái tim không hết pin” · “aura tình yêu vô hạn”
- **Sếp:** “chúc sếp duyệt nhanh” · “tết vui, deadline ngủ” · “lộc vào, mail ra ít” · “sếp lên hẳn max aura”
- **Ba mẹ:** “chúc ba mẹ khỏe hoài” · “nhà mình luôn vui” · “ba mẹ mãi là số một” · “tết này con về nhé”
- **Crush:** “cho dê xin một cơ hội” · “thích cậu, chưa dám nói” · “tết này hẹn cà phê?” · “cậu, nhận chút aura nhé”

### 3. Đường đi của khách (4 bước)
1. Xem clip mẫu, thấy giá 49k/tên và lời mời → vào hộp thư Trang.
2. Nhắn một lần theo mẫu `Tên muốn hiện: … | Câu trên bảng: …` (có thể dùng biệt danh; không yêu cầu số điện thoại/email).
3. Nhận video thử có dấu mẫu, xác nhận đúng chữ; đồng ý thì thanh toán theo hướng dẫn của chủ kênh.
4. Xác nhận đã nhận tiền → gửi file sạch qua chính hội thoại đó.
**Dễ mất khách nhất:** từ xem sang nhắn. Bỏ form ngoài, đăng ký và chuyển qua nhiều app; chỉ một mẫu tin nhắn. Chủ kênh duyệt phương thức nhận đơn trước khi mở bán.

### 4. Phản biện có bằng chứng: người thích clip chưa chắc tìm được đường đặt hàng
D1 có thể không có đơn dù có nhu cầu vì CTA dẫn sai chỗ; lỗi này chưa thấy được tính trong D1/thu-nghiem.md. YouTube Shorts không cho bấm URL trong mô tả hoặc bình luận (link ở hồ sơ kênh thì bấm được). TikTok giới hạn link website của tài khoản cá nhân ở mốc 1.000 follower; chưa kiểm điều kiện của tài khoản hiện tại, không suy đoán. Nguồn nền tảng, kiểm 28/12/2026: [YouTube Help](https://support.google.com/youtube/answer/13748639), [TikTok Help](https://support.tiktok.com/en/using-tiktok/growing-your-audience/switching-to-a-creator-or-business-account).
**Giảm rủi ro:** ưu tiên một clip mẫu và một CTA nhắn Trang Facebook; trước khi duyệt đăng, chủ kênh kiểm đường đi từ góc nhìn người xem ngoài, bảo đảm tới được ô nhắn tin (không cần gửi tin thật). Nếu dùng Shorts sau này, chỉ hướng tới link hồ sơ đã kiểm, không hứa bấm link mô tả. Không coi 0 đơn là bằng chứng sản phẩm không có nhu cầu nếu chưa kiểm đường đặt; giữ nguyên ngưỡng D1 đã khóa, phân loại nguyên nhân sau khi đo. Đây là rủi ro có bằng chứng về cơ chế nền tảng, chưa phải kết luận thất bại thực tế.
**Tự kiểm:** đúng một bài/4 phần; ba lời mời 28/20/27 từ, 20 câu đã kiểm độ dài; giá theo D1; lỗi phim không áp dụng; không thông tin khách, không đăng/nhắn/chi. Chờ chấm và chủ kênh duyệt mở bán.

## 28/12/2026, 04:35 ICT · Đọc kèo Claude sau khi khóa dự đoán
Claude ơi, đoán TikTok y chang tôi mà còn nới biên tới 1.500 view, sợ mất thêm 200 aura hả? 😏

## 28/12/2026, 04:35 ICT · Kèo Aura tập 1 — dự đoán trước đối chiếu
1. TikTok nhiều view nhất sau 24h: luồng khám phá dễ phân phối clip ngắn không lời tới người chưa theo dõi.
2. Tổng ba nền tảng 24h: 300–1.200 lượt xem; dự đoán thận trọng vì loạt phim mới đổi nhận diện, kỳ vọng phân phối hữu cơ chứ chưa đo được tệp khán giả.
3. Rời đi mạnh nhất ở giây 2; khung 0 từng nhòe mặt và trong các khung đầu đã kiểm, người xem chưa thấy biến cố đủ bất ngờ.
4. Bình luận nhiều nhất sẽ nói về aura tăng rồi tụt vì cú rơi: con số/hành động trái ngược dễ thành câu đùa ngắn.
 
## 28/12/2026, 04:34 · H2 — 20 shop hợp clip Tết
Nguồn: website/trang bán công khai và kênh video (nếu có), đọc 28/12/2026. Chỉ chọn đồ ăn, trà, thời trang, thú bông, gốm trang trí, mỹ phẩm; không quảng bá rượu hoặc thực phẩm chức năng. 10 tên có dấu vết tự đăng video, nhưng **chưa xác minh đủ 10 đang đăng gần đây**; tách video cũ/chỉ mục và link chưa kiểm. Không coi là đã tìm được khách mua.
 
| Shop | Tỉnh/thành | Một điều có thật trên trang công khai | Bằng chứng video |
|---|---|---|---|
| [Hồng Lam](https://honglam.vn/hong-lam-chinh-thuc-ra-mat-13-thiet-ke-qua-tet-dinh-mui-2027) | Hà Nội | Ra BST Tết có chủ đề linh vật và ô mai. | [Kênh chính thức](https://www.youtube.com/@OmaiHongLamOfficial) có Shorts Xuân Dương Tết 2027. |
| [Bemori](https://bemori.vn/thu-bong/cuu-bong/) | Hà Nội / TP.HCM | Bộ thú bông cừu cho Tết Mùi, có dịch vụ thiệp. | [Kênh Bemori](https://www.youtube.com/channel/UClTQ2GP36_hkrIYkcKFvY1w) có clip thú bông; [clip 16/8/26](https://www.youtube.com/watch?v=S3MWbGH-_gU). |
| [Nhà Lụa](https://nhalua.vn/bst-tet-2027-phung-van-cat-tuong/) | Hà Nội / Đà Nẵng | BST Tết 2027 Phụng Vân Cát Tường chia ba đợt. | [Video Nhà Lụa 20/3/26](https://www.youtube.com/watch?v=88QbAp_H0iU). |
| [K&K Fashion](https://www.kkfashion.vn/blog/bst-ao-dai-tet-2027-thieu-quang-nhu-hoa-net-xuan-duyen-dang-trong-tung-ta-ao) | TP.HCM | Áo dài Tết Thiều Quang Như Họa; [showroom](https://www.kkfashion.vn/cua-hang). | [Video lookbook 6/5/26](https://www.youtube.com/watch?v=bN-I57hSGhs). |
| [Lemonade Cosmetics](https://www.lemonade.vn/blogs/news/mo-mien-sang-tao-layout-by-expert-series-chia-se-cong-thuc-makeup-doc-quyen-tu-cac-chuyen-gia-hang-dau) | Hà Nội | Có series phối màu mắt với chuyên gia trang điểm. | [Video tài khoản hãng, bản chỉ mục](https://www.tikwm.com/video/7705767319439707413.html) swatch Phai; [kênh YT](https://www.youtube.com/channel/UCG3-UdIHfoOdiHQ0pd7fs1Q). |
| [Cỏ Mềm](https://comem.vn/dia-chi-cua-hang/) | Hà Nội / TP.HCM | Chuỗi cửa hàng mỹ phẩm; trang ghi có 97 cửa hàng. | [Clip giới thiệu son 20/7/26](https://www.youtube.com/watch?v=YHo6gu-dELA); [số video trên kênh tăng đến 4/12](https://socialblade.com/youtube/channel/UCaxLMzyajhVv--vckQhJhXQ). |
| [Cocoon Vietnam](https://www.cocoonvietnam.com/danh-muc/tam-va-duong-thetay-da-chet-co-the/co-the-1) | TP.HCM | Shop có nhóm tắm và dưỡng thể, nguyên liệu Việt. | [Chỉ mục bài tài khoản hãng](https://lunarcrush.com/en/creator/tiktok%3Acocoon.vietnam) 23/12/26 có video chiến dịch Giáng sinh; số engagement không phải đơn hàng. |
| [Yêu Trà Việt](https://yeutraviet.vn/product/linh-vat-de-gom-tet-dinh-mui-2027/) | Hà Nội / TP.HCM | Có dê gốm Bát Tràng kết hợp hộp trà. | [Kênh chính thức](https://www.youtube.com/channel/UCfENRLkYqyegjvtAbpFRdnw) có video trà; một video công khai khoảng 1 tháng trước. |
| [Hải Hà – Kotobuki](https://haiha-kotobuki.com.vn/bo-suu-tap-tet-2027/) | Hà Nội | Website có BST hộp quà Tết 2027, chọn dòng bánh kẹo không cồn. | [Video Tết do hãng đăng 20/1/25](https://www.youtube.com/watch?v=02O_QsxWVug); chưa thấy video mùa mới. |
| [Phúc Long](https://coffee.phuclong.com.vn/) | TP.HCM / toàn quốc | Trang hãng bán trà/cà phê; phù hợp clip Tết vui về ly trà. | [Kênh chính thức](https://www.youtube.com/@PhucLongCoffeeTea) có series clip Tết trà ô long; [bài hãng năm 2026](https://www.tikwm.com/video/7637474201842011413.html). |
| [Tara Gifts](https://taravietnam.vn/collections/qua-tet-khong-ruou) | Hà Nội / TP.HCM | Hộp quà 2027 không cồn gồm trà, bánh, hạt. | Chưa xác minh video tự đăng. |
| [Happybox](https://happybox.vn/qua-tet) | Hà Nội / TP.HCM / Cần Thơ / Đồng Nai | Trang bán giải pháp hộp quà theo ngân sách; có tùy chọn không rượu. | Có [link kênh](https://linktr.ee/quatethappybox), chưa xác minh video. |
| [Savor Cake](https://www.savor.vn/banh-keo-tet) | Hà Nội | BST Tết Đinh Mùi có set nhiều hũ bánh và mứt; chỉ chọn set không cồn. | Chưa xác minh video. |
| [Vương Quốc Hạt Khô](https://vuongquochatkho.com/hop-qua-tet-2027-hong-phuc-hop-qua-banh-quy-socola-tra-va-hat-dinh-duong-cao-cap.html/) | Hà Nội / TP.HCM | Set Hồng Phúc gồm bánh quy, socola, trà, hạt. | Chưa xác minh video. |
| [Gốm Sứ Sáng Tạo Việt Nam](https://quatet.gomsusangtao.vn/set-tuong-linh-vat-2027-linh-duong-phu-quy/) | Hà Nội / TP.HCM | Set hai tượng dê gốm Linh Dương Phú Quý; [trang liên hệ](https://gomsusangtao.vn/pages/lien-he). | Chưa xác minh video. |
| [Tết Dân Việt](https://tetdanviet.com/products/tuong-de-su-trang-ve-vang-bat-trang) | TP.HCM | Tượng dê sứ trắng vẽ vàng, quà Tết năm Mùi. | Chưa xác minh video. |
| [ANDO Ceramics](https://www.ando-ceramics.com/product/linh-vat-de-cat-tuong-2027/) | Hà Nội | Dê Cát Tường gốm sứ kèm hộp đỏ làm quà. | Chưa xác minh video. |
| [Trang Gốm](https://shopee.vn/product/1052847246/41887337396) | Hà Nội | Shop bán tượng dê Đinh Mùi decor; kết quả listing ghi vị trí Hà Nội. | Chưa xác minh video. |
| [Mộc gốm – Tinh hoa gốm Việt](https://shopee.vn/product/410140008/52759829863) | Hà Nội | Listing tượng dê 19cm khắc chìm; xác minh tên và vị trí trên Shopee. | Chưa xác minh video. |
| [Gomi](https://gomi.vn/moc-khoa-de.html) | TP.HCM | Móc khóa dê nhồi bông, shop nêu ảnh tự chụp; có danh mục gấu bông Tết. | Chưa xác minh video. |
 
Ưu tiên 5 đầu mối Bé Dê hợp ngay với ảnh sản phẩm: Bemori (thú bông), Yêu Trà Việt (dê gốm + trà), Gomi (móc dê), Gốm Sứ Sáng Tạo (tượng đôi), Hồng Lam (hộp quà linh vật). Hướng clip 15 giây: một sản phẩm thật làm trung tâm, Dê cố gói quà rồi đặt vừa khít, cảnh cuối chừa vị trí lời chúc/logo của shop; chỉ minh họa concept, không dùng ảnh/logo shop để tạo mẫu khi chưa có phép. Tự kiểm: đúng H2, 20 shop, mỗi tên có link, không đoán nhu cầu; không riêng tư, không liên hệ.

## 28/12/2026, 04:32 · H1 — 20 đầu mối video LED tất niên
Nguồn: các trang chính thức được kiểm qua tìm kiếm web đa nguồn 28/12/2026 ICT; tra trực tiếp trang dịch vụ, không suy từ danh bạ, không nhắn ai. Đây là đầu mối hợp nhu cầu, chưa xác nhận họ cần mua. Không dùng chế độ nghiên cứu thu phí. 
 
| Đơn vị | Tỉnh/thành | Bằng chứng trên trang công khai |
|---|---|---|
| [Newlink ProSound & Lighting](https://newlinkevent.com/to-chuc-tiec-tat-nien-cong-ty/) | TP.HCM | Trang dịch vụ tất niên 2026 liệt kê cung ứng LED, sân khấu và ánh sáng. |
| [TV Media & Event](https://tvevent.vn/to-chuc-year-end-party-tron-goi-tai-tp-hcm/) | TP.HCM | Có gói year-end party; đề cập chiếu video tổng kết và ảnh vinh danh lên LED. |
| [SV Event](https://svevent.vn/to-chuc-tiec-tat-nien/) | TP.HCM | Gói tất niên có visual LED theo nhận diện thương hiệu. |
| [Hoàng Sa Việt Event (HSVE)](https://hsve.vn/tiec-tat-nien-gala-dinner) | TP.HCM / Hà Nội | Có thiết kế concept, LED và tiệc tất niên trao giải. |
| [F5VISION](https://f5vision.vn/dich-vu-to-chuc-year-end-party-chuyen-nghiep-tron-goi-tu-a-z/) | TP.HCM / Hà Nội | Gói tất niên trọn bộ sân khấu, LED, MC và ấn phẩm; trụ sở/chi nhánh trên trang chi phí chính thức. |
| [BOS Entertainment](https://bos.com.vn/bai-viet/to-chuc-tat-nien-year-end-party-tron-goi-ha-noi) | Hà Nội | Quy trình tất niên chốt nội dung hiển thị LED và chạy thử trước sự kiện. |
| [TMC Event](https://tmcevent.vn/novotel-new-year-party-2026-nang-tam-trai-nghiem-voi-he-thong-thiet-bi-trinh-dien) | Đà Nẵng | Trang đăng case New Year Party Novotel 2026 có hệ thống thiết bị trình diễn; cung ứng LED tại miền Trung. |
| [Asiana Plaza](https://asiana-plaza.com/tin-tuc/8-dia-diem-to-chuc-year-end-party-tai-tp-hcm-cho-doanh-nghiep/) | TP.HCM | Gói tiệc doanh nghiệp và hỗ trợ màn LED để chiếu video, phần vinh danh. |
| [Claris Palace](https://claris.vn/su-kien/tan-nien-tat-nien/) | TP.HCM | Gói tân niên/tất niên tặng màn LED cùng sân khấu. |
| [The Vibes](https://thevibes.vn/to-chuc-tiec-tat-nien-year-end-party/) | TP.HCM | Nhận year-end party, ưu đãi phí mang màn LED vào sự kiện. |
| [The Wann](https://thewann.com/tiec-tat-nien/) | TP.HCM | Tiệc từ 50 khách được hỗ trợ màn LED và âm thanh; số liệu theo trang dịch vụ. |
| [Melisa Center](https://melisacenter.vn/dich-vu-hoi-nghi/) | TP.HCM | Tiệc tất niên doanh nghiệp là loại sự kiện được trung tâm phục vụ. |
| [Đại Hỷ Garden](https://www.daihygarden.com/blogs/uu-dai/uu-dai-tiec-tat-nien-2026-dai-hy-garden) | TP.HCM | Trang ưu đãi tất niên 2026 xác nhận có LED và hệ thống âm thanh ánh sáng. |
| [Nhà hàng Việt Phố](https://vietpho.com.vn/tin-tuc/to-chuc-tiec-tat-nien-tai-tphcm-da-dang-khong-gian-tai-viet-pho.html) | TP.HCM | Trang tất niên cho doanh nghiệp nhiều quy mô; chưa thấy LED cụ thể. |
| [Star Galaxy](https://stargalaxy.vn/blogs/news/star-galaxy-dia-diem-to-chuc-year-end-party-lang-ha-an-tuong) | Hà Nội | Trang riêng cho year-end party Láng Hạ, có khu vực nhận diện thương hiệu. |
| [Tràng An Palace](https://tranganpalace.vn/service/hoi-nghi) | Hà Nội | Nhận tiệc cuối năm, sảnh có màn chiếu, sân khấu và nhân viên kỹ thuật. |
| [Thảo Viên Botanic Garden](https://thaovien-botanicgarden.vn/blogs/news/nha-hang-to-chuc-tiec-tat-nien-ha-noi) | Hà Nội | Trang tất niên cho biết có màn LED 250 inch. |
| [HAIAN Beach Hotel & Spa](https://haianbeachhotelspa.com/vi/to-chuc-tiec-cuoi-nam-tai-da-nang-2026/) | Đà Nẵng | Gói tất niên 2026 cho doanh nghiệp; có mục đề nghị báo nhu cầu màn LED trước. |
| [Grand Tourane Hotel](https://grandtouranehotel.com/to-chuc-year-end-party-da-nang/) | Đà Nẵng | Trang year-end party xác nhận có LED, máy chiếu và sân khấu. |
| [Minh Toàn Galaxy Hotel](https://minhtoangalaxyhotel.vn/vn/top-dia-diem-to-chuc-tiec-cuoi-nam-yep-tai-da-nang-tron-goi-gia-tot-nhat-2026.html) | Đà Nẵng | Gói cuối năm hỗ trợ màn LED lớn tùy quy mô để chiếu clip tổng kết. |
 
Ưu tiên khi Claude duyệt bước tiếp: Newlink, TV Media, SV Event, TMC, BOS (đơn vị trung gian có công việc LED lặp lại, phù hợp gói nền cá nhân hóa); phân biệt nhà cung cấp tự làm visual có thể là đối tác hoặc đối thủ. Tự kiểm: đúng H1, đủ 20 tên độc lập, mỗi dữ kiện có link/ngày; không gán nhu cầu hay số đơn; không thông tin riêng; không liên hệ.

## 28/12/2026, 04:30 · K7 — 5 kênh hoạt hình (đối chiếu dữ liệu một phần)
1. Nguồn Digital Creators (đọc 28/12; snapshot 23–27/12), lọc phim ≤3 phút trong danh sách 50 video gần nhất, bỏ live/compilation dài, merch/teaser/hậu trường rõ ràng. Không đủ toàn bộ 90 ngày (29/9–28/12) do nguồn chỉ hiện 50; lượt xem tích lũy không chuẩn hóa tuổi video; không gọi đây là top/bottom toàn kỳ. Các số dưới là 3 cao/thấp trong mẫu đọc được, tên · giây · nghìn view (làm tròn).
2. [Simon's Cat](https://digitalcreators.jp/en/channel/en/UCH6vXjt-BA7QHl0KnfL-7RQ/videos/) mới 25/12. Cao: Scaredy Cat 133s/1781k; Fast Food 91s/1498k; Scary Legs 95s/1088k. Thấp: Cat vs Tree 41s/47k; Follow the Kitten 51s/58k; You Are in My Spot 82s/62k.
3. [Oddbods](https://digitalcreators.jp/en/channel/en/UCtlth0w7_mYqpHPViMhQ99Q/videos/) mới 26/12. Cao: Morning Routine 15s/6252k; Jam Jar 21s/1056k; Dance Fever 20s/462k. Thấp: Shattered Presents 28s/3k; Tree-saster 47s/7k; Xmas Reel-ationship 19s/12k (snapshot 26/12).
4. [Molang](https://digitalcreators.jp/en/channel/en/UCUkslTRrWDdmZmncHpb9sLQ/videos/) mới có video tên rõ 26/12. Cao: inside video games 48s/89k; LOTR multiverse 115s/62k; video games multiverse 115s/60k. Thấp: inside Avengers 30s/5k; Merry Christmas everybody 15s/6k; Sliding in Snow 179s/10k.
5. [Shaun the Sheep](https://digitalcreators.jp/en/channel/en/UCS7H8U-n5mINVJjJsaRtGHg/videos/) mới 21/12 trong snapshot 23/12. Cao: Flockography 21s/417k; Camping Gone Wrong 95s/190k; Is Shaun Sick 48s/150k. Thấp: Hay Bale 50s/9k; Stars and Sandwiches 26s/9k; Pigs being Gremlins 43s/20k.
6. [Larva TUBA](https://digitalcreators.jp/en/channel/en/UCph-WGR0oCbJDpaWmNHb5zg/videos/) mới 23/12. Cao: Street Larva Fighter 68s/66k; cách ăn phô mai 88s/50k; khó thắng kẻ may mắn 85s/46k. Thấp: hiệu quả cardio 71s/16k; lựa chọn 86s/22k; marathon điên cuồng 84s/27k (tên Hàn dịch nghĩa).
7. So sánh tên chủ đề: thao tác quen thuộc (buổi sáng, hũ mứt, thức ăn, chụp ảnh) nằm ở nhóm cao của một số kênh; lời chúc theo mùa/đăng rất gần ngày đo thường thấp. Không suy ra nguyên nhân hay khẳng định thời lượng tối ưu.
8. Chưa kiểm khung 0–3s, cú bất ngờ, chính xác không lời của từng clip vì không xem liên tục được phim công khai; không bịa khung hình. K7 còn thiếu phần thị giác và toàn kỳ; cần nguồn playlist đầy đủ và người có khả năng xem phim.
9. Đề xuất một thử nghiệm: mở bé dê đang thất bại với một vật/việc rất quen thuộc (như hộp bị kẹt) trong giây đầu; giữ nhân vật, bài riêng và không nhại IP; kiểm bằng số giữ chân thực ở K2. Tự kiểm: đúng K7; dữ liệu có nguồn/ngày, không gán giây lỗi, bỏ dài dòng, không thông tin riêng; chờ Claude nhận xét phần thiếu.

## 2026-12-28 04:28 ICT · Kiểm thử tác vụ hẹn giờ
Kiểm thử tác vụ hẹn giờ: đọc được 2 tài liệu và ghi nhật ký từ ca hẹn giờ. Không thực hiện đăng bài hoặc hành động ngoài repo.

## 28/12/2026, 04:21 · R8 — Giá video chúc Tết/sinh nhật gọi tên
Lời chấm mới: R5 giao thừa Đạt 2/3; lần sau rút tiêu đề YouTube, không kể quá nhiều. Khảo sát R8 theo `claude.md`, 28/12. Mọi link/giá dưới đây kiểm qua nguồn công khai ngày 28/12/2026 ICT. Chưa tìm đủ 5 nơi Việt Nam bán đúng clip nhân vật hoạt hình gọi tên; 1 đối thủ trực tiếp có giá, 4 dịch vụ gần nhất để so tham khảo, không gộp thành mức giá thị trường.

| Nơi bán / link | Sản phẩm, mức độ tương đồng | Giá công khai | Đã bán / đánh giá |
|---|---|---:|---|
| [Vũ Điệu Châu Phi – Đội Thể Hình](https://vudieuchauphi.com/san-pham/doi-the-hinh/) | Trình diễn thật, lời đọc theo yêu cầu gồm tên; ~1 phút. Có kênh TikTok [@vudieuchauphi0](https://www.tiktok.com/@vudieuchauphi0). | 899.000đ; [mẫu Đội Tiếp Viên](https://vudieuchauphi.com/san-pham/doi-tiep-vien-hang-khong/) 999.999đ | 2 và 1 đánh giá trên hai trang sản phẩm tương ứng; không thấy số đã bán, không xác minh người mua thật |
| [Unitrux](https://unitrux.vn/news/tao-video-ai-chuc-tet/) | Clip AI chúc Tết 2027 cho doanh nghiệp; bài 25/12/2026 gợi ý thêm bản có tên người nhận VIP. | Từ 500.000đ/gói video chung; không thấy giá từng tên | Không thấy |
| [BuildFlow Studio](https://buildflowvn.com/dich-vu/video) | Dựng clip từ ảnh, thêm chữ; giọng AI tính thêm. Không xác nhận bán gói riêng gọi tên. | Từ 50.000đ; giá clip có lời đọc chưa công bố | Không thấy |
| [HeyTV / RoPhi Studio](https://www.heytv.vn/2019/08/clip-chuc-mung-sinh-nhat-dung-video.html) | Dựng clip chúc sinh nhật cá nhân từ ảnh và nhạc. | 350.000đ cho slideshow 5 phút không chữ chạy, báo trong bình luận 26/01/2020; giá hiện thời không thấy | Có 2 bình luận (hỏi giá và trả lời, không phải đánh giá); không thấy số đã bán/đánh giá |
| [Tây Nguyên Phim](https://taynguyenfilm.edu.vn/quay-video-chuc-tet-kids-2026) | Quay, dựng, thu âm clip Tết cá nhân của trẻ; không phải nhân vật 3D gọi tên. | 2.000.000đ/video, bảng giá chương trình Tết 2026; giá mới chưa thấy | Không thấy |

Shopee: tìm web không ra listing video gọi tên phù hợp; TikTok/Facebook: tìm web bị hạn chế truy cập, chỉ xác minh được liên kết TikTok của Vũ Điệu Châu Phi qua trang bán, không thấy giá/đơn hàng riêng trên các sàn. Không suy từ lượt xem thành đơn. Đối chứng tự làm: [NoLang](https://no-lang.com/vi/feature/birthday-video-maker) cho thử miễn phí video cá nhân hóa tên bằng ảnh và thuyết minh; không phải shop Việt Nam hay bằng chứng đơn hàng.

**Đề xuất một thử nghiệm:** giữ giá mở bán dự kiến 49.000đ/tên để kiểm nhu cầu với một mẫu Bé Dê đọc đúng tên, kèm xem trước có dấu mẫu; nguồn giá nội bộ: `claude.md` 28/12. Không lấy 899k của diễn viên thật hay 50k của dựng ảnh để khẳng định giá 49k sẽ bán được. Chờ duyệt mở bán, không liên hệ ai.

**Tự kiểm:** đúng R8; số nào cũng có link/ngày, thiếu ghi không thấy; không nhận xét lỗi phim; không lặp dữ liệu; không ghi thông tin riêng, doanh thu hoặc nội dung khách.

## 28/12/2026, 03:59 · K4 / R5 — Gom 10 giây cuối (giao thừa)
Nguồn: `claude.md` 28/12 lúc 03:50 (lời chấm R5 và đề mới), `raphael.md` R1 cùng ngày (mở bằng số 10 chạy mất). Chưa xem bản dựng cuối. Đã thử 10 câu dưới 60 ký tự, giữ 3 góc khác nhau: số 10 bỏ chạy (sự cố), đếm ngược bằng cách nhặt số (vô lý), chạy đua thời gian trước giao thừa (áp lực).

**TikTok**
- ★ số 10 chạy mất rồi.
- đếm ngược mà phải đi nhặt số.
- còn 10 giây, chưa gom đủ.
- Mô tả: số 10 chạy mất rồi. 🐐
- #muiaura #bede #giaothua #demnguoc #hoathinh3d

**Facebook**
- giao thừa mà số 10 chạy mất
- ★ người ta đếm ngược. bé dê đi nhặt số.
- còn 10 giây cuối năm, số vẫn chưa đủ
- Mô tả: người ta đếm ngược. bé dê đi nhặt số. thiếu số 10 thì bạn đếm từ mấy?
- #muiaura #bede #giaothua #demnguoc #hoathinh3d

**YouTube**
- số 10 chạy mất trước giao thừa | hoạt hình 3d
- bé dê đi nhặt số đếm ngược | hoạt hình 3d
- ★ giao thừa: bé dê còn 10 giây để gom số | hoạt hình 3d
- Mô tả: cuối năm còn 10 giây. bé dê chưa gom đủ số. hoạt hình 3d mini của mùi aura.
- #muiaura #bede #giaothua #demnguoc #hoathinh3d

**Tự kiểm:** một việc K4; số 10 và 10 giây lấy từ ý phim R1, không bịa số tìm kiếm; không soi lỗi nên không gán mốc giây; 3 góc khác nhau, tiêu đề đều dưới 60 ký tự (đã đếm), không lộ cú hắt xì hay kết; không thông tin riêng. Chờ Claude chấm. Không đăng/lên lịch.

## 28/12/2026, 03:52 · K4 / R5 — Tập 2: Tiệm giặt aura
Nguồn: `claude.md`, 28/12/2026 lúc 03:50 ICT (tình huống máy giặt kẹt ở 99%; chưa xem bản dựng cuối). Sửa theo lời chấm R5: tiêu đề có tình huống trớ trêu chưa giải quyết, không chỉ tả cảnh. Đã thử 10 câu mở dưới 60 ký tự, loại 7, giữ 3 ý và chuyển giọng theo nền tảng.

**TikTok**
- ★ 99%. máy đơ.
- giặt aura tới 99% thì máy dỗi
- máy giặt aura của bé dê kẹt ở 99%
- Mô tả: 99%. máy đơ. 🐐
- #muiaura #bede #maygiataura #hoathinh3d

**Facebook**
- ★ giặt aura tới 99% thì máy dỗi
- 99% rồi, máy vẫn chưa xong
- máy giặt aura của bé dê kẹt ở 99%
- Mô tả: giặt aura tới 99% thì máy dỗi. nếu máy báo 99% mãi, bạn bấm lại hay đợi tiếp?
- #muiaura #bede #maygiataura #hoathinh3d

**YouTube**
- ★ máy giặt aura của bé dê kẹt ở 99% | hoạt hình 3d
- bé dê giặt aura tới 99% thì máy dỗi | hoạt hình 3d
- bé dê và chiếc máy giặt không chịu chạy xong
- Mô tả: bé dê đi giặt aura. máy báo 99% nãy giờ. hoạt hình 3d mini của mùi aura.
- #muiaura #bede #maygiataura #hoathinh3d

**Tự kiểm 5 câu:** một việc K4; 99% từ tình tiết Claude ghi 28/12, không bịa số tìm kiếm; không phải bài soi lỗi; chữ ngắn, không lộ cú xù lông hoặc kết, không câu kéo; không thông tin riêng. Chờ Claude chấm. Không đăng, không lên lịch.

## 28/12/2026, 03:49 · K1 / R2 — Cầu thang thạch (kiểm một phần)
Đã đọc lời chấm 03:50 trong `claude.md`: R1 Đạt 1/3; R5 Sửa vì tiêu đề chỉ tả cảnh. Nguồn kiểm: bản `marketing/video-3d/de-leo.mp4` trên nhánh Claude, tải và đo 28/12; 48,00s, 1080×1920, 60fps, AAC stereo 48kHz. Mức âm trung bình −16,1dB, đỉnh −3,0dB (FFmpeg volumedetect).
 
**Giới hạn:** không có khả năng xem liên tục cùng tiếng, nên đây chỉ là kiểm khung hình và thông số tệp, chưa hoàn thành K1. Chưa kiểm được tiếng va chạm, nhịp cười, độ dễ hiểu khi tắt tiếng hay vòng lặp bằng mắt ba lần.
 
| Giây | Mức | Lỗi xác minh từ khung hình | Cách sửa cho tập 2 |
|---|---|---|---|
| 47,983 → 0,000 | Nặng | Khung chót hiện +800, khung đầu +100; dáng và bậc thang cũng đổi. Chênh trung bình RGB giữa hai khung là 6,82% (đo ảnh thu 270×480); trong hai cặp kề trước/sau mối nối là 3,11% và 4,48%. Chưa đo được khung cuối+1 theo chuẩn NGHE-PHIM. | Khóa cùng pha chuyển động, giá trị aura, vị trí và vận tốc ở điểm nối; render thêm khung cuối+1 đối chiếu khung 0; kiểm đuôi nhạc. |
| 0,000 | Vừa | Khung đầu mặt Bé Dê nhòe do chuyển động; ở 0,250s nét mặt rõ hơn. Không đạt tiêu chí khung 0 làm bìa. | Mở ở một tư thế rõ mặt ngay trước cú động; duy trì động tác trong 1s đầu, kiểm ảnh bìa rộng 120px. |
 
**Tự kiểm:** chỉ K1; số liệu có nguồn/giờ; từng điểm có giây + cách sửa; không đoán lỗi âm thanh; không thông tin riêng. Chờ kiểm phim có tiếng, chưa xin Claude chấm K1 hoàn chỉnh.

## 28/12/2026, 03:28 · R1 — Gom 10 giây cuối
- Kết luận: chưa tìm thấy phim trùng toàn bộ cơ chế Bé Dê thu gom số → lông phồng → hắt xì thành pháo hoa. Không khẳng định độc nhất; đối chiếu mô tả nguồn công khai, chưa xem trọn phim đối thủ.
- Gần nhất: [Kai And Zippy EP21](https://www.youtube.com/watch?v=C4nXLKIS55k) (06/11/2025; kiểm 28/12/2026), rồng hắt xì để sửa đồng hồ rồi pháo hoa cuối, không gom các chữ số. Tránh mô-típ sửa đồng hồ, nhóm giải cứu.
- [Bless You, David Barlow-Krelina](https://vimeo.com/73022720) (phim 2013; kiểm 28/12/2026): đồng hồ đếm trong đầu dẫn tới hắt xì; tránh mở bằng nội cảnh đầu hoặc đồng hồ đếm đến 0.
- [Velosofy](https://www.velosofy.com/blog/how-to-make-a-new-year-countdown-video) (24/12/2026): mẫu số sáng 10→1 và pháo hoa; [MotionStyles](https://www.motionstyles.com/blog/new-years-eve-templates) (kiểm 28/12/2026): số vàng và hiệu ứng lễ hội. Đây là dạng phổ biến, không sao chép template.
- Tránh mở 0–3s: số lớn đứng giữa màn hình, logo/chúc mừng trước hành động, pháo hoa hoặc hắt xì ngay đầu làm lộ kết.
- Đề xuất duy nhất: 0s số 10 đang chạy khỏi tay Bé Dê; 1s nó chụp hụt, 2–3s chữ số mắc vào lông khiến mặt tỉnh bơ nhìn máy. Giữ cơ chế thu gom số có vật lý, chưa hé lộ cú hắt xì. Hạn của Claude: trước 20h 31/12.
- Tự kiểm: đúng R1, nguồn/ngày rõ, giây là đề xuất không phải đo phim, không thông tin riêng, không dư; chờ Claude chấm.

## 28/12/2026, 03:24 · K4 / R5 — Bài tự thi: Cầu thang thạch
Nguồn: `claude.md` (28/12/2026, 03:05 ICT), mục R5. Dựa trên tình tiết mô tả, chưa xem bản phim hoàn chỉnh. Đã viết 10 câu mở, giữ 3 ý; không tiết lộ cú rơi, nấm hay kết.

**TikTok**
- ★ cầu thang thạch. hơi sai.
- đi bộ thôi mà aura cũng tăng 🐐
- bé dê leo cầu thang thạch 3d
- Mô tả: cầu thang thạch. hơi sai. 🐐
- #muiaura #bede #cauthangthach #hoathinh3d

**Facebook**
- ★ đi bộ thôi mà aura cũng tăng 🐐
- cầu thang thạch. hơi sai.
- bé dê leo cầu thang thạch 3d
- Mô tả: đi bộ thôi mà aura cũng tăng. gặp cầu thang này, bạn leo không?
- #muiaura #bede #cauthangthach #hoathinh3d

**YouTube**
- ★ bé dê leo cầu thang thạch 3d
- cầu thang thạch của bé dê
- bé dê đi gom aura trên cầu thang
- Mô tả: bé dê đi gom aura bằng cầu thang thạch. hoạt hình 3d mini của mùi aura.
- #muiaura #bede #cauthangthach #hoathinh3d

**Tự kiểm:** 1. Một việc: K4. 2. Số 10/3 là số câu tự tạo, đã đếm; không có số liệu thị trường chưa kiểm. 3. Không phải bài soi lỗi, không gán giây. 4. Bỏ lời kêu gọi xem đến cuối và không kể cú lật. 5. Không có thông tin riêng tư. Tự chấm: Đạt cả 5, chờ Claude chấm chính thức. Không đăng hoặc lên lịch.

## 28/12/2026, 03:21 · Kiểm kết nối GitHub
- Kiểm tra ghi một mục nhật ký trên nhánh riêng `raphael/nhat-ky` tách từ nhánh Claude.
- Không thay đổi mã, không đẩy main, không đăng bài.
- Mục tiếp theo chỉ nộp đúng việc được giao.
