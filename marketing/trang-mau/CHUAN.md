# Chuẩn trang bán được tiền

Trang mẫu là hàng trưng bày. Khách nhìn vào phải nghĩ "làm cho mình y vậy đi", không phải "trang này máy làm".

## Người xem
Chủ kinh doanh đang chạy quảng cáo, mở bằng điện thoại, có 5 giây. Trang phục vụ **khách của họ**, nên mọi chữ là chữ thật cho khách đó.

## Bắt buộc có
1. **Màn đầu điện thoại (390×844)** thấy trọn: đang bán gì, cho ai, được gì, giá hoặc cách tính giá, một nút.
2. **Một hành động duy nhất** cho cả trang, tên nút giống nhau từ đầu tới cuối.
3. **Bằng chứng không bịa được:** quy trình, bên trong có gì, cam kết đo được, điều gì KHÔNG gồm, câu trả lời cho nỗi lo lớn nhất.
4. **Giá rõ** cùng điều kiện đổi trả.
5. **Form ngắn nhất đủ dùng** (tối đa 4 ô), nói rõ sau khi gửi thì chuyện gì xảy ra.
6. **Hỏi đáp** 3 tới 5 câu, đúng câu khách ngại hỏi.
7. Dòng "Trang mẫu của Nori Studio, ... không có thật" ở cuối trang **và** ngay dưới form.

## Cấm
Đánh giá, số khách, logo đối tác, giải thưởng, "còn 3 suất", đồng hồ đếm ngược giả. Tên hay hình của doanh nghiệp có thật. Hứa kết quả sức khỏe, thu nhập, điểm số. Chữ "LadiPage" trên trang.

## Hình
Hình là thứ khách trả tiền. Tự vẽ hoặc dựng 3D. **Ưu tiên Blender** (`pip install bpy`, xem `gia-von/nguon/`): nhựa trong, đá, kim loại, vải ra thật hơn hẳn kho `marketing/video-3d/src`, không lấy hình trên mạng. Mỗi hình phải nói đúng điều chữ bên cạnh nói. Không dùng Bé Dê: đó là nhân vật của kênh.

## Kỹ thuật LadiPage (đã trả giá mới biết)
- Gọi `get_html_rules` với các phần tử sẽ dùng rồi viết đúng. Có `<meta name="ladipage-rules" content="v2">`.
- Đường dẫn ảnh cuối cùng phải là `https://` đầy đủ. Lúc làm để tương đối, Claude đổi khi đẩy lên.
- Dấu chấm của `<ul>` bị teo: vẽ dấu riêng hoặc dùng cách trình bày khác.
- Hỏi đáp dùng `<details>`: đệm trên dưới của ô bằng nhau, câu hỏi ngắn.
- Mọi ô trong form cùng một kiểu. Nút gửi ngay dưới ô cuối.
- Không dựng phần tử chạy bằng JS. Trang phải đọc được khi tắt JS.
- Phông Google có đủ dấu tiếng Việt, tối đa 2 phông.

## Cửa kiểm
`node marketing/trang-mau/kiem.js <thư mục>` phải ra "ĐẠT", **rồi** nhìn tận mắt ảnh chụp cả hai khổ. Máy không chấm được đẹp xấu.

## Đã dùng, đừng lặp lại
| Trang | Màu | Phông | Ý chính |
|---|---|---|---|
| banh-chung | Xanh lá dong, vàng đậu | Phudu, Asap | Cái bánh buộc lạt, mặt cắt từng lớp |
| gia-von | Hồng giấy than, xanh mực bút bi, đỏ cho khoản hay quên | Darker Grotesque, Hanken Grotesk | Ly cà phê tách 7 lớp, mỗi lớp một dòng giá cộng xuống thành tổng |
| don-nha | Vàng nghệ, đỏ, xanh bạc hà | Paytone One, Reddit Sans | Nhà ống cắt đôi, ba xô ba màu khăn, tờ nghiệm thu 25 việc |
| qua-tet | Cam quất, tím mận, điểm hồng đào | Montagu Slab, Commissioner | Hộp gạch hoa đào mận quất, hộp mẫu niêm phong để đối chứng |
