"""Parda ka icon (tray, shortcut, exe) - PIL se banta hai, koi alag image file nahi chahiye."""
from PIL import Image, ImageDraw


def make_image(size=256, badge=None):
    s = size / 64.0
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((2 * s, 2 * s, 62 * s, 62 * s), radius=14 * s, fill=(43, 108, 255, 255))
    # khidki
    d.rounded_rectangle((14 * s, 14 * s, 50 * s, 50 * s), radius=4 * s, outline=(255, 255, 255, 255), width=max(1, int(3 * s)))
    # aadha parda (left side), sikuron ke saath
    d.rectangle((17 * s, 17 * s, 33 * s, 47 * s), fill=(255, 255, 255, 255))
    for x in (22, 27, 32):
        d.line((x * s, 17 * s, x * s, 47 * s), fill=(160, 190, 255, 255), width=max(1, int(1.6 * s)))
    # badge: a small dot bottom-right that shows whether Sharing Mode is on right now
    if badge in ("on", "off"):
        r = 13 * s
        cx, cy = 62 * s - r * 0.7, 62 * s - r * 0.7
        color = (111, 227, 154, 255) if badge == "on" else (120, 128, 140, 255)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=color, outline=(13, 16, 22, 255), width=max(1, int(2 * s)))
    return img


def save_ico(path):
    make_image(256).save(path, sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])


if __name__ == "__main__":
    import sys
    save_ico(sys.argv[1] if len(sys.argv) > 1 else "parda.ico")
