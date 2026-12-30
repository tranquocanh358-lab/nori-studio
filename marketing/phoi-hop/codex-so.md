# Codex • bàn giao 31/12–02/01

Nhánh codex/sprint-3112 từ dung-tam/goi-ten 22c447d. Mã và caption ảnh ở a1aef353457c0c38b850a42cb00f6191a835e25d, marketing/video-3d/src/rau. Gói duyệt riêng Sprint có Anh.zip, Phim/Board.jpg, Test.mp4, Master.mp4, iPhone.mp4, Contact.jpg, So-sanh.jpg, Bai-dang.txt, JSON kỹ thuật và SHA256.txt. Không đưa file phim hay link affiliate vào repo. Raphael kiểm đích link, disclosure, xem và nghe trên điện thoại, trình chủ duyệt trước khi phát hành. Không dùng lại story đã bác.

Chạy từ marketing/video-3d/src trên Linux có Chromium, Node với three 0.170, esbuild, playwright-core trong $LIB/node_modules, Python NumPy, FFmpeg và ImageMagick. Dùng thư mục trống riêng cho mỗi phiên bản vì bộ dựng bỏ qua khung đã có.

```sh
sh rau/anh.sh /tmp/anh-duyet
export LIB=/tmp/w1
sh rau/run.sh /tmp/khung-thu 360 15,176,349,461,630,844
sh rau/run.sh /tmp/chuyen-dong 540 315:375
# Chỉ sau khi duyệt hình thử
sh rau/run.sh /tmp/r960 1080 0:960
sh rau/xuat.sh /tmp/phim-duyet /tmp/r960
python rau/kiem.py /tmp/phim-duyet/Master.mp4 /tmp/phim-duyet/iPhone.mp4
```

# Bộ ria biết nhảy • phim duyệt nội bộ • 86/100

Chưa đạt 93. Chưa đăng, chưa hẹn. Bản xem trên máy tính qua các khung kiểm, chưa nghe bằng tai hoặc thử iPhone thật. Điểm do Codex tự chấm, chưa có đánh giá của Raphael hay số giữ chân.

| Hạng mục | Điểm | Bằng chứng |
|---|---:|---|
| Hình và nhận diện | 18/20 | Rig deBong matdep, áo GOAT, dây vàng, phòng taoPhong. Phông phòng dựng một lần nên thiếu thị sai và ánh sáng thay đổi như mốc. |
| Diễn xuất và chuyển động | 17/20 | Hai lần nhột, hắt hơi 2s, tay phải theo cán. Sau 7s tay vươn khá xa. 960 hình dựng riêng ở 60 Hz, không nội suy. |
| Câu chuyện và nhịp | 17/20 | Xơ dưới mũi ngay hình đầu, rơi 2–3s, lấy cây 3,65s, lăn 5–6,75s, phát hiện kẻ trốn 8–10s, mọc ria 11,2s, kính rơi 13,38s. Cục xơ có mắt hơi nhỏ ở mép phải, rất dễ bỏ qua trên điện thoại. |
| Nhạc và SFX | 12/15 | Beat tự viết 120 BPM từ tieng_hoat_hinh và tieng, 8 ô nhịp. Gắn tiếng hắt hơi 1,94s, ma sát 5–6,75s, bật ria 11,2s, chạm kính 13,38s. Đo file sau nén, chưa nghe loa thật. |
| Đạo cụ và CTA | 12/15 | Cận cảnh trục lăn bám xơ, thấy cán và móng. Mô hình minh họa, chưa đối chiếu ngoại hình SKU thật. CTA và disclosure ở bài đi kèm, không chèn giá, không đọc lời quảng cáo. |
| Kỹ thuật | 10/10 | FFprobe và FFmpeg -xerror giải mã cả hai luồng trên hai MP4. Không cặp hình liền nhau giống hệt khi thu về xám 72×128. |

**Lỗi lớn nhất ở bản thử** là xơ đã lăn xong hiện trở lại lúc nhấc cây. Đã buộc vị trí xơ theo trục đến khi rời hình. Kiểm lại khung 411, 475, 502, 538 và hàng 3 Contact. Chỉ còn một cục xơ có mắt như kịch bản. Điểm yếu còn lại là độ nổi của cục xơ ấy trong khung rộng.

**So với de-5phut-30s.mp4** ở So-sanh.jpg, trên là Claude, dưới là bản mới, cùng 0, 2, 6, 14 giây. Hai lợi thế hẹp khi lướt dọc là nhìn rõ cả hai mắt và vật gây nhột ở 0s, trong khi mốc cắt một phần gương mặt, và thấy cú hắt hơi ở 2s mà không cần đọc chữ, khi mốc dùng dòng “5 phút nữa…”. Mốc hơn về độ sâu bối cảnh, ánh nắng, diễn xuất phối hợp nhiều đạo cụ. Chưa có bằng chứng bản mới giữ người xem tốt hơn.

**Thị trường** theo sổ Raphael 85541bd có ARPO – Blocks (_cQInuwXKv8) và Oddbods – Problems (wvGwtabJxz4). Mốc tham khảo độ dài 24 và 30 giây theo ghi chú vi-sao-chua-viral, phim mới 16 giây. Máy trả HTTP 403 khi lấy hai ảnh xem trước, chưa xem trực tiếp hai clip để so hình, nhịp hay tiếng. Không cộng điểm theo lượt xem.

| Bản | Độ phân giải | Khung | Hình và tiếng | LUFS-I | Đỉnh thật | Byte |
|---|---|---|---|---|---|---|
| Master | 1080×1920 | 960/960 | 16s, 60 fps, AAC stereo 48 kHz | −13,7 | −1,8 dBTP | 63262042 |
| iPhone | 540×960 | 960/960 | 16s, 60 fps, AAC stereo 48 kHz | −13,7 | −1,5 dBTP | 4118256 |

**Sáu ảnh.** Tất cả 1080×1350. Thời điểm và nhận diện trong Caption.txt. Tránh trùng Reel Giao thừa. Sáu bài ảnh là đề xuất để duyệt, chưa thay đổi dashboard.

### SHA-256

```
7278764e922fc8aa090e86619336bc339bae4a0832d35952e443a65e5d3b3be4  Anh/01.jpg
4fecefa23d382ceccae5037a27e4647983b9b64c4be35dc486cdbe8d667bd835  Anh/02.jpg
96e76b13a491085fa8a3cf0a0f1860ad298545a95dc48c1fe601295f5562dde7  Anh/03.jpg
61d18be64199a2fd3ea4ed189ca2ba31144fbbb50c9dfe090a0b814cebf876c3  Anh/04.jpg
bc2d3341f2fcc7d07949823515c3adaa9d47af3480fdd7db916cdf41c2f9b671  Anh/05.jpg
f31085b76ebb548c95a7cdac841c423a8afe2be9b7de167d81635f094dd87448  Anh/06.jpg
e3c0b3d9217c666376fa11cf028ecb4304d5ae190a14a583722538b39495dfda  Phim/Master.mp4
860fb22c6a24cdbc650e24d4b2ad3c6e77f964d7ab9265572f17e6378c4dca26  Phim/Test.mp4
24e99d0021d6ad6cf76b2195a5268432b1ff06ec467be2776ab95199545f02e2  Phim/iPhone.mp4
```
