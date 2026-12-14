import sys; sys.path.insert(0,'/tmp/jesus')
from PIL import Image, ImageDraw, ImageFont
import names
LS='/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf'
def pin(key,out):
    im=Image.open(names.ART+key+'.png').convert('RGB'); d=ImageDraw.Draw(im)
    x0,y0,x1,y1=326,1116,874,1203
    d.rectangle([x0,y0,x1,y1],outline=(201,168,76),width=2)
    t='$7 PRINTABLE WALL ART'; f=ImageFont.truetype(LS,40)
    w=d.textlength(t,font=f); d.text(((x0+x1)/2-w/2,(y0+y1)/2-3),t,font=f,fill=(245,240,232),anchor='lm')
    im.save(out,quality=92)
for e in names.ENT: pin(e[0],f'/tmp/jesus/pin-{e[0]}.jpg')
