# Run from the repository root. Makes the pins, the schedule sheet and the approval sheets.
import csv, datetime as dt, re
from PIL import Image, ImageDraw, ImageFont
OUT='content-ops/03_pinterest_pins/names-35/'
C='assets/names-of-god/'; T='assets/triune-names/'
src=open(OUT+"names.py").read()
ns={'C':C,'T':T}
for v in 'FSH': exec(re.search(rf'^{v}=\[.*$',src,re.M)[0],ns)
allc=ns['F']+ns['S']+ns['H']; assert len(allc)==35
by={x[0]:x for x in allc}
GOLD=(201,168,76); CREAM=(245,240,232)
font=lambda s,st='Regular':ImageFont.truetype(f'/usr/share/fonts/truetype/liberation/LiberationSerif-{st}.ttf',s)
def center(d,y,t,f,fill): d.text((600-d.textlength(t,font=f)/2,y),t,font=f,fill=fill)
def box(d,y,t):
    f=font(40); w=d.textlength(t,font=f)
    d.rectangle([600-w/2-36,y,600+w/2+36,y+90],outline=GOLD,width=2); center(d,y+22,t,f,CREAM)
def name_pin(s,path):
    im=Image.open(by[s][4]).convert('RGB'); box(ImageDraw.Draw(im),1110,'$7 PRINTABLE WALL ART'); im.save(path)
def set_pin(path):
    im=Image.open(by['elohim'][4]).convert('RGB'); bg=im.getpixel((100,200))
    im=Image.new('RGB',(1200,1500),bg); d=ImageDraw.Draw(im)
    d.rectangle([48,48,1151,1451],outline=GOLD,width=2)
    center(d,100,'35 Names of God',font(84,'Italic'),GOLD)
    center(d,215,'FATHER  \u00b7  SON  \u00b7  HOLY SPIRIT',font(34),CREAM)
    for i,x in enumerate(allc):
        im.paste(Image.open(x[4]).convert('RGB').crop((60,440,1140,1010)).resize((216,114),Image.LANCZOS),(60+(i%5)*216,310+(i//5)*128))
    box(ImageDraw.Draw(im),1245,'ALL 35 PRINTABLE WALL ART, $67')
    center(ImageDraw.Draw(im),1385,'SANCTUARY GRACE',font(26),GOLD)
    im.save(path)
# Christmas names first, then the rest. Attiq Yomin is here because its Dec 22 9 AM pin failed.
order=['set35','immanuel','yeshua','seh','hadavar','kochav','attiq','elohim','shaddai','elyon','olam','roi','adonai','ehyeh','abba','gibbor','deot','qanna','cholelecha','jireh','rapha','nissi','mkaddesh','shalom','rohi','tsidkenu','shammah','hakodesh','haemet','chokmah','mishpat']
done_elsewhere={'shoshannat','gemulot','sabaoth','chavatzelet','goel'}
assert set(order)-{'set35'}==set(by)-done_elsewhere and len(order)==31
slots=[]
for day in range(24,32):
    hs=[9,13,17]+([] if day in (29,30) else [20])
    if day==24: hs=sorted(hs+[11])
    slots+=[dt.datetime(2026,12,day,h) for h in hs]
slots=slots[:31]; assert len(slots)==31
L='https://sanctuary-grace.com/printables.html?utm_source=pinterest&utm_medium=organic&utm_campaign=dec-test&utm_content='
SPEC='Digital download. No frame included. Instant download, 4800x6000 px at 300 DPI, prints at 8x10, 11x14 or 16x20. Nothing is shipped.'
rows=[]
for i,(s,when) in enumerate(zip(order,slots),1):
    fn=f'{i:02d}_{s}.png'
    if s=='set35':
        set_pin(OUT+fn); title='35 Names of God printable wall art, Father, Son and Holy Spirit, all 35 for $67'
        alt='Black and gold chart of 35 Hebrew Names of the Father, the Son and the Holy Spirit.'
        desc='35 Names of God, Father, Son and Holy Spirit, as printable wall art. All 35 for $67. '+SPEC
    else:
        _,n,m,r,_=by[s]; name_pin(s,OUT+fn)
        kind='Hebrew Name of God' if by[s] in ns['F'] else 'Hebrew Name'
        title=f'{n}, {m}, {kind} printable wall art'
        alt=f'Black and gold wall art with the Hebrew Name {n}, meaning {m}, and the reference {r}.'
        desc=f'{n}: {m} ({r}, KJV). Printable wall art, $7. '+SPEC
    assert len(title)<=100 and len(desc)<=500 and '\u2014' not in title+desc,(s,len(title))
    rows.append([i,when.strftime('%a %b %d'),when.strftime('%I:%M %p').lstrip('0')+' ET',fn,title,desc,L+s,'Names of God and Meanings',alt])
with open(OUT+'schedule.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['#','Date','Time','Picture','Title','Description','Link','Board','Alt text']); w.writerows(rows)
# approval sheets, numbered
for p in range(2):
    part=rows[p*16:(p+1)*16]
    sh=Image.new('RGB',(1600,2200),'white'); d=ImageDraw.Draw(sh)
    for k,r in enumerate(part):
        x,y=(k%4)*400,(k//4)*550
        sh.paste(Image.open(OUT+r[3]).resize((388,485),Image.LANCZOS),(x+6,y+6))
        d.text((x+10,y+500),f'{r[0]}.  {r[1]}, {r[2]}',font=font(30),fill=(0,0,0))
    sh.save(OUT+f'approval-sheet-{p+1}.jpg',quality=88)
for r in rows: print(r[0],r[1],r[2],r[3])
