# Xưởng phim Mùi Aura · cổng chất lượng v0.1

Mục tiêu: phim mới hơn phim đã đăng, không đếm khung/phần trăm thay thẩm mỹ. Dùng pipeline chuẩn Three.js của Claude (may.js, de-bong.js, dung.js, goi.sh, tieng.py, am.sh, kiem-het.sh) làm tuyến nhanh; Blender khi shot thực sự cần ánh sáng/vật lý/portal. Không đổi rig gốc hoặc render hàng loạt trước khi mẫu đạt. Không cắt clip cũ thêm chữ để tính là tập mới. Không mua GPU/credit.

## Workflow một phim / một nhánh
| Cổng | Đầu ra bắt buộc | Ai giữ |
|---|---|---|
| 0. Đề tài | 1 logline xung đột, khác tập trước ≥4 yếu tố, 1 kỹ thuật mới, dự kiến hook/punch | Raphael |
| 1. Tiền kỳ | 4–6 keyframe + silhouette 120px + shot list 60fps; 3 điểm hơn phim chuẩn (hình, diễn, tiếng); 1–2 giây thử đoạn khó | Đạo diễn/Codex |
| 2. Sản xuất | Rig Claude nhất quán, set có đèn/đổ bóng, staging ba tầng, keyframe mắt→đầu→thân, timing anticipation/recovery, máy có ý đồ | Animation, camera |
| 3. Hậu kỳ | Cut-on-action/POV/match cut theo điểm nhìn, lặng 0.5–1s trước payoff; cue event JSON từ timeline, beat gốc và FX 3 lớp | Edit/audio |
| 4. Render | Master 1080×1920 60fps; native khung riêng, motion blur nhiều sample khi cần, không gọi sample là output frame. Kiểm ảnh đầu, cảnh chuyển, mối nối cả chữ. Bản nhẹ iPhone chỉ review | Renderer |
| 5. QC độc lập | Đối chiếu với mốc Claude cùng loại cảnh. Xem đầy đủ có tiếng. Ghi 3 điểm hơn + lỗi nặng nhất. Điểm 5 ô ×20 ≥90 và không blocker. Không tự chấm cho tự duyệt | Raphael ↔ Codex |
| 6. Duyệt cuối | Chủ xem đúng phiên bản, đồng ý đúng file SHA; không tự đăng | Quốc Anh |
| 7. Học | 24h & 72h đúng giờ, xem/follow, retain, click affiliate. Đổi một thứ, ghi sổ | Raphael |

## Mốc chất lượng thật
Phim **de-5phut-30s.mp4** trên nhánh dung-tam/goi-ten (mốc của ban-giao.md). Bản kiểm 30/12: 1080×1920/60fps/1800 output frames, 30s; -14.5 LUFS, -2.8 dBTP; decode PASS, không báo khung đen. SHA256 4409518e41690cbe378d3017af0cc922585ef4e643330293952ec6cf0829f814. Các thông số này chỉ là sàn kỹ thuật, Không chứng minh phim tốt hơn. Đọc CACH-LAM.md, NGHE-PHIM.md và SIEU-CHUYEN-DONG.md trước dựng.

## Chạy kiểm nhanh (Python 3, FFmpeg, ffprobe có sẵn)
```sh
python -m unittest -v test_gate.py
python studio_gate.py inspect master.mp4 --out inspection.json
# review.json lấy từ review-template.json, điền bằng chứng thật sau khi xem/nghe.
python studio_gate.py gate inspection.json review.json
```
Máy không thể chấm thẩm mỹ; script không có chức năng đăng hay lịch. Trạng thái BLOCK khi file thấp độ phân giải, âm cắt/thiếu, decode/đen hình, chưa xem/nghe trọn, thiếu review độc lập hoặc dưới 90. CHỜ CHỦ DUYỆT nếu qua QC nhưng SHA chưa được chủ duyệt. READY_FOR_OWNER_APPROVED_RELEASE chỉ có ý nghĩa nếu dữ liệu duyệt do chủ thật, không tự điền. Điểm review không phải dự đoán lượt xem.

Ví dụ lỗi thật: AFF-02 V2 bản nhẹ iPhone 540×960/30fps, 18s, decode PASS nhưng true peak +0.3 dBFS (không dùng làm master). Giữ riêng bản 3.3MB để review, không đẩy lên kênh. Bản master Codex cần kiểm độc lập; không tự pass dựa vào bản nén. 7 story recap bị chủ loại dù decode đúng; không dùng lại.

## Quy tắc sản xuất/quota
Một story W1 chất lượng làm mẫu trước; chưa đạt thì sửa tối đa 1 vòng tại shot gây lỗi, không render lại shot đã duyệt; dùng worker theo scene/lock, checkpoint + SHA. Chỉ khi W1 đạt và chủ chấp nhận mới nhân 6 story riêng có logline/shot/cú kết khác, không cùng cảnh/caption. Một post có nội dung thật; không spam comment để đạt checklist. Giao file riêng, không tiền, không main. Facebook caption affiliate có disclosure; YouTube Shorts liên kết chính ở hồ sơ sau khi được duyệt. TikTok chưa gắn giỏ nếu thiếu điều kiện.
