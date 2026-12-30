"""Type for the three data sculptures. Every number comes from contrib.json or the public repo list."""
from tile import *
import json, os
LB=lambda n: json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'labels',n+'.json')))
def _two(W,H,fb,ff,S=2):
    o=[]
    for f in (fb,ff): L=Image.new('RGBA',(W*S,H*S)); f(ImageDraw.Draw(L),S); o.append(L.resize((W,H),Image.LANCZOS))
    return o
def activity_layers(dk):
    ink=BONE if dk else INK; P=LB('activity')
    def fb(d,S): fitline(d,'1,202',40*S,500*S,40*S,ink)
    def ff(d,S):
        y=272; cap(d,'CONTRIBUTIONS ON GITHUB\nDEC 28 2025 TO DEC 30 2026',40*S,y*S,ink,22*S)
        for k,t in (('2026-10-17','OCT 17\n128'),('2026-09-15','SEP 15\n98'),('2026-06-15','JUN 15\n74')):
            x,yy=P[k]; hot=k=='2026-10-17'; cap(d,t,(x-26)*S,(yy+4)*S,HOT if hot else ink,20*S,'ra')
        for m in 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split():
            x,yy=P['m'+m]; cap(d,m.upper(),x*S,yy*S,BONE,15*S,'mm')
        for x,a,t in ((40,'la','137 ACTIVE DAYS'),(505,'ma','11 DAYS, LONGEST STREAK'),(1240,'ra','ONE BLOCK PER DAY, HEIGHT TO SCALE')): cap(d,t,x*S,674*S,ink,20*S,a)
    return _two(1280,720,fb,ff)
def languages_layers(dk):
    ink=BONE if dk else INK; P=LB('languages')
    def fb(d,S): fitline(d,'31 REPOS',28*S,772*S,34*S,ink)
    def ff(d,S):
        for n,k in (('TYPESCRIPT',10),('PYTHON',8),('HTML',6),('JAVASCRIPT',3),('OTHER',4)):
            x,y=P[n]; d.text((x*S,(y+42)*S),str(k),font=font(38*S),fill=HOT if n=='TYPESCRIPT' else ink,anchor='ms'); cap(d,n,x*S,(y+48)*S,ink,15*S,'ma')
        cap(d,'PUBLIC, WITH CODE,\nBY MAIN LANGUAGE,\nFORKS LEFT OUT',772*S,222*S,ink,18*S,'ra')
    return _two(800,600,fb,ff)
def wins_layers(dk):
    ink=BONE if dk else INK; P=LB('wins')
    def fb(d,S): fitline(d,'6 WINS',28*S,772*S,34*S,ink)
    def ff(d,S):
        for k,n,t in (('a','1','CYBERSHIELD\n2026'),('b','2','STATE KISA\nDEBATE TITLES'),('c','3','BEST MUNNER\nAWARDS')):
            x,y=P[k]
            if k=='c': cap(d,'3 BEST MUNNER AWARDS',x*S,y*S,BONE,17*S,'mm'); continue
            cap(d,t,x*S,(y-4)*S,BONE,15*S,'ma'); d.text((x*S,(y-6)*S),n,font=font(38*S),fill=HOT if k=='a' else BONE,anchor='mb')
        cap(d,'HACKATHON, DEBATE, MUN',28*S,560*S,ink,19*S); cap(d,'ONE CUP EACH',772*S,560*S,ink,19*S,'ra')
    return _two(800,600,fb,ff)
