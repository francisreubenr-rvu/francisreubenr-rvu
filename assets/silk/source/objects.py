"""Eight impossible objects, one per project. All stand in the same water."""
from world import *
from strips import ribbon, hermite
import world; _WORLD = 1; P = world.P
W, H = 1600, 1000
def S(k): return ramp(P['silk'], k)
def water(cx=800, cy=880, r=560, n=4, r0=120, dur=16): return ripples(cx, cy, r0, r, n, dur, .15, w=4, op=.75)
def poly(p): return 'M'+'L'.join(num(a, 1)+' '+num(b, 1) for a, b in p)+'z'

def emet():
    """A watching eye over the water. The pupil is a keyhole; now and then it lets a drop fall."""
    cx, cy, w = 800, 470, 580; d = ''
    def lids(o, i=0):   # o = openness
        u = np.linspace(-1, 1, 9); up = [(cx+w*a, cy-(300*o)*(1-a*a)**.9-14*a) for a in u]; lo = [(cx+w*a, cy+(215*(.55+.45*o))*(1-a*a)**1.05-14*a) for a in u]
        return band_d(np.array(up), np.array(lo))
    blink = [1, 1.03, 1, .97, 1, .06, 1, 1.02, 1]; tm = [0, .15, .3, .45, .6, .635, .69, .85, 1]
    op = [lids(b) for b in blink]
    d += '<clipPath id="e">'+el('path', '', seq('d', op, 14, splines=1, times=tm))+'</clipPath>'
    d += rad('wh', [(0,'#fffaf0'),(.6,'#f6e6d2'),(1,'#c99a8d')])
    iris = ''
    for i in range(9):
        r = 232-i*20
        def ring(p, r=r, i=i):
            a = np.arange(12)/12*TAU; k = r*(1+.035*np.sin(3*a+TAU*p+i*.5)*(i > 0))
            return blob_d(np.stack([k*np.cos(a), k*np.sin(a)], 1))
        iris += el('path', f'fill="{S(.08+.095*i)}"', flow(ring, 9, 10))
    iris += f'<path d="M0 -74a50 50 0 0 1 27 92l24 74h-102l24 -74a50 50 0 0 1 27 -92z" fill="#120a18"/><circle cx="-78" cy="-88" r="26" fill="#fffaf0" opacity=".92"/>'
    gz = tseq('translate', [f'{a} {b}' for a, b in ((790,455),(900,465),(890,445),(690,460),(705,475),(790,455))], 14, splines=1, times=[0,.16,.36,.52,.63,1])
    lash = ''
    for i in range(13):
        a = -1+2*(i+.5)/13*1; x0 = cx+w*a*.93; y0 = cy-300*(1-(a*.93)**2)**.9-14*a-8; L = 100+22*math.cos(a*2)
        f = lambda k: line_d([(x0+a*150*q**1.6+k*34*q*q, y0-L*(q*1.25-.25*q*q)) for q in (0, .25, .5, .75, 1)])
        lash += el('path', f'fill="none" stroke="{S(.35+.4*abs(a))}" stroke-width="9" stroke-linecap="round"', osc('d', f(-1), f(1), 6, i/13))
    b = water()+lash+g(f'<rect x="150" y="120" width="1300" height="660" fill="url(#wh)"/>'+g(iris, '', gz), 'clip-path="url(#e)"')
    b += el('path', f'fill="none" stroke="{P["ink"]}" stroke-width="13" stroke-linejoin="round"', seq('d', op, 14, splines=1, times=tm))
    drop = lambda k, y: f'M800 {num(y-46*k)}C{num(800+10*k)} {num(y-20*k)} {num(800+30*k)} {num(y)} {num(800+30*k)} {num(y+18*k)}C{num(800+30*k)} {num(y+58*k)} {num(800-30*k)} {num(y+58*k)} {num(800-30*k)} {num(y+18*k)}C{num(800-30*k)} {num(y)} {num(800-10*k)} {num(y-20*k)} 800 {num(y-46*k)}z'
    ys = [(0, 690, .0), (.2, 694, .9), (.26, 704, 1), (.3, 726, 1), (.34, 768, 1), (.38, 830, 1), (.4, 876, .5), (.41, 880, 0), (1, 880, 0)]
    b += el('path', f'fill="{P["water"]}"', seq('d', [drop(k, y) for _, y, k in ys], 8, times=[a for a, *_ in ys]))
    return svg(W, H, b, d, 'Emet')

def verdict():
    """Scales weighing one honest star against a stack of paid-for coins."""
    d = lin('st', [(0,P['stone'][2]),(.35,P['stone'][0]),(1,P['stone'][1])]); L = 430; py = 235; cx = 800
    ang = lambda p: -7+6*math.sin(TAU*p)          # degrees, star side heavier
    def end(s): return lambda p: (cx+s*L*math.cos(math.radians(ang(p))), py+s*L*math.sin(math.radians(ang(p))))
    b = water(cy=885, r0=170)
    b += f'<path d="M765 {py}L745 850H855L835 {py}z" fill="url(#st)"/><path d="M600 885C600 840 700 838 800 838S1000 840 1000 885z" fill="url(#st)"/>'
    def pan(s):
        e = end(s); K = 16; v = [e(j/K) for j in range(K)]; v = [f'{num(a,1)} {num(c,1)}' for a, c in v]
        q = f'<path d="M0 0L-180 330M0 0L180 330M0 0L0 330" stroke="{P["dim"]}" stroke-width="5" fill="none"/>'
        if s < 0:
            st = poly([(118*math.sin(TAU*i/10)*(1 if i % 2 == 0 else .46), -118*math.cos(TAU*i/10)*(1 if i % 2 == 0 else .46)) for i in range(10)])
            q += f'<circle cx="0" cy="222" r="230" fill="url(#gl)"/>'+g(el('path', f'd="{st}" fill="{P["gold"]}" stroke="{P["gold"]}" stroke-width="22" stroke-linejoin="round"', tosc('rotate', '-9', '9', 7)), 'transform="translate(0 214)"')
        else:
            for i in range(5):
                x = [6, -9, 8, -5, 3][i]; y = 312-i*34
                q += g(f'<path d="M{x-88} {y-17}v24a88 22 0 0 0 176 0v-24z" fill="{S(.2)}"/><ellipse cx="{x}" cy="{y-17}" rx="88" ry="22" fill="{S(.46)}"/><ellipse cx="{x}" cy="{y-17}" rx="60" ry="13" fill="none" stroke="{S(.66)}" stroke-width="5"/>', '', tosc('translate', '-7 0', '7 0', 6, i*.13))
        q += f'<path d="M-205 326H205C190 408 90 430 0 430S-190 408 -205 326z" fill="url(#st)"/><path d="M-205 326H205" stroke="{P["ink"]}" stroke-width="8" stroke-linecap="round"/>'
        return g(q, '', tseq('translate', v+[v[0]], 10))
    d += rad('gl', [(0,P['gold'],.5),(1,P['gold'],0)])
    K = 16; rv = [num(ang(j/K), 2)+f' {cx} {py}' for j in range(K)]
    beam = f'<path d="M{cx-L-14} {py}C{cx-L*.5} {py-30} {cx-60} {py-58} {cx} {py-58}S{cx+L*.5} {py-30} {cx+L+14} {py}C{cx+L*.5} {py+10} {cx+60} {py+30} {cx} {py+30}S{cx-L*.5} {py+10} {cx-L-14} {py}z" fill="{S(.42)}"/><circle cx="{cx-L}" cy="{py}" r="17" fill="{P["ink"]}"/><circle cx="{cx+L}" cy="{py}" r="17" fill="{P["ink"]}"/>'
    b += pan(-1)+pan(1)+g(beam, '', tseq('rotate', rv+[rv[0]], 10))+f'<circle cx="{cx}" cy="{py-14}" r="40" fill="{P["gold"]}"/><circle cx="{cx}" cy="{py-84}" r="26" fill="{P["ink"]}"/>'
    return svg(W, H, b, d, 'verdict-room')

def suzune():
    """A small bell. Its sound leaves as silk."""
    d, s = ribbon([(520,690),(690,660),(860,670),(1030,610),(1200,560),(1370,460),(1540,330)], 86, 12, 's', n=11, N=13, K=16, amp=40, waves=1.5, grad=(500, 1560), ends=(5, 4), twists=1.6)
    d += lin('be', [(0,S(.12)),(.28,S(.62)),(.42,S(.84)),(.6,S(.6)),(1,S(.2))])
    bell = 'M0 0C70 4 118 60 134 170C150 300 170 370 236 430H-236C-170 370 -150 300 -134 170C-118 60 -70 4 0 0z'
    b = water(480, 880, 430, r0=90)
    arcs = ''
    for i in range(4):
        arcs += el('circle', f'cx="480" cy="640" fill="none" stroke="{P["w2"]}" stroke-width="6"', seq('r', ['150', '335'], 9, i/4), seq('opacity', ['0', '.6', '.25', '0'], 9, i/4))
    clap = g(f'<path d="M0 150V470" stroke="{P["dim"]}" stroke-width="10"/><circle cx="0" cy="486" r="46" fill="{P["gold"]}"/>', '', tosc('rotate', '13', '-13', 5, .06))
    sw = g(clap+f'<path d="{bell}" fill="url(#be)"/><path d="M-236 430H236" stroke="{P["ink"]}" stroke-width="16" stroke-linecap="round"/><path d="M-150 330H150M-141 296H141" stroke="{S(.1)}" stroke-width="6" opacity=".55"/>', '', tosc('rotate', '-9', '9', 5))
    b += arcs+s+g(f'<circle cx="0" cy="-34" r="38" fill="none" stroke="{P["ink"]}" stroke-width="14"/>'+sw, 'transform="translate(480 190)"')
    return svg(W, H, b, d, 'suzune')

def quorum():
    """Six empty chairs convene around a light."""
    d = rad('gl', [(0,P['gold'],.75),(.3,P['gold'],.28),(1,P['gold'],0)]); cx, cy = 800, 560; back, front = [], []
    d += rad('or', [(0,'#fffaf0'),(.55,P['gold']),(1,S(.45))], .5, .5, .55, .35, .3)
    ch = []
    for i in range(6):
        a = TAU*(i/6)+.0001; x, y = cx+570*math.cos(a), cy+40+235*math.sin(a); k = .78+.3*(math.sin(a)+1)/2; ch.append((math.sin(a), i, x, y, k, a))
    def chair(i, a, k):
        c, c2, c3 = [(S(.42), S(.2), S(.62)), (P['water'], mix(P['water'], '#10232c', .5), mix(P['water'], '#ffffff', .35)), (S(.64), S(.42), S(.8))][i % 3]
        f = -1 if math.cos(a) > 0 else 1; far = math.sin(a) < 0
        leg = lambda x, y, h: f'M{x} {y}v{h}'
        seat = 'M-78 0L-40 -44H84L52 0z'; bk = 'M-78 0L-40 -44V-250C-40 -274 -78 -240 -78 -214z'
        o = f'<path d="{leg(-34,-40,112)}{leg(78,-40,112)}" stroke="{c2}" stroke-width="13" stroke-linecap="round"/><path d="{seat}" fill="{c3}"/><path d="M-78 0H52V16H-78zM52 0L84 -44V-28L52 16z" fill="{c2}"/><path d="{leg(-71,8,118)}{leg(45,8,118)}" stroke="{c}" stroke-width="14" stroke-linecap="round"/><path d="{bk}" fill="{c}"/>'
        return f'<g transform="scale({num(f*k*1.08,2)} {num(k*1.08,2)})">{o}</g>'
    thr = ''
    for s, i, x, y, k, a in ch:
        f = lambda q: line_d([(x, y-60*k), ((x+cx)/2+q*24, (y-60+cy-150)/2-70+q*18), (cx, cy-150)])
        thr += el('path', f'fill="none" stroke="{P["w2"]}" stroke-width="5" stroke-dasharray="4 26" stroke-linecap="round" opacity=".95"', osc('d', f(-1), f(1), 7, i/6), seq('stroke-dashoffset', ['90', '0'], 4))
        e = g(g(chair(i, a, k), '', tosc('translate', '0 -20', '0 20', 6.5, i/6)), f'transform="translate({num(x)} {num(y)})"')
        (back if s < 0 else front).append((s, e))
    J = lambda q: ''.join(e for _, e in sorted(q, key=lambda z: z[0]))
    def orb(p):
        a = np.arange(12)/12*TAU; r = 92*(1+.05*np.sin(2*a+TAU*p)+.04*np.sin(3*a-TAU*p)); return blob_d(np.stack([cx+r*np.cos(a), cy-150+r*np.sin(a)], 1))
    b = ripples(cx, 640, 90, 520, 4, 14, .36, w=4, op=.7)+J(back)+f'<circle cx="{cx}" cy="{cy-150}" r="330" fill="url(#gl)"/>'+thr+el('path', 'fill="url(#or)"', flow(orb, 9, 12))+J(front)
    return svg(W, H, b, d, 'quorum')

def coders():
    """Stairs you have to climb yourself. The door is only worth it if you do."""
    d1, dr = door(1235, 520, 400, 'd', leaf=True); n = 5; x0, y0, sw, sh = 210, 850, 178, 66
    d = d1+rad('ba', [(0,'#fffaf0'),(.4,S(.72)),(1,S(.38))], .5, .5, .6, .35, .3)
    b = water(800, 900, 600, r0=200)
    for i in range(n):   # floating treads, far to near
        x, y = x0+i*sw, y0-i*sh
        c = S(.3+.1*i); t = f'<path d="M{x} {y}L{x+46} {y-40}H{x+46+sw}L{x+sw} {y}z" fill="{mix(c,"#ffffff",.32)}"/><path d="M{x} {y}H{x+sw}V{y+34}H{x}z" fill="{c}"/><path d="M{x+sw} {y}l46 -40v34l-46 40z" fill="{mix(c,"#1a0a1c",.45)}"/>'
        b += g(t, '', tosc('translate', '0 0', '0 12', 6, i*.12))
    X, Y = x0+n*sw, y0-n*sh
    c = S(.84); b += f'<path d="M{X-10} {Y}L{X+36} {Y-46}H{X+430}L{X+384} {Y}z" fill="{P["stone"][0]}"/><path d="M{X-10} {Y}H{X+384}V{Y+36}H{X-10}z" fill="{P["stone"][1]}"/><path d="M{X+384} {Y}l46 -46v36l-46 46z" fill="{P["stone"][2]}"/>'+dr
    # the climb: one parabola per step, then through the door
    pts = []; tm = []; m = 7; hops = n+1; r = 40
    lx = lambda i: x0+i*sw+110; ly = lambda i: y0-i*sh-20-r
    for i in range(hops):
        for j in range(m):
            q = j/m; a, e = i-1, i
            pts.append((lx(a)+(lx(e)-lx(a))*q, ly(a)+(ly(e)-ly(a))*q-120*4*q*(1-q))); tm.append((i+q)/(hops+2.2))
    e = (lx(n), ly(n)); pts += [e]; tm += [hops/(hops+2.2)]
    for q in (.25, .5, .75, 1): pts.append((e[0]+(1235-e[0])*q, e[1]+(-6)*q-60*4*q*(1-q))); tm.append((hops+q)/(hops+2.2))
    pts.append(pts[-1]); tm.append(1)
    v = [f'{num(a,1)} {num(c,1)}' for a, c in pts]; T1 = (hops)/(hops+2.2); T2 = (hops+1)/(hops+2.2)
    ball = f'<circle r="{r}" fill="url(#ba)"/>'
    b += g(g(ball, '', tseq('scale', ['1', '1', '.35', '.35'], 11, times=[0, T1, T2, 1]), seq('opacity', ['0', '1', '1', '0', '0'], 11, times=[0, .07, T1+.05, T2, 1])), '', tseq('translate', v, 11, times=tm))
    br = f'fill="none" stroke="{P["ink"]}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"'
    b += g(f'<path d="M300 300c-44 0 -44 24 -44 60s0 58 -36 62c36 4 36 26 36 62s0 60 44 60" {br}/><path d="M470 300c44 0 44 24 44 60s0 58 36 62c-36 4 -36 26 -36 62s0 60 -44 60" {br}/><path d="M340 422h90" {br}/>', '', tosc('translate', '0 -12', '0 12', 7))
    return svg(W, H, b, d, 'coders-zone')

def strings():
    """Six strings over a well with a moon at the bottom. Four fingertips ride the waves."""
    cx, cy, R = 800, 470, 330; d = rad('ho', [(0,P['deep'] if world.TH=='dark' else '#12303a'),(1,'#07131a')])+'<clipPath id="h"><circle cx="800" cy="470" r="330"/></clipPath>'
    dm, m = sphere(cx, cy+70, 150, 'm'); d += dm; b = ''
    for i, r in enumerate((432, 408, 384, 360)): b += el('circle', f'cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{S(.25+.17*i)}" stroke-width="{[8,16,16,8][i]}" stroke-dasharray="{["2 20","60 14","22 9","2 14"][i]}" stroke-linecap="{["round","butt","butt","round"][i]}"', tseq('rotate', [f'0 {cx} {cy}', f'{[360,-360][i%2]} {cx} {cy}'], [90,120,100,80][i]))
    b += g(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#ho)"/>'+ripples(cx, cy+75, 150, 420, 4, 12, .5, col='#4fb3b0', w=4, op=.7)+m, 'clip-path="url(#h)"')+f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{P["ink"]}" stroke-width="9"/>'
    ys = [cy-215+86*i for i in range(6)]
    def yy(i, u, p): return ys[i]+(30-2*i)*math.sin(math.pi*u)*math.sin(TAU*(u*(1.5+.25*i)-p+i*.17))+5*math.sin(math.pi*u)*math.sin(TAU*(u*4+2*p))
    u = np.linspace(0, 1, 15)
    for i in range(6): b += el('path', f'fill="none" stroke="{S(.86-.075*i) if world.TH=="dark" else S(.68-.09*i)}" stroke-width="{16-1.9*i:.1f}" stroke-linecap="round"', flow(lambda p: line_d([(60+1480*a, yy(i, a, p)) for a in u]), 7, 16))
    dots = [(1, .36, .05), (2, .47, .06), (3, .55, .05), (4, .665, .045)]; K = 24
    pos = lambda k, p: (60+1480*(dots[k][1]+dots[k][2]*math.sin(TAU*(p+k*.12))), yy(dots[k][0], dots[k][1]+dots[k][2]*math.sin(TAU*(p+k*.12)), p))
    lk = lambda p: 'M'+'L'.join(f'{num(a,1)} {num(c,1)}' for a, c in (pos(k, p) for k in range(4)))
    b += el('path', f'fill="none" stroke="{P["water"]}" stroke-width="6" stroke-dasharray="2 16" stroke-linecap="round"', flow(lk, 7, K))
    for k in range(4):
        v = [f'{num(a,1)} {num(c,1)}' for a, c in (pos(k, j/K) for j in range(K))]
        b += g(f'<circle r="42" fill="{P["water"]}" opacity=".35"/><circle r="24" fill="#fffaf0" stroke="{P["water"]}" stroke-width="9"/>', '', tseq('translate', v+[v[0]], 7))
    return svg(W, H, b, d, 'strings-guitar')

def marque():
    """An abacus of pearls, doing the arithmetic by itself."""
    d = lin('fr', [(0,S(.22)),(.5,S(.46)),(1,S(.2))]); x0, x1, y0, y1 = 270, 1330, 130, 790
    cols = [S(.44), S(.64), P['water'], S(.8), S(.28)]
    for i, c in enumerate(cols): d += rad(f'p{i}', [(0,'#fffaf0'),(.35,mix(c,'#ffffff',.35)),(.75,c),(1,mix(c,'#180a1c',.5))], .5, .5, .58, .34, .28)
    o = ''; rows = 5; r = 56
    for j in range(rows):
        y = y0+76+j*(y1-y0-152)/(rows-1); o += f'<path d="M{x0} {num(y)}H{x1}" stroke="{P["dim"]}" stroke-width="8"/>'
        nb = 7; free = (x1-x0-60)-nb*2*r
        for k in range(nb):   # each bead crosses in turn, a slow wave through the row
            a = x0+30+r+k*2*r; e = a+free; tl = .10+.045*(nb-1-k); t2 = .55+.045*k
            v = [f'{num(a)} {num(y)}', f'{num(a)} {num(y)}', f'{num(e)} {num(y)}', f'{num(e)} {num(y)}', f'{num(a)} {num(y)}', f'{num(a)} {num(y)}']
            o += g(f'<ellipse rx="{r}" ry="{r-3}" fill="url(#p{j})"/>', '', tseq('translate', v, 14, j*.13, splines=1, times=[0, tl, tl+.14, t2, t2+.14, 1]))
    fr = f'<path fill-rule="evenodd" d="M{x0-60} {y0}q0 -50 50 -50H{x1+10}q50 0 50 50V{y1}q0 50 -50 50H{x0-10}q-50 0 -50 -50zM{x0} {y0+20}V{y1-20}H{x1}V{y0+20}z" fill="url(#fr)"/>'
    b = water(800, 915, 620, r0=300)+g(g(o+fr, '', tosc('rotate', '-1.6 800 460', '1.6 800 460', 10)), '', tosc('translate', '0 -12', '0 12', 7))
    return svg(W, H, b, d, 'marque')

def stonks():
    """A candlestick chart that took the name literally. The moving average is silk."""
    d, s = ribbon([(20,650),(260,560),(520,620),(800,430),(1080,480),(1320,300),(1580,330)], 80, 14, 's', n=11, N=14, K=16, amp=34, waves=1.8, grad=(0, 1600), ends=(4, 4))
    up = lin('u', [(0,S(.3)),(.3,S(.72)),(.45,S(.86)),(1,S(.4))]); dn = lin('n', [(0,mix(P['water'],'#0b1c26',.6)),(.35,mix(P['water'],'#ffffff',.45)),(1,mix(P['water'],'#0b1c26',.45))])
    d += up+dn+rad('gl', [(0,P['gold'],.6),(.4,P['gold'],.18),(1,P['gold'],0)])
    X = [190+i*203 for i in range(7)]; top = [560, 470, 545, 390, 450, 270, 330]; bot = [800, 700, 770, 640, 640, 520, 520]; kind = [1, 1, 0, 1, 0, 1, 0]
    b = ''.join(ripples(x, 885, 40, 190, 2, 12, .16, w=4, op=.6) for x in X); fr = ''
    for i, x in enumerate(X):
        w = 58; a, z = top[i], bot[i]
        def flame(p, x=x, i=i):
            s = 9*math.sin(TAU*(p+i*.31)); s2 = 6*math.sin(TAU*(2*p+i*.17)); h = 122+s2*2
            return blob_d([(0, 0), (30, -34), (21+s*.5, -76), (s*1.5, -h), (-21+s*.6, -72), (-30, -32)])
        def flame2(p, i=i):
            s = 5*math.sin(TAU*(p+i*.31+.1)); return blob_d([(0, -8), (13, -26), (9+s*.5, -46), (s, -72), (-9+s*.5, -44), (-13, -25)])
        lift = tosc('translate', '0 -20', '0 20', 9, -i/7)
        body = f'<path d="M0 {a-34}V{a+10}" stroke="{P["ink"]}" stroke-width="9" stroke-linecap="round"/><path d="M0 {z-6}V{z+66}" stroke="{P["dim"]}" stroke-width="9" stroke-linecap="round"/>'
        body += f'<path d="M{-w} {a+16}V{z}q{w} 26 {2*w} 0V{a+16}z" fill="url(#{"u" if kind[i] else "n"})"/><ellipse cx="0" cy="{a+16}" rx="{w}" ry="15" fill="{mix(S(.8) if kind[i] else P["water"],"#ffffff",.45)}"/>'
        body += f'<path d="M{w-34} {a+20}v{60+18*(i%3)}a13 13 0 0 0 26 0v-{44+18*(i%3)}z" fill="{mix(S(.8) if kind[i] else P["water"],"#ffffff",.3)}"/>'
        fl = f'<circle cy="-60" r="150" fill="url(#gl)"/>'+el('path', f'fill="{S(.5)}"', flow(flame, 4, 10))+el('path', 'fill="#fff1c9"', flow(flame2, 4, 10))
        q = g(g(body+g(fl, f'transform="translate(0 {a-26})"'), '', lift), f'transform="translate({x} 0)"')
        if i % 2: fr += q
        else: b += q
    return svg(W, H, b+s+fr, d, 'stonks')
