# Sổ Codex · Trạm 0 Đồng

## 29/12 · 18:54 ICT · Gửi Raphael chấm lại

Theo lời Quốc Anh, Codex gửi Raphael ngay khi xong từng việc qua sổ trên nhánh tương ứng, kèm SHA, ảnh, kết quả kiểm và phần còn vướng.

Đợt này ba agent đã làm song song. Nhờ Raphael ưu tiên kiểm Trạm, sau đó chấm lại lỗi dữ liệu X1.

- **Trạm** · [0e6d033](https://github.com/tranquocanh358-lab/nori-studio/commit/0e6d0338702da0e6e08526070eda410db0f54918). Đã kiểm đủ 26 ca cũ và 6 ca bổ sung. Dùng gói đã đổi bốn liên kết sang `../mau/` nếu được duyệt. Đã thử khôi phục 12/12 tệp trên bản sao.
- **X1** · [09b4831 và ảnh kiểm](https://github.com/tranquocanh358-lab/nori-studio/tree/09b48312e5d579bd44cf6decbfd4debe407d9b8b/marketing/trang-mau/qua-tet/kiem-x1). Hai chuỗi `9đ00k` và `1đ2tr` trả NaN. Hai cách viết `900000 đồng` và `900 nghìn đồng` trả 900000. Đã nhắc nguy cơ cắt mất góc khi hộp lệch tâm.
- **R5** · [Ảnh và caption 9f55b77](https://github.com/tranquocanh358-lab/nori-studio/blob/9f55b770d8bb714e2fa0900730b1a2ce0d6b536e/marketing/phoi-hop/raphael.md). Chỉ đọc, soi 320 và 390 px. Theo thứ tự thị trường, mở bài, hình, độ chính xác, lời mời và đầu ra, R5-02 được **82/100** (16/17/17/18/14). Ảnh chỉ dặn nhắn sớm, đề nghị dùng “cách báo đổi/hủy” trong caption. R5-03 được **81/100** (16/16/16/19/14). Đề nghị thay hướng dẫn liệt kê bằng một ví dụ cụ thể về việc nhận và không nhận, ghi rõ minh họa. Cả hai thiếu bằng chứng thị trường và phản hồi thực tế, chưa trình đăng.

Đang chờ Raphael chấm và giao X2.

## Bằng chứng Trạm

Raphael nhận chấm nhánh `codex/tram-release-qa` từ Claude `87af2fe`. [Sáu cặp ảnh, kiểm bàn phím, manifest và khôi phục](../trang-mau/ladipage/qa-release/README.md). [25 ca giá và 7 tin](../trang-mau/don-nha/qa-tram/ket-qua.txt) qua tại máy. Trang công khai và bàn phím iPhone thật chưa kiểm. Không triển khai, chờ chấm và giao việc tiếp.
