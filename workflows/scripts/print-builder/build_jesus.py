import sys; sys.path.insert(0,'/tmp/print')
import build, numpy as np
from PIL import Image, ImageFont
ART='/home/claude/the-quiet-authority/assets/triune-names/'
NOTO='/tmp/gf/fonts/ofl/notoserifhebrew/NotoSerifHebrew[wdth,wght].ttf'
ENT=[
('01_yeshua_hamashiach','יֵשׁוּעַ הַמָּשִׁיחַ','YESHUA HA-MASHIACH','Jesus the Messiah','Matthew 1:1'),
('02_immanuel','עִמָּנוּ אֵל','IMMANU EL','God With Us','Isaiah 7:14'),
('03_seh_haelohim','שֵׂה הָאֱלֹהִים','SEH HA-ELOHIM','The Lamb of God','John 1:29'),
('04_hadavar','הַדָּבָר','HA-DAVAR','The Word','John 1:1'),
('05_kochav_nogah','כּוֹכַב נֹגַהּ הַשַּׁחַר','KOCHAV NOGAH HASHACHAR','The Bright and Morning Star','Revelation 22:16'),
('06_ruach_hakodesh','רוּחַ הַקֹּדֶשׁ','RUACH HAKODESH','The Holy Spirit','Genesis 1:2'),
('07_ruach_haemet','רוּחַ הָאֱמֶת','RUACH HA-EMET','The Spirit of Truth','John 14:17'),
('08_ruach_chokmah','רוּחַ חָכְמָה וּבִינָה','RUACH CHOKMAH U-BINAH','The Spirit of Wisdom and Understanding','Isaiah 11:2'),
('09_ruach_adoption','רוּחַ מִשְׁפַּט בָּנִים','RUACH MISHPAT BANIM','The Spirit of Adoption','Romans 8:15'),
('10_rose_of_sharon','חֲבַצֶּלֶת הַשָּׁרוֹן','CHAVATZELET HASHARON','The Rose of Sharon','Song of Solomon 2:1'),
('11_lily_of_the_valleys','שׁוֹשַׁנַּת הָעֲמָקִים','SHOSHANNAT HA-AMAKIM','The Lily of the Valleys','Song of Solomon 2:1'),
]
def bands(a):
    bg=np.array([13,13,13]); diff=np.abs(a-bg).sum(2)>60
    sub=diff[300:1100,150:1050]
    rows=sub.any(1); out=[];s=None
    for i,r in enumerate(rows):
        if r and s is None: s=i
        if not r and s is not None:
            if out and i and s-out[-1][1]<8: out[-1]=(out[-1][0],i-1)
            else: out.append((s,i-1)); 
            s=None
    res=[]
    for y0,y1 in out:
        ys=slice(300+y0,300+y1+1); xs=np.where(diff[ys,150:1050].any(0))[0]
        res.append((150+xs[0],150+xs[-1],300+y0,300+y1))
    return res
def spec(e,hebfont=None):
    a=np.array(Image.open(ART+e[0]+'.png').convert('RGB')).astype(int)
    b=bands(a)
    return b
if __name__=='__main__':
    for e in ENT:
        b=spec(e); print(e[0],len(b),b)
