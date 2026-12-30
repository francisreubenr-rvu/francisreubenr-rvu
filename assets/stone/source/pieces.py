"""Eight sculptures for eight projects. Each scene returns pose(t), t in [0,1), and loops."""
from base import *
import bmesh
ORG = (1,.07,.0)
def link(o): bpy.context.scene.collection.objects.link(o); return o
def box(size, loc, m, bev=.02, seg=3, rot=(0,0,0)):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    if bev: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bev, segments=seg, profile=.5, affect='EDGES')
    me = bpy.data.meshes.new('b'); bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new('b', me)); o.location = loc; o.rotation_euler = rot; me.materials.append(m)
    rest(o, np.array(loc)); 
    for p in me.polygons: p.use_smooth = False
    return o
def rest(o, off=np.zeros(3)):
    me = o.data; n = len(me.vertices); c = np.empty(n*3); me.vertices.foreach_get('co', c); a = me.attributes.new('rest','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector', (c.reshape(-1,3)+off*1.7).ravel())
def lathe(prof, m, loc=(0,0,0), n=96, smooth=True, flute=None):
    """prof: list of (r,z). flute(ang,r,z)->r for carved columns."""
    P = np.array(prof, float); a = np.linspace(0,TAU,n,endpoint=False); V = []
    for r,z in P:
        rr = flute(a,r,z) if flute else np.full(n,r); V.append(np.stack([rr*np.cos(a), rr*np.sin(a), np.full(n,z)],1))
    V = np.concatenate(V); i = np.arange(len(P)*n).reshape(-1,n); j = np.roll(i,-1,1); F = np.stack([i[:-1],j[:-1],j[1:],i[1:]],-1).reshape(-1,4)
    o = mesh('l', V, F, m, smooth, rest=V+np.array(loc)*1.7); o.location = loc; return o
def rod(a, b, r, m, n=24):
    a, b = Vector(a), Vector(b); L = (b-a).length; o = lathe([(0,0),(r,0),(r,L),(0,L)], m, n=n); o.location = a; o.rotation_euler = (b-a).to_track_quat('Z','Y').to_euler(); return o
def ball(r, loc, m, n=48):
    a = np.linspace(-math.pi/2,math.pi/2,n); return lathe([(r*math.cos(q)+1e-5, r*math.sin(q)) for q in a], m, loc, n*2)
def point(loc, e, rad=.08, col=(1,.20,.025)):
    d = bpy.data.lights.new('p','POINT'); d.energy = e; d.color = col; d.shadow_soft_size = rad; o = link(bpy.data.objects.new('p',d)); o.location = loc; return o
def noise(p, f, seed=0):
    from mathutils import noise as N
    return np.array([N.noise(Vector((q[0]*f+seed, q[1]*f, q[2]*f))) for q in p])
CAM = dict(emet=((-2.1,-8.6,1.7),(.02,0,1.55),62), verdict=((-1.5,-9.0,1.7),(.12,0,1.42),62), suzune=((0,-9.2,2.9),(0,0,1.45),62), quorum=((0,-8.2,3.9),(0,0,.98),60),
    takeoff=((-4.8,-7.0,3.0),(.02,.05,1.12),60), strings=((-3.9,-6.3,3.0),(.0,0,.86),62), marque=((-2.3,-8.3,2.1),(0,0,1.45),62), stonks=((1.9,-8.4,1.45),(0.02,0,1.42),62))
def set_stage(w, h, spp, cam=None, floor=True, name=None):
    s = stage(w, h, spp, cam=cam or CAM[name])
    area((-5.2,-1.5,3.9),(0,0,1.0),.45,470,(1,.955,.89)); area((4.2,3.2,2.6),(0,0,1.1),.5,330,(.88,.94,1),2.2); area((1.5,-8,2.),(0,0,1),5,20)
    if floor:
        bpy.ops.mesh.primitive_plane_add(size=30); f = bpy.context.object; f.is_shadow_catcher = True; f.data.materials.append(solid((.3,.3,.3),.9))
    return s
def plinth(w=2.5, d=1.5, h=.26, m=None): return box((w,d,h),(0,0,h/2), m or solid((.028,.028,.03),.55), .018)

def emet():
    M = marble(scale=.9, bump=.6, chisel=.55); plinth(1.9,1.35); NZ, NY = 160, 40; H, D, W, z0 = 2.2, .5, .66, .26
    g = np.random.default_rng(2); kz = np.array([0,.07,.16,.21,.33,.38,.47,.60,.64,.78,.86,1]); kx = np.array([.10,.05,.11,.02,.07,-.04,-.01,-.10,-.03,-.09,.02,.05])
    crack = lambda z: np.interp(z,kz,kx)
    def half(sd):
        V=[];F=[];base=0
        def grid(P):
            nonlocal base
            a,b=P.shape[:2]; i=np.arange(a*b).reshape(a,b)+base; F.append(np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)); V.append(P.reshape(-1,3)); base+=a*b
        z=np.linspace(0,1,NZ); y=np.linspace(-1,1,NY); u=np.linspace(0,1,24)
        top=lambda x: H*(1-.055*np.clip(x*sd,0,1)-.03*x)
        cr=lambda Z,Y: crack(Z)+.05*np.sin(Y*1.9+Z*5)+.012*np.sin(Y*7+Z*31)+.008*np.sin(Z*77+Y*3)
        def pt(X01,Y,Z):
            c=cr(Z,Y); wid=W*(1-.10*Z); x=c+(sd*wid-c)*X01; return np.stack([x, Y*D*(1-.08*Z), z0+Z*top(x)],-1)
        Z,Y=np.meshgrid(z,y,indexing='ij'); i0=pt(0*Z,Y,Z); i1=pt(0*Z+1,Y,Z)
        Z2,U=np.meshgrid(z,u,indexing='ij'); fr=pt(U,0*U-1,Z2); bk=pt(U,0*U+1,Z2); Y3,U3=np.meshgrid(y,u,indexing='ij'); tp=pt(U3,Y3,0*Y3+1)
        s=sd>0
        fl=lambda P,f: P if f else P[:,::-1]
        grid(fl(i0,not s)); grid(fl(i1,s)); grid(fl(fr,s)); grid(fl(bk,not s)); grid(fl(tp,s))
        V=np.concatenate(V);F=np.concatenate(F)
        n=noise(V,1.7,3)*.06+noise(V,5,9)*.03+noise(V,13,2)*.010; c=np.array([sd*.3,0,1.2]); d=V-c; d/=np.linalg.norm(d,axis=1)[:,None]; V=V+d*n[:,None]*np.array([1,1,.5]); return mesh('h',V,F,M,True)
    a,b=half(-1),half(1); gl=box((.52,.02,2.0),(0.0,.30,1.25),glow(power=1.),0); L=[point((.02,.0,z),0) for z in (.7,1.3,1.9)]
    def pose(t):
        o=.5-.5*math.cos(TAU*t); k=.014+.070*o; a.location.x=-k; b.location.x=k; a.rotation_euler.y=-.022*o; b.rotation_euler.y=.03*o
        for i,l in enumerate(L): l.data.energy=(8+22*o)*(1+.25*math.cos(TAU*(2*t)+i*2.1)*(1 if i!=1 else -1)*0+.0)
    return pose
def verdict():
    M=marble(); K=solid((.02,.02,.022),.28,1.); plinth(1.5,1.1)
    tri=lathe([(0,0),(.5,0),(.5,.02),(.05,1.12),(0,1.12)],M,(0,0,.26),n=4,smooth=False); tri.rotation_euler.z=math.pi/4
    piv=link(bpy.data.objects.new('e',None)); piv.location=(0,0,1.44); bm=box((3.5,.34,.075),(0,0,0),K,.012); bm.parent=piv
    c1=box((1.0,1.0,1.0),(-1.10,0,.54),marble(scale=1.1,chisel=.5),.035); c1.parent=piv; c1.rotation_euler.z=.32
    s=ball(.17,(1.45,0,.21),glow(power=1.)); s.parent=piv; l=point((1.45,-.0,.45),20); l.parent=piv
    def pose(t):
        a=math.sin(TAU*t)*.055; piv.rotation_euler.y=.17+a; c1.rotation_euler.z=.32+.05*math.sin(TAU*t); s.location.x=1.45+.05*math.sin(TAU*t); l.location.x=s.location.x
    return pose
def bell():
    M=marble(); K=solid((.035,.033,.032),.30,1.); NR=150; NA=120; r=np.linspace(0,1.28,NR); a=np.linspace(0,TAU,NA,endpoint=False); R,A=np.meshgrid(r,a,indexing='ij')
    lathe([(0,0),(1.28,0),(1.30,.02),(1.30,.24),(1.28,.26)],M,n=128)
    base=np.stack([R*np.cos(A),R*np.sin(A),0*R],-1).reshape(-1,3); i=np.arange(NR*NA).reshape(NR,NA); j=np.roll(i,-1,1); D=mesh('d',base,np.stack([i[:-1],i[1:],j[1:],j[:-1]],-1).reshape(-1,4),M)
    p=[(0,1.0),(.10,.995),(.22,.97),(.31,.90),(.36,.78),(.385,.60),(.42,.38),(.49,.18),(.60,.03),(.625,0),(.60,-.015),(.56,.0),(.46,.16),(.385,.36),(.35,.6),(.32,.78),(.26,.88),(0,.93)]
    q=np.array(p); tt=np.linspace(0,len(p)-1,140); prof=np.stack([np.interp(tt,range(len(p)),q[:,0]),np.interp(tt,range(len(p)),q[:,1])],1)
    ker=np.ones(5)/5; pr=np.pad(prof,((2,2),(0,0)),'edge'); prof=np.stack([np.convolve(pr[:,k],ker,'valid') for k in (0,1)],1)
    pv=link(bpy.data.objects.new('e',None)); pv.location=(0,0,2.62); sc=1.18; bl=lathe(prof*sc,K,(0,0,-1.42),n=128); bl.parent=pv
    for z,rr in ((.60,.392),(.565,.398),(.20,.487)): 
        k=lathe([(rr*sc-.01,z*sc-.012),(rr*sc+.012,z*sc-.006),(rr*sc+.012,z*sc+.006),(rr*sc-.01,z*sc+.012)],K,(0,0,-1.42),n=96); k.parent=pv
    c=rod((0,0,-.22),(0,0,3),.028,K); c.parent=pv
    cl=link(bpy.data.objects.new('e',None)); cl.location=(0,0,2.40); b=ball(.14,(0,0,-1.27),glow(power=1.1)); b.parent=cl; l=point((0,0,-1.22),24); l.parent=cl
    def pose(t):
        pv.rotation_euler.y=.20*math.sin(TAU*t); cl.rotation_euler.y=.235*math.sin(TAU*t-.55); env=np.exp(-R*.55)*np.clip((1.28-R)/.2,0,1)*np.clip(R/.12,0,1)
        P=base.copy(); P[:,2]=(.26+.034*env*np.sin(TAU*(R*4.6-2*t))).ravel(); move(D,P)
    return pose
def quorum():
    M=marble(scale=1.6,bump=.7); lathe([(0,0),(1.62,0),(1.64,.02),(1.64,.14),(1.62,.16),(0,.16)],solid((.028,.028,.03),.55),n=160)
    g=np.random.default_rng(5); n=6; S=[]
    for i in range(n):
        a=TAU*(i+.5)/n; h=1.25+.45*g.random(); V=[];w,d=.25,.13
        o=box((w*2,d*2,h),(0,0,0),M,.03,3); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=9,use_grid_fill=True); bm.to_mesh(o.data); bm.free()
        k=len(o.data.vertices); c=np.empty(k*3); o.data.vertices.foreach_get('co',c); c=c.reshape(-1,3); f=(c[:,2]/h+.5); c[:,0]*=1-.22*f; c[:,1]*=1-.15*f; c+= (noise(c+i*3,2.1,i)*.05+noise(c,8,i)*.012)[:,None]*np.sign(c)*np.array([1,1,.6])
        move(o,c); a_=o.data.attributes['rest']; a_.data.foreach_set('vector',(c+i*2.3).ravel()); [setattr(p,'use_smooth',True) for p in o.data.polygons]
        o.location=(1.2*math.cos(a),1.2*math.sin(a),.16+h/2-.02); o.rotation_euler=(0,0,a+math.pi/2); S.append((o,a,h))
    b=lathe([(0,0),(.2,0),(.2,.10),(0,.10)],glow(power=1.1),(0,0,.16),n=64); l=point((0,0,.62),70,.05); sp=spot((-4,-3,4.6),(0,0,.6),0,40)
    def pose(t):
        a=TAU*t; l.location=(.30*math.cos(a),.30*math.sin(a),.62)
        for i,(o,q,h) in enumerate(S): o.location.z=.16+h/2-.02+.10*(.5+.5*math.sin(a-q)); 
    return pose
def wipe(T,dm,bs,off):
    """Orange crosses the slab as a hard edge instead of a fade, which would turn the marble pink."""
    N=T.nodes.new; L=T.links.new; a=N('ShaderNodeAttribute'); a.attribute_name='rest'; x=N('ShaderNodeSeparateXYZ'); L(a.outputs['Vector'],x.inputs[0]); r=[]
    for nm in ('on','off'):
        e=N('ShaderNodeValue'); e.name=nm; q=N('ShaderNodeMath'); q.operation='SUBTRACT'; L(e.outputs[0],q.inputs[0]); L(x.outputs[0],q.inputs[1]); m=N('ShaderNodeMath'); m.operation='MULTIPLY'; m.use_clamp=True; L(q.outputs[0],m.inputs[0]); m.inputs[1].default_value=40; r.append(m.outputs[0])
    d=N('ShaderNodeMath'); d.operation='SUBTRACT'; d.use_clamp=True; L(r[0],d.inputs[0]); L(r[1],d.inputs[1]); L(d.outputs[0],dm.inputs[0]); L(d.outputs[0],bs.inputs['Emission Strength'])
def takeoff():
    M=marble(scale=1.0,rough=.3); plinth(2.3,2.3,.2); n=6; S=[]
    for i in range(n):
        mm=M.copy(); bs=mm.node_tree.nodes['Principled BSDF']; bs.inputs['Emission Color'].default_value=(*ORG,1); dm=mm.node_tree.nodes.new('ShaderNodeMix'); dm.name='dim'; dm.data_type='RGBA'; lk=bs.inputs['Base Color'].links[0].from_socket; mm.node_tree.links.new(lk,dm.inputs[6]); dm.inputs[7].default_value=(.01,.001,0,1); mm.node_tree.links.new(dm.outputs[2],bs.inputs['Base Color']); wipe(mm.node_tree,dm,bs,i*2.1); o=box((1.75,.075,1.18),(0,0,0),mm,.03,4); a=o.data.attributes['rest']; k=len(o.data.vertices); c=np.empty(k*3); o.data.vertices.foreach_get('co',c); a.data.foreach_set('vector',(c.reshape(-1,3)+i*2.1).ravel()); S.append((o,mm))
    l=point((0,-1.0,1.0),0,.2); e=lambda x: x*x*x*(x*(6*x-15)+10)
    def pose(t):
        # one full loop moves each slab one slot; the front one flies up, over and behind
        for i,(o,mm) in enumerate(S):
            s=i+e(min(1,max(0,t/.86)))         # slot position, 5 -> 6 is the flight
            if s<=n-1: y=.95-.40*s; z=.80; rx=-.10; em=max(0,min(1,(s-(n-2)-.55)/.4))
            else:
                f=s-(n-1); y=.95-.40*(n-1)*(1-f); z=.80+1.12*math.sin(math.pi*f)**.9; rx=-.10-.0*f; em=1-min(1,max(0,f-.30)*5)
            o.location=(0+.0*s,y,z); o.rotation_euler=(rx,0,0); nd=mm.node_tree.nodes; q=lambda v:i*2.1-.95+1.9*v; nd['on'].outputs[0].default_value=q(em if s<=n-1 else 1); nd['off'].outputs[0].default_value=q(0 if s<=n-1 else 1-em); nd['Principled BSDF'].inputs['Specular IOR Level'].default_value=.5*(1-em)
    return pose
def strings():
    M=marble(); K=solid((.62,.61,.60),.22,1.); plinth(3.3,1.55,.2)
    for sx in (-1,1): box((.34,1.5,.62),(sx*1.42,0,.51),M,.03)
    n=6; NS=80; NC=10; T=[]; u=np.linspace(0,1,NS); ph=np.linspace(0,TAU,NC,endpoint=False)
    for i in range(n):
        r=.040-.0042*i; y=.56-.224*i; m=glow(power=1.) if i==3 else K; i_=np.arange(NS*NC).reshape(NS,NC); j_=np.roll(i_,-1,1)
        o=mesh('s',np.zeros((NS*NC,3))+np.random.rand(NS*NC,3),np.stack([i_[:-1],j_[:-1],j_[1:],i_[1:]],-1).reshape(-1,4),m); T.append((o,r,y))
        for sx in (-1,1): b=ball(.062,(sx*1.42,y,.86),solid((.02,.02,.022),.3,1.),20)
    L=[point((x,T[3][2],1.05),5,.1) for x in (-.8,0,.8)]
    def pose(t):
        for i,(o,r,y) in enumerate(T):
            k=1+i%3; A=(.115,.10,.09,.17,.075,.065)[i]; w=A*np.sin(math.pi*k*u)*math.cos(TAU*((2+i%2)*t+i*.21)); x=-1.42+2.84*u; z=.88+w
            P=np.stack([np.repeat(x,NC), y+np.tile(np.cos(ph)*r,NS), np.repeat(z,NC)+np.tile(np.sin(ph)*r,NS)],1); move(o,P)
    return pose
def marque():
    M=marble(scale=2.2); K=solid((.03,.03,.032),.3,1.); plinth(2.9,.9,.2); x0=1.28
    for sx in (-1,1): box((.13,.22,2.0),(sx*x0,0,1.2),K,.02)
    for z in (.27,2.13): box((2*x0+.13,.22,.13),(0,0,z),K,.02)
    rows=4; r=.205; h=.125; B=[]; pf=[(r*math.cos(a)**.55 if math.cos(a)>0 else 0,h*math.sin(a)) for a in np.linspace(-math.pi/2,math.pi/2,24)]
    G=glow(power=1.)
    for j in range(rows):
        z=.62+.385*j; k=rod((-x0,0,z),(x0,0,z),.022,solid((.6,.6,.6),.25,1.))
        for i in range(7):
            o=lathe(pf,G if (j,i)==(2,3) else M,(0,0,0),n=56); o.rotation_euler=(0,math.pi/2,0); at=o.data.attributes['rest']; c=np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',c); at.data.foreach_set('vector',(c.reshape(-1,3)*1.+np.array([j*1.7,i*.9,0])).ravel()); B.append((o,j,i,z))
    l=point((0,-.45,1.39),14,.12); e=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x))); wd=2*h+.004; free=2*(x0-.065)-7*wd
    def pose(t):
        for o,j,i,z in B:
            t0=(.04+.036*(6-i)+.03*j); t1=(.52+.036*i+.03*j); k=e((t-t0)/.17)-e((t-t1)/.17)
            x=-x0+.065+wd*(i+.5)+free*k; o.location=(x,0,z)
            if (j,i)==(2,3): l.location.x=x
    return pose
def stonks():
    M=marble(scale=1.2); K=solid((.55,.55,.55),.3,1.); plinth(3.5,1.05,.22); X=np.linspace(-1.44,1.44,7); mid=[.55,.78,.66,1.0,.92,1.32,1.55]; ln=[.62,.72,.5,.8,.55,.86,.8]; ph=[0,.35,.7,.15,.55,.85,.3]
    fl=lambda a,r,z: r*(1-.085*np.abs(np.sin(a*8))**.6*0-.09*(.5+.5*np.cos(a*16))**1.5); C=[]
    for i,x in enumerate(X):
        L=ln[i]; r=.172; m=glow(power=1.) if i==5 else M; e=link(bpy.data.objects.new('e',None))
        zz=[(0,-L/2),(r*1.02,-L/2)]+[(r,q) for q in np.linspace(-L/2+.004,L/2-.004,12)]+[(r*1.02,L/2),(0,L/2)]
        o=lathe(zz,m,(0,0,0),n=160,flute=fl); o.parent=e; a=o.data.attributes['rest']; c=np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',c); a.data.foreach_set('vector',(c.reshape(-1,3)+i*1.9).ravel())
        q=rod((0,0,-L/2-.22),(0,0,L/2+.24),.017,K); q.parent=e; C.append((e,x,mid[i],ph[i]))
    l=point((X[5],-.5,1.4),16,.12)
    def pose(t):
        for i,(e,x,z,p) in enumerate(C): zz=.42+z*.82+.13*math.sin(TAU*(t-p))+.0; e.location=(x,0,zz); l.location.z=zz if i==5 else l.location.z
        l.location.z=C[5][0].location.z
    return pose
ALL=dict(emet=emet,verdict=verdict,suzune=bell,quorum=quorum,takeoff=takeoff,strings=strings,marque=marque,stonks=stonks)
