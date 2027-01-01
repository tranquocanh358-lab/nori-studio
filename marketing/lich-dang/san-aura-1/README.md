# N9 · Bộ đăng "Săn aura" tập 1

**NHÁP — chờ Claude soi → chủ kênh duyệt.** Chưa đăng, chưa tải lên, chưa hẹn giờ. Chỉ đăng sau khi chủ kênh duyệt cả phim và bộ chữ của từng bài.

## Phim và giờ đăng

- Mã phim: `marketing/video-3d/src/du-an/san-aura.js`, nhạc `marketing/video-3d/src/nhac-san-aura.py`, nhánh `claude/awesome-ramanujan-x072nr` (commit `e4c4a12`).
- Theo cấu hình: 24 giây, 1440 khung, 60 hình/giây, dự kiến 1080×1920, không lồng tiếng.
- Phim cuối sẽ nằm ở nhánh `dung-tam/san-aura`, dự kiến là `san-aura.mp4`, kèm `kiem.txt`. Lúc soạn, nhánh này **chưa có**. File phim cuối, kích thước, độ phân giải và tiếng thật: **chưa kiểm**.
- **Giờ đề xuất: 12:00, thứ Bảy 02/01/2027 (UTC+7)**, cho cả ba nơi. Bỏ 10:00 sáng 02/01 vì lịch nháp trước đã ghi có video homestay lúc đó. Nếu chủ kênh duyệt muộn hơn, đăng vào giờ gần nhất còn trống trong 10:00, 12:00, 18:00 (UTC+7), tối đa 2 tập mỗi ngày. Lịch thực tế trên ba kênh và giờ đông nhất theo số liệu kênh: **chưa kiểm**.
- Bài MA-01 (20:00 ngày 02/01) và MA-03 trên Trang Mùi Aura chỉ đăng sau khi phim lên. Nếu phim dời qua 20:00 ngày 02/01 thì dời luôn MA-01.
- Tập này không có sản phẩm, link tiếp thị hay lời mời mua hàng.

## Kiểm trước khi đăng, dùng chung cho 3 nơi

1. Chỉ lấy bản phim cuối mà chủ kênh đã duyệt. Xác nhận `kiem.txt` báo đạt máy, file dưới 95 MB, 1080×1920. Xem và nghe cả phim.
2. YouTube @muiaura.3d đang có 1 gậy bản quyền cũ. Chỉ dùng nhạc và nhân vật của Mùi Aura. Giữ nguyên tiếng trong file; **không thêm nhạc** từ thư viện YouTube, Facebook hay TikTok.
3. Nhạc được tổng hợp bằng mã trong `nhac-san-aura.py`, `tieng_hoat_hinh.py`, `tieng.py`; mỗi file chỉ tổng hợp hoặc đọc dữ liệu sự kiện, không thấy đọc file nhạc ngoài. Đây là kiểm trên mã nguồn. Tiếng của phim cuối và kết quả quét bản quyền: **chưa kiểm**.
4. Nếu có cảnh báo bản quyền, sai kênh, hoặc không bật được nhãn AI: dừng ở nền tảng đó, chưa bấm đăng. Nếu nền tảng đòi đăng nhập hoặc mã xác minh: dừng, báo chủ kênh.
5. Đăng thủ công từng nơi bằng trình duyệt. Không quảng bá bằng tiền, không bật quảng cáo.

## Ảnh bìa

Cả ba nơi dùng cùng một bìa 1080×1920.

- **Bìa chính tạm:** `bia-tam.jpg`, khung dựng thử từ mã tập 1, lấy ở đoạn mở đầu. Bé Dê hỏi "Aura đâu ta?" trong khi Cục Aura ngồi ngay trên đầu. Không lộ kết phim.
- **Bìa dự phòng:** `bia-du-phong.jpg`, Bé Dê đứng trên đầu con cừu ở biển mây.
- Hai ảnh hiện có là ảnh cục bộ trên máy Nori: `/workspace/n9-san-aura-1/bia-tam.jpg` và `/workspace/n9-san-aura-1/bia-du-phong.jpg`.
- Khi có phim cuối, trích lại từ chính phim:
  ```bash
  python3 /workspace/n9-san-aura-1/trich-bia.py /duong-dan/san-aura.mp4 /workspace/n9-san-aura-1/bia-chinh-thuc --anh /workspace/n9-san-aura-1/bia-tam.jpg
  ```
  Lệnh in ra số khung và giây, lưu `bia.jpg`. Mở ảnh xem lại rồi dùng ảnh đó cho cả ba nơi. Nơi nào chỉ cho chọn khung trong video thì kéo về đúng giây lệnh in ra. Lệnh đã thử trên video ghép từ hai ảnh thử; trên phim cuối: **chưa kiểm**.

---

## 1. YouTube Shorts · @muiaura.3d

**Tiêu đề**
```text
Bé Dê cầm vợt đi săn aura | Săn aura tập 1 #Shorts
```

**Mô tả**
```text
Bé Dê mặt lạnh, cầm vợt đi săn Cục Aura. Qua biển mây, đĩa than tới thế giới khối, rốt cuộc ai săn ai?

Phim hoạt hình 3D của Mùi Aura, dài 24 giây. Nhân vật và nhạc do Mùi Aura tự làm.
Theo dõi Mùi Aura để xem tập sau.
```

**Thẻ**
```text
#MuiAura #BeDe #SanAura #HoatHinh3D #Shorts
```

Dán vào cuối ô Mô tả, cách mô tả một dòng trống.

**Bình luận ghim**
```text
Bạn đoán trước được không? Bạn theo đội Bé Dê hay đội Cục Aura? Bình luận "Dê" hoặc "Aura" nha.
```

**Các bước**
1. Mở https://studio.youtube.com, bấm ảnh đại diện để chắc chắn đang ở kênh **@muiaura.3d**.
2. Bấm **Tạo** (Create) ở góc trên bên phải → **Tải video lên** (Upload videos) → **Chọn tệp** → chọn bản phim đã duyệt. Video dọc 24 giây sẽ được đăng dạng Shorts.
3. Ở **Chi tiết** (Details), xóa tiêu đề tự điền, dán tiêu đề và mô tả ở trên. Nếu còn ô **Danh sách phát**, để trống.
4. Mục **Hình thu nhỏ** (Thumbnail) → **Tải tệp lên** (Upload file) → chọn ảnh bìa. Nếu chưa tải được lúc này, sau khi lưu vào **Nội dung** (Content) → **Shorts** → mở video → **Hình thu nhỏ** → **Tải tệp lên**. Nếu kênh không cho tải ảnh riêng, chọn khung có sẵn gần với bìa nhất.
5. Mục **Đối tượng** (Audience) → chọn **"Không, tôi không tạo nội dung này cho trẻ em"** (No, it's not made for kids). Không bật giới hạn độ tuổi.
6. Bấm **Hiện thêm** (Show more) cuối trang Chi tiết. Tìm **Sử dụng AI** (AI use; giao diện cũ có thể ghi **Nội dung bị thay đổi** / Altered content) → chọn **Có** (Yes). Quy định của kênh là luôn bật nhãn AI, dù YouTube không bắt buộc với hoạt hình không chân thực.
7. Trong phần mở rộng:
   - **Quảng cáo và sản phẩm trả tiền** (Paid promotion): **Không**.
   - **Thẻ** (Tags), nếu có ô riêng: `Mùi Aura, Bé Dê, Săn aura, hoạt hình 3D`.
   - **Phối lại Shorts** (Shorts remixing): nếu muốn hạn chế việc dùng lại tiếng, chọn **Không cho phép phối lại**. Lựa chọn này không bắt buộc.
   - **Ngôn ngữ**: Tiếng Việt. **Danh mục**: Điện ảnh và hoạt hình.
   - **Bình luận**: Bật.
8. Bấm **Tiếp** (Next). Bỏ qua **Thành phần video** (Video elements) nếu không cần → **Tiếp**.
9. Ở **Kiểm tra** (Checks), chờ YouTube quét xong bản quyền. Có cảnh báo thì dừng, lưu riêng tư, báo Claude.
10. Bấm **Tiếp** → **Chế độ hiển thị** (Visibility). Nếu đăng đúng giờ đã duyệt: **Công khai** (Public) → **Xuất bản** (Publish). Nếu muốn hẹn giờ: **Lên lịch** (Schedule) → ngày giờ đã duyệt, múi giờ GMT+7 / Việt Nam → **Lên lịch**. Chưa tới giờ mà không hẹn thì giữ **Riêng tư** (Private).
11. Video công khai rồi: mở video, vào bình luận, kiểm tên bình luận là Mùi Aura, dán bình luận ghim → **Bình luận**. Bấm **⋮** cạnh bình luận đó → **Ghim** (Pin) → xác nhận **Ghim**.

## 2. Facebook Reels · Trang Mùi Aura

Trang: https://www.facebook.com/muiaura.stu. Không đăng bằng trang cá nhân.

**Tiêu đề**
```text
Săn aura tập 1: Bé Dê đi săn Cục Aura
```

**Mô tả**
```text
Bé Dê cầm vợt, bước ra hẻm với vẻ mặt của một thợ săn thực thụ.
Mục tiêu: Cục Aura. Đường đi: hơi xa dự kiến.

Xem 24 giây rồi cho Mùi Aura biết bạn đoán ai thắng nha!
```

**Thẻ**
```text
#MuiAura #BeDe #SanAura #HoatHinh3D
```

Dán vào cuối ô mô tả, cách mô tả một dòng trống. Nếu không có ô tiêu đề riêng, đưa tiêu đề lên dòng đầu của mô tả, rồi xuống dòng và dán phần mô tả.

**Bình luận ghim**
```text
Cảnh nào làm bạn bất ngờ nhất: biển mây, đĩa than hay thế giới khối?
```

**Các bước**
1. Mở https://business.facebook.com, chọn đúng **Trang Mùi Aura**. Bấm **Tạo thước phim** (Create reel).
2. Ở **Đăng lên** (Post to), chỉ chọn Trang Mùi Aura. Instagram hiện chưa nối; bỏ chọn mọi Trang khác nếu có.
3. **Thêm video** (Add video) → chọn bản phim đã duyệt.
4. **Hình thu nhỏ** (Thumbnail) → tải ảnh bìa lên. Nếu chỉ cho chọn trong phim, chọn giây của ảnh bìa.
5. Điền tiêu đề (nếu có) và mô tả kèm thẻ.
6. Bấm **Tiếp** (Next) → bước **Chỉnh sửa** (Edit). Không cắt, không thêm nhạc, không đổi âm thanh → **Tiếp**.
7. **Nhãn AI:** tìm công tắc **Thêm nhãn AI** (Add AI label / AI label) ở các bước tạo và chia sẻ, bật lên. Vị trí chính xác trong Meta Business Suite: **chưa kiểm**.
   - Nếu Meta Business Suite không có công tắc này, dừng trước khi chia sẻ. Chuyển sang facebook.com, bấm ảnh đại diện → **Chuyển trang cá nhân** sang **Trang Mùi Aura** → **Tạo** → **Thước phim** (Reel) → tải cùng video, điền cùng nội dung và bìa. Ở trình tạo thước phim của Facebook, bật **Thêm nhãn AI** (Add AI label) trong menu bên trái, rồi chia sẻ. Chỉ dùng một trong hai đường để tránh đăng trùng.
8. **"Không dành cho trẻ em":** Facebook không có mục tương đương cố định như YouTube. Nếu thấy mục đối tượng hoặc "dành cho trẻ em", chọn không dành riêng cho trẻ em / đối tượng chung. Nếu có giới hạn độ tuổi thì để mặc định cho người lớn và thanh thiếu niên xem được. Không gắn các thẻ như #treem, #kids. Việc giao diện Facebook có hiện mục này hay không: **chưa kiểm**.
9. Ở bước **Chia sẻ** (Share): tắt quảng bá; không gắn sản phẩm hay quảng cáo. Chọn **Chia sẻ ngay** khi đúng giờ, hoặc **Lên lịch** rồi nhập ngày giờ đã duyệt (UTC+7). Bấm **Chia sẻ** / **Lên lịch**.
10. Bài công khai rồi: mở thước phim trên Trang Mùi Aura, kiểm ô bình luận đang dùng tên **Trang Mùi Aura**, dán bình luận ghim và gửi. Bấm vào giờ đăng bình luận để mở bình luận nếu cần → **⋯** cạnh bình luận → **Ghim bình luận** (Pin comment). Nếu thước phim không có nút ghim, giữ bình luận đó và ghi lại, không xóa hay đăng lại phim.

## 3. TikTok · @muiaura

**Tiêu đề**
```text
Bé Dê đi săn aura, ai ngờ đi lạc mấy thế giới
```

**Mô tả**
```text
Săn aura tập 1. Bé Dê vẫn giữ mặt lạnh, còn Cục Aura thì chạy khắp nơi. Rốt cuộc ai săn ai?
```

**Thẻ**
```text
#MuiAura #BeDe #SanAura #HoatHinh3D #PhimNgan
```

**Bản dán một lần vào ô mô tả TikTok**
```text
Bé Dê đi săn aura, ai ngờ đi lạc mấy thế giới.
Săn aura tập 1. Bé Dê vẫn giữ mặt lạnh, còn Cục Aura thì chạy khắp nơi. Rốt cuộc ai săn ai?

#MuiAura #BeDe #SanAura #HoatHinh3D #PhimNgan
```

**Bình luận ghim**
```text
Gửi cho đứa bạn lúc nào cũng làm mặt lạnh như Bé Dê. Bạn theo đội Dê hay đội Aura?
```

**Các bước**
1. Mở https://www.tiktok.com/tiktokstudio/upload, kiểm tài khoản đúng **@muiaura**. Bấm **Chọn video** (Select video) → chọn bản phim đã duyệt.
2. Nếu có ô tiêu đề riêng thì dán tiêu đề và dán riêng mô tả kèm thẻ. Nếu chỉ có một ô **Mô tả** (Description), xóa chữ tự điền và dán **bản dán một lần** ở trên.
3. **Bìa** (Cover) → **Chỉnh sửa bìa** (Edit cover) → kéo thanh thời gian tới giây của ảnh bìa → **Lưu** (Save). Nếu có **Tải bìa lên** (Upload cover) thì tải ảnh bìa.
4. Không thêm âm thanh, không dùng nhạc đề xuất của TikTok.
5. **Ai có thể xem video này** (Who can watch this video): **Mọi người** (Everyone). Cho phép **Bình luận** (Comment).
6. Bấm **Hiện thêm** (Show more; một số giao diện ghi **Tùy chọn khác**) để mở hết cài đặt.
7. **Nhãn AI:** bật **Nội dung do AI tạo** (AI-generated content). Nếu hiện hộp hỏi xác nhận thì xác nhận bật. Nhìn lại để chắc công tắc đang bật. Bật trước khi đăng; không dựa vào việc sửa sau.
8. **Công khai nội dung** (Disclose post content): để **tắt**, vì tập này không quảng cáo, không tài trợ, không tiếp thị liên kết. Đây là mục khác với nhãn AI.
9. **"Không dành cho trẻ em":** TikTok thường không có mục giống YouTube và yêu cầu người dùng từ 13 tuổi. Nếu thấy mục hỏi video có dành cho trẻ em không, chọn **Không**. Để **tắt** mục **Kiểm soát đối tượng** (Audience controls, chỉ từ 18 tuổi) nếu có, vì phim dành cho khán giả phổ thông. Giao diện cụ thể trên tài khoản: **chưa kiểm**.
10. Chọn **Đăng ngay** (Now) khi đúng giờ, hoặc **Lên lịch** (Schedule) với ngày giờ đã duyệt (UTC+7). Nếu TikTok chạy kiểm tra nhạc và báo lỗi bản quyền: dừng.
11. Bấm **Đăng** (Post) / **Lên lịch**. Nếu TikTok hỏi đăng khi kiểm tra chưa xong, chọn chờ và đợi kiểm tra xong.
12. Video công khai rồi: mở video trên @muiaura → **Bình luận** → dán bình luận ghim → gửi. Mở menu **⋯** của bình luận hoặc nhấn giữ bình luận trên ứng dụng điện thoại → **Ghim bình luận** (Pin comment). Web không có nút ghim thì ghim bằng ứng dụng TikTok trên điện thoại.

---

## Tự đánh giá bằng mắt người lướt

**Nếu mình là người lướt, mình có dừng lại xem không? Có.** Ảnh bìa cận cảnh hai nhân vật, màu rõ, hiểu ngay câu đùa: Bé Dê hỏi "Aura đâu ta?" trong khi Cục Aura ngồi trên đầu. Tiêu đề và mô tả ngắn, đặt câu hỏi mà không lộ kết phim.

**Điểm yếu**
- Ảnh bìa là khung dựng thử, cần trích lại từ phim cuối.
- Nếu trang cá nhân cắt giữa ảnh thành 3:4 hoặc 4:5, dòng chữ "Aura đâu ta?" ở phía trên có thể bị mất; mặt hai nhân vật vẫn thấy rõ.
- Bài MA-03 trước đây cũng dùng khung `b000.jpg` này, nên hai bài có hình giống nhau.
- Chưa xem nhãn và vị trí từng nút trực tiếp trên giao diện đăng. Tên nút có thể khác tùy ngôn ngữ và phiên bản; tên tiếng Anh đi kèm để đối chiếu.

**Đo sau khi đăng:** sau 24 giờ và 72 giờ, ghi lượt xem, thời gian xem và bình luận của từng nơi. Hiện tại: chưa có.

## Nguồn đối chiếu các bước

- YouTube, tải video: https://support.google.com/youtube/answer/57407?hl=en
- YouTube, nhãn AI: https://support.google.com/youtube/answer/14328491?hl=vi
- YouTube, hình thu nhỏ: https://support.google.com/youtube/answer/72431?hl=en
- YouTube, ghim bình luận: https://support.google.com/youtube/answer/6000964
- Facebook, tạo thước phim trong Meta Business Suite: https://www.facebook.com/business/help/794942355314453
- Facebook, nhãn AI: https://www.facebook.com/help/7434563519957988
- TikTok, nhãn AI: https://support.tiktok.com/en/using-tiktok/creating-videos/ai-generated-content
- TikTok, kiểm soát đối tượng: https://support.tiktok.com/en/safety-hc/account-and-user-safety/audience-controls
