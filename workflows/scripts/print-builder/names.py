import sys; sys.path.insert(0,'/tmp/print'); sys.path.insert(0,'/tmp/jesus')
import run, build, build_jesus as bj, numpy as np
from PIL import Image
ART='/home/claude/the-quiet-authority/assets/names-of-god/'
ENT=[
('11_yahweh_rapha','יְהוָה רָפָא','YAHWEH RAPHA','The Lord Our Healer','Exodus 15:26'),
('15_el_elyon','אֵל עֶלְיוֹן','EL ELYON','The Most High God','Genesis 14:18-20'),
('06_elohim','אֱלֹהִים','ELOHIM','God, Creator','Genesis 1:1'),
('16_yahweh_sabaoth','יְהוָה צְבָאוֹת','YAHWEH SABAOTH','The Lord of Hosts','1 Samuel 1:3'),
('22_attiq_yomin','עַתִּיק יוֹמִין','ATTIQ YOMIN','The Ancient of Days','Daniel 7:9'),
]
bj.ART=ART
if __name__=='__main__':
    for e in ENT:
        sp=run.getspec(e); res={}
        for nm,(p,ax) in {'frank':(build.FR,[700]),'noto':(bj.NOTO,[700,100])}.items():
            run.HEBFONT['axes']=ax; old=build.FR; build.FR=p
            out=f'/tmp/jesus/{e[0]}-{nm}.jpg'; build.build(sp,out); build.FR=old
            im=Image.open(out).resize((1200,1500),Image.LANCZOS); ref=Image.open(ART+e[0]+'.png').convert('RGB')
            res[nm]=round(float(np.abs(np.array(im).astype(int)-np.array(ref).astype(int)).sum(2).mean()),2)
        print(e[0],res,sp['name'][1:],sp['heb'][1:])
