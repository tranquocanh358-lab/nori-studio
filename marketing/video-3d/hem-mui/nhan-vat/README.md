# Nhân vật Hẻm Mùi, dựng thẳng trong Blender

| File | Để làm gì |
|---|---|
| `chung.py` | Bộ khung chung: khối, lông, xương, khuỷu gối tự gập, mắt, miệng, lò xo, chất liệu, cảnh chụp thử |
| `be_de.py` | Bé Dê. Mẫu để chép khi dựng bạn khác |
| `thu.py` | Chụp thử một dáng |
| `bang.py` | Bảng nét mặt, bảng miệng |
| `dong.py` | Dựng thử một chuyển động ra chuỗi ảnh |
| `khung_02b.py` | Dựng lại bốn khung 2, 4, 7, 9 của `phac/hem-mui-02b.jpg` để so với đích hình |
| `do_thu.py` | Chổi và mâm tạm để thử dáng. Vào phim dùng đồ thật |

Cần `pip install bpy==5.1.2 numpy scipy scikit-image pillow` (Python 3.13).

```
python thu.py ra.png --goc 34,chinh --long 1 --ti .5 --mau 16 --p "mieng=(.95,.12,0),miT=.1,miP=.1"
```
```
python thu.py ra.png --goc 34 --do choi --p "tu_the='chong_choi',net='ngap'"
python bang.py ra/ net --long 2
python dong.py ra/di di_bo --giay 2.3
```
Góc: `chinh 34 34t nghieng mat mat0 tay k7`. Lông: 0 không, 1 cảnh rộng, 2 cận.

## Dùng trong cảnh
```python
from chung import *; import be_de
d = be_de.dung(long=1)
def dien(k): return dict(goc=(0,0,0,.3), mieng=SAU_HINH['A'], nhin=(.4,0))
d.dien(dien, 0, 240, fps=24)   # tính trước tai, đuôi, mặt dây văng theo người
d.khung(57)                    # đặt đúng khung 57, khung nào trước cũng được
```
Hoặc `d.dat(khung, **thông_số)` nếu không cần đồ văng.

## Bé Dê có sẵn
- `NET`: tinh_bo, nghi_ngo, bat_ngo, so_giau, que, khoai, buon, quyet_tam, dang_song, ngap, quyet (lườm, mày chéo), cuoi_het (cười hết cỡ, lưỡi). Trộn bằng `tron_net(a,b,t)`.
- `TU_THE`: nghi, chong_choi, quet, dung_mam, chong_tay, ngap_choi (khung 2), do_mam (4), keo_non (7), ngoi_mam (9). Ghép: `d.dat(k, **{**TU_THE['chong_choi'], **NET['ngap']})`.
- Hàm theo giây: `di_bo`, `dung_khong`, `quet_san` (trả thêm `choi`, lấy ra trước khi `dat`, xem `dong.py`).
- `CHOI`, `CHOI_QUET`: hai đầu cây chổi khớp với tay ở từng tư thế.

## Thông số
z lên trời, nhân vật nhìn về -y, bên trái của nó (T) là +x. Không truyền thì về dáng nghỉ của nhân vật.

| Nhóm | Thông số |
|---|---|
| Thân | `goc`(x,y,z,xoay) · `lan`(3 góc) lộn cả người quanh hông · `hong bung nguc co dau`(3 góc rad, x dương là gập tới trước) · `nen` (-.2 bẹp, .2 dãn) · `dich_hong`(x,y,z): **ngồi, nhún thì hạ cái này**, đừng hạ `goc` |
| Tay chân | `tayT tayP chanT chanP`: điểm đích (x,y,z) theo gốc nhân vật, hoặc `('dau',(x,y,z))` để tay dính vào đầu · chân thêm (gập mũi, xoay mũi) · **`namT namP`(x,y,z): đưa lòng bàn tay tới đúng điểm đó**, dùng khi cầm chổi, mâm, chống đất · `khuyuT khuyuP goiT goiP`: hướng khuỷu chĩa · `cotayT cotayP` · `bantayT bantayP` 0 xòe, 1 nắm |
| Mắt | `nhin`(ngang,dọc -1..1) · `miT miP` 0 mở, 1 nhắm · `miduoi` mí dưới đẩy lên · `tron` trợn |
| Mày | `mayT mayP` -1..1 · `nghieng` dương là lo, âm là quạu |
| Miệng | `mieng`(mở, ngang, chu), có sẵn `SAU_HINH` · `cuoi` -1..1 · `lech` · `ma` phồng má |
| Khác | `tai` -1..1 · `gio`(x,y,z) · `cam_day` 1 tay cầm dây tai nghe, 0 dây thả vào túi · `non` 0 xếp sau gáy, 1 trùm, 1.3 kéo sụp |

Gắn đồ: `d.diem('tayT')`, `'tayP'`, `'lung'`, `'dau'` trả về vị trí sau khi `dat`.

## Dựng bạn khác
1. Chép `be_de.py`. Sửa khớp trong `s.J`, đổi các hàm `*_sdf` (đầu, thân, quần).
2. `s.gan(lưới, 'tên xương')` cho món cứng, `s.gan(lưới, trong_so(...))` cho món mềm.
3. `s.them_long(lưới, dai, day, chai, mau)`. Mặt trơn như Trâu, Rùa thì bỏ.
4. Nếp áo quần: `cuon()`, mỗi nếp một dòng (vị trí, hướng, bề ôm, độ xiên, dày, cao). Đặt nếp ở chỗ vải dồn: khuỷu, trên bo tay, eo, lai quần. Đường chỉ: `chi_may()`.
5. Đồ văng: khai `s.keo['tên']=(xương, gốc, ngọn, LoXo(tần số, tắt dần))` rồi dùng `uon()`.
6. `DauMieng` chỉ cần đầu nhìn từ tâm ra không bị khuất. Mỏ thì dựng hai lưới riêng, mỏ dưới quay bằng `s.dm.ham(mở)`.

## Bẫy đã gặp
- Sợi lông gốc dài 0 vẫn mọc: phải bỏ gốc ngắn hơn .003, không thì có sợi trắng lạc ngang mặt.
- Vân dệt sọc nhỏ hơn hai điểm ảnh thành vòng đồng tâm. Dùng nhiễu mịn.
- Mặt nạ hàm phẳng thì miệng há thành cái hộp. Độ há phải theo hình elip.
- Hốc mắt: gộp mềm nhãn cầu vào đầu trước, rồi cho mí lặn xuống dưới da, mới hết vành kính.
- Mô phỏng vải của Blender đã thử: ra sần sùi hoặc xẹp mất phồng, không ra nếp lớn. Nặn bằng `cuon()`.
- Lông mặt dài quá 2 phần trăm thì khối mặt thành cục bông. Mặt .019, chỉ mái, gáy, tai mới dài.
- Lông chân áo khác màu nền áo thì áo lấm tấm. Để gần cùng màu.
- Mõm nhô quá .10 ngoài má thì dê thành voi con, nhất là lúc há. Mõm chỉ nhú, `goc_ham` .40, `be_ham` .21 để hàm mở không kéo cả má.
- Tai xòe bản rộng cũng ra voi. Tai dê hẹp, rủ dọc má, mặt lông quay ra ngoài.
- Nón phải trùm lúc dựng dáng kéo nón: `non` giữa 0 và 1 chỉ dùng để chuyển, không dừng ở đó.
- Bé Dê quay đầu về bên phải của nó thì mảng cam (mắt trái) quay vào máy. Cận mặt thì ưu tiên hướng này.

## Còn dở (28/12)
- Chưa ghép bảng nét mặt và bảng miệng có nhãn: chạy `bang.py ra/ net` và `bang.py ra/ mieng`, rồi xếp ô.
- Chưa dựng clip `di_bo`, `quet_san`, `dung_khong` bản cuối bằng `dong.py`. Mới soi vài khung rời, chưa xem chạy liền.
- Chưa chỉnh: lông mái gần nón, nếp vải trên nón, gấu quần lúc ngồi mâm còn dày. `dung_khong` còn động tác cuộn dây tuy dây tai nghe đã bỏ.
