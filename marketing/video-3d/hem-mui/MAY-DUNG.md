# Máy dựng Hẻm Mùi (`may-dung.py`)

Blender thuần, chạy bằng CPU. Cài một lần: `python3.13 -m venv blv && blv/bin/pip install bpy==5.3.1 numpy scipy pillow`. Máy phải có `ffmpeg`.
Sân cần thư mục `san/tx/` (không có trong git): xem mục cuối.

## Dùng
```
python may-dung.py ke   canh.py ra                  xem chia cảnh, chưa dựng
python may-dung.py dung canh.py nhap --ti .3 --mau 4 --mau-nen 12 --kieu thang --no-nhoe     nháp, 2,5 giây một khung
python may-dung.py thu  canh.py ra 12,40,77         vài khung lẻ bản nét
python may-dung.py dung canh.py ra --may 1/5        phần 1 trong 5 máy. Đứt thì gõ lại y vậy
python may-dung.py goi  canh.py ra --may 1/5        gói phần đó thành một mkv nhỏ để chuyển máy
python may-dung.py ghep canh.py phim.mp4 ra1 ra2 …  tỏa sáng, phụ đề, tiếng, xuất dưới 95 MB
```
File cảnh mẫu: `thu-may/bay-qua-ghe.py`. Cần `DAI`, `dung()`, `canh(t)`; thêm `PHU_DE`, `TIENG` nếu có.
- Dựng nhân vật qua `may.nhan_vat(vit.dung)` để máy biết đâu là nhân vật. Đặt máy bằng `may.quay(vị_trí, nhìn_vào, tiêu_cự)`.
- `canh(t)` **chỉ được phụ thuộc t**: máy gọi nó không theo thứ tự, và gọi cả ở giữa khung để tính nhòe.
- Đèn riêng cho nhân vật thì để đứng yên trong một cảnh. Đèn nhúc nhích là cả khung phải dựng lại.

## Máy tự làm gì
- **Chia đoạn:** máy quay và đèn đứng yên thì nền dựng một lần, mỗi khung chỉ dựng ô có nhân vật và bóng. Máy chạy, đèn đổi, hoặc nhân vật choán hết khung thì dựng cả khung.
- **Chỗ nào không khác nền thì lấy luôn nền**, nên nền đứng im thật sự, không nhấp nháy, không lộ mép ô.
- **Chữ ký từng khung:** sửa lời, tiếng hay một cảnh thì chỉ khung nào đổi hình mới dựng lại. Khung y hệt nhau chỉ dựng một lần. Đổi sang loại máy khác giữa chừng mà bị dựng lại thì thêm `--tin`.

## Số đo (28/12, một máy 4 nhân, sân đêm tập 2, Vịt có lông và Trâu, có nhòe)
Chấm bằng khoảng cách tới ảnh chuẩn 1080, 200 mẫu, trên cùng vùng mặt hai nhân vật.

| Cỡ, số mẫu | Giây (cùng một vùng) | Sai lệch, thấp là tốt | Độ nét (chuẩn 3,21) | Nhấp nháy mảng to |
|---|---|---|---|---|
| 720, 32 mẫu, phóng và kéo nét | 26,1 | 7,99 | 2,45 | 1,09 |
| 720, 16 mẫu, phóng và kéo nét | 12,7 | 9,23 | 2,37 | chưa đo |
| **1080, 12 mẫu (mặc định)** | 22,3 | nằm giữa hai dòng dưới | | **1,09** |
| 1080, 10 mẫu | 18,1 | 7,99 | 2,60 | chưa đo |
| 1080, 14 mẫu | 25,8 | 7,30 | 2,67 | chưa đo |
| 1080, 8 mẫu (`--mau 8`, bản nhanh) | 14,7 | chưa đo | | 1,29 |

**Dựng thẳng 1080 ít mẫu hơn thắng dựng 720 rồi phóng**: cùng độ nhấp nháy, nét hơn, rẻ hơn. Vẫn muốn 720 thì `--ti .6667 --mau 32`.

Tiền giờ máy nằm ở đâu: khởi động mỗi khung khoảng 8 giây, còn lại đều theo số mẫu. Lông gần như không tốn. Nhòe khoảng 15%. Các luồng sáng (`luong` trong san.py) 12 tới 20%. Ánh sáng dội giản lược (`--gi`) đỡ khoảng 1/5 mà nhìn không khác. Tắt cây đèn nhanh hơn 1/7 nhưng hạt nhiều hơn, không đáng. Chặn bớt tầng nhiễu của vân: không ăn thua.

**`tach_nen.py` (tấm hứng bóng) đã thử, để làm lựa chọn `--kieu lop`, không dùng mặc định:** cùng một khung 136 giây so với 94 giây dựng thẳng, vì phải tính cả cảnh có bóng lẫn không bóng; có nhòe thì lộ viền trắng ở ván và hạt ở bóng. Dựng thẳng trong ô không bị cả hai.

## Bẫy đã dính
- Khoét khối (boolean) của Blender chạy đa luồng, mỗi lần xếp đỉnh một thứ tự. Gieo lông theo thứ tự tam giác là mỗi máy ra một kiểu lông: phải sắp tam giác theo vị trí trước khi gieo. `trau.py` hàm `long_ngan` đang dính, cần sửa hai dòng:
  `tg=sorted(me.loop_triangles,key=lambda t:tuple(round(x,3)for x in t.center))` và
  `a,b,c=sorted((me.vertices[i].co for i in t.vertices),key=lambda q:tuple(q))`
- Ngưỡng dừng sớm của Cycles không chạy dưới 64 mẫu nếu để số mẫu tối thiểu tự động.
- `children_recursive` duyệt cả sân mỗi lần gọi, đừng gọi trong vòng lặp khung.
- Hàng rào chữ TRƯỢT (nha.py) và hông ván bật nhìn từ sân ra bị **ngược chữ**.

## Vẽ lại ảnh vân của sân (`san/tx/`)
Đặt `SedgwickAveDisplay.ttf` và `DelaGothicOne.ttf` (giấy phép OFL, có trên npm `@fontsource`, phải gộp phần chữ Việt) vào `san/`, tạo `san/tx`, rồi trong `san/`: `node chup-san.js tx` và `node chup-tap2.js tx 0.4995`.
