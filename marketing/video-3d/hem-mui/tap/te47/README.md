# Té lần thứ 47: các cảnh 3D

Mỗi cảnh một file `c_<giây đầu>.py`: `KHUNG`, `dung(long)` dựng một lần, `dat(t)` đặt mọi thứ theo giây thật của phim. 30 khung mỗi giây.

| File | Giây | Cảnh |
|---|---|---|
| `c_29.py` | 29 tới 33 | Cận mắt, thở ra, mắt mở, nón tuột, buông chổi |
| `c_33.py` | 33 tới 38,3 | Nhảy lên mâm, lao dốc, xoắn lên cột, xoay một vòng rời cột |
| `c_38.py` | 38,3 tới 41,7 | Nghiến thanh vàng, tia lửa, cười hết cỡ |
| `nen47.py` | | Đồ chung: `De`, `Choi`, `cham(t)`, `tren_mam`, máy đuổi trễ `tre`, đèn theo `den_theo`, đèn xe `xe` |
| `dung.py` | | `python dung.py c_33 ra/ [--ti .25] [--mau 8] [--long 1] [--phan 0/2] [--chi 36.1,36.4]` |

- Nhanh chậm trên đường chạy sửa ở `MOC` trong `nen47.py`, không sửa `duong.py`.
- Chân luôn gắn vào mâm vì cả người dựng theo `goc4` của mâm. Muốn xoay thì đổi `quay_(t)`, đừng dời chân.
- Bé Dê đang ở cỡ .58. Thông số tay chân tính theo đơn vị của Dê, máy quay và đèn tính bằng mét.
- Trong tối, Dê chìm mất nếu chỉ có đèn sân. Cảnh nào cũng phải có `den_theo`.
- Trên cột mà quay mặt theo hướng chạy thì chỉ thấy gáy. Giảm `quay_` còn khoảng một nửa thì mặt quay về máy.
- Xem tiếng ở `../../tieng/am47.py`. Ghép: khung đầu tên `00870.png`, tiếng cắt từ giây 29.

## Ảnh đích `dich_hinh.py` (giây 39,6): đang dở, chưa có `dich-hinh.jpg`

Chạy: `python dich_hinh.py ra.jpg --ti .25 --mau 16 --long 1` (dò), `--ti 1 --long 2` (nét, chưa từng chạy). Đã đo: dò 270x480, 16 mẫu mất 12,4 giây; 454x806, 20 mẫu, lông mức 2 mất 48,4 giây; chuẩn bị 17 tới 29 giây.

- **Lần 1**: ánh sáng trên Dê được, giữ. Yếu: nền quá tối, miệng to, tay trái của Dê (bên phải khung) bị cắt, viền ngọc yếu, vệt ngọc không thấy.
- **Lần 2** (số đang nằm trong file): hỏng, một vật tối che gần kín máy. Chưa biết vật nào. Giữa hai lần đổi cùng lúc: lùi máy, `--long 1` thành 2, tay trái, độ sáng nền, đèn viền, cỡ vệt ngọc, sương. Dò bằng `scene.ray_cast` từ máy trước khi dựng lại.
- Muốn về lần 1 thì trả: máy `p+A(-.62,-1.42,-.10)`, nhìn `+A(.03,0,0)`, `tayT (.84,-.30,1.36)`, miệng `(.62,.62,0)`, `nen_diu(.50,.42)`, đèn sân `*.55`, trời `*.75`.
- Chưa kiểm: mắt lõm, lông mức 2 và nếp vải ở cỡ lớn.
- 29 tới 41,7: tai, mái, miệng, nón, cận mâm mới xem ảnh rời; `nhap-29-41.mp4` vẫn là bản cũ.
- Bài học: mỗi lần dò chỉ đổi một nhóm (máy, hoặc đèn, hoặc dáng), đổi hết một lượt thì hỏng không biết tại đâu.
