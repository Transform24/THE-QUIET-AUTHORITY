from PIL import Image, ImageDraw, ImageFont
# v(ref) returns the KJV verse text (github.com/aruljohn/Bible-kjv)
exec(open('/tmp/v.py').read())
C='/tmp/cz/package/files/cinzel-latin-600-normal.woff'; G='/tmp/f/package/files/cormorant-garamond-latin-'
font=lambda p,s: ImageFont.truetype(p,s)
GOLD=(201,168,76); CREAM=(245,240,232); TERRA=(193,89,60); BG=(13,13,13)
S='JESUS SAID, I AM'; H='THE HOLY SPIRIT'
P=[('01-bread','Fri Jan 1',S,'THE BREAD OF LIFE','John 6:35',None,'Why did God send the manna only one day at a time?','Exodus 16:4'),
('02-light','Sat Jan 2',S,'THE LIGHT OF THE WORLD','John 8:12',None,'There was light before there was a sun. On which day did God make the sun?','Genesis 1:3, 14-19'),
('03-door','Sun Jan 3',S,'THE DOOR','John 10:9',None,'Noah built the ark. Who shut the door?','Genesis 7:16'),
('04-shepherd','Mon Jan 4',S,'THE GOOD SHEPHERD','John 10:11',None,'David kept sheep. So who did David call his shepherd?','Psalm 23:1'),
('05-resurrection','Tue Jan 5',S,'THE RESURRECTION AND THE LIFE','John 11:25',None,'How long had Lazarus been in the grave when Jesus called him out?','John 11:39-44'),
('06-way','Wed Jan 6',S,'THE WAY, THE TRUTH, AND THE LIFE','John 14:6',None,'What was torn so that you could come in?','Matthew 27:51, Hebrews 10:19-20'),
('07-vine','Thu Jan 7',S,'THE TRUE VINE','John 15:1',None,'God planted a vineyard. What did He look for, and what did He find?','Isaiah 5:7'),
('08-comforter','Fri Jan 8',H,'THE COMFORTER','John 14:16',None,'Jesus promised another Comforter. Who is our advocate with the Father?','1 John 2:1'),
('09-grace','Sat Jan 9',H,'THE SPIRIT OF GRACE','Zechariah 12:10','And I will pour upon the house of David, and upon the inhabitants of Jerusalem, the spirit of grace and of supplications ...','When He pours out this Spirit, on whom will they look?','Zechariah 12:10, John 19:37'),
('10-life','Sun Jan 10',H,'THE SPIRIT OF LIFE','Romans 8:2',None,'The first man was formed from dust. What made him a living soul?','Genesis 2:7')]
def wrap(d,t,f,w):
    out=['']
    for word in t.split():
        s=(out[-1]+' '+word).strip()
        if d.textlength(s,font=f)<=w: out[-1]=s
        else: out.append(word)
    return out
def block(d,y,t,f,fill,lh,w=820):
    for l in wrap(d,t,f,w): d.text((500,y),l,font=f,fill=fill,anchor='ma'); y+=lh
    return y
for slug,day,head,title,ref,text,q,more in P:
    im=Image.new('RGB',(1000,1500),BG); d=ImageDraw.Draw(im); d.rectangle([34,34,965,1465],outline=GOLD,width=2)
    block(d,95,head,font(C,32),CREAM,40)
    y=block(d,190,title,font(C,66),GOLD,82,860)+22
    d.line([360,y,640,y],fill=GOLD,width=2); y+=55
    y=block(d,y,'\u201c'+(text or v(ref).rstrip(':;'))+'\u201d',font(G+'400-normal.woff',42),CREAM,55)+22
    y=block(d,y,ref.upper()+' (KJV)',font(C,26),GOLD,34)
    assert y<930,(slug,y)
    d.rectangle([90,960,910,1340],outline=TERRA,width=3)
    block(d,990,'GO AND SEE',font(C,28),TERRA,36)
    y=block(d,1055,q,font(G+'600-italic.woff',50),CREAM,60,740)
    assert y<1275,(slug,y)
    block(d,1280,more,font(C,28),GOLD,36,780)
    block(d,1385,'SANCTUARY-GRACE.COM',font(C,24),GOLD,30)
    im.save(f'/home/claude/jan/{slug}.jpg',quality=92)
sheet=Image.new('RGB',(2040,1270),(245,240,232)); d=ImageDraw.Draw(sheet)
for i,p in enumerate(P):
    x=8+(i%5)*406; y=10+(i//5)*630
    d.text((x+200,y),p[1],font=font(C,24),fill=BG,anchor='ma')
    sheet.paste(Image.open(f'/home/claude/jan/{p[0]}.jpg').resize((398,597)),(x,y+32))
sheet.save('/home/claude/January 1 to 10 new pins.jpg',quality=90)
