# Phép thử: đưa cảnh Bé Dê từ three.js sang Blender Cycles (28/12)

**Kết luận: đi được.** Diễn xuất và máy quay ở lại trong three.js, không sửa file phim. Blender lo chất liệu, lông và đèn. Nên dựng 720×1280, 32 mẫu, 30 khung/giây rồi phóng lên 1080×1920.

| File | Là gì |
|---|---|
| `khung-net.jpg` | Bé Dê ngủ, 1080×1920, 64 mẫu |
| `so-sanh.jpg` | Cùng khung 31 của phim: trái là three.js, phải là Blender |
| `10-khung-cham-6-lan.mp4` | Khung 24 tới 33 có nhòe chuyển động, chiếu chậm 6 lần, lặp 4 vòng |
| `moc-1.jpg` | Khung thô đầu tiên |

## Đo được trên một máy 4 nhân
Xuất từ three.js 0,1 giây một khung. Nạp vào Blender 5 giây cho khung đầu, 1,5 giây cho khung sau. Cảnh có khoảng 1,06 triệu sợi lông và nhung, thêm 420 nghìn sợi thảm.

| Cỡ | Mẫu | Nhòe | Giây một khung |
|---|---|---|---|
| 1080×1920 | 32 | không | 97 |
| 1080×1920 | 64 | không | 203 đến 212 |
| 1080×1920 | 128 | không | 372 |
| 1080×1920 | 32 | có | 123 |
| 720×1280 | 32 | có | 55 đến 63 (10 khung liền) |

Mắt thường không phân biệt được 32 với 64 mẫu sau khi khử nhiễu.

## Ước lượng phim 40 giây, 5 máy chia đều
| Cỡ, 32 mẫu, có nhòe | 30 khung/giây (1200) | 60 khung/giây (2400) |
|---|---|---|
| 720×1280 rồi phóng lên | **khoảng 4 giờ** | khoảng 8 giờ |
| 1080×1920 | khoảng 8 giờ | khoảng 17 giờ |

Tính từ hai góc máy. Cảnh đông vật hay lông sát ống kính có thể chậm hơn. Chưa tính lúc máy hỏng hay phải dựng lại.

## Có nhấp nháy không
Thử khó nhất: máy quay đứng yên, đổi hạt nhiễu mỗi khung, 32 mẫu, bốn khung liền. Độ lệch trung bình trên thang 255: tường 1,1, tủ gỗ 1,5, nhung chăn 3,6. Tường và tủ không thấy được bằng mắt. Nhung chăn có thể lăn tăn nhẹ. Khi dựng thật thì giữ cố định hạt nhiễu (mặc định). Chưa xem một đoạn dài đang chạy.

## Còn phải làm trước khi dựng cả phim
- Chỉ mới gán chất liệu cho đồ thấy trong hai góc máy này. Loa, xe, bàn, trần thủng, tường bên còn màu trơn.
- Giọt nước và tia nổ chưa lấy màu riêng, đang ra trắng. Khói còn là quả cầu trơn.
- Lông Bé Dê ngả xám hơn bản three.js, mõm hơi xỉn. Mi mắt nhắm còn lồi như hai cái nắp.
- Chữ giờ (6:05) và vạch tốc độ là lớp phẳng, phải ghép sau.
- Bóng mờ kéo theo kiểu ba bóng của three.js không còn, thay bằng nhòe thật.

## Chạy
Cần file phim tập 5 (`src/du-an/de-baothuc.js`, nhánh `dung-tam/goi-ten`). `NM` là đường dẫn đầy đủ tới `node_modules` có three và esbuild.
```
pip install bpy==5.3.1 scipy pillow              # Python 3.13, tải 428 MB
node goi-xuat.js $NM                              # gói cảnh, chạy lại khi file phim đổi
node xuat.js khung 60 24-33 .6                    # thư mục, khung/giây, từ-đến, cửa sập
python dung-bl.py khung ra 24,25,26 --mau 32 --ti .6667 --nhoe
```
Khung nét ở trên dùng khung 8, đè diễn xuất bằng tham số cuối của `xuat.js` và máy quay bằng `--may`. `do-toc.py` đo tốc độ từng cách cấu hình.

## Bẫy đã gặp
- Lưới nằm riêng ở `luoi.json`. Nhiều máy chia khung thì chép cả file này, thiếu nó cảnh sẽ trống.
- Xuất đoạn nào thì `luoi.json` chỉ có vật xuất hiện trong đoạn đó.
- `phong_ngu.py` gán chất liệu theo tên `nhóm_số_màu`. Thêm hay bớt vật trong phim là số bị dịch, phải soát lại.
- Chữ nổ gồm nhiều lớp trong suốt chồng nhau: `transparent_max_bounces` thấp là hiện nền đen.
- Fast GI nhanh gấp rưỡi mà hình gần như y hệt. Màu trời dùng để chiếu sáng tách khỏi màu trời nhìn thấy, không thì lông bị xanh.
