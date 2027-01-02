# Cách dựng một tập Mùi Aura

Mẫu chuẩn để học: `du-an/de-leo.js` (hình) và `nhac-de.py` (nhạc). Đọc cả hai cùng `may.js`, `de-bong.js`, `tieng.py` trước khi viết.

**Từ tập 5 đọc thêm `SIEU-CHUYEN-DONG.md`: mức chuyển động và tiếng bắt buộc.**

## Luật số 1: tập sau phải hơn tập trước
Tập 2 hơn tập 1, tập 3 hơn tập 2, tập 100 hơn tập 99. Cách làm:
- Trước khi viết: đọc sổ nâng cấp bên dưới, xem ảnh các tập trước, ghi ra 3 điểm sẽ hơn (ít nhất 1 về hình, 1 về diễn xuất, 1 về tiếng hoặc nhịp).
- Trước khi nộp: đặt ảnh tập mới cạnh tập trước, cùng loại cảnh. Chỗ nào thua thì sửa, chưa hơn thì chưa nộp.
- Kỹ thuật tập trước đã có thì tập sau mặc nhiên phải có. Khi duyệt xong, người điều phối ghi thêm một dòng vào sổ.

### Sổ nâng cấp
| Tập | Cái mới |
|---|---|
| 1 Cầu thang thạch | Lông thật, áo quần vải, một cú máy liền nối vòng, nhạc khớp từng bước, mặt biết diễn (lông mày, liếc, mi mắt) |
| 2 Tiệm giặt aura | Lồng giặt có đồ bay thật, bọt dâng ngập tiệm, lông xù 500%, lăn dính quần áo, cả tiệm nhìn được từ nhiều phía, 2 cú cười trong 3 giây đầu |
| Gọi đúng tên (clip theo đơn) | Hai nền cùng mẫu khung (thường và dát vàng) để ghép chữ mà không dựng lại, trăng làm móc treo, lông dựng vì nổ rồi rũ xẹp |

## Tập phải đạt
- **Phim "Hẻm Mùi": 45–75 giây, được cắt cảnh, có thoại, theo skill `phim-ngan`; không buộc nối vòng.** Clip lẻ kiểu cũ: 40–58 giây, 1080×1920, 60 khung/giây, một cú máy liền. Khung cuối nối liền khung đầu (hình lẫn tiếng).
- Mọi chuyển động có lấy đà, quá đà và lắng lại bằng lò xo (`kenh`, `lx`). Không có gì đứng chết, trừ khoảng lặng cố ý dưới 1,2 giây.
- Hành động chính rơi đúng phách. Mỗi va chạm có tiếng riêng, lấy mốc từ `window.suKien`, không gõ tay mốc lần hai trong file nhạc.
- Không quá 4 giây mà chuyện không leo thang. Tập 2 bị đều từ giây 4 tới 10.
- 3 giây đầu đã có chuyện đang xảy ra, có một cú cười. Có một khoảng im bất ngờ rồi cú lật.
- Bé Dê luôn đọc được mặt ở cảnh chính, không bị vật che, không ra khỏi khung. Chữ to nằm trong y 150–420 và x 90–990; chừa 340 điểm ảnh dưới cùng và 140 bên phải cho nút của app.
- Khác tập trước ít nhất 4 thứ: bối cảnh, trò vật lý, góc máy, bảng màu, nhạc, cú kết.
- Không logo hãng, không nhạc hay giai điệu có sẵn, không meme của người khác. Áo chỉ in GOAT / 2027.

## Bẫy đã gặp
- Mọi thứ phải là hàm của t: `seek(t)` gọi theo thứ tự bất kỳ, nhiều tab, phải ra cùng một hình. Vật lý rapier thì tính sẵn cả quỹ đạo lúc nạp, đường lặp phải khép.
- `lechLong()` gọi một lần mỗi khung phụ trong `dat`.
- LatheGeometry: điểm đi từ dưới lên trên, từ ngoài vào trong, nếu không mặt trên bị thủng.
- Nạp phông `phong/dela.ttf` TRƯỚC khi tạo `deBong`, nếu không chữ áo sai phông.
- Vật trong suốt: tránh `transmission` (chậm, hỏng ở SwiftShader); dùng MeshStandardMaterial transparent + viền fresnel.
- Bóng đổ có khung khoảng ±11 đơn vị quanh điểm nhìn.
- Chữ thay được theo đơn: `chup(...,hai)` trong `may.js` vẽ thêm lượt thứ hai cho vật ở lớp 1. Cách làm đơn ở `../goi-ten/README.md`.
- Vật nhỏ sáng ở nền xa (sao) bị xóa phông thành chùm chấm: làm đốm mềm to hơn độ nhòe.
- Giấy vụn bay ngoài khung vẫn đổ bóng thành vệt bẩn: tắt `castShadow`.
- File `du-an/goi-*.js` bị `.gitignore` bỏ qua: phải `git add -f`.
- Hai kênh trùng tên trong `kenh`/`KV`: cái sau đè cái trước mà không báo lỗi (tập 5 từng làm Bé Dê quay lưng vì trùng `ry`). Đặt tên kênh khác nhau.
- `dung.js` bỏ qua khung đã có: sửa cảnh xong phải dựng vào thư mục mới, không thì phim lẫn khung cũ.
- Phòng kín có trần: chặn độ cao máy quay dưới trần, nếu không lùi máy là chui lên trên, ra mảng đen.
- Vật nhân vật cưỡi mà xoay vòng: trừ góc xoay khỏi nhân vật để mặt luôn về máy, và cho máy quay đi theo nửa quãng.
- Vật che kín ống kính: tối đa 0,2 giây rồi phải lộ mặt. Lỗ, hố tối màu nhìn nghiêng thành đĩa dẹt: thêm mép vụn thòng ra.
- Hàm lún, sóng va chạm phải bắt đầu từ 0 (nhân `em(e/.075)`), không thì cả mặt nệm và nhân vật tụt trong một khung, máy báo giật.
- Lộn nhào thì quay quanh trục nhìn của máy (`rz`), đừng lộn về trước (`rx`): lộn về trước là mất mặt, nhất là khi đầu đang đội gì đó.
- Tay với xa: truyền `voi` lớn hơn 1.2 cho `dat`, tay tự cong và lộ lông.
- Giữ dưới khoảng 0,5 giây cho một khung phụ ở bản nhỏ: dùng InstancedMesh khi có trên 40 vật giống nhau.
- Phim nối vòng: vật rời cảnh bằng lò xo phải ra **hẳn** ngoài khung trước mối nối. Máy kiểm vẫn báo ĐẠT, phải nhìn các khung quanh mối nối mới thấy.
- Tiếng sau khi nén AAC có thể nhô thêm tới 0,6 dB. `kiem-het.sh` chê đỉnh thì **không ghép lại hình**: `ffmpeg -i phim.mp4 -i b.wav -map 0:v -map 1:a -c:v copy -af volume=-0.6dB -c:a aac -b:a 224k -shortest`, vài giây là xong.
- Đừng vừa dựng khung vừa nén hai phim cùng lúc: nén giao thừa mất 8 phút thay vì 2.
- Phim ngang cho màn LED: dùng `may-led.js`, `dung-led.js`, `kiem-led.py`, xem `../led/README.md`. Đừng sửa `may.js`.

## Lệnh (đứng trong thư mục này, S=/tmp/claude-0/s/851725501600/scratchpad/v3)
- Gói: `sh goi.sh <dự án> $S`
- Xem thử: `VAR=<dự án> NHO=1 TAB=1 sh hang.sh node dung.js $S/<dự án>-x --s 0.5,3,...` (tối đa 8 mốc mỗi lần, ra b000.jpg...). Ghép bảng bằng ffmpeg rồi mở bằng Read mà nhìn thật.
- Xem chuyển động: chọn 1–2 giây khó nhất, chụp 8 mốc sát nhau.
- Sự kiện: `VAR=<dự án> NHO=1 sh hang.sh node dung.js $S/<dự án>-e --e`
- Nhạc: `python3 nhac-<dự án>.py $S/<dự án>-e/su-kien.json $S/<dự án>-e/a.wav && sh am.sh $S/<dự án>-e/a.wav $S/<dự án>-e/b.wav`; cần khoảng −14,5 LUFS, đỉnh dưới −2 dB.
- Máy chỉ có 4 nhân và đang dựng bản nét: mọi lệnh trình duyệt đi qua `hang.sh`. Không dựng cả phim, việc đó do người điều phối.

## Mặt biết diễn (de-bong.js)
Tham số thêm cho `dat(p)`, bỏ trống thì mặt bình thường: `nhinx, nhiny` (−1..1, liếc), `mi` (0 mở..1 nhắm; .42 là mặt tỉnh bơ), `mato` (cỡ mắt, 1.15–1.2 lúc hoảng), `mayl, mayr` (−1..1, lông mày thấp/cao), `nghieng` (−1 giận..1 lo). Diễn theo thứ tự: mắt trước, lông mày sau 2–4 khung, đầu sau 5–10, thân sau 10–15. Xem `de-leo.js` các kênh nx, ny, mi, mato, mayl, mayr, ngh. Đọc thêm bảng kiểm `NGHE-PHIM.md`.

## Lỗi tập 1 không được lặp lại
- Mối nối: mọi **con số trên màn hình** ở khung cuối phải bằng khung 0, không chỉ hình. Tập 1 bị +800 nhảy về +100.
- Khung 0: mặt nhân vật phải nét. Đặt cú động mạnh sau khung 0, không đặt đúng khung 0.
- Tiếng: tập 1 có thể có tiếng tách nhỏ ở mối nối vì bộ chặn đỉnh trễ 2 ms. `am.sh` đã sửa; đừng tự gọi `alimiter` chỗ khác.

## Bài học nháp tập 5 "siêu chuyển động" (28/12)
- Chủ kênh chê: chuyển động ổn nhưng rối, chuyện quá đơn giản, hình chưa chi tiết. Số `nang-luong.py` cao (22,7) không cứu được phim: chuyện và chi tiết hình phải chốt trước, chuyển động chỉ phục vụ chuyện.
- Máy quay bám đường chạy phải chặn trong phòng (cả trước, sau, hai bên). Ra ngoài tường là đồ treo tường thành tấm che kín khung.
- Nối hai thế máy là đi thẳng giữa hai điểm: xem điểm giữa có chui vào người nhân vật không, có thì thêm một thế đi vòng.
- Vật chạy cùng nhân vật (đồng hồ) phải nằm khác phía với máy quay lúc máy đổi bên, không thì lướt qua che mặt.
- Chữ nổ phải ép trọn trong khung và né mặt bằng tọa độ màn hình (`datNo` trong `du-an/baothuc-do.js`), đừng canh bằng tay.
- Tiếng nổ nhiều âm cao làm AAC vượt đỉnh sau khi nén: cắt trên 14,5 kHz trước khi chặn đỉnh, rồi đo lại trên file đã nén.
- Dựng lại vài đoạn: dựng vào thư mục mới rồi ghép với khung cũ, khỏi phải xóa.
- **Cú nhún theo phách không viết `exp(-(b%1)*k)` trần:** đúng phách nó nhảy từ 0 lên đỉnh trong một khung, mắt thấy giật, `kiem-het.sh` báo hỏng. Dùng `phach(co,k)` trong `du-an/de-5phut.js`: đi xuống trong 4 khung cuối trước phách, chạm đáy đúng tiếng.
- **Điều kiện hai nửa vòng phải kín mép:** `b>40` với `b<40` bỏ sót đúng nhịp 40, chữ "6:00" lóe một khung giữa phim. Viết `>=` với `<`, rồi soi bảng ảnh cả khung đúng phách.
- **Giữ dáng phải đo, không ước bằng mắt:** `VAR=<dự án> node do-giu-dang.js <từ> <tới>`. Lần đầu đo tập 5, sáu động tác chỉ một cái đủ 6 khung vì cú nhún theo phách chạy suốt. Cách sửa: bỏ bớt một động tác, cho riêng nhân vật chậm gần như đứng rồi đuổi kịp nhạc (`giu(b)` trong `du-an/de-5phut.js`), tắt nhún quanh đó. Đồ vật xung quanh vẫn nhảy nên phim không đứng hình.
- **Muốn nới một đoạn mà không dời cả bảng mốc:** uốn giờ bằng bảng `UON` do file nhạc xuất ra, hình và tiếng đọc chung (`T(b)` trong nhạc, `kb(r)` trong hình). Nới đoạn này thì rút đoạn khác bù lại, tổng nhịp giữ nguyên.
- **Đồ là cú lật thì phải kiểm nó không lộ trước:** lịch CHỦ NHẬT từng hiện từ giây 3. Treo ra mảng tường mà mọi thế máy trước đó không quay tới, rồi dựng thử từng nửa giây để soi.
- **Ghép phòng đẹp vào phim đã diễn xong:** viết lớp nối giữ đúng tên và tâm xoay cũ (`du-an/5phut-dep.js`), không sửa diễn xuất theo phòng.
- **Xem lại ảnh thử:** thư mục thử trùng tên cũ thì `ls | head -1` lấy nhầm bản cũ. Dùng đường dẫn lệnh vừa in ra.
- **Đổi ánh nền thì trộn hai tấm thành một, đừng chọn tấm theo từng khung phụ:** ít khung phụ thì cả khung hình tối sáng nhảy nấc, `kiem-het.sh` báo giật. Dùng `tronNen` trong `du-an/5phut-dep.js`. Đèn bật đúng phách cũng phải lên dần trong 3 khung trước phách.
- **Vải nhìn như chiếu cói là do sợi to:** `vai(mau,{min:4,noi:...})` thu nhỏ sợi mà hoa văn in giữ nguyên cỡ.
- **Dựng nền tách rời (`setsid nohup`) vẫn đứt khi phiên ngủ:** 29/12 lượt dựng tắt ở khung 1427, chỉ khoảng 47 khung sau khi lệnh canh hết giờ, và máy khởi động lại lúc phiên thức dậy. Luôn có một lệnh canh nền còn sống, lệnh này hết giờ thì mở ngay lệnh kế; cứ khoảng 500 khung thì nén khúc và đẩy lên nhánh một lần (mẫu: `../khung-5phut/DOC-TRUOC.md`).

## Loạt "Săn aura" (từ 01/01): cổng không gian, dựng bằng máy GitHub
- **Dựng cả phim không tốn hạn mức:** sửa `dung-phim.json` (dự án, số khung, file nhạc, số máy) rồi đẩy nhánh. 20 máy GitHub chia nhau dựng, tự ghép nhạc, tự chạy `kiem-het.sh`, phim ra nhánh `dung-tam/<dự án>`. Ý này của Nori.
- **Cổng thật:** trả `hai:{M,ct,vao,ra,cat}` từ `dat`. Máy vẽ thế giới bên kia bằng đúng ống kính đó (đổi hệ tọa độ bằng `M`), mặt cổng dùng `m.matCong`. Máy quay chui qua đúng lúc thì đổi `TG(b)`, mắt không thấy vết cắt. Ba kiểu mẫu: lật trọng lực (vũng nước), rơi thẳng (lỗ giữa đĩa), phóng to (màn hình máy game).
- **Thế giới mới** chép khuôn một hàm trong `the-gioi.js`: vòm trời, đèn, sương, `dat(b)`. Nhân vật, cục Aura, vợt dùng chung. Thứ nhìn thấy qua cổng phải có chi tiết: vũng nước soi trời trống thì trông như vũng sơn.
- Hạt bắn ra phải có bán kính đầu `r`, không thì khung đầu chụm thành một cục.
- `ct` của thế giới bên kia phải có `nhin`, thiếu là lỗi "reading '0'".
- Quầng sáng chạm sàn bị cắt ngang một đường: nâng tâm quầng lên giữa thân. Đừng tắt `depthTest` (phủ nhạt mắt), đừng khoét rỗng giữa (thành vòng nhẫn ở cảnh tối).
- Trước khi dựng nét: `NHO=2 TAB=4` cả phim rồi `kiem.py`, khoảng 10 phút, bắt hết chỗ giật. Xem bằng một bảng 96 khung.
- **Dựng lâu thì đo trước:** `VAR=<dự án> node do-toc-do.js 0.5,2.7` (dự án phải để `window._m`, `_W`, `_DE`). Tập "Săn aura": lông Bé Dê quay cận ngốn hơn nửa thời gian và bị vẽ hai lần trong cổng mà không ai thấy. Chỉ bật cổng khi nó lọt khung hình, giấu nhân vật trong lượt vẽ bên kia cho tới lúc nhân vật chạm cổng. Hình giống hệt từng điểm ảnh, 4 khung thử từ 47,6 xuống 32,9 giây.
- Chia khung xen kẽ cho các máy (`CHIA=3/20`), đừng chia theo đoạn: chia theo đoạn thì cả phim phải chờ máy ôm cảnh nặng nhất.
- Mỗi lúc chỉ một phim được dựng trên GitHub: 20 máy là dùng chung, hai phim cùng chạy thì cả hai cùng chậm.
- Giới hạn mỗi máy từng đặt 80 phút nên 3 máy ôm cảnh nặng bị ngắt, mất trắng. Nay 180 phút, máy bị ngắt vẫn nộp phần đã dựng, và có chế độ dựng bù (`bu`, `tu_luot` trong `dung-phim.json`).
- **Chớp một khung ở cổng** (Săn aura tập 1, giây 4,27): đúng lúc đổi thế giới, một khung lấy nhầm ánh sáng bên kia. Phép "giật" không bắt được vì trước sau đều bình thường. `kiem.py` giờ có dòng `chớp`, phải rỗng. Vá rẻ: trộn hai khung bên cạnh, không dựng lại.

- **Nền đẹp và chui cổng (01/01/2027, chủ kênh yêu cầu):** nền bạc màu là do sương trong cảnh quá dày và dư sáng, chỉnh màu ở ảnh cuối không cứu được. Sửa trời, sương, đèn trong cảnh trước, rồi mới bật `dep`. Mẫu: `canh-dep.js`. Nước màu cam sáng bị ngả hồng khi chỉnh màu, chọn màu nâu vàng sẫm hơn mắt muốn thấy. Đổi nền xong phải dựng liền khung quanh từng cổng rồi soi nháy.
- **Chui cổng bị nháy 1 tới 4 khung:** máy quay đi lố qua mặt cổng trước mốc đổi thế giới. Đổi thế giới theo **khoảng cách máy tới cổng** (dưới 0,5), không theo mốc nhịp. Nhân vật nhìn qua cổng phải dùng đúng dáng ngay sau khi qua cổng, không thì giật. Mẫu: `CACH`, `CAU`, `dangSau` trong `du-an/san-aura-2.js`.
- **1080 thật (chủ kênh nhắc 01/01/2027):** khung 1080 x 1920 mà cảnh vẫn mờ là do ống kính mở rộng với ít khung phụ (ra bóng đôi) và tranh nền vẽ bằng nửa độ nét. Để `khau` khoảng 0,015, 12 khung phụ, 24 ở đoạn máy lia nhanh, tranh nền vẽ bằng `net(w,h,2,...)` trong `chi-tiet.js`. **Soi ảnh 1080 cắt đúng cỡ thật**, không soi ảnh thu nhỏ.
- **Đồ vật xung quanh:** mỗi thế giới phải có chi tiết ở ba tầng xa, giữa, gần. Mẫu và món dùng lại được (xe máy, chậu cây, đèn lồng, biển hiệu, rau thơm, thước, sáp màu, bướm giấy) ở `chi-tiet.js`.
- **Đổi dáng nhân vật phải có chuyển tiếp:** đừng gán góc quay hay dáng chân bằng điều kiện có hoặc không, dùng `em()` cho vào ra dần. `kiem.py` báo giật thì thường là chỗ này.
- **Lông cừu gọn (chủ kênh yêu cầu 01/01/2027):** từ tập 2 luôn gọi `deBong({gon:1,...})`: lông ngắn, đều, mịn, rủ xuôi. Không dùng lông gai xù cũ nữa. `window.soPhu` tính số khung phụ theo tốc độ máy quay, chép từ `du-an/san-aura-2.js`.
- **Lông vẽ hai lượt (02/01):** đo ra lông ăn 77% thời gian cảnh có con vật to, vì 20 lớp lông đều bị tính sáng dù chỉ thấy một. `longHaiLuot` trong `may.js`: lượt một chỉ ghi chiều sâu, lượt hai tính sáng đúng lớp nhìn thấy. Cảnh mèo 7,5 xuống 3,2 giây mỗi lớp trên máy thường, hình lệch dưới 0,03% điểm ảnh. Tự bật cho mọi lông làm bằng `phuLong` và `longMin`. Muốn nhanh nữa thì đo từng phần trước (bỏ bóng, bỏ lông, vật liệu phẳng), đừng đoán.
- **Gộp món đứng yên (02/01):** `gopTinh(R,dat,moc)` gọi ngay trước `window.suKien`, xem `keo-bong-phim.js`. Lệnh vẽ mỗi lớp từ khoảng 4.300 còn 530, trên Mac cảnh đó còn khoảng nửa thời gian, hình lệch dưới 0,01% điểm. Không khóa ma trận của đèn và đích đèn. Thêm `&khonggop` vào địa chỉ để so. Vật có trạng thái riêng thì đặt `userData.khongGop=true`.
- **Máy Mac chỉ mở MỘT cửa sổ:** hai cửa sổ chậm hơn khoảng 30% và từng làm card sập, ra khung đen từ giây 17 mà không báo lỗi. `dung.js` giờ tự hỏi card còn sống không, sập thì mở lại dựng đúng khung đó.
- **Chỗ phí lớn nhất từng nằm ngoài lúc vẽ:** tải cả kho mất gần 50 giây mỗi máy, giờ chỉ tải `src`. Máy giành nhau từng đoạn 30 khung, phim ghép ngay khi đủ khung: xem nhánh `dung-tam/<dự án>`, đừng chờ cả lượt báo xong. Đo lại máy: sửa `do-may.json`.
- **Hạt lông lấy theo số khung** (`PHA` trong `may.js`) nên dựng lại ra y hình cũ: sửa tốc độ thì phải so từng điểm ảnh trước khi dùng.
- **Cổng đổi thế giới:** đổi khi máy còn cách mặt cổng khoảng 1,4, lúc mặt cổng đã phủ kín hình. Để .5 thì mặt cổng bị ống kính cắt mất, lộ lại thế giới cũ 4 khung (phim kẹo bông, lượt 1).
- **Vật che hình để chuyển cảnh không được tới nơi rồi đứng chờ:** cho nó tới đúng lúc cắt và rời đi ngay với vận tốc đang có.
- **Máy Mac miễn phí của GitHub (đo 02/01, khung nét tập 2):** 4 khung mất 24 tới 28 giây kể cả mở máy, máy thường khoảng 65 giây một khung. Màu lệch khoảng 1/255 nên không trộn hai loại máy trong một phim. Hay phải xếp hàng, có lượt chờ 15 phút rồi bị hủy. Dùng: `"loai":"mac","may":4` trong `dung-phim.json`. Lượt Mac không được cấp máy thì bỏ `loai`, trả `may` về 20 và dựng lại cả phim.
- **Giữ Bé Dê cũ (chủ kênh chốt 02/01):** đã nặn thử con mới theo tranh Raphael (hoodie, tai nghe, chân dài), chủ kênh chê xấu. Không thay thiết kế nhân vật nữa. Nâng hình bằng bối cảnh, ánh sáng, chất liệu và diễn xuất.
- **Đồ mới của Bé Dê (chủ kênh yêu cầu 02/01), dùng từ tập "Thành phố kẹo bông":** giày tự thiết kế `aura27:{}` và dây chuyền số nhỏ `so:{font,chu:'2027'}` trong `do` của `deBong` (file `giay-aura.js`). Số phải nhỏ, `co` mặc định .52. Không bật thì phim cũ giữ nguyên.
- **Con vật to hoặc quay gần thì dùng lông `long-min.js`**, không dùng `vatLong` của Bé Dê: lông cũ nhìn gần lộ vân ô lưới như vải len. Nhớ gọi `lechLongMin()` mỗi khung phụ.
- **Cổng nhìn sang thế giới khác trong cảnh tĩnh (kẹo bông cảnh 4):** `dat` trả thêm `hai:{ct,M,vao,ra}`, mặt cổng dùng `may.matCong`. `vao` ẩn mọi nhóm của thế giới này trừ đèn và đổi sương; máy cách cổng 20 đơn vị nên sương bên kia phải bắt đầu từ 24, không thì biển hiệu tối thui.
- **Phim phải nối vòng** (chủ kênh nhắc 02/01): nghĩ đoạn kết ngay từ kịch bản, khung cuối trùng khung đầu. Cách đã chạy: vật che kín ống kính, cắt sau lưng nó, diễn lại cảnh đầu ở giây âm. Hai bên chỗ cắt phải cùng vị trí, đo chênh lệch ảnh nháp trước khi dựng nét (lệch 4% là thấy tụt). Cú rung máy thì tăng dần trong 0,14 giây, đừng bật ngay khung đầu.
- **Nhiều cảnh trong một phim (`du-an/nam-qua.js`):** cắt cảnh ở một khung trời chung, cùng máy quay và cùng dáng, vận tốc bằng 0 đúng lúc cắt, nên không lộ mối nối và phim tự lặp. Cảnh nào đứng quá 4 giây thì thêm cận cảnh bằng `C.can`. Vật bay chung với nhân vật phải vòng ra sau, không ngang mặt.
- **Màu cam, vàng hay ngả hồng đỏ sau khi chỉnh màu phim:** chọn màu gốc có phần xanh lá cao hơn mắt tưởng (đu đủ `#e08a00`, không phải `#d94a00`).
- **Đường ướt soi bóng (02/01, `pho-neon.js`, `may.guong()`):** nhòe bóng bằng cách lệch theo khung phụ thì 16 khung phụ hiện thành từng vệt lặp. Phải lấy 6 mẫu mỗi điểm ảnh, lệch theo nhiễu từng điểm. Máy đứng xa 22 mét, ống kính hẹp (42 độ) thì cổng và quầy mới lọt khung dọc.
- **Phông mới phải khai trong `dung-phim.yml` (02/01):** thư mục `phong/` không lên kho, máy Mac chỉ có phông được tải ở bước Cài. Hiện có `dela` và `bevietnam-900`. Dùng phông khác mà quên thêm thì cả 5 máy hỏng ngay từ khung đầu.
- **Cảnh mất điện, có điện (02/01):** không nháy cả khung hình nhanh hơn 3 lần mỗi giây, vừa bị máy kiểm báo chớp vừa hại mắt người nhạy sáng. Cho tối dần một lần, rồi sáng lại theo ba nấc mượt. Bảng hiệu đổi mặt thì lật dẹt rồi bung ra, đừng thay phụt.
- **Nori chấm tập 2 (8/10, 02/01):** đứng dậy dưới 0,3 giây nhìn như cắt cảnh, cho ít nhất 0,5 giây có lấy đà. Cú giả vờ thua phải có dấu hiệu cố ý (liếc mắt, nhếch mép) ngay lúc đó, đừng đợi kết quả mới gỡ.
- **Lia máy dọc (ngửa lên rồi cảnh sau hiện từ dưới):** trời đỉnh và trời đáy khác màu nên đúng chỗ nối bị nhảy màu, máy báo giật. Kéo trời về một màu chung quanh chỗ nối, thêm vệt tốc độ; góc lia không để máy ngửa quá 90 độ, sẽ xoáy. (phim Hành tinh, 02/01)
- **Sửa cảnh xong phải chạy `goi.sh` rồi mới đo**, không thì đo nhầm bản cũ.
- **"Card đồ họa sập 4 lần ở khung N"**: dựng bù bằng Mac sẽ sập lại đúng khung đó (đã thử, 2 đời macOS đều sập ở khung 1627 của Chợ đêm, chưa rõ nguyên nhân). Dựng thử khung đó ở máy này, ra bình thường thì bù bằng máy thường: `"loai":"thuong"`, kèm `bu` và `tu_luot` của lượt đầu. Nhánh `dung-tam` lúc đó vẫn là bản CŨ: **đọc kết quả báo xong hay hỏng trước khi tải phim**. (02/01)

## Cảnh trong phòng, đèn dây (02/01, du-an/goc-chill.js)
- Đèn dây sáng quá là cháy trắng cả phông: để đèn điểm cách tường ít nhất 3 đơn vị, ánh hắt lên vải vẽ sẵn bằng vân (`emissiveMap`, `channel=1`), đừng tăng cường độ đèn.
- Áo quần phủ lên gò: đi từng bước theo mặt dốc, đừng chiếu thẳng xuống, không thì chữ và sọc bị kéo giãn.
- Màn hình điện thoại trong cảnh: dựng trước góc máy của điện thoại (`seek(1)`), lưu `anh/goc-chill.jpg`, rồi mới dựng cảnh chính. Chữ trên màn hình đặt ở nền trống, không đè lên áo nhân vật.

## Rút ra từ "Góc chill giả trân" (02/01)
- Nước trong ly: tô đầy thành ly rồi cắt theo một mặt phẳng ngang của thế giới (`mNuoc`, `mucNuoc` trong `goc-chill.js`), nghiêng ly thì nước vẫn phẳng. Đừng làm khối nước cứng.
- Màn hình điện thoại chiếu trực tiếp cảnh: vẽ vào `RenderTarget` một lần mỗi khung, hạ màu vật liệu còn khoảng 0,65 cho khỏi cháy.
- Đoạn nhân vật tỉnh bơ không nhúc nhích quá 1 giây phải có một vật nhỏ chuyển động (con ruồi), không thì nhìn như phim đứng.
- `kiem.py` báo "đứng hình 1" đúng đỉnh cú chớp mắt trong cảnh tối là báo nhầm; tìm đúng khung rồi mới kết luận.
- Đừng đặt tên hàm `H` trong file cảnh: trùng hàm khối hộp, báo "before initialization".
- Nháp cả phim trên máy này quá chậm (khoảng 1 khung mỗi giây). Xem khung lẻ ở đây, dựng cả phim trên 5 máy Mac mất khoảng 3 phút.
- **Phim nối vòng dùng `kenh`:** mỗi kênh bị đổi giữa phim phải có mốc trả về giá trị đầu, trước khi hết phim hơn 1 giây. Quên một kênh (`sq` trong `led-hai.js`) là nhân vật giật ở mối nối. Đừng đoán kênh nào: chép đoạn `lechVong` trong `led-hai.js`, chạy `dung.js --e`, danh sách phải rỗng rồi mới đẩy lên máy dựng. Đổi hình trên màn hình trong cảnh thì phóng to hoặc khép vòng 0,2 tới 0,4 giây, đừng đổi trong một khung.

## Clip khung chat "Nhắn tên nào, màn hình lên tên đó" (02/01), thư mục `clip-chat/`
Quảng cáo nền LED dựng bằng trang web, không cần máy dựng 3D. 1) `ghep-genz.py` ra ba phim với ba tên đùa (không dùng tên công ty thật). 2) `ffmpeg -t 6.8 -vf scale=1004:564` tách thành `1-001.jpg`... 3) `node clip-chat/dung.js <hình> <ra>` khoảng 2 phút cho 960 khung, `--s` để dựng lại đúng mấy khung vừa sửa. 4) `python3 clip-chat/nhac.py <lap.wav> a.wav`, rồi `am.sh`, ghép 60 hình mỗi giây, `kiem-het.sh`.
- Đổi tên, đổi câu trả lời: hai mảng `K`, `L` ở đầu `clip.html`. Tên trong khung chat phải **y hệt** tên trên màn LED.
- Phim 30 hình đặt trong clip 60 hình thì khung lẻ phải trộn hai hình, không thì máy kiểm báo đứng hình.
- Ô trả lời đổi từ ba chấm sang chữ phải nở bề ngang từ từ, nhảy thẳng là bị báo giật.

### Mẫu chuẩn từ 02/01 (chủ kênh chốt): tiêu đề trên, màn hình giữa, khung chat dưới
Mỗi clip sau sửa **hai lỗi nặng nhất** của clip trước và thêm **một** cách mới. Cảnh 3D chỉ dựng khung ngang 1032x780 (nhanh hơn cả khung dọc), rồi `TRANG=<tên> node clip-chat/dung.js` ghép vào khung chat.

| Clip | Lỗi thấy được sau khi xem | Sửa ở clip sau |
|---|---|---|
| 1. Nhắn tên nào, màn hình lên tên đó | (1) 2 giây đầu chưa có trò gì; (2) tên trên màn LED nhỏ, máy quay đứng im; (3) ba lượt giống hệt nhau, không có cú lật; (4) Bé Dê chỉ là cái ảnh đại diện; (5) giấy bay che tiêu đề; (6) giá chỉ hiện 2,5 giây cuối | 1, 2, 3, 4, 5 |
| 2. Tin nhắn nói xạo, màn hình nói thật (`du-an/su-that.js`, `clip-chat/su-that.html`) | (1) từ giây 12 tới 15 sếp nằm một góc, ít chuyện; (2) ba cảnh cùng một phòng, cùng một góc nhìn; (3) tờ lịch bị cắt mất chữ thứ Hai; (4) tiếng mới đo bằng máy, chưa ai nghe | 1, 2 |
| 3. Mặc áo mẹ mua, tưởng cả lớp nhìn (`du-an/ao-me-mua.js`, `clip-chat/ao-me-mua.html`) | Mới: nắp đầu mở, Bé Dê chui vào. Chờ chủ kênh chấm | |

Cách mới ở clip 2: màn hình là cảnh 3D có diễn, khung đầu đã có đủ trò, câu cuối dẫn lại đúng câu đầu.
- Ghép 960 khung mất khoảng 2 phút 30 giây ở máy này: chạy nền, đừng đặt giới hạn 2 phút. Bị cắt ngang thì chạy lại, chỉ dựng khung thiếu.
- Tin mới đẩy tin cũ lên phải vào và ra êm (`em`), đẩy giật ngay khung đầu thì máy kiểm báo giật.
- Tiếng: `python3 nhac-su-that.py su-kien.json a.wav .95`, số cuối là độ lệch giữa cảnh 3D và clip.
- Mền đắp hai gò chân đều nhau nhìn thành cái quần: dùng một gò rộng, hai bàn chân lệch nhau ở cuối giường.
- Đồ có ngày giờ trong cảnh (lịch, đồng hồ) phải hợp chuyện: đi làm trễ thì lịch là thứ Hai, đồng hồ 12 giờ.

## Phim 2D nét đậm có lồng tiếng (`marketing/video-2d/`, từ 02/01, chủ kênh gửi clip mẫu, chờ chấm)
Không cần máy Mac: 2610 khung 1080x1920 dựng ngay trên máy này khoảng 2 phút, đóng phim 1 phút.
1. Thu mỗi câu 4 bản bằng VieNeu, cho whisper chép lại, lấy bản giống lời nhất, ghi vào `chon.json`.
2. `python3 lo-mic-tieng.py <thư mục thu> thoai.wav` sinh `lo-mic/thoai.js` (giờ từng từ, độ mở miệng). Hình, phụ đề, tiếng động đều bám file này, đổi lời thì mọi thứ tự dời theo.
3. `python3 lo-mic-nhac.py thoai.wav tho.wav`, rồi `am.sh`. Nhạc tự nhường khi có thoại.
4. Xem tĩnh: `node dung.js lo-mic <ra> --s 1,5,9`. Dựng đủ: `node dung.js lo-mic <ra>`. Đóng: `sh dong.sh <ra> am.wav phim.mp4`.
- Giọng Quang Sơn bị máy nghe nhầm "biết la" thành "biết lắm": Gà Cồ dùng Thái Sơn. Chọn giọng theo điểm chép lại, không theo cảm tính.
- Kéo cao giọng trên 3 nửa cung kèm tăng tốc là khó nghe: Chíp để 2,5 và 1,08.
- Một khung đứng quá 5 giây là chán: cho máy quay lại gần đúng thứ đang được nhắc tên.
- Hai nhân vật cùng loại trong một khung phải khác màu (mic dưới vàng, mic sau tím).
- `kiem-het.sh` sẽ báo giật và khung đen ở chỗ cắt cảnh cố ý: soi bằng mắt các giây nó chỉ rồi mới kết luận.
- Dựng lại một đoạn: nối cứng khung cũ còn đúng sang thư mục mới, máy chỉ vẽ khung thiếu.
- Lời thoại đọc lên phải kiểm nghĩa bóng: đã bỏ câu "chọc lại cái lỗ đó".
- **Raphael phác khung trước, Claude dựng theo** (chủ kênh nhắc 02/01). Giải thích bằng đồ vật ai cũng biết (phở với hành), không dùng tên bộ phận máy.
- Giọng: chỉ dùng giọng miền Nam (Adam, Thái Sơn, Đức Trí, Minh Triết, Mỹ Duyên, Thục Đoan, Thùy Dung, Kim Thanh). **Trúc Ly là giọng Bắc.** Nhắm khoảng 5 tiếng mỗi giây, cắt bớt khoảng lặng giữa câu. Không bẻ dạng sóng, không `loudnorm` từng câu ngắn: nghe gắt.
- Lời thoại: hội bạn thân mày tao, cà khịa nhau (chủ kênh chốt 02/01). Giọng bản 2: Gà = Adam, Vịt = Thục Đoan, Dê = Đức Trí, Mic = Mỹ Duyên, Chíp = Minh Triết, Má = Kim Thanh; chỉnh bằng `giong-muot.py`.
- **Ảnh 3D giống thật (Blender, `marketing/video-blender/`, 02/01):** mặt kính phẳng hắt nguyên tấm đèn thành miếng trắng, dùng chất trong suốt thay vì kính; lỗ nhỏ phải tối và có lưới mới ra cái lỗ; mỗi cảnh một nhãn, cảnh mở đầu cận đúng vật đang hỏi; cho Raphael soi trước khi gửi chủ kênh.
