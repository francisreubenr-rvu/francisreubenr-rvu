from PIL import Image, ImageDraw, ImageFont
F=''; BLK=(6,6,7); CON=(203,202,198); BONE=(238,234,226); INK=(12,12,13); HOT=(255,74,10)
def font(s, w=900, wd=62):
    f=ImageFont.truetype(F+'Archivo.ttf',int(s)); f.set_variation_by_axes([w,wd]); return f
def fitline(d, t, x0, x1, y, ink, maxh=None, **k):
    """Set t so its ink fills x0..x1 exactly; y is the cap top. Returns the baseline."""
    f=font(1000,**k); L=Image.new('L',(int(f.getlength(t))+400,1500)); ImageDraw.Draw(L).text((200,100),t,font=f,fill=255); b=L.getbbox()
    c=Image.new('L',(1400,1500)); ImageDraw.Draw(c).text((200,100),'H',font=f,fill=255); h=c.getbbox(); s=(x1-x0)/(b[2]-b[0])
    G=L.crop(b); G=G.resize((round(G.width*s),round(G.height*s)),Image.LANCZOS); d.bitmap((x0,y+round((b[1]-h[1])*s)),G,fill=ink); return y+(h[3]-h[1])*s
import numpy as np
def dash(d, a, b, col, on=9, off=7, w=2):
    (x0,y0),(x1,y1)=a,b; L=max(abs(x1-x0),abs(y1-y0)); k=0
    while k<L:
        e=min(k+on,L); d.line([(x0+(x1-x0)*k/L,y0+(y1-y0)*k/L),(x0+(x1-x0)*e/L,y0+(y1-y0)*e/L)],fill=col,width=w); k+=on+off
def dot(d,x,y,col,r=4): d.ellipse([x-r,y-r,x+r,y+r],fill=col)
def cap(d, t, x, y, ink, s=20, anchor='la', gap=1.25):
    for i,l in enumerate(t.split('\n')): d.text((x,y+i*s*gap),l,font=font(s,600,100),fill=ink,anchor=anchor)
def hero(w, dk):
    """w: RGBA render 1280x960. Two slabs of name with the wings held between them."""
    W,H=1280,960; SS=2; ink=BONE if dk else INK; m=40
    def layer(fn):
        L=Image.new('RGBA',(W*SS,H*SS),(0,0,0,0)); fn(ImageDraw.Draw(L)); return L.resize((W,H),Image.LANCZOS)
    s=SS
    def back(d):
        fitline(d,'FRANCIS',m*s,(W-m)*s,(m+6)*s,ink)
        dash(d,(m*s,470*s),((W-m)*s,470*s),HOT,9*s,7*s,2*s); [dot(d,x*s,470*s,ink,5*s) for x in (m,W-m)]
    def front(d):
        fitline(d,'REUBEN R',m*s,(W-m)*s,(H-m-40-346)*s+18*s,ink)
        cap(d,'B.TECH CSE\n(DATA SCIENCE)',m*s,404*s-8*s,ink,22*s); cap(d,'BENGALURU\nIND',(W-m)*s,404*s-8*s,ink,22*s,'ra')
        for x,t,a in ((m,'RV UNIVERSITY','la'),(W/2+18,'SOFTWARE / SECURITY / ML','la'),(W-m,'OPEN TO INTERNSHIPS','ra')): cap(d,t,x*s,(H-46)*s,ink,20*s,a)
    B,F_=layer(back),layer(front)
    return B,F_
def comp(w,B,F_,dk,size):
    im=Image.new('RGB',size,BLK if dk else CON); im.paste(B,(0,0),B); im.paste(w,(0,0),w); im.paste(F_,(0,0),F_); return im
