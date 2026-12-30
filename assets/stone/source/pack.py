"""Frames + type -> looping WebP, dark and light, plus stills."""
from tile import *
import sys, os
FR='frames/'; OUT='../'; os.makedirs(OUT,exist_ok=True)
SP=dict(kirana=('kirana-ledger',['KIRANA','LEDGER'],'PYTHON / SARVAM AI / ESP32-S3'),takeoff=('takeoff',['TAKEOFF'],'SWIFT'),stonks=('stonks',['STONKS'],'TYPESCRIPT / CLOUDFLARE WORKER'),recurrence=('recurrence',['RECURRENCE'],'PYTHON / HINDSIGHT / GROQ'),
  dhristi=('dhristi',['DHRISTI'],'ONNX / NODE / GROQ'),shocktwin=('shocktwin',['SHOCKTWIN'],'JAVASCRIPT / GRAPHSAGE'),sentinel=('sentinel',['SENTINEL'],'C++ / PYTHON / ESP32'),emet=('emet',['EMET'],'PYTHON'))
DATA=dict(activity=(1280,720),languages=(800,600),wins=(800,600)); HALF=('emet','sentinel','shocktwin','dhristi')
STILL=dict(kirana=30,takeoff=0,stonks=12,recurrence=30,dhristi=30,shocktwin=34,sentinel=30,emet=30,activity=0,languages=0,wins=0)
def order(n):
    if n in HALF: return [i if i<=48 else 96-i for i in range(96)]
    return list(range(len([f for f in os.listdir(FR+n) if f.endswith('.png') and 'tmp' not in f])))
def tile_layers(n,dk):
    W,H=800,600; S=2; ink=BONE if dk else INK; k=list(SP).index(n)+1
    B=Image.new('RGBA',(W*S,H*S)); d=ImageDraw.Draw(B); y=34*S
    for l in SP[n][1]: y=fitline(d,l,28*S,(W-28)*S,y,ink)+22*S
    F_=Image.new('RGBA',(W*S,H*S)); d=ImageDraw.Draw(F_)
    cap(d,f'{k:02d} / 08',28*S,(H-40)*S,ink,19*S); cap(d,SP[n][2],(W-28)*S,(H-40)*S,ink,19*S,'ra')
    return [q.resize((W,H),Image.LANCZOS) for q in (B,F_)]
def hello_layers(dk):
    W,H,S=1280,480,2; ink=BONE if dk else INK; B=Image.new('RGBA',(W*S,H*S)); d=ImageDraw.Draw(B); fitline(d,'SAY HELLO',40*S,(W-40)*S,92*S,ink)
    F_=Image.new('RGBA',(W*S,H*S)); d=ImageDraw.Draw(F_); cap(d,'OPEN TO INTERNSHIPS',40*S,(H-46)*S,ink,20*S); cap(d,'LINKEDIN / FRANCISREUBENR',(W-40)*S,(H-46)*S,ink,20*S,'ra')
    return [q.resize((W,H),Image.LANCZOS) for q in (B,F_)]
def make(n,ms=50,q=None):
    q=q or dict(hero=62,emet=70).get(n,80)
    size,lay,name=(DATA[n],getattr(__import__('stats'),n+'_layers'),n) if n in DATA else ((1280,960),lambda k:hero(None,k),'hero') if n=='hero' else ((1280,480),hello_layers,'hello') if n=='feather' else ((800,600),lambda k:tile_layers(n,k),SP[n][0])
    o=order(n)
    for dk in (1,0):
        B,F_=lay(dk); C={}
        for i in set(o): C[i]=comp(Image.open(f'{FR}{n}/{i:03d}.png').convert('RGBA'),B,F_,dk,size)
        th='dark' if dk else 'light'; fs=[C[i] for i in o]
        fs[0].save(f'{OUT}{name}-{th}.webp',save_all=True,append_images=fs[1:],duration=ms,loop=0,quality=q,method=4,minimize_size=False,kmin=9,kmax=60)
        si={'hero':44,'feather':58}.get(n,STILL.get(n)); C[si].save(f'{OUT}{name}-{th}-still.webp',quality=86,method=6)
        print(name,th,os.path.getsize(f'{OUT}{name}-{th}.webp')//1024,'KB',flush=True)
if __name__=='__main__':
    for n in sys.argv[1:]: make(n)
