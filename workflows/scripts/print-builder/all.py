import sys; sys.path.insert(0,'/tmp/print'); sys.path.insert(0,'/tmp/jesus')
import run, build, build_jesus as bj
from PIL import Image
import os
run.HEBFONT['axes']=[700,100]
res={}
for e in bj.ENT:
    sp=run.getspec(e); old=build.FR; build.FR=bj.NOTO
    out=f'/tmp/jesus/{e[0]}.jpg'; build.build(sp,out); build.FR=old
    s=run.score(e,out); res[e[0]]=s
    im=Image.open(out); print(e[0],im.size,im.info.get('dpi'),round(os.path.getsize(out)/1e6,2),'MB',round(float(s[0]),2),int(s[1]))
# comparison sheet
W,H=500,625
sheet=Image.new('RGB',(W*6,H*4),(40,40,40))
for i,e in enumerate(bj.ENT):
    a=Image.open(bj.ART+e[0]+'.png').convert('RGB').resize((W,H),Image.LANCZOS)
    b=Image.open(f'/tmp/jesus/{e[0]}.jpg').resize((W,H),Image.LANCZOS)
    r=(i//3)*2; c=(i%3)*2
    sheet.paste(a,(c*W,r*H//2*0+ (i//3)*H)) if False else None
    col=(i%3)*2; row=i//3
    sheet.paste(a,(col*W,row*H)); sheet.paste(b,((col+1)*W,row*H))
sheet.resize((1800,1250)).save('/tmp/jesus/compare.png')
