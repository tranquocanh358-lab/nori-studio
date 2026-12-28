/* TẤT CẢ GIÁ VÀ LINK NẰM Ở ĐÂY — sửa file này là cả trang đổi theo.

   GẮN LINK HOA HỒNG (chỉ sau khi được duyệt affiliate):
   1. Dán link vào  aff: "https://..."
   2. Tự dùng công cụ đó thật, rồi ghi ngày vào  tested: "2027-01-15"
   Thiếu một trong hai thì nút vẫn mở link chính thức bình thường, không gắn hoa hồng.
   Khi đủ cả hai, trang tự hiện chữ "link có hoa hồng" cạnh nút và gắn rel="sponsored".

   MỖI THÁNG: mở lại từng trang trong  src,  sửa giá, rồi đổi CHECKED. */
const CHECKED = "27/12/2026";

const LINKS = {
  loyverse: { name: "Loyverse",  url: "https://loyverse.com/pricing",                 aff: "", tested: "" },
  sapo6870: { name: "Sapo 6870", url: "https://www.sapo.vn/sapo-6870.html",           aff: "", tested: "" },
  sapo:     { name: "Sapo",      url: "https://www.sapo.vn/bang-gia.html",            aff: "", tested: "" },
  posapp:   { name: "PosApp",    url: "https://posapp.vn/phi-dich-vu",                aff: "", tested: "" },
  kiotviet: { name: "KiotViet",  url: "https://www.kiotviet.vn/phi-dich-vu",          aff: "", tested: "" },
  ladipage: { name: "LadiPage",  url: "https://ladipage.vn/banggia",                  aff: "https://ladipage.vn/?ref=donghequan", tested: "2026-12-28" },
  azdigi:   { name: "AZDIGI",    url: "https://azdigi.com/hosting-gia-re",            aff: "", tested: "" },
  hostinger:{ name: "Hostinger", url: "https://www.hostinger.com/vn/web-hosting",     aff: "", tested: "" },
  vietnix:  { name: "Vietnix",   url: "https://vietnix.vn/web-hosting/",              aff: "", tested: "" },
};

/* Giá năm, đơn vị đồng */
const PRICE = {
  pos_basic: 1800000, pos_start: 2640000, pos_inv: 2295000, pos_inv_quota: 10000, pos_inv_more: 570000, pos_inv_step: 5000, pos_inv_big: 5150000, pos_inv_big_quota: 50000,
  kv: [[3240000, 5000, "Hỗ trợ"], [3960000, 20000, "Chuyên nghiệp"], [5880000, 50000, "Cao cấp"]],
  sapo_start: 2040000, sapo_pro: 2988000,            // bán lẻ
  sapo_fnb_start: 2988000, sapo_fnb_pro: 4788000,     // nhà hàng, cafe: giá thường, không phải giá mua từ 2 năm
  s6870_quota: 2000,
  web_host: 348000, web_nori: 1990000,
  printer: 1520000, label: 1690000, scanner: 1100000, handheld: 4890000,
};

/* Số ví dụ khi mới mở trang, người dùng tự kéo lại */
const PRESET = {
  cafe: { orders: 60, ticket: 45,  team: 3, stock: false, label: "Quán cafe" },
  spa:  { orders: 6,  ticket: 350, team: 4, stock: false, label: "Spa, tiệm nail" },
  shop: { orders: 12, ticket: 250, team: 2, stock: true,  label: "Shop bán lẻ" },
};
