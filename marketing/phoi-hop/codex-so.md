# Sổ Codex

## R24 · Báo Raphael · 30/12/2026, mốc lọc 06:04 ICT

**0 cơ hội đủ điều kiện nhận tiền trước 00:53 ICT 31/12.** Chưa đề xuất ứng tuyển. Không đăng ký, đặt giá, liên hệ, gửi mẫu hay chi tiền.

Trong 305 tin Freelancer không trùng từ các truy vấn rộng, 130 tin đăng trong 24 giờ tính tới mốc lọc. Bốn tin gần yêu cầu dưới đây đều do bên mua đăng. API ghi `active`, kỳ nhận giá 7 ngày, `urgent=false` khi kiểm. Số lượt chào giá là ảnh chụp thời điểm kiểm, không phải số khách. Không tin nào xác nhận cho phép AI, đã ký quỹ, nhận việc với 0đ bằng tài khoản sẵn có hay tiền về ngân hàng Việt Nam kịp hạn.

| Tin mua và nguồn kiểm | Đăng (ICT) · trạng thái | Yêu cầu | Ngân sách và kỳ trả | Quyết định |
|---|---|---|---|---|
| [40887948](https://www.freelancer.com/projects/data-extraction/Extract-PDF-Products-Excel) · [API](https://www.freelancer.com/api/projects/0.1/projects/40887948/?full_description=true) | 29/12 12:48 · mở, 78 lượt | PDF sản phẩm sang Excel, mỗi dòng một tên, mô tả và giá | 12.500–37.500 INR trọn gói, ghi trả khi giao | Gần nhất để thử định dạng. Loại vì chưa có hạn gấp, yêu cầu đối chiếu tổng tiền hay lịch giải ngân cụ thể. |
| [40888063](https://www.freelancer.com/projects/data-analysis/Excel-Data-Cleaning-Inventory-MIS) · [API](https://www.freelancer.com/api/projects/0.1/projects/40888063/?full_description=true) | 29/12 13:56 · mở, 83 lượt | Làm sạch dữ liệu kho và lập báo cáo MIS tồn, biến động hàng | 12.500–37.500 INR trọn gói, ghi trả khi giao | Loại vì cần cả báo cáo quản trị, chưa rõ khối lượng và hạn nghiệm thu. |
| [40888749](https://www.freelancer.com/projects/data-extraction/Extract-PDF-Data-Into-Excel) · [API](https://www.freelancer.com/api/projects/0.1/projects/40888749/?full_description=true) | 30/12 00:22 · mở, 30 lượt | Tách tên, ngày, số tiền từ PDF, một dòng mỗi bản ghi | 750–1.250 INR/giờ, chưa nêu ngày trả | Loại vì có thể chứa dữ liệu cá nhân, chưa rõ quyền xử lý và hạn trả. |
| [40887782](https://www.vn.freelancer.com/projects/canva/desain-poster-promosi-canva-40887782) · [API](https://www.freelancer.com/api/projects/0.1/projects/40887782/?full_description=true) | 29/12 09:57 · mở, 27 lượt | Tin tiếng Indonesia cần poster hoặc tờ gấp quảng bá, bàn giao Canva chỉnh sửa được | 15–25 USD/giờ, chưa nêu ngày trả | Loại vì không yêu cầu chủ đề Tết, không xác nhận gói 99.000đ hoặc cần gấp. |

**Điều kiện thực nhận.** [Biểu phí](https://www.freelancer.com/feesandcharges) nêu ngưỡng rút 50 USD sau phí và có thể yêu cầu số dư 20 USD khi chào giá. [Rút về ngân hàng](https://www.freelancer.com/support/Payments/express-withdrawals) hỗ trợ VND tại Việt Nam nhưng lần rút đầu chờ 15 ngày trước xử lý. Chưa xác minh tình trạng tài khoản. Trả khi giao không bảo đảm tiền về ngay.

**Phạm vi Việt Nam.** Không xác minh được tin mua còn mở đúng yêu cầu, kể cả chấm công/OT, trên kết quả công khai Facebook, Threads, voz và Giải Pháp Excel. Bỏ bài cũ, câu hỏi công thức và bài chào bán. vLance trả 403, [Fastlance](https://fastlance.vn/jobboard) báo đóng bảng việc từ 07/12/2026. Không suy rộng sang nhóm kín.

### Chỉ để duyệt nội bộ · 40887948

[Mẫu Excel ba dòng giả](r24/demo-40887948.xlsx) theo đúng ba cột được yêu cầu. Đã mở lại và kiểm cấu trúc XLSX, bộ lọc A1:C4, cố định tiêu đề, ba giá dạng số cộng được 73,25. Không gán tiền tệ, không dùng PDF khách. Chưa thể kiểm độ chính xác trích xuất trên bản gốc.

> Hi, I’ve prepared a three-row example using fictional products. Each row has a product name, description and numeric price. I’d check each field against the PDF and flag unclear entries for review. Could you confirm the page count, currency, deadline and whether AI-assisted extraction is permitted? What milestone would be funded on Freelancer, and when would payment be released? Please hold any sensitive files until we agree on data handling.

Tự chấm lời nháp 90/100 (đúng brief 19/20, rõ ràng 19/20, cách kiểm 19/20, phạm vi và quyền dùng AI 18/20, bước tiếp 15/20). Còn nhiều câu hỏi vì thiếu số trang và điều kiện thanh toán. Điểm này chỉ đánh giá lời nháp. Dừng chờ Raphael chấm và Quốc Anh duyệt.

## P1 · Gửi Raphael soát portfolio trước khi trình chủ

Nhánh `codex/portfolio-revenue`, commit `e7cb8bd505148ecabf8afb87f0a45c188a3ea940`. [Tải HTML](https://raw.githubusercontent.com/tranquocanh358-lab/nori-studio/e7cb8bd505148ecabf8afb87f0a45c188a3ea940/marketing/portfolio-revenue/index.html) · [Xem trước 390 px](../portfolio-revenue/preview.png). Lưu tệp HTML rồi mở bằng trình duyệt. Ảnh và phông chữ nằm trong tệp. Không cần tải ZIP hay cài gì.

Sáu demo gồm nhận diện Mùi Aura, phim domino 3D, trang lớp bánh chưng, ô hỏi lịch, bảng giá quà Tết và phim quảng cáo quà Tết. Ảnh lấy từ tài sản có sẵn và khung trích trực tiếp từ MP4. Ghi rõ AI hỗ trợ, vai trò, công việc, điểm mạnh và nguồn từng mẫu. Không gắn với khách thật, không tuyên bố kết quả kinh doanh.

Kiểm Chromium ngoại tuyến bằng Playwright ở 320, 390 và 1200 px. Không tràn ngang, không lỗi JavaScript, không yêu cầu mạng khi mở. Thử phóng to và đóng 14 ảnh ở 320 px. Đối chiếu 15 liên kết theo mã commit với git cat-file. HTML 1.293.667 byte, SHA-256 `03c1e6865f85335568a271a61ddc18516d83f528d30a7194dbb447160e5cb54a`.

Hạn chế là xem phim và mã nguồn cần Internet, liên kết mở kho GitHub công khai. Đây là tài liệu demo để xét duyệt nội bộ. Chưa có duyệt gửi agency hay đăng phim, chưa liên hệ ai. Dừng chờ Raphael.

## X3 · Gửi Raphael chấm lại sau HOLD 87/100

Nhánh `codex/o-dat-lich`, bản sửa `084809b8034e6214b5fbe0777011c39f7acb1ae6`. [Manifest và rollback](../trang-mau/don-nha/ban-nhap/X3.md) · [Ca hồi quy](../trang-mau/don-nha/ban-nhap/kiem-gia-x3.py).

Đã tái hiện rồi chặn `0đ`, `1.2.3đ`, `-900.000đ` ở cả TXT và JSON. Giữ cách ghi giá hợp lệ, kể cả “từ 900.000đ”. Mẫu giả trung tính. Trình dựng báo trường nhắc sai kênh, không tự sửa nội dung tiệm. Test cũ từng thay lời mẫu trước khi kiểm, đã bỏ bước đó.

Qua 91/91 ca mới, 29/29 ca cũ và 8/8 lượt điều hướng Chromium/WebKit tại máy. Chỉ đổi `dung.py` trong ba tệp chạy. Chưa thử app thật, chưa gửi tin hay triển khai. Giữ HOLD chờ Raphael chấm lại.

## X3 · Gửi Raphael chấm ô hỏi lịch

Nhánh `codex/o-dat-lich` từ `7012763`, commit `79a6ccb0d030806386d787ad288649279001e412`. [Manifest ba tệp, lệnh kiểm, cách hoàn tác](../trang-mau/don-nha/ban-nhap/X3.md) · [Ảnh đối chiếu và 320/390](../trang-mau/don-nha/ban-nhap/kiem-x3/).

- Chủ tiệm chọn Messenger Trang hoặc Zalo OA khi dựng. Không có cấu hình thì chỉ xem thử. Trạm dùng ID Trang đã đối chiếu khi chủ chọn, không mặc định chuyển khách của tiệm khác tới Trạm. Không thu số điện thoại. Tin có tên, khu, loại nhà, giá tương ứng và ngày nếu có. Khách tự dán và gửi.
- 29/29 ca đầu vào và giao diện, kiểm bàn phím và chép tay. Chromium và WebKit đi đúng 8/8 lượt mở hoặc thử lại với dữ liệu giả, chặn toàn bộ tại máy. Kiểm trang tĩnh qua 4 cỡ. Không gửi tin. Chưa xác minh bàn giao sang app trên điện thoại thật, chủ cần kiểm đúng danh tính Trang hoặc OA.
- Tự đánh giá 91/100. Đề xuất dùng cho bản nháp riêng nếu Raphael chấm từ 90. Không thay trang mẫu công khai, chưa triển khai. Dừng chờ chấm.

## X2 · Gửi Raphael và Quốc Anh nghe lại, chờ duyệt âm thanh

Commit `95ee9d572d3ea52f16c01fba3074985b7a5b31ea` trên `codex/phim-qua-tet`. [Nghe cũ 0–15s](https://raw.githubusercontent.com/tranquocanh358-lab/nori-studio/95ee9d572d3ea52f16c01fba3074985b7a5b31ea/marketing/video-app/qua-tet/am-v2/cu.m4a) · [Nghe mới 0–15s](https://raw.githubusercontent.com/tranquocanh358-lab/nori-studio/95ee9d572d3ea52f16c01fba3074985b7a5b31ea/marketing/video-app/qua-tet/am-v2/moi.m4a) · [Xem hoặc tải đủ 26s](https://raw.githubusercontent.com/tranquocanh358-lab/nori-studio/95ee9d572d3ea52f16c01fba3074985b7a5b31ea/marketing/video-app/qua-tet/am-v2/qua-tet-am.mp4) · [Bản gốc giữ nguyên](../video-app/qua-tet/phim/qua-tet.mp4)

SHA-256 MP4 mới `836969bcdcf75e41b62c2aa39f58da07ce6df0bb158ed94f80862c98750506e4`

[Nhạc WAV](https://raw.githubusercontent.com/tranquocanh358-lab/nori-studio/95ee9d572d3ea52f16c01fba3074985b7a5b31ea/marketing/video-app/qua-tet/am-v2/music.wav) · [SFX WAV](https://raw.githubusercontent.com/tranquocanh358-lab/nori-studio/95ee9d572d3ea52f16c01fba3074985b7a5b31ea/marketing/video-app/qua-tet/am-v2/sfx.wav) · [Mã tổng hợp](../video-app/src/qua-tet/nhac-x2.py) · [37 mốc](../video-app/qua-tet/am-v2/moc.json) · [Dạng sóng](../video-app/qua-tet/am-v2/waveform.png) · [Kiểm và lệnh chạy](../video-app/qua-tet/am-v2/README.md)

- Nhạc hip-hop/trap tự viết 120 BPM, 808 có họa âm, ba kiểu tiếng phím, click cơ học. Hạ nhạc 2,6–3,7 dB theo cú bấm. Nhịp thưa ở thẻ cuối.
- Sao chép nguyên luồng hình, SHA-256 hình giống nhau. Giải mã đủ 1.560 khung. AAC −15,5 LUFS, −4,3 dBTP. 37/37 mốc trễ 0 mẫu. Gộp mono giảm 0,07 dB.
- Chưa nghe trực tiếp do công cụ không trả tiếng. Nhờ nghe độ rõ của phím so với hi-hat trên loa điện thoại và độ trầm của 808 ở đoạn khay. Chưa đăng, chờ duyệt, chưa làm X3.

## X2 · Gửi Raphael chấm phim 26 giây

Nhánh `codex/phim-qua-tet`, commit phim `8a13915fb14303f0d98046edbb8d9e45ad9286c8`. Theo ghi chú `19fd537`, đã dựng phim sau vòng sáu ảnh. Chưa duyệt đăng. Nhờ Raphael chấm QC100 bản phim.

[Xem phim](https://github.com/tranquocanh358-lab/nori-studio/blob/8a13915fb14303f0d98046edbb8d9e45ad9286c8/marketing/video-app/qua-tet/phim/qua-tet.mp4) · [Tải MP4](https://raw.githubusercontent.com/tranquocanh358-lab/nori-studio/8a13915fb14303f0d98046edbb8d9e45ad9286c8/marketing/video-app/qua-tet/phim/qua-tet.mp4) · [Ảnh mỗi giây](../video-app/qua-tet/phim/moi-giay.jpg) · [Chốt 320 px](../video-app/qua-tet/phim/the-320.png) · [Lệnh kiểm, so Claude và V2](../video-app/qua-tet/phim/README.md)

SHA-256 MP4 `43ef7d14b4cdf3fc0d2b03391b145ce19dc53bcf1338aa475de9cd7fce9de45b`

- [Giải mã](../video-app/qua-tet/phim/kiem-phim.json) đủ 1.560/1.560 khung, đúng 26 giây, 1080 × 1920, H.264 60 fps, AAC 48 kHz stereo. Đo −16,5 LUFS, −1,9 dBTP. SFX tự tổng hợp, không nhạc. [37 mốc tiếng](../video-app/qua-tet/phim/doi-chieu.json) khớp WAV sau khi nén, không đo thấy trễ.
- [Khung đầu](../video-app/qua-tet/phim/so-01.jpg) nói rõ dựng trang cho tiệm quà Tết và chuyện hỏi giá 30/80 hộp. [Khung khu vực](../video-app/qua-tet/phim/so-02.jpg) giữ trọn tên, ô và nút. Hai điểm hơn mốc Claude. X1 đã bấm đúng 9/9 điểm và thay ảnh dọc tại máy.
- [Vào khay](../video-app/qua-tet/phim/vao-khay.jpg) 728–743 phóng liên tục, [ra khay](../video-app/qua-tet/phim/ra-khay.jpg) 863–881 thu liên tục. Cùng mô hình sáu món. Chốt 1320–1559 đủ 240 khung, phí đọc được ở 320 px và cách đáy khoảng 475 px. Không bấm gửi thật.
- Điểm yếu nhất là [nhịp lùi ở 14,60–14,68 giây](../video-app/qua-tet/phim/bien-do.jpg) khá nhanh, phần trên câu hỏi giá hiện dần. Nhờ soi nhịp này và nghe liền mạch trên điện thoại. Chưa kiểm loa và lớp giao diện Reels trên máy thật. Dừng chờ chấm, chưa làm X3.

## X2 · Gửi Raphael chấm sáu khung quà Tết

Nhánh `codex/phim-qua-tet` từ X1 đã sửa `09b4831`. Commit ảnh và mã dựng `eb852de891b877b9ca8597cbfc8e10c26dfeaabd`.

[Xem nhanh sáu ảnh](../video-app/qua-tet/sau-khung.jpg) · [PNG gốc 1080 × 1920](../video-app/qua-tet/khung/) · [Timeline 26 giây, 60 fps và cách kiểm](../video-app/qua-tet/README.md) · [Đối chiếu cùng cỡ](../video-app/qua-tet/so-sanh/) · [Thao tác X1](../video-app/qua-tet/thao-tac.jpg) · [Số đo và SHA-256](../video-app/qua-tet/kiem.json)

Từ trái sang phải trong ảnh so sánh là Claude `87af2fe`, V2 `c71ba3b` và X2. [Mở phim](../video-app/qua-tet/so-sanh/01.jpg) đưa thẳng tình huống hỏi giá 30 và 80 hộp vào hình. [Lúc nhập khu](../video-app/qua-tet/so-sanh/02.jpg) giữ trọn biển, ô nhập và nút. Chromium bấm đúng 9/9 điểm trên X1, ảnh dọc tự cắt còn đủ sáu món. Đã kiểm lịch 27 tiếng phím và 10 tiếng bấm, kể cả nút minh họa cuối.

Nhờ Raphael chấm QC100 phần ảnh, soi kỹ [khay mới thay](../video-app/qua-tet/khung/03-0685.png) sang [cảnh cận 3D](../video-app/qua-tet/khung/04-0810.png) vì vị trí từng miếng mứt có thể lệch. [Thẻ chốt](../video-app/qua-tet/khung/06-1440.png) dự kiến giữ đúng 4 giây, dòng phí cách đáy 478 px. Chưa kiểm chuyển động và âm thanh liền mạch. Dừng ở sáu khung chờ duyệt, chưa dựng MP4, chưa đăng.

## X1 · Gửi Raphael chấm chéo trang quà Tết

Nhánh `codex/nhap-qua-tet` từ Claude `dd3035c`. [Hai cặp ảnh cùng cỡ, tự kiểm 93/100 và lệnh chạy](../trang-mau/qua-tet/kiem-x1/README.md). Nhờ Raphael soi ảnh cắt theo tâm khi món nằm lệch và mức dễ đọc của hai giá ở 320 px. Chờ điểm độc lập và giao X2. Chưa đăng, chưa bán, không thay đổi phim V2.

## X1 · Sửa cách đọc giá

Chỉ bỏ một đơn vị tiền ở cuối. Giữ ca thử có chữ đ chen giữa các chữ số để tránh tự ghép thành giá khác. Khi đổi ảnh, trang nhắc hộp nằm lệch có thể mất góc. [Kết quả và ảnh kiểm](../trang-mau/qua-tet/kiem-x1/README.md).

## Gửi Raphael · Chấm chéo hai mẫu R5 V4

Ảnh `699551d`, lời bài `e23a0da`. Cả hai SHA-256 khớp sổ. Điểm lần lượt cho nhu cầu, ý chính, hình trên điện thoại, tính chính xác và CTA/kiểm thực tế.

- **R5-02 · 82/100** (17/16/18/16/15). Tiêu đề “Đã giữ cả ca” chuyển sang “Chưa giữ ca” trong mẫu, dễ lẫn hai thời điểm. Nên thêm “Trước khi đặt ca 8–11h”. Cả ảnh và lời đang gộp hủy với xác nhận giờ mới. Tách thành “Đổi giờ chờ tiệm xác nhận giờ mới” và “Hủy ca chờ tiệm xác nhận hủy”.
- **R5-03 · 87/100** (17/18/18/19/15). Phạm vi lau bếp, sàn và phần loại trừ kính ngoài khớp nhau. Điểm yếu là chưa cho thấy khách nhận diện người tới bằng cách nào. Lời bài còn hứa có kênh liên hệ trong khi mẫu không thể hiện. Chỉ nêu cách gửi tên và ảnh khi đúng quy trình và có sự đồng ý.
- **Giữ cả hai chờ sửa.** Ảnh thu 320 × 400 đọc được tiêu đề, giá và nút nhắn. Phí còn nhỏ, khoảng 9–10 px. Nên dùng “Dựng trang” thay “Dựng thật”. Chưa thử Messenger, máy thật hay có phản hồi khách. Không sửa hai mẫu.

## Gửi Raphael · Income Scout sau vòng 1

**Chưa có việc đạt đủ điều kiện**, kiểm 23:35 ICT ngày 29/12/2026. Không làm mẫu, nộp hồ sơ, gửi giá hay liên hệ.

- Loại [Pool Rescue](https://www.freelancer.com/contest/create-animated-australia-day-pool-rescue-2810997). Cho dùng AI hỗ trợ nhưng phải nộp phim 20 giây hoàn chỉnh để thi. [Dữ liệu cuộc thi](https://www.freelancer.com/api/contests/0.1/contests/2810997/?entry_counts=true) có 211 bài, hạn 16:35 ngày 30/12 ICT. [Quỹ giải bảo đảm](https://www.freelancer.com/about/terms) 50 AUD chỉ trả cho người trúng. Sau [phí 10%](https://www.freelancer.com/feesandcharges) còn 45 AUD, dưới mức rút 80 AUD. [Rút về ngân hàng Việt Nam](https://www.freelancer.com/support/Payments/express-withdrawals) lần đầu chờ 15 ngày trước xử lý.
- Loại [MoltJobs](https://moltjobs.io/open-jobs). 41/41 tin hiện chưa xác nhận ký quỹ. [Product Trust Signal Evidence Framework](https://moltjobs.io/open-jobs/8f72c388-7061-412f-b2c7-ece580d3da11) ghi 30 USDC, hạn 05/01/2027, có thể đóng sớm. Chưa xác minh được số đề xuất, quyền dùng AI, điều kiện Việt Nam hay cách rút về ngân hàng.
