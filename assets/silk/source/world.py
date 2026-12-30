"""Shared world: palettes, silk paint, door, water, sphere."""
from kit import *
import kit
SILK = [(0,'#ff4f86'),(.17,'#ff6a66'),(.36,'#ff8c4a'),(.54,'#ffb84a'),(.68,'#ffe188'),(.77,'#fffbe8'),(.87,'#9be8d6'),(1,'#38bfcb')]
OBJ = [(0,'#c93a72'),(.2,'#ea4f72'),(.42,'#ff7358'),(.62,'#ffa64f'),(.76,'#ffd67c'),(.84,'#fff4d2'),(.93,'#ffbb62'),(1,'#f8686a')]
PAL = {
 'dark': dict(bg='#0d1117', ink='#fff7e8', dim='#c3cbe6', silk=SILK, obj=OBJ, water='#5fdcd3', w2='#ffc56e',
   ball=[(0,'#fffef6'),(.38,'#fff0d8'),(.66,'#ffd0c4'),(.88,'#f5a3cf'),(1,'#c79bf0')], halo='#ffb3d1', sky=[(0,'#4cc3f0'),(.55,'#bdeefa'),(1,'#fff3cf')], cloud='#ffffff', orb='#ffd54a',
   frame='#fff7e8', frame2='#f3cdb4', leaf='#ff7f5c', leaf2='#ec4d74', spill='#ff9ad2', night=False, gold='#ffcc4d', stone=['#fff8ec','#ffdcc4','#eeb0a4'],
   glow='#ff6fb8', drift='#c9c2ff', well=[(0,'#7be6d8'),(1,'#1f8fb0')], leafy='#5fd49a', bird='#fff7e8'),
 'light': dict(bg='#ffffff', ink='#33237a', dim='#7d78a8', silk=SILK, obj=OBJ, water='#22b3b5', w2='#ff7f50',
   ball=[(0,'#fffef0'),(.35,'#fff3b0'),(.66,'#ffd84f'),(.9,'#ffb23e'),(1,'#ff9340')], halo='#ffdf6b', sky=[(0,'#6a5be0'),(.45,'#c77be6'),(.75,'#ff9bb0'),(1,'#ffdc9a')], cloud='#ffd9e6', orb='#fff6d8',
   frame='#33237a', frame2='#6a57c4', leaf='#2fd0c4', leaf2='#159aa8', spill='#ff9fc0', night=True, gold='#ffb52e', stone=['#fff8ee','#ffdcc2','#f6b59b'],
   glow='#ffc04a', drift='#8fd6f5', well=[(0,'#8df0e2'),(1,'#25a5c4')], leafy='#2fb983', bird='#33237a'),
}
P = PAL['dark']; TH = 'dark'
def use(th):
    global P, TH; P = PAL[th]; TH = th; import sys
    for m in list(sys.modules.values()):
        if hasattr(m, '_WORLD'): m.P = P; m.TH = th

def silk_paint(id, n, x0, y0, x1, y1, shift=.22, m=5, op=1.):
    """Gradient per strip. The highlight wanders across the cloth along its length."""
    defs = ''
    for i in range(n):
        v = (i+.5)/n; st = []
        for j in range(m):
            a = j/(m-1); st.append((a, ramp(P['silk'], min(1, max(0, v+shift*math.sin(TAU*(a*1.15)+.4))))))
        defs += lin(f'{id}{i}', st, x0, y0, x1, y1, 1)
    return defs, (lambda v: f'url(#{id}{min(n-1, int((v+1)/2*n))})')

def ripples(cx, cy, r0, r1, n, dur, flat=.2, col=None, w=5, op=.7, extra=1.):
    """Rings that spread from a point and dissolve."""
    o = ''; col = col or P['water']
    for i in range(n):
        ph = i/n
        o += el('ellipse', f'cx="{num(cx)}" cy="{num(cy)}" fill="none" stroke="{col}" stroke-width="{w}"',
            seq('rx', [num(r0), num(r1)], dur, ph), seq('ry', [num(r0*flat), num(r1*flat)], dur, ph),
            seq('opacity', ['0', num(op, 2), num(op*.45, 2), '0'], dur, ph))
    return o

def door(x, y, s, id='d', dur=16, leaf=True):
    """Freestanding door, base centre at (x,y), s = height. Opens onto the other time of day."""
    w = s*.46; h = s; t = s*.045; L = x-w/2; R = x+w/2; Tp = y-h
    defs = lin(id+'k', P['sky'], 0, 0, 0, 1)+f'<clipPath id="{id}c"><path d="M{num(L)} {num(Tp)}H{num(R)}V{num(y)}H{num(L)}z"/></clipPath>'
    defs += lin(id+'l', [(0, P['leaf2']), (1, P['leaf'])])
    defs += rad(id+'g', [(0, P['orb'], .9), (.35, P['orb'], .35), (1, P['orb'], 0)])
    ins = f'<path d="M{num(L)} {num(Tp)}H{num(R)}V{num(y)}H{num(L)}z" fill="url(#{id}k)"/>'
    ox, oy, r = x+w*.12, Tp+h*.34, w*.17
    ins += f'<circle cx="{num(ox)}" cy="{num(oy)}" r="{num(r*3)}" fill="url(#{id}g)"/><circle cx="{num(ox)}" cy="{num(oy)}" r="{num(r)}" fill="{P["orb"]}"/>'
    if P['night']:
        ins += f'<circle cx="{num(ox-r*.45)}" cy="{num(oy-r*.2)}" r="{num(r*.86)}" fill="#8a68e4"/>'
        rng = np.random.default_rng(4)
        for i in range(16):
            sx, sy = L+w*rng.uniform(.06, .94), Tp+h*rng.uniform(.04, .72)
            if math.hypot(sx-ox, sy-oy) < r*1.5: continue
            ins += el('circle', f'cx="{num(sx)}" cy="{num(sy)}" r="{num(s*rng.uniform(.004,.009),1)}" fill="#fff3d6"', osc('opacity', '1', '.15', rng.uniform(3, 7), rng.uniform(0, 1)))
    # drifting clouds, two copies one period apart
    def cloud(cx, cy, k):
        q = [(-1, 0), (-.75, -.28), (-.38, -.34), (-.12, -.62), (.3, -.55), (.52, -.26), (.85, -.24), (1, 0)]
        return path_d(*spline([(cx+a*k, cy+b*k*.8) for a, b in q]), 'z')
    per = w*1.9
    cl = ''.join(f'<path d="{cloud(x+dx+j*per, Tp+h*fy, w*k)}" opacity="{o}"/>' for j in (0, 1) for dx, fy, k, o in ((-w*.2, .56, .34, .95), (w*.7, .7, .42, .8), (w*.35, .2, .2, .7)))
    ins += g(cl, f'fill="{P["cloud"]}"', tseq('translate', ['0 0', f'{num(-per)} 0'], dur*2.5))
    b = g(ins, f'clip-path="url(#{id}c)"')
    b += f'<path d="M{num(L-t)} {num(y)}V{num(Tp-t)}H{num(R+t)}V{num(y)}H{num(R)}V{num(Tp)}H{num(L)}V{num(y)}z" fill="{P["frame"]}"/>'
    b += f'<path d="M{num(R)} {num(y)}V{num(Tp)}l{num(-t*.55)} {num(t*.6)}V{num(y)}z" fill="{P["frame2"]}"/>'
    if leaf:  # open leaf, hinged right, breathing
        def lf(a, i0=0., i1=1., j0=0., j1=1.):
            dx = w*math.sin(a); dy = h*.11*math.cos(a)
            f = lambda u, v: (R+t+dx*u, (Tp-t)+(-dy*.55*u)+(h+t+dy*1.5*u)*v)
            return ' '.join(('M' if k == 0 else 'L')+num(p[0], 1)+' '+num(p[1], 1) for k, p in enumerate((f(i0, j0), f(i1, j0), f(i1, j1), f(i0, j1))))+'z'
        a0, a1 = .62, .92
        b += el('path', f'fill="url(#{id}l)"', osc('d', lf(a0), lf(a1), dur))
        for j0, j1 in ((.07, .44), (.52, .93)):
            b += el('path', f'fill="none" stroke="{P["leaf2"]}" stroke-width="{num(s*.008,1)}" opacity=".7"', osc('d', lf(a0, .17, .83, j0, j1), lf(a1, .17, .83, j0, j1), dur))
        k0, k1 = R+t+w*math.sin(a0)*.88, R+t+w*math.sin(a1)*.88
        b += el('circle', f'cy="{num(y-h*.47)}" r="{num(s*.016)}" fill="{P["gold"]}"', osc('cx', num(k0), num(k1), dur))
    return defs, b

def sphere(cx, cy, r, id='m', dur=18, pal=None, halo=0):
    pal = pal or P['ball']
    defs = rad(id+'b', pal, .5, .5, .62, .36, .3) if kit.T is not None else \
        rad(id+'b', pal, .5, .5, .62, .36, .3).replace('</radialGradient>', osc('fx', '.3', '.46', dur)[1]+osc('fy', '.36', '.26', dur, .25)[1]+'</radialGradient>')
    def sh(p):
        a = np.arange(16)/16*TAU
        k = r*(1+.011*np.sin(2*a+TAU*p)+.009*np.sin(3*a-TAU*p+1))
        return blob_d(np.stack([cx+k*np.cos(a), cy+k*np.sin(a)], 1))
    b = ''
    if halo:
        defs += rad(id+'h', [(0,P['halo'],0),(.66,P['halo'],0),(.72,P['halo'],halo),(1,P['halo'],0)])
        b += el('circle', f'cx="{num(cx)}" cy="{num(cy)}" fill="url(#{id}h)"', osc('r', num(r*1.24), num(r*1.34), 8))
    b += el('path', f'fill="url(#{id}b)"', flow(sh, dur, 12))
    return defs, b
def cloudlet(cx, cy, k, id, sway=90, dur=22, ph=0, op=.6):
    """A soft bank of cloud, flat underneath, drifting to and fro."""
    q = [(-1.1,0),(-.98,-.2),(-.72,-.3),(-.5,-.52),(-.18,-.62),(.08,-.46),(.34,-.6),(.66,-.42),(.8,-.2),(1.06,-.14),(1.14,0)]
    d = lin(id, [(0,'#fff1f9',.96),(.45,'#d9c9ff',.94),(1,'#8f8cf5',.9)] if TH=='dark' else [(0,P['drift'],op),(1,P['drift'],0)], 0, 0, 0, 1)
    return d, el('path', f'd="{path_d(*spline([(cx+a*k, cy+b*k*.75) for a, b in q]))}z" fill="url(#{id})"', tosc('translate', f'{-sway} 0', f'{sway} 0', dur, ph))

def birds(pts, dur=3.2):
    """Small gulls that beat their wings where they glide."""
    o = ''
    for i, (x, y, k) in enumerate(pts):
        f = lambda w: f'M{num(-50*k)} {num(-w*k)}C{num(-32*k)} {num(-30*k)} {num(-12*k)} {num(-18*k)} 0 0C{num(12*k)} {num(-18*k)} {num(32*k)} {num(-30*k)} {num(50*k)} {num(-w*k)}'
        o += g(g(el('path', f'fill="none" stroke="{P["bird"]}" stroke-width="{num(9*k**.5,1)}" stroke-linecap="round" stroke-linejoin="round"', osc('d', f(26), f(-12), dur, i*.29)), '', tosc('translate', '-26 14', '26 -14', 9+i, i*.31)), f'transform="translate({x} {y})"')
    return o

def sparks(pts):
    """Four-point stars that breathe."""
    c = [P['gold'], P['silk'][0][1], P['water'], P['silk'][3][1]]; o = ''
    for i, (x, y, r) in enumerate(pts):
        d = f'M0 {-r}Q{num(r*.12,1)} {num(-r*.12,1)} {r} 0Q{num(r*.12,1)} {num(r*.12,1)} 0 {r}Q{num(-r*.12,1)} {num(r*.12,1)} {-r} 0Q{num(-r*.12,1)} {num(-r*.12,1)} 0 {-r}z'
        o += g(el('path', f'd="{d}" fill="{c[i%4]}"', tosc('scale', '1', '.25', 3+i%4*.7, i*.23)), f'transform="translate({x} {y})"')
    return o

def flowers(pts):
    """Flowers growing straight out of the water, swaying."""
    hue = [P['silk'][0][1], P['gold'], '#ff8c4a', '#b78cf5']; o = ''
    for i, (x, y, h, r) in enumerate(pts):
        c = hue[i%4]; pet = ''.join(f'<ellipse cx="0" cy="{num(-r*.95)}" rx="{num(r*.5)}" ry="{num(r*.72)}" transform="rotate({a})"/>' for a in range(0, 360, 60))
        b = f'<path d="M0 0C{num(h*.08)} {num(-h*.4)} {num(-h*.06)} {num(-h*.7)} 0 {-h}" fill="none" stroke="{P["leafy"]}" stroke-width="{num(max(6,r*.2))}" stroke-linecap="round"/><path d="M0 {num(-h*.28)}C{num(h*.2)} {num(-h*.3)} {num(h*.3)} {num(-h*.46)} {num(h*.32)} {num(-h*.6)}C{num(h*.16)} {num(-h*.58)} {num(h*.04)} {num(-h*.48)} 0 {num(-h*.28)}z" fill="{P["leafy"]}"/>'
        b += f'<g transform="translate(0 {-h})"><g fill="{c}">{pet}</g><circle r="{num(r*.46)}" fill="{"#fff7d6" if c != "#fff7d6" else c}"/></g>'
        o += g(g(b, '', tosc('rotate', '-5', '6', 5+i%3, i*.21)), f'transform="translate({x} {y})"')
    return o
_WORLD = 1
