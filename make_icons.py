"""Рисует иконки приложения: 180 (iOS), 192 и 512 для manifest."""
import os

from PIL import Image, ImageDraw

OUT = os.path.dirname(os.path.abspath(__file__))
BG_TOP, BG_BOTTOM = (0, 196, 187), (2, 152, 158)


def rounded_gradient(size):
    img = Image.new("RGB", (size, size))
    px = img.load()
    for y in range(size):
        for x in range(size):
            t = (x + y) / (2 * (size - 1))
            px[x, y] = tuple(int(BG_TOP[i] + (BG_BOTTOM[i] - BG_TOP[i]) * t) for i in range(3))
    return img


def draw_note(size):
    scale = size / 512
    img = rounded_gradient(size)
    d = ImageDraw.Draw(img)

    # лист бумаги
    x0, y0, x1, y1 = int(150 * scale), int(110 * scale), int(362 * scale), int(402 * scale)
    r = int(34 * scale)
    d.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=(255, 255, 255))

    # строки текста
    line_w = [int(150 * scale), int(120 * scale), int(140 * scale)]
    y = y0 + int(74 * scale)
    for w in line_w:
        d.rounded_rectangle(
            [x0 + int(36 * scale), y, x0 + int(36 * scale) + w, y + int(22 * scale)],
            radius=int(11 * scale),
            fill=(34, 34, 34) if y == y0 + int(74 * scale) else (200, 205, 203),
        )
        y += int(46 * scale)

    # акцентная точка
    cx, cy, rr = x1 - int(20 * scale), y0 + int(20 * scale), int(0)
    return img


for size in (180, 192, 512):
    img = draw_note(size)
    img.save(os.path.join(OUT, f"icon-{size}.png"), "PNG", optimize=True)

print("icons written:", ", ".join(f"icon-{s}.png" for s in (180, 192, 512)))
