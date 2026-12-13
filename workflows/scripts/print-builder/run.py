import sys; sys.path.insert(0,'/tmp/print'); sys.path.insert(0,'/tmp/jesus')
import build, numpy as np
from PIL import Image, ImageFont
import build_jesus as bj
HEBFONT={'p':build.FR,'axes':[700]}
def font(path,size,hebrew=False):
    f=ImageFont.truetype(path,int(round(size)))
    if hebrew: f.set_variation_by_axes(HEBFONT['axes'])
    return f
build.font=font
def bands2(a):
    bg=np.array([13,13,13]); diff=np.abs(a-bg).sum(2)>60
    sub=diff[300:1100,70:1130]; rows=sub.any(1); out=[];s=None
    for i,r in enumerate(list(rows)+[False]):
        if r and s is None: s=i
        if not r and s is not None:
            out.append((s,i-1)); s=None
    bb=[]
    for y0,y1 in out:
        ys=slice(300+y0,300+y1+1); xs=np.where(diff[ys,70:1130].any(0))[0]
        bb.append([70+xs[0],70+xs[-1],300+y0,300+y1])
    return bb
def getspec(e):
    a=np.array(Image.open(bj.ART+e[0]+'.png').convert('RGB')).astype(int)
    b=bands2(a)
    heb=[x for x in b if x[3]<755]; rest=[x for x in b if x[2]>=755]
    hx0=min(x[0] for x in heb);hx1=max(x[1] for x in heb);hy0=min(x[2] for x in heb);hy1=max(x[3] for x in heb)
    terra,name,mean,ref=rest[0],rest[1],rest[2],rest[3]
    return dict(heb=(e[1],hx0,hx1,hy0,hy1),name=(e[2],name[0],name[1],name[2],name[3]),mean=(e[3],mean[0],mean[1],mean[2],mean[3]),ref=(e[4],ref[0],ref[1],ref[2],ref[3]))
def score(e,out):
    im=Image.open(out).resize((1200,1500),Image.LANCZOS)
    ref=Image.open(bj.ART+e[0]+'.png').convert('RGB')
    d=np.abs(np.array(im).astype(int)-np.array(ref).astype(int)).sum(2)
    return d.mean(),(d>150).sum()
if __name__=='__main__':
    which=sys.argv[1:] or [e[0] for e in bj.ENT]
    for e in bj.ENT:
        if e[0] not in which: continue
        sp=getspec(e)
        for name,(p,ax) in {'frank':(build.FR,[700]),'noto':(bj.NOTO,[700,100])}.items():
            HEBFONT['axes']=ax
            # monkeypatch hebrew font path used in build.fit call
            build.FR_orig=build.FR
            sp2=dict(sp)
            im=Image.new('RGB',(1200*build.S,1500*build.S),build.BG)
            tmp=f'/tmp/jesus/{e[0]}-{name}.jpg'
            # build with chosen heb font
            old=build.FR; build.FR=p
            build.build(sp2,tmp); build.FR=old
            print(e[0],name,score(e,tmp))
