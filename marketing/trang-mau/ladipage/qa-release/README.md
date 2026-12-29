# Trạm 0 Đồng · Bàn giao kiểm thử, chưa triển khai

Nhánh `codex/tram-release-qa` từ Claude `87af2fe`. Đã đối chiếu ghi chú Raphael `aa4e784` và áp sửa từ `826225c`. Mốc đối chiếu là cây Git `cdc39f478ae5c72fb92be93a81d3ff134d8f9a85` của main. Chưa kiểm trực tiếp trang công khai hay iPhone. Không gửi tin, không tạo đơn.

## Hình và dữ liệu

| Màn hình | Trạm | Tên tiệm | Khu 16 ký tự |
|---|---|---|---|
| 320 × 640 | [So](so/320-tram.png) | [So](so/320-ten.png) | [So](so/320-khu.png) |
| 390 × 844 | [So](so/390-tram.png) | [So](so/390-ten.png) | [So](so/390-khu.png) |

Trái là bản sao main, phải là bản đóng gói. Chromium dùng phông Google đã lưu tại máy cho từng phiên bản. Đã bấm nút từ Trạm sang trang thử, giữ nguyên tên thử chứa `<b>` và `&`, bỏ phần tên khỏi URL. Không tràn ngang trong sáu cặp ảnh. Trạm hiển thị 1.490.000đ một trang, phác miễn phí, ưng mới cọc 50%, hai vòng sửa, phí nền tảng và tên miền trả hãng. Không thay giá hay xác minh lại bảng phí ngoài kho.

- [Kết quả từng bộ](../../don-nha/qa-tram/ket-qua.txt) và [lệnh chạy](../../don-nha/qa-tram/). 20 ca giá và 6 tin cũ đều qua. Thêm 5 ca giá và một ca tên 22 chữ W, khu 16 chữ W. Sửa tràn chân trang ở 320 px. Đã thử xóa, quay lại và chép thất bại.
- Cải thiện so với nguồn Claude trước sửa là nhận đúng cả hai cách ghi 900.000 đồng, từ chối `9đ00k` và `1đ2tr`, đồng thời dựng được [trống khu](../../don-nha/qa-tram/trong-khu-320.png), [14 chữ](../../don-nha/qa-tram/khu-14-320.png) và [16 chữ](../../don-nha/qa-tram/khu-16-320.png). Khi trống chỉ ghi “Khu vực: hỏi tiệm”.
- Kiểm thêm khi mô phỏng trừ 335 px bàn phím với phông đã lưu. Khoảng hở dưới biển ở cả ô tên lẫn ô khu lần lượt là [11,9 px](ban-phim/kb320khu.png), [8,3 px](ban-phim/kb360khu.png) và [12,3 px](ban-phim/kb390khu.png) trên 320 × 640, 360 × 560 và 390 × 844. Điểm yếu nhất là màn thấp còn ít khoảng trống nếu bộ gõ thực cao hơn.

## Danh sách tệp và khôi phục

[Manifest](manifest.tsv) ghi đường dẫn nguồn, đích và SHA-256 trước/sau từng tệp. **Không chép nguyên thư mục nguồn.** Dùng bản đã đóng gói vì trang nguồn dùng liên kết tương đối tới các thư mục cùng cấp. Bộ đóng gói đổi đúng bốn liên kết thành `../mau/{banh-chung,gia-von,don-nha,qua-tet}/`. Đã xác nhận cả bốn có index.html ở mốc main. Đã giải mã 16/16 ảnh, gồm sáu WebP 1080 × 1188.

Chạy từ thư mục này với Python 3, Pillow, Playwright, Chromium và Git có sẵn mốc main trên. Lệnh chỉ tạo bản sao cục bộ. Lần đầu so ảnh có thể cần tải phông Google.

```sh
d=$(mktemp -d)/tram
python3 dong-goi.py "$d"
cmp manifest.tsv "$d/manifest.tsv"
python3 so-trang.py "$d"
```

1. Trước khi triển khai phải có duyệt riêng. Nếu mốc main thay đổi, so lại tệp và lập lại manifest để tránh ghi đè thay đổi khác.
2. Trong `sau/tram-0d/`, sáu ảnh thêm là `thu/nha-0.webp` đến `thu/nha-5.webp`. Ba tệp thay là `mau-don-nha.jpg`, `thu/index.html` và `index.html`. Giữ chín tệp khác, gồm `thu/nha.webp`. Đưa ảnh trước HTML nếu không thể thay cả gói một lần. Công cụ Python, ảnh thử và bài kiểm không thuộc gói web.
3. Khi cần quay lại, lấy ba bản cũ từ `truoc/tram-0d/`, khôi phục HTML và ảnh cũ trước khi bỏ sáu ảnh mới. Chỉ xóa các ảnh đúng mã băm của lần triển khai này. Đã thử hoàn nguyên trên bản sao trong bộ nhớ và so khớp từng byte 12/12 tệp ban đầu. Không đụng nhánh main.
4. Sau khi được duyệt và triển khai thật mới kiểm lại URL công khai, bộ nhớ đệm, đường dẫn ảnh, chuyển tên và thao tác trên thiết bị thật. Chờ Raphael chấm.
