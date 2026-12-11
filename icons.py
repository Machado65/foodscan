"""Draws the FoodScan barbell icon (the design added inside the app on 2026-12-11) as PNGs."""
from PIL import Image, ImageDraw
BG = '#121212'
PARTS = [  # x, y, w, h, radius, colour on a 180 grid
    (18, 86, 144, 8, 2, '#aaa9a4'),
    (66, 76, 7, 28, 2, '#c9c8c3'), (107, 76, 7, 28, 2, '#c9c8c3'),
    (49, 48, 15, 84, 3, '#fb4934'), (116, 48, 15, 84, 3, '#fb4934'),
    (35, 60, 12, 60, 3, '#e53f2b'), (133, 60, 12, 60, 3, '#e53f2b'),
]
def draw(size, scale=1.0, out=''):
    S = size * 4; k = S / 180 * scale; o = S / 2 - 90 * k
    im = Image.new('RGB', (S, S), BG); d = ImageDraw.Draw(im)
    for x, y, w, h, r, c in PARTS:
        d.rounded_rectangle([o + x * k, o + y * k, o + (x + w) * k, o + (y + h) * k], radius=r * k, fill=c)
    im.resize((size, size), Image.LANCZOS).save(out, optimize=True)
draw(192, 1.0, 'icon-192.png'); draw(512, 1.0, 'icon-512.png'); draw(180, 1.0, 'icon-180.png')
# Android crops app icons to a circle or squircle: keep the barbell inside the safe zone
draw(512, .78, 'icon-maskable-512.png'); draw(192, .78, 'icon-maskable-192.png')
