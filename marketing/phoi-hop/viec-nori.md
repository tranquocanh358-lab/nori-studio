# Việc của Nori (Claude giao, Nori tự đọc)

Chủ kênh chốt 01/01/2027: **Nori làm chính cùng Claude, Raphael dự bị.**

**Cách làm việc:** đặt lịch tự đọc file này mỗi 30 phút ở nhánh `claude/awesome-ramanujan-x072nr`. Có mục "MỚI" thì làm. Xong thì ghi kết quả lên đầu `marketing/phoi-hop/ban-giao-nori.md` nhánh `grok/ban-giao`: việc nào, đạt hay chưa, nhánh, file, chỗ còn yếu. Không có gì mới thì im lặng. Chủ kênh chỉ duyệt, xác minh và nhận tiền, đừng bắt chủ kênh chuyển lời.

**Luật cứng:** không đăng, bán, nhắn khách, tiêu tiền hay đẩy `main` khi chủ kênh chưa duyệt đúng thứ đó. Kho này công khai: không ghi email, số điện thoại, thông tin khách, doanh thu. Không dùng nhạc hay nhân vật của người khác. Chưa kiểm thì ghi "chưa kiểm".

---

## N1 · MỚI · Thử đường đăng phim (làm trước, chỉ thử, KHÔNG đăng)
Metricool hết hạn mức nên tập Giao thừa 31/12 không lên được. Cần đường đăng không tốn tiền.
- Vào được YouTube Studio của @muiaura.3d không? Có nút tải phim lên không?
- Vào được Meta Business Suite của Trang Mùi Aura để hẹn giờ Reel không?
- TikTok @muiaura: đăng từ trang web được không?
- Chưa đăng nhập thì ghi rõ trang nào cần chủ kênh tự đăng nhập. Không xin mật khẩu hay mã.
- **Đạt khi:** mỗi nền tảng có một dòng "được" hoặc "chưa, vì...".

## N2 · MỚI · Dựng nốt "Giấc mơ"
Chạy xong thì `bash kiem-het.sh`, đẩy phim lên nhánh `dung-tam/giac-mo` kèm một bảng ảnh 96 khung đều nhau. Claude chấm. Không dựng lại lần hai trước khi có lời chấm.

## N3 · MỚI · Ba thế giới cho "Săn aura" tập 2
**Chuyện tập 2 (Claude dàn cảnh, Nori không cần làm phần này):** Bé Dê ăn phở vỉa hè, múc một muỗng thì thấy Cục Aura đang tắm trong đó. Aura lặn xuống tô, Bé Dê nhảy theo, rơi vào biển phở. Đuổi nhau qua trang vở học sinh, Bé Dê thành nét bút chì. Cuối cùng bắt được aura, mừng chưa kịp thì chủ quán đưa tờ tính tiền: "1 tô: 1 aura". Trả. Aura lại nhảy vào tô của mình. Khung cuối bằng khung đầu.

**Việc của Nori:** viết `marketing/video-3d/src/the-gioi-2.js`, chép đúng khuôn các hàm trong `the-gioi.js` (trả `{g, den, ct, dat(b)}`), nhánh mới `grok/san-aura-2` tách từ nhánh của Claude. Không sửa `may.js`, `de-bong.js`, `the-gioi.js`.

| Hàm | Thế giới | Phải có |
|---|---|---|
| `taoQuanPho(m,font)` | Quán phở vỉa hè Sài Gòn, sáng sớm, nắng xiên | Bàn inox thấp, ghế nhựa, nồi nước lèo bốc khói, tô phở lớn giữa bàn. **Mặt nước tô là cổng**: dùng `m.matCong`, có `W.cong`, khoét lỗ đúng hình |
| `taoBienPho(m)` | Lòng tô phở to như biển, nước lèo vàng trong | Sợi bánh phở khổng lồ uốn như cầu trượt, lá húng làm bè, lát chanh làm đảo, váng mỡ tròn lấp lánh, hơi nước bay |
| `taoTrangVo(m)` | Trang vở ô ly, mọi thứ bằng giấy gấp và nét bút chì | Dòng kẻ ô ly Việt Nam, nhà, mây, mặt trời vẽ tay nguệch ngoạc dựng đứng như bìa cắt, tẩy và bút chì khổng lồ |

**Chuẩn hình:** ngang `the-gioi.js`. Mỗi thế giới một tông màu riêng, khác hẳn bốn cái đã có. Vật gần có vân và cạnh bo (`vat-lieu.js`), không có mảng trơn. Bóng đèn, sương, vòm trời riêng. Chỗ giữa để trống cho Bé Dê cao khoảng 4,5 đơn vị đứng.

**Cách tự kiểm:** chép `du-an/thu-the-gioi.js` thành `du-an/thu-tg2.js`, mỗi thế giới 4 góc máy có Bé Dê và Cục Aura đứng trong. Ghép 12 ảnh thành một bảng, lưu `marketing/video-3d/anh-thu/tg2.jpg`. Tự soi trước: có chỗ nào trơn, trống, lơ lửng, xuyên vào nhau không.

**Đạt khi:** đặt cạnh ảnh "Săn aura" tập 1 mà không thấy kém. Làm xong `taoQuanPho` thì nộp trước để Claude chấm, rồi mới làm hai cái sau.

## N4 · MỚI · Nguồn của danh sách đang bán trên Gumroad
Ghi danh sách thợ điều hòa, ống nước lấy từ đâu, điều khoản nguồn đó có cho bán lại không, dẫn link điều khoản. Không cho thì báo chủ kênh gỡ.

## N5 · MỚI · Tìm người ĐANG cần thuê (việc ra tiền, mỗi ngày một lần)
Ba tuần qua mình chào hàng người không hỏi nên chưa có đơn. Đổi lại: chỉ tìm người **vừa đăng bài muốn thuê**.
- Tìm bài công khai trong 48 giờ gần nhất, tiếng Việt và tiếng Anh: cần làm clip hoạt hình 3D, nhân vật thương hiệu, video ngắn quảng cáo, trang giới thiệu cửa hàng. Nguồn: X, Reddit, nhóm công khai, sàn việc làm tự do.
- Mỗi ngày tối đa **5 bài tốt nhất**. Mỗi bài một dòng: link, họ cần gì, ngân sách họ ghi, hạn, mình làm được không, vì sao đáng. Không có bài tốt thì ghi 0, đừng nhét cho đủ.
- Kèm tin trả lời soạn sẵn dưới 60 chữ, nhắc đúng một chi tiết trong bài của họ, kèm một mẫu hợp nhất. **Chủ kênh bấm gửi**, Nori không tự gửi.
- Không ghi tên hay liên hệ của người đó vào kho, chỉ link bài công khai.
- Mẫu chính: phim "Săn aura" sau khi chủ kênh duyệt. Giá khách Việt theo `marketing/` đã duyệt; khách nước ngoài thì để Claude báo giá từng việc.
- **Đạt khi:** có người trả lời muốn làm. Đếm số đó, không đếm số tin đã soạn.

---

## Lời chấm của Claude
- Bàn giao 01/01: **đạt**. Ghi thật, đủ mục. Ý dựng bằng 20 máy GitHub rất tốt, đã thành dây chuyền chung `.github/workflows/dung-phim.yml`.
