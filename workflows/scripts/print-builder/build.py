from PIL import Image, ImageDraw, ImageFont
G='/tmp/gf/fonts/ofl/'
FR=G+'frankruhllibre/FrankRuhlLibre[wght].ttf'
LS='/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf'
LI='/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf'
S=4
BG=(13,13,13);GOLD=(201,168,76);CREAM=(245,240,232);TERRA=(193,89,60);GRAY=(150,150,144)
def font(path,size,hebrew=False):
    f=ImageFont.truetype(path,int(round(size)))
    if hebrew: f.set_variation_by_axes([700])
    return f
def mask(text,f,track,rtl=False):
    # returns L mask with tight bbox
    if rtl or track==0:
        w=int(f.getlength(text,direction='rtl' if rtl else None))+400; h=int(f.size*2.2)
        m=Image.new('L',(w,h),0); d=ImageDraw.Draw(m)
        d.text((200,int(f.size*0.5)),text,font=f,fill=255,direction='rtl' if rtl else None)
    else:
        w=int(sum(f.getlength(c)+track for c in text))+400; h=int(f.size*2.2)
        m=Image.new('L',(w,h),0); d=ImageDraw.Draw(m); x=200
        for c in text:
            d.text((x,int(f.size*0.5)),c,font=f,fill=255); x+=f.getlength(c)+track
    bb=m.getbbox(); return m.crop(bb)
def fit(canvas,text,path,color,tx0,tx1,ty0,ty1,spaced=False,hebrew=False,anchor='top'):
    tw=(tx1-tx0+1)*S; th=(ty1-ty0+1)*S
    best=None
    for size in range(int(th*0.35),int(th*3.2),2) if not hebrew else range(80,1400,4):
        f=font(path,size,hebrew)
        if spaced:
            # solve tracking for width
            m0=mask(text,f,0); base=m0.size[0]
            tr=(tw-base)/max(len(text)-1,1)
            m=mask(text,f,tr)
        else:
            m=mask(text,f,0,rtl=hebrew)
        err=abs(m.size[1]-th)/th if not hebrew else abs(m.size[0]-tw)/tw
        if spaced and tr<0: continue
        if best is None or err<best[0]: best=(err,m)
        if best[1] is not m and err>best[0]+0.2: break
    m=best[1]
    if m.size[0]!=tw and not hebrew and not spaced:
        pass
    cx=(tx0+tx1+1)/2*S
    x=int(round(cx-m.size[0]/2)); y=ty0*S
    canvas.paste(Image.new('RGB',m.size,color),(x,y),m)
def ornament(d,cy):
    for x0,x1 in((510,570),(630,690)): d.rectangle([x0*S,(cy)*S-S//2,(x1+1)*S-1,cy*S+S//2],fill=GOLD)
    c=600*S+S//2; r=8*S; y=cy*S+S//2
    d.polygon([(c,y-r),(c+r,y),(c,y+r),(c-r,y)],fill=GOLD)
def build(spec,out):
    im=Image.new('RGB',(1200*S,1500*S),BG); d=ImageDraw.Draw(im)
    d.rectangle([48*S,48*S,1152*S-1,1452*S-1],outline=GOLD,width=2*S)
    ornament(d,200); ornament(d,1330)
    d.rectangle([460*S,760*S,740*S-1,762*S-1],fill=TERRA)
    h=spec['heb']; fit(im,h[0],FR,GOLD,h[1],h[2],h[3],h[4],hebrew=True)
    n=spec['name']; fit(im,n[0],LS,CREAM,n[1],n[2],n[3],n[4],spaced=True)
    m=spec['mean']; fit(im,m[0],LI,GOLD,m[1],m[2],m[3],m[4])
    r=spec['ref']; fit(im,r[0],LS,GRAY,r[1],r[2],r[3],r[4])
    fit(im,'SANCTUARY GRACE',LS,GOLD,460,739,1386,1399,spaced=True)
    im.save(out,quality=95,dpi=(300,300),subsampling=0)
SPECS={
'goel':dict(heb=('גֹּאֵל',439,760,520,741),name=("GO'EL",519,679,819,840),mean=('The Redeemer',487,714,888,915),ref=('Isaiah 47:4 / Ruth 4',499,702,966,983)),
'yahweh-shalom':dict(heb=('יְהוָה שָׁלוֹם',200,1000,520,733),name=('YAHWEH SHALOM',381,817,817,836),mean=('The Lord Is Peace',456,745,888,915),ref=('Judges 6:24',538,661,966,989)),
'ehyeh':dict(heb=('אֶהְיֶה',373,831,520,720),name=('EHYEH',511,689,819,840),mean=('I AM',559,640,890,915),ref=('Exodus 3:14',535,664,966,983)),
'el-gemulot':dict(heb=('אֵל גְּמֻלוֹת',280,917,520,710),name=('EL GEMULOT',460,739,817,833),mean=('God of Recompense',458,743,888,920),ref=('Jeremiah 51:56',520,679,966,983)),
}
if __name__=='__main__':
    import sys
    for k in SPECS: build(SPECS[k],f'/tmp/print/{k}.jpg'); print(k)
