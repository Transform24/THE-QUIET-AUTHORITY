#!/usr/bin/env python3
"""Framed wall-art mockup pin (1000x1500) from a 4800x6000 print file.
Usage: make-mockup-pin.py <art.jpg> "<NAME>" <out.png>
Brand colors only: black #0d0d0d, gold #C9A84C, cream #F5F0E8."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
art, name, out = sys.argv[1], sys.argv[2], sys.argv[3]
W, H = 1000, 1500
BLACK, GOLD, CREAM = (13, 13, 13), (201, 168, 76), (245, 240, 232)
F = "assets/fonts/Cinzel-Bold.ttf"; FR = "assets/fonts/Cinzel-Regular.ttf"
img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)
# wall: soft cream with subtle floor band
d.rectangle([0, 1180, W, H], fill=(226, 218, 204))
# frame
fw, fh = 560, 700
fx, fy = (W - fw) // 2, 190
shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(shadow).rectangle([fx + 14, fy + 18, fx + fw + 14, fy + fh + 18], fill=(0, 0, 0, 90))
img.paste(shadow.filter(ImageFilter.GaussianBlur(14)), (0, 0), shadow.filter(ImageFilter.GaussianBlur(14)))
d = ImageDraw.Draw(img)
d.rectangle([fx - 22, fy - 22, fx + fw + 22, fy + fh + 22], fill=GOLD)
d.rectangle([fx - 12, fy - 12, fx + fw + 12, fy + fh + 12], fill=BLACK)
d.rectangle([fx - 6, fy - 6, fx + fw + 6, fy + fh + 6], fill=CREAM)
a = Image.open(art).convert("RGB").resize((fw, fh), Image.LANCZOS)
img.paste(a, (fx, fy))
def center(text, y, font, fill):
    w = d.textlength(text, font=font)
    d.text(((W - w) / 2, y), text, font=font, fill=fill)
center("INSTANT DOWNLOAD", 70, ImageFont.truetype(F, 34), BLACK)
center(name.upper(), 1000, ImageFont.truetype(F, 40), BLACK)
d.rectangle([0, 1250, W, H], fill=BLACK)
center("ALL 21 NAMES OF GOD", 1290, ImageFont.truetype(F, 54), GOLD)
center("PRINTABLE WALL ART  |  $67", 1362, ImageFont.truetype(F, 40), CREAM)
center("Print at 8x10, 11x14 or 16x20", 1425, ImageFont.truetype(FR, 28), CREAM)
img.save(out)
