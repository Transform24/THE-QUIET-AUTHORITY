"""Ten January pins and their answer page (i-am.html). Question on the pin, answer only on the page.
Run from the repo root:  KJV=<dir of aruljohn/Bible-kjv json> FONTS=<dir of @fontsource packages> python3 workflows/scripts/make_jan_iam_pins.py"""
import csv, datetime as dt, html, json, os
from PIL import Image, ImageDraw, ImageFont

K, F = os.environ["KJV"], os.environ["FONTS"]
def v(r):
    b, cv = r.rsplit(" ", 1); c, n = cv.split(":")
    d = json.load(open(f"{K}/{b.replace(' ', '')}.json"))
    ch = next(x for x in d["chapters"] if str(x["chapter"]) == c)
    return next(x for x in ch["verses"] if str(x["verse"]) == n)["text"]

S, H = "JESUS SAID, I AM", "THE HOLY SPIRIT"
# slug, head, title, verse on pin, question, answer, answer refs
P = [
 ("bread", S, "THE BREAD OF LIFE", "John 6:35", "Why did God send the manna only one day at a time?",
  "To prove them, to see whether they would walk in His law. The manna taught them to come to Him again every morning.", ["Exodus 16:4"]),
 ("light", S, "THE LIGHT OF THE WORLD", "John 8:12", "There was light before there was a sun. On which day did God make the sun?",
  "The fourth day. Light came on the first day, when God spoke, before there was any sun to carry it.", ["Genesis 1:3", "Genesis 1:16", "Genesis 1:19"]),
 ("door", S, "THE DOOR", "John 10:9", "Noah built the ark. Who shut the door?",
  "The LORD shut him in. Noah built it, but God closed it.", ["Genesis 7:16"]),
 ("shepherd", S, "THE GOOD SHEPHERD", "John 10:11", "A lion took something from young David\u2019s flock. What did David do?",
  "He went after it and took the lamb out of the lion\u2019s mouth.", ["1 Samuel 17:34", "1 Samuel 17:35"]),
 ("resurrection", S, "THE RESURRECTION AND THE LIFE", "John 11:25", "How long had Lazarus been in the grave when Jesus came?",
  "Four days. Jesus still called him by name, and he came out.", ["John 11:17", "John 11:43"]),
 ("way", S, "THE WAY, THE TRUTH, AND THE LIFE", "John 14:6", "What was torn so that you could come in?",
  "The veil of the temple, torn from the top to the bottom. The way in is open.", ["Matthew 27:51", "Hebrews 10:19", "Hebrews 10:20"]),
 ("vine", S, "THE TRUE VINE", "John 15:1", "God planted a vineyard. What did He look for, and what did He find?",
  "He looked for grapes and found wild grapes. Jesus is the true vine, and fruit comes from staying in Him.", ["Isaiah 5:2"]),
 ("comforter", H, "THE COMFORTER", "John 14:16", "Jesus promised another Comforter. Who is our advocate with the Father?",
  "Jesus Christ the righteous. He speaks for you, and He sent the Comforter to be with you.", ["1 John 2:1"]),
 ("truth", H, "THE SPIRIT OF TRUTH", "John 14:17", "The Spirit of truth does not speak of Himself. So what does He speak?",
  "Whatever He hears. He guides you into all truth and shows you things to come.", ["John 16:13"]),
 ("adoption", H, "THE SPIRIT OF ADOPTION", "Ephesians 1:5", "What two words does the Spirit of adoption teach you to cry?",
  "Abba, Father. You come to God as His child.", ["Romans 8:15"]),
]
GOLD, CREAM, TERRA, BG = (201,168,76), (245,240,232), (193,89,60), (13,13,13)
def font(fam, w, s, st="normal"):
    return ImageFont.truetype(f"{F}/{fam}/package/files/{fam}-latin-{w}-{st}.woff", s)
def wrap(d, t, f, w):
    out = [""]
    for word in t.split():
        s = (out[-1] + " " + word).strip()
        if d.textlength(s, font=f) <= w: out[-1] = s
        else: out.append(word)
    return out
def block(d, y, t, f, fill, lh, w=840):
    for l in wrap(d, t, f, w):
        d.text((500, y), l, font=f, fill=fill, anchor="ma"); y += lh
    return y
os.makedirs("assets/pins/jan-2027", exist_ok=True)
for f in os.listdir("assets/pins/jan-2027"): os.remove("assets/pins/jan-2027/" + f)
for slug, head, title, ref, q, ans, refs in P:
    im = Image.new("RGB", (1000,1500), BG); d = ImageDraw.Draw(im)
    d.rectangle([34,34,965,1465], outline=GOLD, width=2)
    block(d, 90, head, font("cinzel",600,32), CREAM, 40)
    y = block(d, 160, title, font("cinzel",600,62), GOLD, 76, 860) + 18
    y = block(d, y, "\u201c" + v(ref).rstrip(":;,") + "\u201d", font("cormorant-garamond",400,34,"italic"), CREAM, 43, 800) + 10
    y = block(d, y, ref.upper() + " (KJV)", font("cinzel",400,22), GOLD, 30)
    d.line([360, y+30, 640, y+30], fill=GOLD, width=2)
    qf = font("cormorant-garamond",600,88); lines = wrap(d, q, qf, 840)
    top, bottom = y + 70, 1180
    assert len(lines)*96 <= bottom-top, (slug, len(lines))
    block(d, top + (bottom-top-len(lines)*96)//2, q, qf, CREAM, 96)
    d.rounded_rectangle([170,1215,830,1335], radius=60, fill=TERRA)
    d.text((500,1275), "TAP FOR THE ANSWER", font=font("cinzel",600,38), fill=CREAM, anchor="mm")
    block(d, 1385, "SANCTUARY-GRACE.COM", font("cinzel",400,26), GOLD, 30)
    im.save(f"assets/pins/jan-2027/{slug}.jpg", quality=92)

e = html.escape
BUY = "https://buy.stripe.com/bJecN5dVu6G50Es2AicQU0H"
secs = ""
for slug, head, title, ref, q, ans, refs in P:
    quotes = "".join(f'<blockquote>\u201c{e(v(r).rstrip(":;,"))}\u201d<cite>{r} (KJV)</cite></blockquote>' for r in refs)
    secs += f'<section id="{slug}"><p class="tag">{title.title().replace(" Of "," of ").replace(" The "," the ").replace(" And "," and ")}</p><h2>{e(q)}</h2><p class="ans">{e(ans)}</p>{quotes}<a class="more" href="#book">Get the book &darr;</a></section>\n'
open("i-am.html","w").write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Go and See: The Answers | Sanctuary Grace Ministry</title>
<meta name="description" content="Answers from the King James Bible about the I AM sayings of Jesus and the Holy Spirit.">
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600&family=Cormorant+Garamond:ital,wght@0,400;0,600;1,400&family=Jost:wght@400;500&display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#0d0d0d;color:#F5F0E8;font-family:Jost,sans-serif;line-height:1.6;text-align:center}}
main{{max-width:640px;margin:0 auto;padding:36px 20px}}
h1,h2,blockquote{{font-family:'Cormorant Garamond',serif}}
h1{{color:#C9A84C;font-size:2.4rem;margin:0}}h2{{font-size:1.9rem;line-height:1.2;margin:6px 0 14px}}
section{{border-top:1px solid #C9A84C55;padding:34px 0;scroll-margin-top:8px}}
.tag,cite{{font-family:Cinzel,serif;color:#C9A84C;font-size:.8rem;letter-spacing:.12em;text-transform:uppercase;font-style:normal}}
.ans{{font-size:1.15rem}}blockquote{{font-style:italic;font-size:1.3rem;margin:18px 0}}cite{{display:block;margin-top:6px}}
a.more{{color:#C9A84C}}
#book{{border:2px solid #C1593C;padding:30px 20px;scroll-margin-top:8px}}
a.buy{{display:inline-block;background:#C1593C;color:#F5F0E8;text-decoration:none;font-family:Cinzel,serif;padding:16px 32px;border-radius:40px}}
footer{{font-size:.8rem;padding:30px 0}}footer a{{color:#C9A84C}}
</style></head><body><main>
<p class="tag">Sanctuary Grace Ministry</p><h1>Go and See</h1><p>You tapped for the answer. Here it is, from the King James Bible.</p>
{secs}<section id="book"><h2>Keep going: The Names &amp; Attributes of God</h2>
<p>Thirty-five names with a prayer for each, plus the seven I AM sayings, the Comforter, and the gifts and fruit of the Spirit. PDF download, $17.99.</p>
<a class="buy" href="{BUY}">Get The Book, $17.99</a></section>
<footer><a href="https://sanctuary-grace.com">sanctuary-grace.com</a></footer>
</main></body></html>
''')

p = "content-ops/pin-feed/schedule.csv"
rows = list(csv.DictReader(open(p, newline=""))); keys = list(rows[0])
rows = [r for r in rows if "/pins/jan-2027/" not in r["Media URL"]]
for i, (slug, head, title, ref, q, ans, refs) in enumerate(P):
    when = dt.datetime(2027,1,2,1) + dt.timedelta(days=i)   # 8pm Eastern, Jan 1 to 10
    rows.append({"Title": q[:100], "Media URL": f"https://sanctuary-grace.com/assets/pins/jan-2027/{slug}.jpg",
      "Pinterest board": "He Told Us His Name | Hebrew Names of God", "Thumbnail": "",
      "Description": f"{q} Tap for the answer from the King James Bible.",
      "Link": f"https://sanctuary-grace.com/i-am.html#{slug}", "Publish date": when.isoformat(), "Keywords": ""})
with open(p, "w", newline="") as f:
    w = csv.DictWriter(f, keys, lineterminator="\n"); w.writeheader(); w.writerows(rows)
