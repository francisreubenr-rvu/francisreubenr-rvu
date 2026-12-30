"""Section headings, the river of tools, and the closing door."""
from world import *
import world; _WORLD = 1; P = world.P

def hermite(key):
    key = np.array(key, float); M = np.gradient(key, axis=0); m = len(key)-1
    def f(u):
        i = min(int(u*m), m-1); k = u*m-i
        return (2*k**3-3*k*k+1)*key[i]+(k**3-2*k*k+k)*M[i]+(-2*k**3+3*k*k)*key[i+1]+(k**3-k*k)*M[i+1]
    return f

def ribbon(key, w, dur, id, n=12, N=16, K=16, amp=40, waves=2.2, twists=1.5, ends=(5, 5), base=.5, grad=(0, 3200), ph=0, shift=.2):
    c = hermite(key); defs, paint = silk_paint(id, n, grad[0], 0, grad[1], 0, shift)
    env = lambda u: (min(1, u*ends[0]) if ends[0] else 1)*(min(1, (1-u)*ends[1]) if ends[1] else 1)
    def cen(u, p):
        q = c(u); a = amp*(.35+.65*env(u)) if ends[0] or ends[1] else amp; t = TAU*(u*waves-p)
        return (q[0]+a*.3*math.sin(t+1), q[1]+a*math.sin(t))
    wid = lambda u, p: (3+w*env(u)**.8)*(1+.18*math.sin(TAU*(u*1.7-p)))
    tw = lambda u, p: base+1.1*math.sin(TAU*(u*twists-p))+.45*math.sin(TAU*(u*twists*1.7-p)+1)
    hi = P['silk'][5][1]
    return defs, silk(cen, wid, tw, paint, dur, n=n, N=N, K=K, ph=ph, sheen=[(-.98, hi, 4, .5), (.98, hi, 4, .45)])

PLANETS = [[(0,'#fffef0'),(.35,'#fff0a0'),(.7,'#ffcf4a'),(1,'#ff9a45')], [(0,'#f4fffb'),(.35,'#b8f5e6'),(.7,'#5fdccf'),(1,'#2fa9d0')],
    [(0,'#fff8f6'),(.35,'#ffd3d6'),(.7,'#ff8fae'),(1,'#f0609a')], [(0,'#fdf8ff'),(.35,'#e2d2ff'),(.7,'#b79bf7'),(1,'#8a78e8')]]
def planet(cx, cy, r, k, id):
    """A small bright world with one moon going round it."""
    d, b = sphere(cx, cy, r, id, pal=PLANETS[k]); K = 24; a = [TAU*j/K for j in range(K+1)]; dot = PLANETS[(k+2)%4][2][1]
    pos = [f'{num(cx+r*1.55*math.cos(q),1)} {num(cy+r*.42*math.sin(q)-r*.34*math.cos(q),1)}' for q in a]
    f = [math.sin(q) >= -1e-6 for q in a]                       # near half of the orbit
    c = f'<circle r="{num(r*.17)}" fill="{dot}"/>'
    half = lambda near: g(g(c, '', seq('opacity', ['1','1','0','0','1'] if near else ['0','0','1','1','0'], 12, times=[0,.499,.5,.999,1])), '', tseq('translate', pos, 12))
    return d, half(False)+b, half(True)

H = {  # word, front letters, ribbon path, moon phase
 'now': ('Now', {0, 2}, [(90,420),(420,250),(820,330),(1250,210),(1750,330),(2250,200),(2700,300),(3110,150)], 0, 0),
 'work': ('Work', {1, 3}, [(60,140),(380,330),(840,240),(1300,350),(1800,200),(2300,330),(2750,210),(3120,360)], 1, .2),
 'record': ('Record', {0, 2, 3, 5}, [(80,430),(420,260),(900,330),(1400,220),(1850,330),(2300,190),(2720,320),(3110,170)], 2, .4),
 'toolkit': ('Toolkit', {0, 2, 4, 6}, [(60,150),(420,320),(900,230),(1400,340),(1850,210),(2300,340),(2720,220),(3120,350)], 3, .6),
}
def head(k):
    w, fr, key, mp, ph = H[k]
    d, s = ribbon(key, 88, 16, 's', n=11, N=16, K=14, amp=34, waves=1.8, ph=ph, ends=(4, 4))
    dm, m, near = planet(2700, 262, 150, mp, 'm')
    L = letters(swell(w, 120, 440, 470, 260, 860, 9, .11, ph, 4), P['ink'])
    return svg(3200, 540, sparks([(1900,90,26),(2280,470,22),(1500,470,20),(3000,80,24)])+m+''.join(l for i, l in enumerate(L) if i not in fr)+s+near+''.join(l for i, l in enumerate(L) if i in fr), d+dm, w)

ROWS = [['Python','TypeScript','Rust','SQL','C','JavaScript','React','Next.js'], ['FastAPI','Supabase','Prisma','Git','Vercel','Railway','Cloudflare Workers','OpenRouter','ESP32']]
def river():
    W, HH = 3200, 760; size = 235
    d, s = ribbon([(-250,400),(300,340),(850,410),(1400,330),(1950,410),(2500,330),(3050,400),(3450,360)], 78, 18, 's', n=12, N=18, K=16, amp=34, waves=2, ends=(0, 0))
    o = ['', '']
    for r, words in enumerate(ROWS):
        x = 0; body = ''
        for i, wd in enumerate(words):
            wt = 330 if (i+r) % 2 else 760; p = ''; x0 = x
            for ch in wd:
                gd, gw = glyph(ch, wt, size)
                if ch != ' ': p += f'<path d="{gd}" transform="translate({num(x)} 0)"/>'
                x += gw+3
            u = i/len(words)
            body += g(p, '', tosc('translate', '0 -20', '0 20', 6, u*3))
            x += 60; body += el('circle', f'cx="{num(x)}" cy="-62" r="13" fill="{P["w2"]}"', tosc('translate', '0 -20', '0 20', 6, u*3+.12)); x += 60
        dur = x/ (62 if r == 0 else 54); a, b = ('0', num(-x)) if r == 0 else (num(-x), '0')
        y = 262 if r == 0 else 640
        o[r] = g(g(g(body, f'id="r{r}"')+f'<use href="#r{r}" x="{num(x)}"/>', '', tseq('translate', [a+' 0', b+' 0'], dur)), f'transform="translate(0 {y})" fill="{P["ink"]}"')
    d += lin('fa', [(0,'#fff',0),(.09,'#fff'),(.91,'#fff'),(1,'#fff',0)])+f'<mask id="mk" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{HH}"><rect width="{W}" height="{HH}" fill="url(#fa)"/></mask>'
    return svg(W, HH, g(o[0]+s+o[1], 'mask="url(#mk)"'), d, 'Toolkit')

def foot():
    W, HH = 3200, 1240
    dd, dr = door(2560, 960, 700, 'd')
    # the same silk, going home: wide on the left, down to nothing at the orb
    c = hermite([(60,180),(330,420),(760,560),(1200,470),(1640,640),(2030,900),(2380,985),(2570,800),(2599,500)]); n = 13
    d, paint = silk_paint('s', n, 0, 0, 3000, 0, .2)
    cen = lambda u, p: (c(u)[0]+16*math.sin(TAU*(u*2-p)+1), c(u)[1]+52*min(1, (1-u)*4)*min(1, u*5+.2)*math.sin(TAU*(u*2-p)))
    wid = lambda u, p: (2+16*min(1, (1-u)*9)+135*min(1, (1-u)*2.2)**1.6*min(1, u*5)**.8)*(1+.18*math.sin(TAU*(u*1.7-p)))
    tw = lambda u, p: .5+1.1*math.sin(TAU*(u*1.6-p))+.45*math.sin(TAU*(u*2.7-p)+1)
    hi = P['silk'][5][1]
    s = silk(cen, wid, tw, paint, 18, n=n, N=18, K=16, sheen=[(-.98, hi, 4, .5), (.98, hi, 4, .45)])
    d += lin('sp', [(0,P['spill'],.75),(1,P['spill'],0)], 0,0,0,1)
    sp = el('path', 'fill="url(#sp)"', osc('d', 'M2399 960L2721 960L2930 1230L2170 1230z', 'M2399 960L2721 960L2840 1230L2270 1230z', 16))
    L = letters(swell('Say hello', 120, 760, 640, 260, 880, 12, .075, 0, 4), P['ink'])
    fr = {0, 1, 4, 5, 7}
    c1, k1 = cloudlet(1750, 330, 330, 'c1', 100, 28, 0, .6); c2, k2 = cloudlet(700, 1120, 420, 'c2', 110, 32, .3, .5); d += c1+c2
    sky = k1+k2+sparks([(1500,140,36),(2080,480,30),(180,1060,30),(3040,240,36),(1500,1060,34)])+birds([(1900,190,1),(2040,120,.75)])
    fl = flowers([(2170,1035,120,32),(2245,1062,84,24),(2318,1025,190,42),(2900,1020,150,40),(3010,1055,200,44)])
    return svg(W, HH, sky+ripples(2560, 978, 180, 610, 5, 18, .15, w=5, op=.8)+sp+''.join(l for i, l in enumerate(L) if i not in fr)+dr+fl+s+''.join(l for i, l in enumerate(L) if i in fr), d+dd, 'Say hello')
