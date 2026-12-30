"""Newer projects, and the numbers, as sculpture."""
from pieces import *
import json, datetime as DT
from bpy_extras.object_utils import world_to_camera_view as w2c
HERE = os.path.dirname(os.path.abspath(__file__))
CAM.update(kirana=((-2.5,-8.2,2.5),(0,0,1.36),60), recurrence=((0,-9.0,2.0),(0,0,1.45),62), sentinel=((-2.2,-8.4,2.2),(0,0,1.36),62), shocktwin=((-2.6,-8.4,2.2),(-.05,0,1.18),60), dhristi=((-2.6,-8.0,2.0),(0,0,1.42),62),
    activity=((-1.9,-9.8,3.9),(.0,0,1.02),53), languages=((-1.6,-9.0,2.5),(0,0,1.28),58), wins=((1.7,-8.9,2.2),(0,0,1.30),58))
sm = lambda x: (lambda x: x*x*x*(x*(6*x-15)+10))(min(1.,max(0.,x)))
def half(t): return .5-.5*math.cos(TAU*t)
def torus(R, r, m, n=160, k=28):
    a=np.linspace(0,TAU,n,endpoint=False); b=np.linspace(0,TAU,k,endpoint=False); A,B=np.meshgrid(a,b,indexing='ij'); V=np.stack([(R+r*np.cos(B))*np.cos(A),(R+r*np.cos(B))*np.sin(A),r*np.sin(B)*1.0],-1).reshape(-1,3)
    i=np.arange(n*k).reshape(n,k); i2=np.roll(i,-1,0); return mesh('t',V,np.stack([i,i2,np.roll(i2,-1,1),np.roll(i,-1,1)],-1).reshape(-1,4),m)
def kirana():
    M=marble(scale=1.2); K=solid((.03,.03,.032),.45); plinth(3.0,1.9,.2)
    box((2.55,1.45,.05),(0,0,.245),K,.012); box((2.45,1.36,.30),(.02,-.0,.42),marble(scale=2.5),.008); box((2.55,1.45,.05),(0,0,.595),K,.012); box((.05,1.45,.40),(-1.27,0,.42),K,.012)
    for z in np.linspace(.30,.54,7): box((2.452,1.362,.004),(.02,0,z),solid((.25,.23,.21),.8),0)
    n=21; X=np.linspace(-1.2,1.2,n); G=glow(power=1.); S=[]
    for i,x in enumerate(X): S.append(box((.072,.30,1.),(x,0,1.62),G if i==10 else M,.0))
    l=point((0,-.55,1.62),16,.12); env=np.exp(-(X/.78)**2)
    def pose(t):
        for i,o in enumerate(S):
            a=abs(i-10); v=.5+.5*math.sin(TAU*(2*t)-a*.85); w=.5+.5*math.sin(TAU*(3*t)+a*1.9+.7); o.scale.z=.09+1.42*env[i]*(.22+.50*v+.28*w)
        l.data.energy=8+12*S[10].scale.z
    return pose
def recurrence():
    M=marble(scale=1.4); K=solid((.03,.03,.032),.3,1.); lathe([(0,0),(.72,0),(.74,.02),(.74,.16),(.72,.18),(0,.18)],solid((.028,.028,.03),.55),n=128); rod((0,0,.16),(0,0,.42),.05,K)
    c=(0,0,1.62); R=[]
    for q,(rr,th) in enumerate(((1.20,.075),(.95,.068),(.71,.060),(.49,.052))):
        o=torus(rr,th,M); a=o.data.attributes['rest']; k=len(o.data.vertices); v=np.empty(k*3); o.data.vertices.foreach_get('co',v); a.data.foreach_set('vector',(v.reshape(-1,3)*1.5+q*3.1).ravel()); o.location=c; o.rotation_mode='XYZ'; R.append(o)
    b=ball(.135,(1.20,0,0),glow(power=1.1)); piv=link(bpy.data.objects.new('e',None)); piv.location=c; b.parent=piv; l=point((1.20,0,0),26,.13); l.parent=piv
    R[0].rotation_euler=(math.radians(78),0,math.radians(14)); from mathutils import Matrix, Euler; base=Euler(R[0].rotation_euler).to_matrix().to_4x4()
    piv.rotation_mode='QUATERNION'
    def pose(t):
        a=math.pi*t; R[1].rotation_euler=(math.radians(78)+a,.35,.2); R[2].rotation_euler=(math.radians(60),a+.5,.9); R[3].rotation_euler=(math.radians(100)-a,.6,-.5)
        piv.rotation_quaternion=(base@Matrix.Rotation(-TAU*t,4,'Z')).to_quaternion(); l.location=(1.02,0,0)
    return pose
def sentinel():
    M=marble(scale=1.3); K=solid((.45,.45,.45),.28,1.); D=solid((.03,.03,.032),.35,1.); plinth(3.2,1.25,.22); nz=70; H=1.72; r=.315; S=[]
    z=np.linspace(0,1,nz); rnd=np.minimum(1,np.sqrt(np.clip(1-((np.abs(z-.5)-.48)/.02).clip(0,1)**2,0,1))*.06+.94)
    for i,x in enumerate((-1.08,-.36,.36,1.08)):
        m=glow(power=1.) if i==2 else M; o=lathe([(0,0)]+[(r*rnd[j],H*z[j]) for j in range(nz)]+[(0,H)],m,(x,0,.22),n=96); a=o.data.attributes['rest']; k=len(o.data.vertices); c=np.empty(k*3); o.data.vertices.foreach_get('co',c); c=c.reshape(-1,3); a.data.foreach_set('vector',(c+i*2.3).ravel())
        lathe([(0,0),(.12,0),(.12,.09),(.105,.105),(0,.105)],K,(x,0,.22+H),n=48); 
        if i!=2:
            for zz in (.22+.10,.22+H-.12): lathe([(r+.001,-.02),(r+.008,-.018),(r+.008,.018),(r+.001,.02)],D,(x,0,zz),n=96)
        S.append((o,c.copy()))
    l=point((.36,-.75,1.1),10,.15); l2=point((.0,.35,1.1),6,.1)
    def pose(t):
        o,c=S[2]; k=half(t); f=1+.30*k*np.sin(np.clip(c[:,2]/H,0,1)*math.pi)**1.6; P=c.copy(); P[:,0]*=f; P[:,1]*=f; move(o,P); l.data.energy=5+20*k; l2.data.energy=4+14*k; l.location.y=-.72-.15*k
        for i,s in ((1,-1),(3,1)): S[i][0].rotation_euler.y=s*.0
    return pose
def shocktwin():
    M=marble(scale=1.1); plinth(4.1,1.35,.2); n=8; h,th,w=1.42,.11,.86; X=[-1.86+.40*i for i in range(n)]; S=[]
    for i,x in enumerate(X):
        o=box((th,w,h),(-th/2,0,h/2),M,.012); a=o.data.attributes['rest']; k=len(o.data.vertices); c=np.empty(k*3); o.data.vertices.foreach_get('co',c); a.data.foreach_set('vector',(c.reshape(-1,3)+i*1.7).ravel()); p=link(bpy.data.objects.new('e',None)); p.location=(x,0,.2); o.parent=p; S.append(p)
    xb=X[-1]+.42; box((.34,1.0,1.55),(xb+.17,0,.2+.775),glow(power=1.),.02); l=point((xb-.5,-.35,1.0),14,.12)
    def lean(gap,tn):          # largest tilt before the corner meets the next slab's face
        lo,hi=0,1.5
        for _ in range(40):
            q=(lo+hi)/2; c=np.array([h*math.sin(q),h*math.cos(q)]); f0=np.array([gap-th*math.cos(tn),th*math.sin(tn)]); d=c-f0; s=d[0]*math.cos(tn)-d[1]*math.sin(tn)
            if s>0: hi=q
            else: lo=q
        return lo
    T=[0]*n; T[-1]=lean(xb-X[-1]+th*0,0) if False else math.asin(min(1,(xb-X[-1])/h))
    for i in range(n-2,-1,-1): T[i]=lean(X[i+1]-X[i],T[i+1])
    def pose(t):
        u=1-abs(2*t-1)                       # out and back
        a=T[-1]*sm((u-.06-.065*(n-1))/.36); S[-1].rotation_euler.y=a
        for i in range(n-2,-1,-1):
            a=min(T[i]*sm((u-.06-.065*i)/.36), lean(X[i+1]-X[i],a)); S[i].rotation_euler.y=a      # never through its neighbour
        l.data.energy=10+14*sm((u-.5)/.4)
    return pose
def dhristi():
    M=marble(scale=1.0,chisel=.0); K=solid((.018,.018,.02),.32,1.); plinth(2.9,1.2,.22); box((2.5,.24,2.15),(0,0,.22+1.075),M,.02); G=glow(power=1.); m2=marble(scale=2.); y=-.15; rows=np.linspace(2.12,.52,7)
    lay=[((-.98,.2),(.35,.9)),((-.98,.1),(.25,.75)),((-.98,.35),(.5,.98)),((-.98,-.3),(-.15,.9)),((-.98,.7),),((-.98,-.05),(.1,.98)),((-.98,.3),)]
    hot={1:0,3:1,5:1}; bars=[]
    for i,(z,L) in enumerate(zip(rows,lay)):
        for j,(a,b) in enumerate(L):
            hh=hot.get(i)==j; box((b-a,.10,.115),((a+b)/2,y,z),G if hh else m2,.01)
            if hh: s=1 if i!=3 else -1; bars.append((box((1,.13,.175),(0,y-.045,z),K,.0),(a+b)/2,s,(b-a+.10)))
    P=[point((c,-.55,o.location.z),7,.12) for o,c,s,wd in bars]
    def pose(t):
        u=1-abs(2*t-1)
        for i,((o,c,s,wd),l) in enumerate(zip(bars,P)):
            k=sm((u-.10-.16*i)/.42); o.scale.x=max(1e-3,wd*k); o.location.x=c-s*wd*(1-k)/2; o.hide_render=k<.002; l.data.energy=9*(1-k)
    return pose
# ---------------- the numbers ----------------
def label(name, pts):
    s=bpy.context.scene; bpy.context.view_layer.update(); W,H=s.render.resolution_x,s.render.resolution_y
    out={k:[w2c(s,s.camera,Vector(p)).x*W,(1-w2c(s,s.camera,Vector(p)).y)*H] for k,p in pts.items()}; os.makedirs(os.path.join(HERE,'labels'),exist_ok=True); json.dump(out,open(os.path.join(HERE,'labels',name+'.json'),'w'))
def activity():
    """One marble block per day, height in true proportion to the contributions GitHub shows for it."""
    C={DT.date.fromisoformat(k):v for k,v in json.load(open(os.path.join(HERE,'contrib.json'))).items()}; d0=DT.date(2025,12,28); d1=DT.date(2026,12,29); u=.108; g=.088; k=2.55/128
    days=[d0+DT.timedelta(i) for i in range((d1-d0).days+1)]; nw=(len(days)+6)//7; cx=lambda w:(w-(nw-1)/2)*u; cy=lambda r:(3-r)*u*1.7
    plinth(nw*u+.3,7*u*1.7+.3,.14); F0=np.array([[0,1,2,3],[7,6,5,4],[0,4,5,1],[1,5,6,2],[2,6,7,3],[3,7,4,0]])[:,::-1]; V=[];F=[];TOP=[];HT=[];XX=[]; hot=max(C,key=C.get); orange=None; pts={}
    for i,d in enumerate(days):
        w,r=divmod(i,7); x,y=cx(w),cy(r); hh=.018+C.get(d,0)*k; s=g/2; sy=g*1.7/2
        q=np.array([[x-s,y-sy,0],[x+s,y-sy,0],[x+s,y+sy,0],[x-s,y+sy,0],[x-s,y-sy,hh],[x+s,y-sy,hh],[x+s,y+sy,hh],[x-s,y+sy,hh]])+[0,0,.14]
        if d==hot: orange=(q,x,hh)
        else: F.append(F0+len(V)*8); V.append(q); HT.append(hh); XX.append(x)
        if C.get(d,0)>=46: pts[d.isoformat()]=(x,y,.14+hh)
        if d.day==1: pts['m'+d.strftime('%b')]=(cx(w+(1 if r else 0))+.12,-(7*u*1.7+.3)/2,.068)
    V=np.concatenate(V); o=mesh('days',V,np.concatenate(F),marble(scale=1.0),False); HT=np.repeat(HT,8); XX=np.repeat(XX,8); top=np.tile([0,0,0,0,1,1,1,1],len(HT)//8)>0
    oo=mesh('hot',orange[0],F0,glow(power=1.),False); l=point((orange[1]-.1,-.75,1.1),12,.12); label('activity',pts); L=cx(nw-1)
    def pose(t):
        c=-L-1.1+(2*L+2.2)*t; f=lambda x: 1-.88*np.exp(-((x-c)/.42)**2); P=V.copy(); P[:,2]=np.where(top,.14+np.maximum(HT*f(XX),.018),.14); move(o,P)
        Q=orange[0].copy(); Q[4:,2]=.14+orange[2]*f(orange[1]); move(oo,Q); l.data.energy=12*f(orange[1])
    return pose
def languages():
    """One fluted drum per repository, stacked by main language."""
    N=[('TYPESCRIPT',10),('PYTHON',9),('HTML',6),('JAVASCRIPT',3),('OTHER',4)]; plinth(3.7,1.05,.2); X=np.linspace(-1.42,1.42,5); r,dh=.235,.182; M=marble(scale=1.2); G=glow(power=1.); S=[]; fl=lambda a,R,z:R*(1-.085*(.5+.5*np.cos(a*16))**1.5); pts={}
    for i,(x,(nm,n)) in enumerate(zip(X,N)):
        for j in range(n):
            o=lathe([(0,0),(r*.97,0),(r,.012),(r,dh-.018),(r*.97,dh-.006),(0,dh-.006)],G if (i==0) else M,(x,0,.2+dh*j),n=128,flute=fl); a=o.data.attributes['rest']; k=len(o.data.vertices); c=np.empty(k*3); o.data.vertices.foreach_get('co',c); a.data.foreach_set('vector',(c.reshape(-1,3)+i*1.9+j*.7).ravel()); S.append((o,i,j,n))
        pts[nm]=(x,-.53,.0); pts['n'+nm]=(x,0,.2+dh*n+.05)
    l=point((X[0],-.8,1.2),14,.14); label('languages',pts)
    def pose(t):
        for o,i,j,n in S:
            u=((t-.10*i)%1.); k=half(min(1,u/.62)) if u<.62 else 0; o.location.z=.2+dh*j+.034*j*k; o.rotation_euler.z=k*.5*(1 if j%2 else -1)*TAU/16*2
    return pose
def wins():
    """1 hackathon, 2 debate titles, 3 MUN awards: one cup each."""
    M=marble(scale=1.6); G=glow(power=1.); P=solid((.028,.028,.03),.55); hs=(1.02,.62,.30); X=(0,-1.32,1.36); W_=(1.05,1.35,1.55)
    for x,h,w in zip(X,hs,W_): box((w,1.0,h),(x,0,h/2),P,.018)
    pr=[(0,0),(.17,0),(.175,.02),(.16,.05),(.06,.075),(.035,.12),(.032,.20),(.05,.235),(.035,.27),(.08,.30),(.17,.36),(.215,.46),(.235,.60),(.245,.70),(.235,.71),(.22,.70),(.20,.58),(.15,.42),(0,.36)]
    q=np.array(pr); tt=np.linspace(0,len(pr)-1,120); prof=np.stack([np.interp(tt,range(len(pr)),q[:,0]),np.interp(tt,range(len(pr)),q[:,1])],1); fl=lambda a,R,z: R*(1-(.10*(.5+.5*np.cos(a*12))**1.5 if .30<z<.62 else 0)); C=[]
    def cup(x,y,h,m,s,p):
        o=lathe(prof,m,(x,y,h),n=144,flute=fl); o.scale=(s,s,s); C.append((o,h,p))
        for sd in (-1,1):                    # handles
            a=np.linspace(-1.25,1.75,26); cx_,cz_=.235*sd,.535; pth=np.stack([cx_+sd*.115*np.cos(a),0*a,cz_+.125*np.sin(a)],1); b=np.linspace(0,TAU,12,endpoint=False); VV=[]
            for v_,a_ in zip(pth,a): nn=np.array([sd*math.cos(a_),0,math.sin(a_)]); VV.append(v_+.021*(np.cos(b)[:,None]*nn+np.sin(b)[:,None]*np.array([0,1,0])))
            i=np.arange(26*12).reshape(26,12); j=np.roll(i,-1,1); hd=mesh('hd',np.concatenate(VV),np.stack([i[:-1],j[:-1],j[1:],i[1:]],-1).reshape(-1,4)[:,::-1 if sd<0 else 1],m); hd.parent=o
        return o
    cup(0,0,hs[0],G,1.32,0.)
    for i,dx in enumerate((-.32,.32)): cup(X[1]+dx,0,hs[1],M,.98,.2+.17*i)
    for i,dx in enumerate((-.50,0,.50)): cup(X[2]+dx,0,hs[2],M,.88,.45+.15*i)
    l=point((0,-.8,1.5),16,.14); label('wins',dict(a=(0,-.5,hs[0]/2),b=(X[1],-.5,hs[1]/2),c=(X[2],-.5,hs[2]/2)))
    def pose(t):
        for o,h,p in C:
            u=(t-p)%1.; k=half(min(1,u/.55)) if u<.55 else 0; o.location.z=h+.20*k; o.rotation_euler.z=-.35+sm(u/.55)*math.pi
    return pose
ALL.update(kirana=kirana,recurrence=recurrence,sentinel=sentinel,shocktwin=shocktwin,dhristi=dhristi,activity=activity,languages=languages,wins=wins)
SIZE=dict(activity=(1280,720))
