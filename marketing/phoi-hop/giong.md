# Giọng của hội "Hẻm Mùi"

Bản thử 28/12. **Chủ kênh nghe rồi, dặn: tự nhiên và gần gũi hơn.** Đang cho chọn lại giọng, bảng dưới là bản cũ, chỉ để tham khảo. Máy đọc: VieNeu v3 Turbo, giấy phép Apache 2.0 cho cả mô hình và file giọng đi kèm (đã đọc LICENSE và NOTICE trên kho gốc). Giữ dòng ghi công trong NOTICE khi chia sẻ lại mã. Không nhái giọng người thật. Không dùng "Adam" và "Adam bựa": tên trùng giọng của hãng khác, chưa rõ nguồn gốc.

| Nhân vật | Giọng gốc | Miền | Nâng/hạ (nửa cung) | Tốc độ |
|---|---|---|---|---|
| Bé Dê | Đức Trí | Nam | +1,5 | 0,98 |
| Vịt Lạch | Mỹ Duyên | Nam | +4,5 | 1,08 |
| Trâu Đô | Minh Triết | Nam | −2,6 | 0,95 |
| Gà Cồ | Quang Sơn | Trung | +1,5 | 1,08 |
| Bà Rùa | Kim Thanh | Nam | −1,5 | 0,86 |
| Cú Mực | để thử, định giọng Bắc | Bắc | | |

Bài học: hạ quá 3 nửa cung là rối chữ (Trâu ở −4 nghe không ra lời).

Cài: `pip install vieneu`, đặt `HF_HUB_DISABLE_XET=1`. Mã mẫu: `marketing/video-3d/src/long-tieng/` (`thoai.py` đọc, `ghep.py` chỉnh giọng và ghép, `nghe.py` chép ngược ra chữ để kiểm lời; cần `faster-whisper` và `av<16`). Chín câu ngắn mất chừng một phút trên máy 4 nhân.
