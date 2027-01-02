# Mùi Aura: đọc trước khi làm

Kho này **công khai**. Không ghi email, số điện thoại, mật khẩu, doanh thu, thông tin khách vào bất kỳ file nào.

## Mục tiêu
Tiền thật về tài khoản chủ kênh, bền vững, từ 3 kênh TikTok, Facebook, YouTube tên **Mùi Aura** (nhân vật Bé Dê 3D, hip hop, tỉnh bơ, hài gen Z). Từ 28/12 làm **phim ngắn có nhân vật, không lồng tiếng** (chủ kênh bỏ 29/12: hình phải đẹp, kể bằng hình và nhạc), loạt "Săn aura". **Chủ kênh cần có tiền thật trước 20/01/2027 (dời sớm từ 25/01, nói ngày 01/01), để ăn Tết và làm lâu dài: có đơn trả tiền đầu tiên, món chính duy nhất là video nền LED tất niên 490.000đ; lượt xem chỉ là phụ.** Chủ kênh đổi thứ tự ngày 01/01: **ưu tiên một là 2 tập phim mỗi ngày, còn hạn mức thì làm việc kiếm tiền khác.** Chủ kênh chỉ duyệt, KYC và nhận tiền. Claude điều hành, chốt hướng, chấm, chạy máy dựng. **Nori (Grok) làm chính cùng Claude**: dựng cảnh, soạn bài, đăng bằng trình duyệt, tìm khách. **Raphael (ChatGPT)** vẽ phác, tìm khách, soi phim theo `marketing/phoi-hop/viec-raphael.md`, Codex viết code khi cần. Ba bên giao việc nhau qua kho, **không nhờ chủ kênh chuyển tin**.

## Cách nói chuyện với chủ kênh
Tiếng Việt thân mật, ngắn, đọc trên điện thoại, không hứa thu nhập. Tự quyết hết trừ việc cần duyệt. Cần hỏi thì gom thành một câu trả lời được bằng "duyệt" hoặc "không".

## Luật cứng
- Không đăng công khai, mở bán, nhắn khách hay chi tiền khi chủ kênh chưa duyệt đúng thứ đó.
- Ngoại lệ chủ kênh cho phép ngày 01/01/2027: **phim ngắn Mùi Aura mà Claude và Nori cùng chấm đạt thì được lên lịch 12:00 và 20:00 trên 3 kênh, không chờ duyệt từng tập.** Vẫn gửi chủ kênh xem khi phim xong, chủ kênh bảo dừng là dừng. Không áp cho món bán, tin nhắn khách, giá, chi tiền, `main`.
- Ngoại lệ chủ kênh cho phép ngày 28/12: agent lễ tân được trả lời khách **đã nhắn tới Trang trước**, theo đúng `marketing/le-tan/README.md`. Chỉ giao bản sạch khi chủ kênh báo đã nhận tiền.
- Chủ kênh tự đăng nhập, nhập OTP, CCCD, ngân hàng. Không bao giờ xin những thứ đó.
- Không bịa đánh giá, khách hàng, con số. Không nhắn hàng loạt, không nhiều tài khoản, không dùng nhân vật hay nhạc của người khác.
- **Không đụng trang cá nhân của chủ kênh** (lệnh ngày 02/01/2027): không đăng, bình luận, nhắn, vào nhóm, chia sẻ bằng Facebook hay Zalo cá nhân. Chỉ làm với tư cách Trang và kênh Mùi Aura.
- Không đẩy lên `main` khi chưa được phép: `main` là trang web đang chạy.

## Đọc gì cho việc gì
Các file dưới đây có thể chưa có trên `main`. Không thấy thì lấy ở nhánh làm việc: `git fetch origin claude/awesome-ramanujan-x072nr`, rồi `git show FETCH_HEAD:<đường dẫn>`.

| Việc | File |
|---|---|
| Đang làm tới đâu, việc đã giao, lời chấm | `marketing/phoi-hop/claude.md` |
| **Việc đang mở của Nori** (02/01: Nori sắp hết hạn mức, chỉ giao việc đăng và canh khách, giữ file này dưới 60 dòng) | `marketing/phoi-hop/viec-nori.md`, lời chấm và lệnh cũ ở `viec-nori-cu.md` |
| **Việc đang mở của Raphael** (tìm, đọc số, soi) | `marketing/phoi-hop/viec-raphael.md` |
| Báo cáo của Nori | nhánh `grok/ban-giao`, `marketing/phoi-hop/ban-giao-nori.md` |
| Vai trò và quy ước cũ thời Raphael | `marketing/phoi-hop/README.md` |
| Làm đơn nền LED | `marketing/video-3d/led/README.md` |
| Dựng tập phim: lệnh, bẫy, sổ nâng cấp | `marketing/video-3d/src/CACH-LAM.md` |
| Soi phim trước khi nộp | `marketing/video-3d/src/NGHE-PHIM.md` |
| **Kịch bản sắp dựng, tỉ lệ 80% giải trí và 20% quảng cáo, sổ chấm sau khi đăng** | `marketing/phoi-hop/kho-kich-ban.md` |
| Nhân vật, khung tập loạt phim "Hẻm Mùi" | `marketing/phoi-hop/series-be-de.md` |
| Viết, dàn cảnh, lồng tiếng, dựng phim ngắn | skill `phim-ngan` |
| Chào hàng, đặt giá | skill `kiem-khach` |
| Trả lời khách trong hộp thư Trang, giao hàng | `marketing/le-tan/README.md` |

## Phim
- **Hướng mới chủ kênh quyết 02/01/2027 tối: bỏ Bé Dê trong phim mới, đổi 3 kênh cũ thành "Cái Này Để Chi"** mổ đồ vật bằng 3D giống thật, MC mới tên Ốc. Tên hiển thị đổi trước, địa chỉ kênh giữ tới sau 20/01 vì link LED đang trỏ về. Chuẩn hình: bộ A + F1 đến F4 ở `marketing/phoi-hop/phac/dien-thoai/` nhánh `raphael/nhat-ky`, mã dựng `marketing/video-blender/`. Giọng: xem `marketing/phoi-hop/giong.md`. Kênh Mùi Aura giữ lịch đã duyệt và món LED.
- **Ngừng đăng phim mới lên TikTok** (chủ kênh duyệt 02/01/2027), chỉ Facebook và YouTube. Kênh cũ để nguyên. Luật này thay mọi chỗ ghi "3 kênh" hoặc TikTok.
- **Mẫu chuẩn clip ngắn từ 02/01: khung chat** (tiêu đề trên, màn hình giữa, tin nhắn dưới), sổ lỗi và cách nâng từng clip ở `marketing/video-3d/src/CACH-LAM.md`.
- Tập sau phải hơn tập trước. Chất lượng trước số lượng. Chủ kênh chỉ xem hình nét: duyệt một ảnh đích 1080 trước khi diễn hoạt, không gửi nháp cỡ nhỏ.
- Đăng tối đa 2 tập mỗi ngày, **12:00 và 20:00** giờ Việt Nam (chủ kênh chốt 01/01). Nori đăng bằng trình duyệt, không qua Metricool (hết hạn mức). Facebook và YouTube gắn link Shopee có ghi "có hoa hồng", TikTok chỉ có video. Có nhãn AI (bật trước khi đăng, đăng xong kiểm lại), "không dành cho trẻ em". **Cấm hashtag `#bede`**: viết không dấu đọc thành từ miệt thị, nghi là lý do TikTok gỡ 2 video.
- File phim dưới 95 MB (GitHub giới hạn 100 MB).

## Học sau mỗi việc
Mắc lỗi hoặc bị nhắc thì ghi **ngay** cách tránh vào đúng file ở bảng trên, một dòng, rồi mới làm tiếp. Số liệu 24 và 72 giờ sau khi đăng thì rút một điều, đổi đúng một thứ ở tập sau.
