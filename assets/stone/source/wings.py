"""Two carved wings, wrapped shut like a cloak, that open on a blade of light."""
from base import *
ss = lambda x: (lambda x: x*x*x*(x*(6*x-15)+10))(np.clip(x,0,1))
NU, NV = 11, 34
def feather():
    """Unit feather: u across, v along, closed lens section. Returns u, v, lift, barb, quads."""
    u = np.linspace(-1,1,NU); v = np.linspace(0,1,NV); U, V = np.meshgrid(u, v)
    w = np.where(V<.12, .55+.45*np.sin(V/.12*math.pi/2), 1.)*np.sqrt(np.clip(1-np.clip((V-.62)/.38,0,1)**2.3,0,1))
    w = np.maximum(w, .02)
    top = (.62*(1-U**2)**.8 + .5*np.exp(-(U/.12)**2)*(1-.6*V))
    bot = -.22*(1-U**2)**.8 - .3*np.exp(-(U/.12)**2)*(1-.6*V)
    barb = np.abs(U)
    idx = np.arange(NU*NV).reshape(NV,NU); q = []
    for off, fl in ((0,0),(NU*NV,1)):
        a,b,c,d = idx[:-1,:-1]+off, idx[:-1,1:]+off, idx[1:,1:]+off, idx[1:,:-1]+off
        q.append(np.stack([a,b,c,d] if not fl else [d,c,b,a],-1).reshape(-1,4))
    n = NU*NV
    def strip(e, fl):
        a,b,c,d = e[:-1], e[1:], e[1:]+n, e[:-1]+n; return np.stack([a,b,c,d] if fl else [d,c,b,a],-1)
    q += [strip(idx[:,0],0), strip(idx[:,-1],1), strip(idx[0],1), strip(idx[-1],0)]
    f = lambda A,B: np.concatenate([A.ravel(),B.ravel()])
    return f(U,U), f(V,V), f(w,w), f(top,bot), f(barb,barb), np.concatenate(q)
FU, FV, FW, FL, FB, FQ = feather()
# rows: count, base inset from the arm, length factor, width, layer depth, s-range
ROWS = [(24,.00,1.00,.150,.000,(.02,1.)), (22,.02,.62,.125,.040,(.0,.97)), (24,.03,.40,.098,.074,(.0,.96)), (26,.03,.255,.078,.103,(.0,.95)), (28,.02,.165,.062,.126,(.0,.95)), (30,-.02,.115,.052,.142,(.0,.96))]
rng = np.random.default_rng(4)
FE = []
VENTRAL = [(20,.03,.46,.12,-.036,(.0,.97)),(22,.03,.25,.09,-.062,(.0,.95)),(24,.02,.14,.065,-.082,(.0,.95))]
for side in (1,-1):
    for r,(n,ins,lf,wd,dp,(a,b)) in enumerate(ROWS+VENTRAL):
        for i in range(n):
            s = a+(b-a)*(i+(.5 if r%2 else 0))/(n-.5); FE.append((side, r, s, ins, lf*(1+rng.normal(0,.035)), wd, dp, rng.normal(0,1,4)))
def arm(s, o):
    """Leading edge of the wing in its own sheet: shoulder, wrist, hand. o = how open."""
    P0, P1, P2, P3 = [(1-o)*np.array(p)+o*np.array(q) for p,q in (((.02,1.55),(.02,1.62)),((.30,2.12),(.62,2.35)),((.86,2.22),(1.38,2.72)),((1.16,1.62),(1.98,2.62)))]
    return (1-s)**3*P0+3*(1-s)**2*s*P1+3*(1-s)*s*s*P2+s**3*P3
def wing(o_of, sway=0.):
    """All feathers of one wing at openness o_of(s)."""
    out = []
    for side, r, s, ins, lf, wd, dp, e in FE:
        o = float(o_of(s)); p = arm(s, o); t = arm(min(s+.01,1), o)-arm(max(s-.01,0), o); t /= np.linalg.norm(t)
        L0 = (1-o)*(1.55+.75*math.sin(math.pi*min(1,s*.9+.05))+.25*s) + o*(1.15+1.05*s**1.2)
        ang = (1-o)*(-math.pi/2-.16+.20*s) + o*(-math.pi/2-.18+1.62*s**1.25)
        ang += .02*e[0]+sway*s*.05
        L = L0*lf; W = wd*(1.+.25*(r==0)*(s-.4))*(1+.05*e[1])*(1-.12*(1-o))
        d = np.array([math.cos(ang), math.sin(ang)]); n = np.array([-d[1], d[0]])
        base = p - np.array([-t[1],t[0]])*ins*0 + d*(-.03+ins)
        bend = .10*(1-o)+.16*o*(s-.3)                        # feathers sweep along their length
        x = FU*FW*W*.62; y = FV*L
        a = base[0]+d[0]*y+n[0]*(x+bend*L*FV**2*.5); h = base[1]+d[1]*y+n[1]*(x+bend*L*FV**2*.5)
        roll = .22+.05*e[2]; th = (.050 if r==0 else .042)*(.6+lf*.5)
        fl = -1 if dp<0 else 1
        z = dp + fl*FL*th + x*roll + fl*(.055*FV**2.5*(1+.6*e[3])*(1 if r else .5) - .03*FV)
        out.append((side, a, h, z, dp))
    return out
TS, TC = 60, 14
def tubes(o_of):
    out = []; ph = np.linspace(0,TAU,TC,endpoint=False)
    for side in (1,-1):
        for j in range(TS):
            s = j/(TS-1); o = float(o_of(s)); p = arm(s,o); t = arm(min(s+.01,1),o)-arm(max(s-.01,0),o); t /= np.linalg.norm(t); n = np.array([-t[1],t[0]])
            r = (.105+.03*math.exp(-((s-.38)/.14)**2))*(1-.72*s**1.6)*math.sqrt(max(1-((s-.5)/.5)**14,0))+.004
            out.append((side, p[0]+n[0]*(np.cos(ph)*r-.045), p[1]+n[1]*(np.cos(ph)*r-.045), .035+np.sin(ph)*r*.95, 0, s))
    return out
def shape(o_of, kclosed=2.35, kopen=.34, sway=0.):
    VV = []
    for side,a,h,z,dp,s in [(*q, f[2]) for q,f in zip(wing(o_of,sway), FE)]+tubes(o_of):
        o = float(o_of(s)); k = kclosed*(1-o)+kopen*o; R = 1/k
        th = np.clip(a,0,None)*k; aa = np.minimum(a,0)
        rr = R+z+(.05 if side<0 else .0)*(1-o)
        # taper the cloak toward the feet
        tp = 1-(1-o)*.30*np.clip((1.3-h)/1.9,0,1)
        x = rr*np.sin(th)*tp+aa; y = .55*(1-o)*0 + (rr*np.cos(th)-R)*tp + (.42*(1-o)+.10*o)
        VV.append(np.stack([side*x, y, h],1))
    return np.concatenate(VV)
def tq():
    q = []
    for k,side in enumerate((1,-1)):
        i = np.arange(TS*TC).reshape(TS,TC)+k*TS*TC; j = np.roll(i,-1,1); f = np.stack([i[:-1],j[:-1],j[1:],i[1:]],-1).reshape(-1,4); q.append(f if side<0 else f[:,::-1])
    return np.concatenate(q)
def build(m):
    n = len(FU); Q = np.concatenate([(FQ if (fe[0]>0)==(fe[6]>=0) else FQ[:,::-1])+i*n for i,fe in enumerate(FE)]+[tq()+n*len(FE)])
    V = shape(lambda s: 0.); o = mesh('wings', V, Q, m, rest=shape(lambda s: .8)); b = o.data.attributes.new('barb','FLOAT_VECTOR','POINT')
    B = np.concatenate([np.stack([FB*fe[5], FV*fe[4]*1.6, 0*FB],1) for fe in FE]+[np.zeros((2*TS*TC,3))]); b.data.foreach_set('vector', B.astype(np.float32).ravel()); return o
