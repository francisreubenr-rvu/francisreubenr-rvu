"""One marble feather, falling past the last line."""
from base import *
def fgrid(NU=61,NV=260):
    u=np.linspace(-1,1,NU); v=np.linspace(0,1,NV); U,V=np.meshgrid(u,v)
    sh=np.clip((V-.13)/.87,0,1); w=.215*np.sin(np.clip(sh,0,1)**.62*math.pi)**.62*(1-.18*sh)+.0*V
    asym=np.where(U<0,.72,1.12); 
    # splits: barbs parted at a few places on each side
    cutd=np.ones_like(V)
    for sd,c,dp,wd in ((1,.36,.55,.012),(1,.62,.4,.010),(-1,.47,.6,.012),(-1,.74,.45,.010),(1,.83,.5,.008),(-1,.27,.35,.008)):
        vv=V-.13*np.abs(U)*1.0; m=(np.sign(U)==sd); cutd=np.where(m,cutd*(1-dp*np.exp(-((vv-c+.0)/wd)**2)*np.clip((np.abs(U)-.35)/.65,0,1)),cutd)
    x=U*w*asym*cutd; y=V*2.3+.16*np.abs(U)*w*2.2*np.clip(sh*4,0,1)*(V<.985)
    sweep=.34*(V-.2)**2; x=x+sweep*np.where(V>.2,1,.2)
    quill=.030*(1-.8*V); q=np.exp(-(np.abs(U*w)/.016)**2); ax=np.abs(U)*w
    top=.012+.05*(1-U**2)*np.clip(w/.2,0,1)*.55+quill*q; bot=-.010-quill*.7*q
    wq=np.where(V<.14,.020*(1-.2*V),0); x=np.where(V<.14,U*np.maximum(wq,np.abs(x-0)*0+w*np.where(U<0,.72,1.12))+0,x)
    curl=.42*(V-.45)**2-.30*(U**2)*w*1.2
    top=top+curl; bot=bot+curl
    n=NU*NV; i=np.arange(n).reshape(NV,NU); Q=[]
    a,b,c,d=i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]; Q+=[np.stack([a,b,c,d],-1).reshape(-1,4),np.stack([d,c,b,a],-1).reshape(-1,4)+n]
    def st(e,fl): A,B=e[:-1],e[1:]; return np.stack([A,B,B+n,A+n] if fl else [A+n,B+n,B,A],-1)
    Q+=[st(i[:,0],1),st(i[:,-1],0),st(i[0],0),st(i[-1],1)]
    P=np.concatenate([np.stack([x,y-1.15,top],-1).reshape(-1,3),np.stack([x,y-1.15,bot],-1).reshape(-1,3)])
    B=(np.stack([np.abs(U)*w,V*2.3,0*V],-1)*(V>.14)[...,None]).reshape(-1,3); return P,np.concatenate(Q),np.concatenate([B,B])
def set_feather(w,h,spp):
    stage(w,h,spp,cam=((0,-10,0),(0,0,0),70)); m=marble(grooves=True,bump=.35); P,Q,B=fgrid(); o=mesh('f',P,Q,m,rest=P*1.5); a=o.data.attributes.new('barb','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',B.astype(np.float32).ravel())
    area((-4.6,-3.0,4.2),(0,0,0),.4,560,(1,.955,.89)); area((3.6,3.6,1.0),(0,0,0),.4,300,(.95,.97,1),2.4); area((1.5,-8,-1.),(0,0,0),5,22)
    L=[]
    for z in np.linspace(-2.2,2.2,7):
        d=bpy.data.lights.new('p','POINT'); d.color=(1,.125,.006); d.shadow_soft_size=.05; d.energy=9; q=bpy.data.objects.new('p',d); bpy.context.scene.collection.objects.link(q); q.location=(0,.15,z)
    bpy.ops.mesh.primitive_cylinder_add(radius=.016,depth=12,location=(0,.30,0)); bpy.context.object.data.materials.append(glow())
    o.rotation_mode='XYZ'
    def pose(t):
        s=math.sin(TAU*2*t); c=math.cos(TAU*2*t); o.location=(.62*s,-.2,2.05-4.1*t+.12*math.cos(TAU*4*t)); o.rotation_euler=(1.15+.30*c,.95*c*.55+.95,.25*s+.1)
    return pose
