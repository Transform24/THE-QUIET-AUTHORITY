# Builds all 11 Names pins from pins.json. One CTA line for every pin. Run from repo root.
import json, os
from PIL import Image, ImageDraw, ImageFont
R='/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf'
H='content-ops/03_pinterest_pins/names-of-jesus/'
cfg=json.load(open(H+'pins.json')); out='assets/pins/names-dec-2026/v2/'; os.makedirs(out,exist_ok=True)
for p in cfg['pins']:
    im=Image.open('assets/triune-names/'+p['art']).convert('RGB'); d=ImageDraw.Draw(im)
    f=ImageFont.truetype(R,40); t=cfg['cta']; w=d.textlength(t,font=f)
    d.rectangle([600-w/2-36,1110,600+w/2+36,1200],outline=(201,168,76),width=2)
    d.text((600-w/2,1132),t,font=f,fill=(245,240,232))
    im.save(f"{out}{p['n']:02d}.jpg",quality=88)
print('ok',len(cfg['pins']))
