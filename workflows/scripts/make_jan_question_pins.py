"""Ten question pins, January 1 to 10, 2027. Same frame as the name print series."""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
OUT = os.path.join(ROOT, "assets", "pins", "jan-2027-questions")
W, H = 1200, 1500
BG, GOLD, TERRA, CREAM = (13, 13, 13), (201, 168, 76), (193, 89, 60), (245, 240, 232)

def font(size, bold=False):
    return ImageFont.truetype(os.path.join(ROOT, "assets", "fonts", "Cinzel-%s.ttf" % ("Bold" if bold else "Regular")), size)

PINS = [
    ("01-el-roi", "Who gave God a name when she believed no one was watching?"),
    ("02-yahweh-rapha", "What turned sweet just before God called Himself your healer?"),
    ("03-yahweh-nissi", "Was this banner raised before the battle was won, or after?"),
    ("04-yahweh-shalom", "What was Gideon doing when God first found him?"),
    ("05-yahweh-shammah", "What is the name of the rebuilt city in Ezekiel's vision?"),
    ("06-el-olam", "What did Abraham plant before he called on God?"),
    ("07-el-shaddai", "Which name did God give Abram before an impossible promise?"),
    ("08-yahweh-sabaoth", "What does God command that you cannot see?"),
    ("09-el-gibbor", "A child was promised. Which of His titles speaks of might?"),
    ("10-attiq-yomin", "What was Daniel watching rise and fall when he saw God seated?"),
]

def wrap(d, text, f, width):
    lines = [""]
    for word in text.split():
        trial = (lines[-1] + " " + word).strip()
        if d.textlength(trial, font=f) <= width:
            lines[-1] = trial
        else:
            lines.append(word)
    return lines

def divider(d, y):
    d.line([(510, y), (571, y)], fill=GOLD, width=2)
    d.line([(629, y), (690, y)], fill=GOLD, width=2)
    d.polygon([(600, y - 8), (608, y), (600, y + 8), (592, y)], fill=GOLD)

os.makedirs(OUT, exist_ok=True)
for slug, question in PINS:
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.rectangle([48, 48, W - 49, H - 49], outline=GOLD, width=2)
    divider(d, 200)
    divider(d, H - 170)
    f = font(78)
    lines, width = wrap(d, question, f, 940), 940
    while len(wrap(d, question, f, width - 10)) == len(lines):  # even out the lines
        width -= 10
    lines = wrap(d, question, f, width)
    y = 660 - len(lines) * 116 // 2
    for line in lines:
        d.text((600, y + 58), line, font=f, fill=CREAM, anchor="mm")
        y += 116
    d.line([(462, y + 70), (738, y + 70)], fill=TERRA, width=3)
    cta, cf = "TAP FOR THE ANSWER", font(46, True)
    half = d.textlength(cta, font=cf) / 2 + 48
    d.rectangle([600 - half, 1090, 600 + half, 1198], outline=GOLD, width=3)
    d.text((600, 1145), cta, font=cf, fill=GOLD, anchor="mm")
    d.text((600, H - 100), "SANCTUARY GRACE", font=font(30), fill=GOLD, anchor="mm")
    im.save(os.path.join(OUT, slug + ".jpg"), quality=93)
print(len(PINS), "pins written")
