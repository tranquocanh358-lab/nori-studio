"""Tạo poster sản phẩm 4:5. Cần Pillow >= 9.1, DejaVu Sans và Noto Serif."""
import argparse
from math import cos, pi, sin
from pathlib import Path
from unicodedata import normalize

from PIL import Image, ImageDraw, ImageFont, ImageOps


SIZE = (1080, 1350)
BOLD = "DejaVuSans-Bold.ttf"
SERIF = "NotoSerif-Bold.ttf"
RUST = "#A03B1C"
INK = "#382017"
PAPER = "#FFF6E7"


def line(draw, text, face, size, x, y, width, color, align="l"):
    """Co chữ theo chiều rộng và căn giữa theo chiều cao thực có dấu."""
    text = normalize("NFC", " ".join(text.split()))
    if not text:
        return
    for px in range(size, 19, -1):
        font = ImageFont.truetype(face, px)
        left, top, right, bottom = font.getbbox(text)
        if right - left <= width:
            offset = (left + right) // 2 if align == "center" else left
            draw.text((x - offset, y - (top + bottom) // 2), text, color, font)
            return
    raise ValueError(f"Nội dung quá dài, vui lòng rút gọn «{text[:32]}…»")


def watermark(image):
    label = "TRẠM 0 ĐỒNG • BẢN XEM TRƯỚC"
    font = ImageFont.truetype(BOLD, 23)
    stamp = Image.new("RGBA", (round(font.getlength(label)) + 12, 54))
    ImageDraw.Draw(stamp).text(
        (6, 27), label, font=font, anchor="lm", fill=(255, 255, 255, 100),
        stroke_width=1, stroke_fill=(40, 20, 10, 70),
    )
    stamp = stamp.rotate(24, Image.Resampling.BICUBIC, expand=True)
    for row, y in enumerate(range(-100, image.height, 240)):
        for x in range(-460 + 230 * (row % 2), image.width, 460):
            image.paste(stamp, (x, y), stamp)


def poster(args):
    with Image.open(args.source) as source:
        photo = ImageOps.exif_transpose(source).convert("RGBA")
        photo = ImageOps.fit(photo, (1080, 912), Image.Resampling.LANCZOS)
    image = Image.new("RGB", SIZE, PAPER)
    image.paste(photo, (0, 0), photo)
    draw = ImageDraw.Draw(image)
    for ray in range(16):
        angle = ray * pi / 8
        draw.line([(94 + r * cos(angle), 1000 + r * sin(angle))
                   for r in (8, 27)], RUST, 4)
    line(draw, args.shop.upper(), BOLD, 30, 143, 1000, 510, RUST)
    if args.price.strip():
        draw.rounded_rectangle((687, 956, 1010, 1044), radius=44, fill=RUST)
        line(draw, args.price, BOLD, 40, 849, 1000, 265, PAPER, "center")
    draw.line((70, 1078, 1010, 1078), "#CCA88D", 2)
    line(draw, args.title, SERIF, 96, 70, 1170 if args.subtitle else 1200, 940, INK)
    line(draw, args.subtitle, "DejaVuSans.ttf", 36, 73, 1276, 934, INK)
    if not args.clean:
        watermark(image)
    return image


def main():
    parser = argparse.ArgumentParser(description="Tạo poster PNG 1080 × 1350 có dấu xem trước.")
    parser.add_argument("source", type=Path, help="Ảnh sản phẩm")
    parser.add_argument("output", type=Path, help="Tệp PNG đích")
    parser.add_argument("--title", required=True, help="Tên sản phẩm")
    parser.add_argument("--subtitle", default="", help="Mô tả ngắn")
    parser.add_argument("--price", default="", help="Giá hiển thị, gồm đơn vị")
    parser.add_argument("--shop", default="", help="Tên cửa hàng")
    parser.add_argument("--clean", action="store_true", help="Xuất bản không có dấu xem trước")
    args = parser.parse_args()
    if not args.title.strip():
        parser.error("Cần nhập tên sản phẩm.")
    if args.output.suffix.lower() != ".png":
        parser.error("Tệp đích cần có đuôi .png")
    try:
        if args.output.exists() and args.output.samefile(args.source):
            parser.error("Không được ghi đè ảnh gốc.")
        poster(args).save(args.output, format="PNG")
    except (OSError, ValueError, Image.DecompressionBombError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
