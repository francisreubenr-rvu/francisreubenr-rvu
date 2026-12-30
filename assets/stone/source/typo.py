"""Section heads and the tool marquee, as pure vector: heavy type cut like stone, one hot line in the cut."""
import sys, os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
FP=os.environ.get('ARCHIVO','Archivo.ttf'); _c={}
def F(w,wd):
    if (w,wd) not in _c: f=instantiateVariableFont(TTFont(FP),dict(wght=w,wdth=wd)); _c[w,wd]=(f,f.getGlyphSet(),f.getBestCmap(),f['OS/2'].sCapHeight)
    return _c[w,wd]
def text(t,x,y,cap,w=900,wd=62,track=0,anchor='l'):
    """Outlines of t with cap height `cap` and baseline y. Returns path, end x."""
    f,g,c,ch=F(w,wd); s=cap/ch
    adv=sum(g[c[ord(q)]].width*s+track for q in t)-track
    if anchor=='r': x-=adv
    d=''
    for q in t:
        gl=g[c[ord(q)]]; p=SVGPathPen(g,ntos=lambda v:('%.1f'%v).rstrip('0').rstrip('.')); gl.draw(TransformPen(p,(s,0,0,-s,x,y))); d+=p.getCommands(); x+=gl.width*s+track
    return d,x-track
HOT='#ff4a0a'; EASE='.76 0 .24 1'
COL=dict(dark='#eeeae2',light='#0c0c0d')
def an(kind,vals,dur,times=None,sp=EASE,extra=''):
    n=len(vals)-1; k=f' keyTimes="{";".join(map(str,times))}"' if times else ''
    return f'<animateTransform attributeName="transform" type="{kind}" values="{";".join(vals)}" dur="{dur}s"{k} calcMode="spline" keySplines="{";".join([sp]*n)}" repeatCount="indefinite"{extra}/>'
def wrap(w,h,b,label,theme):
    st=f'.k{{fill:{COL["dark"]}}}.o{{fill:none;stroke:{COL["dark"]}}}' if theme=='dark' else f'.k{{fill:{COL["light"]}}}.o{{fill:none;stroke:{COL["light"]}}}'
    if theme=='still': st+=f'@media(prefers-color-scheme:dark){{.k{{fill:{COL["dark"]}}}.o{{stroke:{COL["dark"]}}}}}'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{label}"><style>{st}</style>{b}</svg>'
def head(word,i,n,theme):
    W,H=1280,200; base,cap=176,150; cut=base-cap*.46; sl=9
    d,x1=text(word.upper(),0,base,cap); x1+=0; up=f'M-60 0H{x1+60:.0f}V{cut+sl:.0f}L-60 {cut-sl:.0f}z'; dn=f'M-60 {cut-sl:.0f}L{x1+60:.0f} {cut+sl:.0f}V{H}H-60z'
    T=[0,.12,.44,.56,.88,1]; mv=(theme!='still')
    a1=an('translate',['2 -1.6','2 -1.6','14 -5','14 -5','2 -1.6','2 -1.6'],8,T) if mv else ''; a2=an('translate',['-2 1.6','-2 1.6','-14 5','-14 5','-2 1.6','-2 1.6'],8,T) if mv else ''
    s0='' if mv else ' transform="translate(9 -3)"'; s1='' if mv else ' transform="translate(-9 3)"'
    c,_=text(f'{i:02d} / {n:02d}',W-3,40,17,600,100,.6,'r'); xs=x1+70
    b=f'<defs><clipPath id="u"><path d="{up}"/></clipPath><clipPath id="d"><path d="{dn}"/></clipPath></defs><g transform="translate(14 0)">'
    b+=f'<path d="M-14 {cut-sl*.75:.1f}L{x1+22:.0f} {cut+sl*.62:.1f}" stroke="{HOT}" stroke-width="{7 if mv else 6}"/>'
    b+=f'<g{s0}>{a1}<path class="k" clip-path="url(#u)" d="{d}"/></g><g{s1}>{a2}<path class="k" clip-path="url(#d)" d="{d}"/></g></g>'
    ly=cut+sl*.62; b+=f'<path d="M{xs:.0f} {ly:.0f}H{W-6}" stroke="{HOT}" stroke-width="2" stroke-dasharray="9 7">'+(f'<animate attributeName="stroke-dashoffset" values="0;-160" dur="8s" repeatCount="indefinite"/>' if mv else '')+'</path>'
    b+=f'<circle class="k" cx="{xs:.0f}" cy="{ly:.0f}" r="5"/><circle class="k" cx="{W-6}" cy="{ly:.0f}" r="5"/><path class="k" d="{c}"/>'
    if mv: b+=f'<circle r="7" cy="{ly:.0f}" cx="{xs:.0f}" fill="{HOT}">'+an('translate',['0 0',f'{W-6-xs:.0f} 0','0 0'],8)+'</circle>'
    return wrap(W,H,b,word,theme)
R1=['Python','TypeScript','Rust','SQL','React','Next.js','FastAPI','C']; R2=['Supabase','Prisma','Git','Vercel','Railway','Cloudflare Workers','OpenRouter','JavaScript','ESP32']
def tools(theme):
    W,H=1280,290; b=''
    for k,(L,y,cls,dur) in enumerate(((R1,124,'k',34),(R2,262,'o',44))):
        cap=104; d='';s='';x=0
        for t in L:
            p,x=text(t.upper(),x,y,cap); d+=p; s+=f'M{x+34:.0f} {y}l26 {-cap}h15l-26 {cap}z'; x+=34+41+34
        L0=x; g=f'<path class="{cls}" d="{d}"'+(' stroke-width="2.5"' if cls=='o' else '')+f'/><path fill="{HOT}" d="{s}"/>'
        fr,to=((0,-L0) if k==0 else (-L0,0)); st=-420 if k==0 else -L0+300
        a=f'<animateTransform attributeName="transform" type="translate" from="{fr:.0f} 0" to="{to:.0f} 0" dur="{dur}s" repeatCount="indefinite"/>' if theme!='still' else ''
        b+=f'<g transform="translate({st if theme=="still" else 0:.0f} 0)">{a}<g id="r{k}">{g}</g><use href="#r{k}" x="{L0:.0f}"/></g>'
    return wrap(W,H,b,'Tools: '+', '.join(R1+R2),theme)
if __name__=='__main__':
    out=sys.argv[1]; HS=['Now','Numbers','Work','Record','Toolkit']
    for th in ('dark','light','still'):
        for i,w in enumerate(HS): open(f'{out}/head-{w.lower()}-{th}.svg','w').write(head(w,i+1,len(HS),th))
        open(f'{out}/tools-{th}.svg','w').write(tools(th))
