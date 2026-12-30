from world import *
import world; _WORLD = 1; P = world.P
def hero():
    W, H = 3200, 1980; n = 15
    defs, paint = silk_paint('s', n, 100, 0, 3200, 0, .2)
    # silk path: out of the door, left under line two, round, back across line one, away over the moon
    key = np.array([(2643,1125),(2610,1400),(2420,1650),(2040,1520),(1640,1250),(1200,1290),(740,1310),(370,1190),(195,935),(330,670),(660,570),(1040,630),(1450,600),(1900,400),(2340,440),(2760,330),(3000,120)], float)
    s = np.linspace(0, 1, len(key))
    M = np.gradient(key, axis=0)
    def cen(u, p):
        i = min(int(u*(len(key)-1)), len(key)-2); k = u*(len(key)-1)-i
        a, b, m0, m1 = key[i], key[i+1], M[i], M[i+1]
        q = (2*k**3-3*k*k+1)*a+(k**3-2*k*k+k)*m0+(-2*k**3+3*k*k)*b+(k**3-k*k)*m1
        amp = 58*min(1, u*4)*min(1,(1-u)*6)*(1-.72*math.exp(-((u-.43)/.085)**2)); w = TAU*(u*2.6-p)
        return (q[0]+amp*.5*math.sin(w+1), q[1]+amp*math.sin(w)+18*math.sin(TAU*(u*5-2*p)))
    wid = lambda u, p: (2+16*min(1,u*9)+122*min(1, u*2.6)**1.5+34*max(0,min(1,(u-.6)*5))-30*math.exp(-((u-.43)/.09)**2))*(1+.18*math.sin(TAU*(u*1.7-p)))*min(1,(1-u)*4.2)**.8
    tw = lambda u, p: .55+1.15*math.sin(TAU*(u*1.9-p))+.5*math.sin(TAU*(u*3.1-p)+1)
    S = silk(cen, wid, tw, paint, 20, n=n, N=24, K=16, sheen=[(-.98,P['silk'][5][1],4,.55),(.98,P['silk'][5][1],4,.5),(.35,'#fffaf0',3,.35)])
    d1, dr = door(2600, 1640, 780, 'd'); d2, mo = sphere(2400, 540, 400)
    defs += d1+d2
    # light on the water
    defs += lin('sp', [(0,P['spill'],.75),(1,P['spill'],0)], 0,0,0,1)
    spill = el('path', 'fill="url(#sp)"', osc('d', 'M2421 1640L2779 1640L3010 1960L2160 1960z', 'M2421 1640L2779 1640L2910 1960L2270 1960z', 16))
    wat = ripples(2600, 1660, 200, 600, 5, 18, .15, w=5, op=.8)
    L1 = letters(swell('Francis', 130, 790, 700, 260, 880, 12, .085, 0, 4), P['ink'])
    L2 = letters(swell('Reuben R', 130, 1480, 700, 260, 880, 12, .085, .45, 4), P['ink'])
    front = {0, 2, 4, 5, 6}; f2 = {0, 1, 4, 6}
    back = ''.join(l for i, l in enumerate(L1) if i not in front)+''.join(l for i, l in enumerate(L2) if i not in f2)
    fr = ''.join(l for i, l in enumerate(L1) if i in front)+''.join(l for i, l in enumerate(L2) if i in f2)
    return svg(W, H, wat+spill+mo+back+dr+S+fr, defs, 'Francis Reuben R')
if __name__ == '__main__':
    import sys
    for th in ('dark','light'):
        world.use(th); P = world.P
        kit.T = None; open(f'hero-{th}.svg','w').write(hero())
        for t in sys.argv[1:]:
            kit.T = float(t); open(f'/tmp/h-{th}-{t}.svg','w').write(hero())
