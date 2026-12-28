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
