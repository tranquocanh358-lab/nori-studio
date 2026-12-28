# Máy dựng Hẻm Mùi (`may-dung.py`)

Blender thuần, chạy bằng CPU. Cài một lần: `python3.13 -m venv blv && blv/bin/pip install bpy==5.3.1 numpy scipy pillow`. Máy phải có `ffmpeg`.
Cần `san/`, `nhan-vat/`, `do-vat/`, `tieng/` nằm cạnh, và phông phụ đề `../src/phong/bevietnam-900.ttf`.

## Dùng
```
python may-dung.py ke   canh.py ra                  xem chia cảnh, chưa dựng
python may-dung.py dung canh.py nhap --ti .3 --mau 4 --mau-nen 12 --kieu thang --no-nhoe     nháp, 2,5 giây một khung
python may-dung.py thu  canh.py ra 12,40,77         vài khung lẻ bản nét
python may-dung.py dung canh.py ra --may 1/5        phần 1 trong 5 máy. Đứt thì gõ lại y vậy
python may-dung.py dung tap/te47 ra --may 1/5       CẢ TẬP: mọi c_*.py trong thư mục, máy 1 trong 5
python may-dung.py goi  tap/te47 ra --may 1/5       gói phần đó thành một mkv nhỏ để chuyển máy
python may-dung.py ghep tap/te47 phim.mp4 ra1 ra2 … --tieng am.wav --chu chu.json    tỏa sáng, phụ đề, tiếng, 1080x1920, dưới 95 MB
```
Mọi lệnh nhận một file cảnh hoặc cả thư mục tập. Quy ước tập: `KHUNG=(t0,t1)`, `dung()`, `dat(t)` theo giây phim, nhân vật nằm dưới vật trống tên `cum_*`. `chu.json` là `[[từ, đến, "chữ"], …]` theo giây phim.

Kiểu ngắn gọn cho cảnh lẻ, mẫu: `thu-may/bay-qua-ghe.py`. Cần `DAI`, `dung()`, `canh(t)`; thêm `PHU_DE`, `TIENG` nếu có.
- Dựng nhân vật qua `may.nhan_vat(vit.dung)` để máy biết đâu là nhân vật. Đặt máy bằng `may.quay(vị_trí, nhìn_vào, tiêu_cự)`.
- Độ nhòe: `may.cua(.5)` trong `canh(t)`; cú bay nhanh lấy .35 cho đọc được mặt.
- `canh(t)` **chỉ được phụ thuộc t**: máy gọi nó không theo thứ tự, và gọi cả ở giữa khung để tính nhòe.
- Đèn chỉ rọi diễn viên (`light_linking`) cứ cho đi theo người, không sao. Đèn rọi cả sân mà nhúc nhích thì cả khung phải dựng lại.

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

## Giờ máy cho một tập
Đo trên `chung_canh.py` (Trâu, bà Rùa, Vịt, đèn mặt; `thu-may/ba-dua.py`), một máy 4 nhân. Cách cũ: 109 tới 118 giây một khung ở 720, 32 mẫu.

| | Giây một khung | 1.900 khung, 5 máy |
|---|---|---|
| Cả khung, 1080, 12 mẫu | 87 | 9,2 giờ |
| Trong ô (máy đứng yên), 1080, 12 mẫu | 68 tới 77, thêm 320 giây dựng nền mỗi cảnh | khoảng 7,7 giờ và tiền nền |
| `--mau 8` | ước 60 | ước 6,3 giờ |
| `--ti .6667 --mau 16` (720 rồi phóng, mềm hơn) | ước 45 tới 50 | ước 5 giờ |

**Chưa đạt mục tiêu 5 giờ ở mức đẹp.** Chậm nhất là số mẫu trên sàn và tường: khoảng 85 tới 90% thời gian. Lông, vật ngoài khung và nạp lại cảnh cộng lại không đáng kể nên bớt chúng không cứu được. Dựng trong ô chỉ lợi nhiều khi nhân vật nhỏ trong khung: trời và trần bỏ đi được thì vốn đã rẻ, cái đắt là sàn dưới chân. Đường rẻ nhất để xuống dưới 5 giờ: 24 khung/giây với 8 mẫu (ước 5 giờ), hoặc 8 máy.

Bốn cảnh Vịt, Gà của te47 (315 khung) đã chạy thử trọn đường ống ở cỡ tí hon: chia 2 máy, gói, ghép từ mkv, có tiếng, đều thông. Chưa dựng nét cảnh nào của tập. Cả bốn cảnh máy quay đều chạy nên đều phải dựng cả khung.

## Còn dở
1. Bốn dòng "ước" ở bảng trên suy từ tỉ lệ đo trên cảnh khác, chưa đo thẳng trên cảnh ba nhân vật.
2. Chưa thử bớt đèn sân theo cảnh và nướng sẵn vân sàn, tường: bề mặt xám trơn nhanh hơn 35%, đó là trần của khoản này.
3. Tập còn thiếu cảnh ở giữa thì `ghep` nối sát các cảnh lại và báo "chú ý", lúc đó tiếng theo giây phim sẽ lệch. Đủ cảnh thì khớp.
4. Hai lỗi của người khác cần sửa: gieo lông trong `trau.py`, chữ ngược ở hàng rào (xem dưới).

## Bẫy đã dính
- Khoét khối (boolean) của Blender chạy đa luồng, mỗi lần xếp đỉnh một thứ tự. Gieo lông theo thứ tự tam giác là mỗi máy ra một kiểu lông: phải sắp tam giác theo vị trí trước khi gieo. `trau.py` hàm `long_ngan` đang dính, cần sửa hai dòng:
  `tg=sorted(me.loop_triangles,key=lambda t:tuple(round(x,3)for x in t.center))` và
  `a,b,c=sorted((me.vertices[i].co for i in t.vertices),key=lambda q:tuple(q))`
- Ngưỡng dừng sớm của Cycles không chạy dưới 64 mẫu nếu để số mẫu tối thiểu tự động.
- Để Blender tự gọi lại hàm diễn khi tính nhòe là tốn thêm khoảng 8 giây một khung ở cảnh te47. Giờ máy ghi chỗ đứng lúc mở và đóng cửa sập rồi nội suy.
- `children_recursive` duyệt cả sân mỗi lần gọi, đừng gọi trong vòng lặp khung.
- Hàng rào chữ TRƯỢT (nha.py) và đầu bệ mài chữ "trà đá" (san.py) nhìn từ sân bị **ngược chữ** (thấy ở bản sân d0a5b61, chưa soi lại bản mới).
