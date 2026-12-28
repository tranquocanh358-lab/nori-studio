# Phép thử: đưa cảnh Bé Dê từ three.js sang Blender Cycles

**Kết quả mốc 1: đi được.** Diễn xuất và máy quay vẫn nằm trong file phim three.js, không sửa file nào. Mỗi khung xuất ra vị trí đỉnh, Blender lo chất liệu, lông, đèn.

`moc-1.jpg`: khung thô Bé Dê ngủ, 540×960, 24 mẫu, máy 4 nhân.

| Việc | Đo được |
|---|---|
| Xuất một khung (319 vật) | 0,1 giây khi chỉ có vị trí; 0,4 giây khi kèm lưới và ảnh |
| Nạp vào Blender, mọc lông (630 nghìn sợi) | 3 giây |
| Dựng thô 540×960, 24 mẫu | 33 giây |

## Chạy
Cần file phim tập 5 (`src/du-an/de-baothuc.js`, nhánh `dung-tam/goi-ten`). `NM` là thư mục `node_modules` có three và esbuild.
```
pip install bpy==5.3.1 scipy pillow        # Python 3.13, tải 428 MB
node goi-xuat.js $NM                        # gói cảnh, chạy lại khi file phim đổi
node xuat.js khung 60 8 .5                  # thư mục, khung hình/giây, khung số mấy, cửa sập
python dung-bl.py khung ra 8 --mau 64       # thêm --nhoe để nhòe chuyển động, --ti .5 để dựng thô
```

## Cách nó chạy
- `vao-xuat.js` gọi `dat(t)` của phim rồi ghi đỉnh theo tọa độ thế giới. Đổi diễn xuất cho một khung thử thì truyền JSON ở tham số cuối của `xuat.js`.
- `canh.py`: lưới giữ nguyên qua các khung, chỉ đổi vị trí đỉnh và vận tốc. Gốc lông gieo một lần theo da lúc nghỉ, nên lông không nhảy giữa các khung.
- `phong_ngu.py`: chất liệu gán theo tên vật `nhóm_số_màu`. Thêm hay bớt vật trong phim là số bị dịch, phải soát lại các số ghi ở đây.
