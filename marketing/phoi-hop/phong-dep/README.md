# Phòng đẹp tập 5 (bước A)
Bản vá `phong-dep.patch` dựng trên commit `a06fb5a` của nhánh `dung-tam/goi-ten`. Lấy về dùng:
`git checkout -b <nhánh của bạn> a06fb5a && git am marketing/phoi-hop/phong-dep/phong-dep.patch`
Xem khung: `sh goi.sh phong-dep <thư mục node_modules>` rồi `VAR=phong-dep node dung.js <ra> --s 1,20`.
- `khung-01s-*.jpg`: giây 1, đích là ô 02s của `phac/tap-05b.jpg`. `khung-20s-*.jpg`: giây 20, đích là ô 18s.

## Đo và ghi nhớ
- Giờ dựng một khung nét, một trình duyệt, 10 khung phụ: giây 1 là 21,9 giây (phòng cũ 11,8), giây 20 là 23,3 giây (phòng cũ 9,9). Tức 1,9 và 2,4 lần.
- `may.js`, `de-bong.js` chỉ thêm tuỳ chọn: khung giây 20 của `de-baothuc` dựng trước và sau khi sửa giống nhau từng byte.
- Tuỳ chọn mới: `san({sau:1})` rồi trả `nang`, `vom`, `ao`, `tia` trong `dat(t)`; `deBong({matdep:1,do:{ve,soi,mong,vaiTay,vaiQuan}})`; `vatLong({lop})` bớt lớp lông cho món phụ.
- Diễn món nào thì gọi `P.veCho()` đầu mỗi khung rồi mới dời, để mọi thứ vẫn là hàm của t. Rèm nắng: `P.renang(z,y)`; trời: `P.troi(0..1)`; luồng nắng: `P.luong`.
- Bẫy: hai chất lông khác số lớp phải có khoá chương trình riêng, không thì three dùng nhầm bản đã biên dịch. Đổi thứ tự khung thì hạt lông đổi (bộ đếm `lechLong`), so khung phải dựng cùng thứ tự.
- Còn yếu: giây 20 nền hơi chật bên phải, luồng nắng còn nhạt so với ô 18s; ấm nước và ba lô đỏ hơi gắt; dép chưa nhìn theo nhân vật; chưa thử cả đoạn chuyển động, mới xem khung tĩnh.
