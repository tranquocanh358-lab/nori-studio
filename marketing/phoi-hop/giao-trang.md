# Giao trang cho khách: từ tin nhắn tới bàn giao

Đọc nguồn ngày 28/12/2026. Gói bán, phiếu hỏi, tin nhắn mẫu: [goi-dung-trang.md](goi-dung-trang.md).

## Chốt trước
1. **Trang nằm trong tài khoản khách đứng tên.** Nori không giữ trang, không giữ dữ liệu khách của khách, không cầm mật khẩu.
2. **Đường chính: giao gói nguồn HTML do Nori viết, khách nhập bằng HTML To LadiPage.** Khách có gói Grow hoặc Max thì mời Nori làm thành viên, Claude dựng thẳng trong đó.
3. **Trang bán hàng thật cần gói trả phí.** Gói 0đ không bật được SSL cho tên miền riêng, còn tên miền miễn phí thì hãng cấm dùng để bán hàng.
4. **Chưa nhận cọc của khách đầu tiên khi chưa thử xong T1 và T2** ở cuối bài. Đường chính đúng theo tài liệu, nhưng chưa ai ở đây làm thử trọn vẹn.

Độ chắc của nguồn:
- **[Đọc]**: Claude mở thẳng trang trên ladipage.vn, hoặc xem bằng công cụ đọc của LadiPage.
- **[Trích]**: trang trợ giúp của hãng bị chặn ở máy này, chỉ đọc được đoạn trích qua tìm kiếm. Một số trang là bản cũ (helpv3).

## 1. Chuyển trang sang tài khoản khách
| Cách | Gói 0đ | Khách tự làm trên điện thoại | Nguồn |
|---|---|---|---|
| **Nhập HTML** (HTML To LadiPage): tải file `.html`, `.zip` hoặc dán link | Hãng ghi "trải nghiệm miễn phí", không nêu gói nào được dùng. **Chưa rõ, thử T1** | Dán link hay chọn file có vẻ làm được. **Chưa rõ, thử T1** | [Đọc] [HTML To LadiPage](https://ladipage.vn/html-to-ladipage) |
| **Mời Nori làm thành viên** | Không. Starter và Core chỉ có 1 thành viên. Grow 3, Max 5 | Chưa rõ màn hình mời trên điện thoại | [Đọc] [bảng giá](https://ladipage.vn/banggia), [MCP cho agency](https://ladipage.vn/p/ladipage-mcp-danh-cho-ai) |
| **File `.ladipage`** | **Nguồn nói ngược nhau.** Bảng giá: Starter không tải xuống landing page được [Đọc]. Nhưng bài 26/08/2025 của hãng ghi cả 4 gói, kể cả Starter, tải được từng trang từ **Website Builder** rồi tải lên thành landing page [Đọc]. Trang trợ giúp bản cũ: Starter không tải lên được [Trích] | Chưa rõ | [Bảng giá](https://ladipage.vn/banggia), [bài Website Builder](https://ladipage.vn/p/website-builder-cap-nhat-2-tinh-nang-moi-nhat-dinh-ban-nen-thu), [Trích] [Export file](https://helpv3.ladipage.vn/quan-ly-landingpage/export-file.ladipage) |
| **Sao chép hoặc chia sẻ mẫu sang tài khoản khác** | Không thấy tài liệu nào nói có | Không rõ | Đã tìm, không ra |
| **Bán hoặc sang tên cả tài khoản** | **Cấm** | | [Đọc] [điều khoản, phần 2](https://ladipage.vn/dieukhoandichvu) |
| **Khách đưa mật khẩu cho Nori** | **Không làm.** Hãng cấm chia sẻ tài khoản, luật nhà cũng cấm | | [Đọc] như trên |

Gói nguồn là HTML Nori tự viết, không phải file xuất từ LadiPage, nên không vướng giới hạn tải xuống của gói 0đ.

Đường dự phòng: dựng trang trong Website Builder, bấm "Export .ladipage", gửi file cho khách gói Core trở lên tải lên. Chính hãng gợi ý gửi file này cho khách hàng. Chưa rõ website do Claude dựng qua MCP có nút đó không, thử ở T1.

Đường có thể tiện hơn cho khách chỉ có điện thoại: trang hỏi đáp của hãng ghi có **dùng thử gói Max 14 ngày** [Đọc] ([câu 6](https://ladipage.vn/cauhoithuonggap)). Nếu còn thật, khách bật dùng thử, mời Nori, Claude dựng thẳng rồi khách chọn gói. Chưa rõ còn áp dụng không và hết 14 ngày trang ra sao.

## 2. Gói 0đ (Starter) giới hạn gì
| Mục | Đã xác nhận | Ảnh hưởng tới khách |
|---|---|---|
| Lượt xem | 1.000 mỗi tháng [Đọc], tính chung cả tài khoản [Trích] | Chạy quảng cáo là dễ hết |
| Số trang | 10 | Đủ |
| Tên miền riêng | 1 | Đủ cho một khách, không đủ để Nori giữ hộ nhiều khách |
| SSL (ổ khóa, `https`) cho tên miền riêng | **Không có** [Đọc bảng giá], [Trích] [Bật SSL](https://helpv3.ladipage.vn/ten-mien/bat-ssl) | Trình duyệt có thể báo "Không bảo mật". Đây là lý do lớn nhất phải lên gói |
| Nơi nhận form | 1 tài khoản tích hợp, chỉ Email. **Không** Google Sheet, Telegram, webhook | Mỗi đơn là một email |
| Khách hàng lưu được | 100 | Vượt 100 thì sao: chưa rõ |
| Kho file | 50 MB | Nén ảnh trước |
| Thành viên | 1 | Không mời được Nori |
| Chỉnh giao diện riêng cho điện thoại (Mobile Only) | Không có | Trang phải tự co giãn đúng ngay từ HTML |
| Hỗ trợ | Chỉ có AI | Khách kẹt sẽ hỏi Nori |

Nguồn chung: [Đọc] [bảng giá](https://ladipage.vn/banggia).

**Trang của hãng đang nói ngược nhau:**
- **AI Landing Page:** thẻ gói Starter ghi có, bảng so sánh ghi không. Thực tế Claude đã tạo và sửa trang qua MCP, credit vẫn 250. Bài của hãng lại nói tạo trang mới *có dùng* lượt hoặc credit ([hỏi đáp MCP](https://ladipage.vn/p/ladipage-mcp-faq)). Xem credit trước và sau mỗi trang.
- **Tên miền riêng:** [bài hướng dẫn 29/07/2026](https://ladipage.vn/p/huong-dan-tro-ten-mien-ve-ladipage) nói từ gói Core. Bảng giá và [trang MCP](https://ladipage.vn/ladipage-mcp) nói Starter có 1. Tin bảng giá, kiểm khi thêm tên miền thật.
- **SSL:** [một bài blog](https://ladipage.vn/p/huong-dan-chuyen-doi-html-code-thanh-landing-page-hoan-chinh-voi-html-to-ladipage) nói HTML To LadiPage "tự động tích hợp SSL miễn phí", không nêu gói. Bảng giá và trang trợ giúp nói Starter không có. **Coi như không có** tới khi thử được.

**Chưa rõ:**
- **Vượt 1.000 lượt thì trang bị gì.** Không tìm thấy tài liệu nào nói. Cách kiểm: T2. Trong lúc chờ, nói với khách là "chưa có câu trả lời chính thức", không nói "không sao".
- **Có chữ hay logo của hãng trên trang 0đ không.** Bảng giá không nhắc. Trang trợ giúp chỉ nói logo hiện khi đem file xuất từ LadiPage sang hosting khác [Trích]. Cách kiểm: T1, kéo xuống cuối trang.

**Link miễn phí không phải chỗ bán hàng.** Điều khoản ghi: "Không sử dụng tên miền miễn phí cho các marketing, quảng cáo và bán hàng" [Đọc]. Link xem thử chỉ sống 10 phút.

## 3. Trỏ tên miền riêng
Nguồn: [Đọc] [hướng dẫn của hãng](https://ladipage.vn/p/huong-dan-tro-ten-mien-ve-ladipage), [hỏi đáp](https://ladipage.vn/cauhoithuonggap).

LadiPage không bán tên miền. Khách mua ở nhà cung cấp và **đứng tên khách**.

| Nơi mua | Host `www` | Host `@` |
|---|---|---|
| Mắt Bão, PA Việt Nam, Nhân Hòa, Tenten | CNAME tới `dns.ladipage.com` | URL Redirect tới `http://www.tenmien.com` |
| GoDaddy, Namecheap, Hostinger | CNAME tới `dns.ladipage.com` | A tới `13.229.38.226` |
| Tên miền phụ, nơi nào cũng vậy | CNAME: host là tên phụ, tới `dns.ladipage.com` | Không cần |

- **Luôn dùng đúng bản ghi LadiPage hiện ra khi thêm tên miền.** Bảng trên chỉ để biết trước, IP có thể đổi.
- **Khách đã có website thì dùng tên miền phụ** như `uudai.tenmien.com`. Không đụng vào `www` và `@`, kẻo sập website đang chạy.
- **Thời gian:** thường vài phút tới 2 giờ, có nơi 24 tới 48 giờ. SSL thêm khoảng 15 tới 30 phút, có khi vài giờ.
- **Lỗi hay gặp:** "Tên miền đã tồn tại trên một tài khoản khác". Phải gỡ ở tài khoản cũ. Vì vậy **không gắn tên miền của khách vào tài khoản Nori**, kể cả để thử.

Khách làm: mua tên miền, thêm bản ghi, thêm tên miền trong LadiPage, bật SSL, chọn tên miền khi xuất bản. Claude viết sẵn từng giá trị để khách chép.

## 4. Ai cần gói nào
Giá đọc ngày 28/12/2026 tại [bảng giá](https://ladipage.vn/banggia), trả tối thiểu 12 tháng.

| Khách | Gói | Giá một năm |
|---|---|---|
| Muốn xem thử, chưa bán | Starter | 0đ |
| Một trang bán hàng có tên miền riêng và `https`, hoặc chạy quảng cáo, hoặc cần đơn về Google Sheet, Telegram | **Core**: 100.000 lượt, 10 tên miền | 3.360.000đ |
| Có đội 2 tới 3 người, muốn Nori vào làm trực tiếp, cần thử nhiều phiên bản hoặc lưu số khách điền dở | **Grow**: 500.000 lượt, 3 thành viên | 5.400.000đ |
| Trên 500.000 lượt mỗi tháng hoặc đội 4 tới 5 người | **Max**: không giới hạn lượt, 5 thành viên | 7.200.000đ |
| Cần trang giới thiệu cửa hàng, không chạy quảng cáo bán hàng | Website doanh nghiệp: có SSL, tên miền riêng, Google Sheet | 2.400.000đ |

- Hãng nói website chỉ hợp quảng cáo thương hiệu, "không dành cho các nhà bán hàng vít đơn". Có hoa hồng cho gói này không: chưa rõ.
- **Khuyến mãi:** đợt Giáng Sinh hết ngày 27/12/2026, dù bảng giá còn hiện. Mục "khách mới tặng 3 tháng" vẫn hiện, nhưng chỉ nói với khách "xem ở màn thanh toán", không hứa hộ hãng.
- **Phải báo khách trước khi họ mua:** hãng **không hoàn phí** sau khi nâng cấp ([chính sách thanh toán](https://ladipage.vn/chinhsachthanhtoan)).
- **Hết hạn là trang khóa:** gói mua từ 1/12/2026, quá hạn 1 ngày thì trang gắn tên miền không vào được, quá 3 tháng thì xóa dữ liệu ([điều khoản](https://ladipage.vn/dieukhoandichvu)).

## 5. Điều khoản có cấm không
**Làm trang thuê bằng gói 0đ:** không thấy câu nào cấm trong [điều khoản](https://ladipage.vn/dieukhoandichvu) [Đọc]. [Bài giới thiệu của hãng](https://ladipage.vn/p/ladipage-la-gi) còn nói công cụ hợp với freelancer làm dịch vụ thiết kế trang cho khách. Có ba ranh giới:
- Cấm mua bán, sang nhượng tài khoản. Cấm chia sẻ tài khoản dưới mọi hình thức.
- Gói không giới hạn "chỉ dành riêng cho sản phẩm, dịch vụ của cá nhân, công ty". Đơn vị làm dịch vụ được mời liên hệ hãng. Nên **không gom trang nhiều khách vào một tài khoản Nori**.
- Người dùng chịu trách nhiệm nội dung mình đưa lên. Khách phải xác nhận có quyền dùng ảnh, chữ, logo.

**Nhận hoa hồng từ khách mình dựng trang:** [điều khoản affiliate](https://ladipage.vn/chinhsachaffiliate) [Đọc] không có câu nào cấm, cũng **không có câu nào cho phép rõ**. Điều khoản còn dẫn tới một hợp đồng trên Google Docs mà máy này không mở được. Chưa đọc hợp đồng thì chưa kết luận hẳn. Cách kiểm: T2.

Phải giữ: không đặt chữ "LadiPage" trong tên trang, nhóm, kênh, tên miền. "Thiết kế landing page" thì được, "Thiết kế LadiPage" thì không.

## Quy trình
Thời hạn và tiền cọc theo [goi-dung-trang.md](goi-dung-trang.md). Lễ tân chỉ được bán gói này sau khi chủ kênh duyệt và gói được thêm vào `marketing/le-tan/README.md`.

| # | Việc | Ai làm | Xong khi có |
|---|---|---|---|
| 1 | Khách nhắn. Trả lời, gửi phiếu hỏi | Claude (lễ tân) | Khách đã nhận phiếu |
| 2 | Trả lời phiếu, gửi ảnh và logo | Khách | Đủ mục "bắt buộc" trong phiếu |
| 3 | Lọc: hàng có bị cấm không, khách cần gói nào, có tên miền chưa | Claude | Một câu "nhận" hoặc "không nhận, vì" |
| 4 | Phác **màn đầu điện thoại**, gửi ảnh, kèm phạm vi, giá, ngày giao | Claude | Khách nhắn "đồng ý" với đúng phạm vi đó |
| 5 | Gửi mã nhận tiền, kiểm tiền vào | Chủ kênh | Chủ kênh báo "đã nhận cọc". Ảnh chuyển khoản của khách không tính |
| 6 | Viết trang theo `marketing/trang-mau/CHUAN.md`, chạy `kiem.js`, tự nhìn hai khổ | Claude | `kiem.js` ra "ĐẠT" và ảnh chụp sạch |
| 7 | Tạo bản nháp trong LadiPage của Nori để soi bản chuyển đổi | Chủ kênh duyệt, Claude làm | Bản kéo thả đúng như thiết kế, credit đã ghi lại |
| 8 | Gửi khách ảnh chụp cả trang. Khách rảnh thì hẹn giờ mở link xem thử 10 phút | Claude gửi, chủ kênh duyệt xuất bản link thử | Khách đã xem trên điện thoại của họ |
| 9 | Khách góp ý gom một tin mỗi vòng, Claude sửa | Khách, Claude | Khách nhắn "chốt trang" |
| 10 | Khách mở tài khoản của họ, chọn gói, mua tên miền. Nói rõ hoa hồng **trước** khi gửi link | Khách | Khách đăng nhập được, tên miền đứng tên khách |
| 11 | Nhận phần tiền còn lại | Chủ kênh | Chủ kênh báo "đã nhận đủ" |
| 12 | Giao gói nguồn (`.zip`: HTML và ảnh), khách nhập vào tài khoản. Grow hoặc Max thì Claude dựng thẳng | Claude, khách | Trang hiện trong tài khoản khách |
| 13 | Đặt nơi nhận form, trỏ tên miền, bật SSL, xuất bản | Khách bấm, Claude chỉ từng bước | Tên miền mở ra trang, có `https` |
| 14 | Gửi thử form, soi theo danh sách dưới | Khách, Claude | Khách nhận được đơn thử |
| 15 | Gửi tin bàn giao, tính ngày sửa lỗi miễn phí | Claude | Khách nhắn "đã nhận" |
| 16 | Dọn: gỡ bản nháp, xóa ảnh khách khỏi máy | Chủ kênh duyệt gỡ, Claude làm | Tài khoản Nori không còn trang của khách |

**Kho này công khai.** Ảnh, logo, tên, nội dung khách không bao giờ vào git, kể cả nhánh phụ. Bản nháp ở bước 7 cần ảnh có link `https://`, chỗ để ảnh kín cho khách **chưa có**, xem T3.

## Kiểm trước khi bàn giao
**Trang**
- [ ] Mở bằng iPhone và một máy Android, đúng tên miền khách, có `https`
- [ ] Màn đầu thấy đủ: bán gì, cho ai, giá, một nút
- [ ] Đủ ảnh, không vỡ, không ảnh nào còn trỏ về Nori
- [ ] Chữ tiếng Việt đủ dấu, đúng giá, đúng địa chỉ, đúng giờ mở cửa
- [ ] Mọi nút bấm được, số điện thoại bấm là gọi, link Zalo mở đúng
- [ ] Không còn dòng "trang mẫu", chữ giả, chữ hay logo lạ ở cuối trang

**Đơn hàng**
- [ ] Gửi thử form: đơn tới đúng email hoặc bảng **của khách**, không phải của Nori
- [ ] Sau khi gửi, người mua thấy lời cảm ơn và biết chuyện gì xảy ra tiếp
- [ ] Đã bật lưu Data Leads làm bản dự phòng
- [ ] Có Pixel thì đã thấy nhận sự kiện

**Quyền và tiền**
- [ ] Tài khoản và tên miền đứng tên khách, khách tự giữ mật khẩu
- [ ] Khách xác nhận bằng tin nhắn: có quyền dùng ảnh, chữ, logo
- [ ] Không có đánh giá, con số, khan hiếm bịa
- [ ] Khách biết: giới hạn lượt, ngày hết hạn gói, quá hạn 1 ngày là khóa
- [ ] Chủ kênh đã báo nhận đủ tiền
- [ ] Đã giao gói nguồn để khách giữ

## Phải thử trước khi nhận cọc
Cả ba đều cần chủ kênh duyệt. Chưa làm cái nào.

- **T1, trên iPhone chủ kênh, dùng trang mẫu bánh chưng:** mở HTML To LadiPage trong Safari, nhập bằng file `.zip`, rồi thử lại bằng cách dán link. Ghi lại: gói 0đ có cho không, có trừ credit không, đặt được nơi nhận form trên điện thoại không, cuối trang có logo hãng không, nút tải lên tệp `.ladipage` có mở cho gói 0đ không. Tốn 1 tới 2 trong 10 trang.
- **T2, hỏi hỗ trợ của hãng, chép nguyên:**
  > Chào LadiPage, mình làm dịch vụ dựng landing page. Cho mình hỏi: (1) Tài khoản Starter vượt 1.000 lượt một tháng thì trang bị khóa, hiện cảnh báo, hay vẫn chạy? (2) Starter gắn 1 tên miền riêng thì có HTTPS không? (3) Trên trang Starter có hiện logo LadiPage không? (4) Starter có dùng được HTML To LadiPage không? (5) Còn dùng thử gói Max 14 ngày không, hết hạn thì trang đã xuất bản ra sao? (6) Mình là affiliate, khách thuê mình dựng trang rồi tự mua gói qua link của mình thì có được tính hoa hồng không? (7) Mình dựng trang rồi chuyển sang tài khoản riêng của khách thì cách nào đúng quy định?
- **T3:** tìm chỗ để ảnh khách không công khai mà LadiPage vẫn lấy được. Có công cụ tải ảnh lên LadiPage nhưng chưa thử cho landing page.

T1 hỏng thì đường dự phòng là khách nhập trên máy tính, dùng file `.ladipage` từ Website Builder, hoặc khách mua Grow rồi mời Nori. Không quay về cách mượn mật khẩu.
