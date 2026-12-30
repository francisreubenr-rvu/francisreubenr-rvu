"""Eight impossible objects, one per project. All stand in the same water."""
from world import *
from strips import ribbon, hermite
import world; _WORLD = 1; P = world.P
W, H = 1600, 1000
def S(k): return ramp(P['obj'], k)
def water(cx=800, cy=880, r=560, n=4, r0=120, dur=16): return ripples(cx, cy, r0, r, n, dur, .15, w=4, op=.75)
def poly(p): return 'M'+'L'.join(num(a, 1)+' '+num(b, 1) for a, b in p)+'z'

def emet():
    """A lighthouse that finds the weak spots before anyone runs aground on them."""
    cx, ly = 800, 268; d = rad('lb', [(0,'#fff6c4',.95),(.35,P['glow'],.6),(1,P['glow'],0)], cx, ly, 720, units=1)
    d += rad('gl', [(0,'#fff6c4',.95),(.4,P['glow'],.4),(1,P['glow'],0)])+lin('tw', [(0,P['stone'][1]),(.35,'#ffffff'),(1,P['stone'][1])])+lin('st', [(0,S(.2)),(.4,S(.5)),(1,S(.2))])
    d += '<clipPath id="t"><path d="M722 356L678 800H922L878 356z"/></clipPath>'
    def beam(s):    # one half of a turning beam, seen from the side
        def f(p):
            a = TAU*(p+(0 if s > 0 else .5)); x = math.cos(a); w = 34+96*abs(x)+70*max(0, math.sin(a))
            return f'M{cx} {ly-7}L{num(cx+700*x)} {num(ly-w)}Q{num(cx+745*x)} {ly} {num(cx+700*x)} {num(ly+w)}L{cx} {ly+7}z'
        return el('path', 'fill="url(#lb)"', flow(f, 12, 24))
    c, k = cloudlet(330, 640, 210, 'c1', 50, 20, 0, .7); c2, k2 = cloudlet(1290, 560, 190, 'c2', 50, 24, .4, .6); d += c+c2
    b = k+k2+water(cy=890, r=640, r0=230)+beam(1)+beam(-1)
    b += f'<path d="M560 888C590 800 690 782 800 782S1010 800 1040 888z" fill="{P["leafy"]}"/>'
    b += '<path d="M722 356L678 800H922L878 356z" fill="url(#tw)"/>'
    bands = ''
    for i in range(4):     # stripes that climb the tower like silk
        def sw(p, i=i):
            y = 900-(i+p)*160; u = np.linspace(0, 1, 6); A = np.array([(660+280*a, y-70*a+16*math.sin(TAU*(a+p))) for a in u]); return band_d(A, A+[0, 78])
        v = [sw(j/8) for j in range(9)]; bands += el('path', 'fill="url(#st)"', seq('d', v, 9))
    b += g(bands, 'clip-path="url(#t)"')
    b += f'<path d="M756 800v-58a44 44 0 0 1 88 0v58z" fill="#6a57c4"/><circle cx="828" cy="764" r="6" fill="#ffd54a"/><circle cx="800" cy="560" r="26" fill="#6a57c4"/><path d="M690 356h220v-26H690z" fill="{P["ink"]}"/><path d="M716 330v-34M758 330v-34M842 330v-34M884 330v-34M704 294h192" stroke="{P["ink"]}" stroke-width="9" stroke-linecap="round"/>'
    b += el('circle', f'cx="{cx}" cy="{ly}" fill="url(#gl)"', osc('r', '130', '175', 3))+f'<rect x="750" y="214" width="100" height="116" rx="8" fill="#fff6c4"/><path d="M750 214v116M800 214v116M850 214v116" stroke="{P["ink"]}" stroke-width="9"/><path d="M728 218C740 150 782 132 800 122C818 132 860 150 872 218z" fill="{S(.42)}"/><path d="M800 124V84" stroke="{P["ink"]}" stroke-width="9" stroke-linecap="round"/>'
    fl = lambda k: f'M804 84C{840} {70-14*k} {868} {92+14*k} 906 {num(80+4*k)}V{num(108+4*k)}C{868} {120+14*k} {840} {98-14*k} 804 112z'
    b += el('path', f'fill="{P["silk"][0][1]}"', osc('d', fl(-1), fl(1), 2.6))
    b += flowers([(600,872,96,24),(652,842,74,20),(962,846,100,26),(1006,874,70,20)])
    boat = f'<path d="M-92 0H92C78 44 50 56 0 56S-78 44 -92 0z" fill="{S(.42)}"/><path d="M-6 -8V-176L-86 -8z" fill="{P["stone"][0]}" stroke="{P["water"]}" stroke-width="5" stroke-linejoin="round"/><path d="M8 -8V-196C70 -150 92 -80 88 -8z" fill="{P["gold"]}"/>'
    b += g(g(g(boat, '', tosc('rotate', '-5', '5', 4)), '', tosc('translate', '-36 0', '46 -8', 11)), 'transform="translate(1270 832)"')+birds([(300,250,.9),(420,180,.7),(1240,150,.8)])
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
    d += rad('gl', [(0,P['glow'],.55),(1,P['glow'],0)])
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
    d = rad('gl', [(0,P['glow'],.75),(.3,P['glow'],.28),(1,P['glow'],0)]); cx, cy = 800, 560; back, front = [], []
    d += rad('or', [(0,'#fffaf0'),(.55,P['gold']),(1,S(.45))], .5, .5, .55, .35, .3)
    ch = []
    for i in range(6):
        a = TAU*(i/6)+.0001; x, y = cx+570*math.cos(a), cy+40+235*math.sin(a); k = .78+.3*(math.sin(a)+1)/2; ch.append((math.sin(a), i, x, y, k, a))
    def chair(i, a, k):
        c, c2, c3 = [(S(.42), S(.2), S(.62)), (P['water'], mix(P['water'], '#2b6fb0', .4), mix(P['water'], '#ffffff', .35)), (S(.64), S(.42), S(.8))][i % 3]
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

def takeoff():
    """Every window in flight. A paper plane tows the silk past all of them."""
    key = [(60,800),(330,850),(560,690),(760,560),(960,610),(1130,470),(1240,280),(1360,186)]
    d, s = ribbon(key, 76, 12, 's', n=11, N=15, K=16, amp=30, waves=1.7, grad=(0, 1500), ends=(4, 3))
    c, k = cloudlet(330, 330, 230, 'c1', 60, 20, 0, .65); c2, k2 = cloudlet(1230, 820, 240, 'c2', 60, 24, .4, .65); d += c+c2
    skies = [('#7fd8f7','#fff3c4'), ('#ff9bb8','#ffe0a0'), ('#8df0dc','#eafff2'), ('#b9a2fb','#ffd0e6'), ('#ffc15a','#fff0b0')]
    for i, (a, b) in enumerate(skies): d += lin(f'w{i}', [(0,a),(1,b)], 0, 0, 0, 1)+f'<clipPath id="v{i}"><rect x="-150" y="-66" width="300" height="172" rx="4"/></clipPath>'
    def scene(i):
        if i == 0: return f'<circle cx="60" cy="0" r="34" fill="#ffcf3f"/>'+el('path', 'fill="#ffffff"', osc('d', 'M-190 70C-150 20 -90 30 -70 50C-40 20 10 30 20 70z', 'M-150 70C-110 20 -50 30 -30 50C0 20 50 30 60 70z', 9))
        if i == 1: return '<path d="M-150 106V60L-70 -10L0 60L70 0L150 70V106z" fill="#ff7358"/><path d="M-150 106V84L-30 40L60 90L150 50V106z" fill="#c93a72" opacity=".75"/>'
        if i == 2: return flowers([(-80,108,90,22),(0,108,116,26),(80,108,84,22)])
        if i == 3: return '<circle cx="-10" cy="22" r="44" fill="#fff6d8"/><circle cx="10" cy="10" r="38" fill="#c7a8f6"/>'+sparks([(80,-20,16),(-90,-10,12),(90,60,10)])
        u = np.linspace(-190, 190, 9); f = lambda q: line_d([(x, 20+q*.5+16*math.sin(x/38+q)) for x in u])
        return ''.join(el('path', f'fill="none" stroke="{c}" stroke-width="13"', osc('d', f(j*1.1), f(j*1.1+3.14), 5, j*.2)) for j, c in enumerate(('#ff7358', '#ffffff', '#ff4f86')))
    def win(i, x, y, k, r):
        b = f'<rect x="-162" y="-118" width="324" height="236" rx="26" fill="{P["stone"][0]}" stroke="{P["ink"]}" stroke-width="9"/><circle cx="-126" cy="-92" r="10" fill="#ff5f6d"/><circle cx="-96" cy="-92" r="10" fill="#ffc53d"/><circle cx="-66" cy="-92" r="10" fill="#3ccf8e"/>'
        b += f'<rect x="-150" y="-66" width="300" height="172" rx="14" fill="url(#w{i})"/>'+g(scene(i), f'clip-path="url(#v{i})"')
        return g(g(g(b, '', tosc('rotate', f'{r-3}', f'{r+3}', 7+i, i*.23)), '', tosc('translate', '0 -20', '0 20', 5.5+i*.6, i*.19)), f'transform="translate({x} {y}) scale({k})"')
    back = win(3, 430, 470, .92, -8)+win(1, 1010, 330, .86, 6); front = win(0, 260, 660, .8, 5)+win(2, 740, 780, 1.02, -4)+win(4, 1180, 690, .9, 8)
    pl = f'<path d="M150 -70L-120 -20L-40 22z" fill="#ffffff"/><path d="M150 -70L-40 22L-26 96z" fill="{S(.76)}"/><path d="M150 -70L-26 96L20 44z" fill="{S(.42)}"/><path d="M150 -70L20 44L92 78z" fill="#ffffff"/><path d="M150 -70L-120 -20L-40 22L-26 96L20 44L92 78z" fill="none" stroke="{P["ink"]}" stroke-width="8" stroke-linejoin="round"/>'
    plane = g(g(g(pl, '', tosc('rotate', '-7', '6', 6)), '', tosc('translate', '-10 12', '14 -14', 6, .1)), 'transform="translate(1372 176) scale(.92)"')
    return svg(W, H, k+k2+ripples(800, 930, 240, 640, 4, 16, .1, w=4, op=.7)+sparks([(700,150,26),(130,180,20),(1480,470,22),(560,250,18)])+back+s+front+plane, d, 'TakeOff')

def strings():
    """Six strings over a sound hole with a sunrise at sea inside it. Four fingertips ride the waves."""
    cx, cy, R = 800, 470, 330; hz = cy+95; sx = cx+90
    d = '<clipPath id="h"><circle cx="800" cy="470" r="330"/></clipPath><clipPath id="hs"><path d="M400 100H1200V%dH400z"/></clipPath><clipPath id="hw"><path d="M400 %dH1200V900H400z"/></clipPath>' % (hz, hz)
    d += lin('sky', [(0,'#8d7bf2'),(.35,'#ff8fc0'),(.7,'#ffc48f'),(1,'#fff0b8')], 0, 0, 0, 1)+lin('sea', [(0,'#a6f3e4'),(.4,'#3fc9cc'),(1,'#2f8fd6')], 0, 0, 0, 1)
    d += rad('sg', [(0,'#fffbe0',.95),(.5,'#fff0b0',.4),(1,'#fff0b0',0)]); b = ''
    dm, m = sphere(sx, hz, 128, 'm', pal=[(0,'#fffef0'),(.4,'#fff0a0'),(.75,'#ffcf4a'),(1,'#ff9a45')]); d += dm
    for i, r in enumerate((392, 362)): b += el('circle', f'cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{S(.3+.3*i)}" stroke-width="{[14,8][i]}" stroke-dasharray="{["60 14","2 20"][i]}" stroke-linecap="{["butt","round"][i]}"', tseq('rotate', [f'0 {cx} {cy}', f'{[360,-360][i]} {cx} {cy}'], [120,90][i]))
    rise = tosc('translate', '0 26', '0 -26', 9)
    cl = lambda x, y, k: f'<path transform="translate({x} {y}) scale({k})" d="M-90 0Q-88 -26 -56 -26Q-46 -58 -8 -52Q18 -78 46 -48Q86 -44 90 0z" fill="#ffffff" opacity=".88"/>'
    sky = f'<rect x="{cx-R}" y="{cy-R}" width="{2*R}" height="{hz-cy+R}" fill="url(#sky)"/><circle cx="{sx}" cy="{hz}" r="300" fill="url(#sg)"/>'+g(g(m, '', rise), 'clip-path="url(#hs)"')
    sky += g(cl(640, 395, .95), '', tosc('translate', '-26 0', '26 0', 14))+g(cl(930, 285, .7), '', tosc('translate', '22 0', '-22 0', 17))
    sea = f'<rect x="{cx-R}" y="{hz}" width="{2*R}" height="{cy+R-hz}" fill="url(#sea)"/>'
    for i in range(6):
        w = 118-13*i; sea += g(f'<path d="M{sx-w} {hz+22+36*i}H{sx+w}" stroke="#fff3b0" stroke-width="{12-i}" stroke-linecap="round" opacity="{.95-.11*i:.2f}"/>', '', tosc('translate', f'{-14-3*i} 0', f'{14+3*i} 0', 5, -i/6))
    b += g(sky+g(sea, 'clip-path="url(#hw)"'), 'clip-path="url(#h)"')+f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{P["ink"]}" stroke-width="9"/>'
    ys = [cy-215+86*i for i in range(6)]
    def yy(i, u, p): return ys[i]+(30-2*i)*math.sin(math.pi*u)*math.sin(TAU*(u*(1.5+.25*i)-p+i*.17))+5*math.sin(math.pi*u)*math.sin(TAU*(u*4+2*p))
    u = np.linspace(0, 1, 15)
    for i in range(6): b += el('path', f'fill="none" stroke="{S(.86-.075*i) if world.TH=="dark" else S(.7-.13*i)}" stroke-width="{16-1.9*i:.1f}" stroke-linecap="round"', flow(lambda p: line_d([(60+1480*a, yy(i, a, p)) for a in u]), 7, 16))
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
    d = lin('fr', [(0,'#38bfcb'),(.5,'#7fe8d6'),(1,'#38bfcb')]); x0, x1, y0, y1 = 270, 1330, 130, 790
    cols = ['#ff7358', '#ffb13d', '#35cbbf', '#a98bf5', '#ff5f93']
    for i, c in enumerate(cols): d += rad(f'p{i}', [(0,'#fffaf0'),(.35,mix(c,'#ffffff',.35)),(.75,c),(1,mix(c,'#c93a72',.35))], .5, .5, .58, .34, .28)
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
    up = lin('u', [(0,S(.3)),(.3,S(.72)),(.45,S(.86)),(1,S(.4))]); dn = lin('n', [(0,mix(P['water'],'#2b6fb0',.4)),(.35,mix(P['water'],'#ffffff',.45)),(1,mix(P['water'],'#2b6fb0',.3))])
    d += up+dn+rad('gl', [(0,P['glow'],.65),(.4,P['glow'],.2),(1,P['glow'],0)])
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
