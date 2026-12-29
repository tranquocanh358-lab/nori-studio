# X2 · Bản phối thứ hai, chờ nghe duyệt

[Phim 26 giây](qua-tet-am.mp4) · [15 giây cũ](cu.m4a) · [15 giây mới](moi.m4a) · [Nhạc](music.wav) · [Hiệu ứng](sfx.wav) · [37 mốc](moc.json) · [Kiểm âm](qc.json)

Hai đoạn đều từ 0 đến 15 giây, giữ mức âm của mỗi bản. Nghe câu nhạc mở, bấm ô tên lúc 3 giây, gõ hai mức giá rồi lao vào khay từ giây 11,83. Nghe bản đầy đủ để kiểm nhạc hạ khi hiện giá dựng trang từ giây 22.

Nhạc không lời 120 BPM, 13 ô nhịp 4/4. [Mã tổng hợp](../../src/qua-tet/nhac-x2.py) tạo toàn bộ âm thanh từ dao động và nhiễu lọc tại máy. Nốt trầm 808 có thêm họa âm bậc 2–4. Kick ngắt ngắn, clap nhiều lớp, hi-hat có đảo nhịp và chùm nốt. Tiếng đàn gảy dẫn câu, pad nhẹ ở hai bên. Hạ nhạc 2,6 dB ở thao tác chuột, 3,7 dB khi đổi ảnh, mở trang và bấm nút chốt. Tiếng phím chia ba kiểu, click cơ học có hai va chạm, dài 43–58 ms. Gió và tiếng đặt hộp nhấn cú zoom và cảnh mở. Không dùng nhạc hay mẫu âm bên ngoài.

Hai stem WAV 48 kHz stereo đồng thời từ mẫu 0, trước xử lý tổng. Cộng stem rồi áp dụng đường cong tanh trong mã và giảm 0,55 dB khi ghép AAC. [Ghép phim](../../src/qua-tet/ghep-am.sh) dùng copy luồng H.264 của [bản đầu](../phim/qua-tet.mp4). [Kiểm âm](../../src/qua-tet/qc-am.py) so thời điểm với canh.js, đo phổ và tương quan. Chạy từ marketing/video-app/src/qua-tet vào thư mục tạm.

```bash
D=$(mktemp -d)
bash ghep-am.sh "$D"
python3 -B qc-am.py "$D"
```

## Kiểm bản nộp

- FFmpeg giải mã 1.560 khung, 1080 × 1920, 60 fps, 26,000 giây. Hình và AAC stereo 48 kHz đều bắt đầu từ 0. SHA-256 riêng luồng hình trước và sau cùng là `9f6277e4f1298114943991277135afcd843edb94fc9e6301d16626a75f801891`.
- −15,5 LUFS tích hợp, −4,3 dBTP, dải âm lượng 2,5 LU. 27 tiếng gõ và 10 cú bấm khớp 37/37, trễ đo được 0 mẫu. Tương quan hai kênh 0,96761. Gộp mono giảm 0,07 dB. Bốn giây cuối có RMS thấp hơn bốn giây trước 5,58 dB.
- Sau điều chỉnh 808, dải dưới 60 Hz đo −20,68 dBFS, dải 60–250 Hz đo −20,56 dBFS. Xem [dạng sóng](waveform.png) và qc.json. Điểm cần nghe kỹ trên loa điện thoại là độ nổi của phím nhỏ nhất so với hi-hat. Trong dải 1,2–8,5 kHz, có mốc hiệu ứng chỉ cao hơn nền 2,25 dB. Chưa nghe trực tiếp vì công cụ không trả âm thanh để thẩm âm. Chưa duyệt đăng.
