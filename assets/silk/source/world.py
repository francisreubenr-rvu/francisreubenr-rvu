"""Shared world: palettes, silk paint, door, water, sphere."""
from kit import *
import kit
PAL = {
 'dark': dict(bg='#0d1117', ink='#f7eee1', dim='#9aa7ad', silk=[(0,'#2a0f2e'),(.2,'#7c1f45'),(.42,'#e2543c'),(.62,'#ff9a55'),(.76,'#ffd9a0'),(.84,'#fff4df'),(.93,'#ff9f63'),(1,'#a83a42')],
   water='#4fb3b0', w2='#ffb36b', ball=[(0,'#fffaf0'),(.35,'#e9e2d4'),(.62,'#8fb0b3'),(.85,'#2f5f6b'),(1,'#123039')], rim='#bfe6e2',
   sky=[(0,'#5fb7d4'),(.55,'#bfe5e6'),(1,'#fff0cf')], cloud='#ffffff', orb='#ffcf5c', frame='#f7eee1', frame2='#b9a99a', leaf='#e2543c', leaf2='#8c2740', spill='#ffe7b5', night=False, line='#f7eee1', deep='#16323a', gold='#ffc46b', stone=['#f3e7d7','#c9b3a2','#7a6a70']),
 'light': dict(bg='#ffffff', ink='#1d1422', dim='#5d6670', silk=[(0,'#5a1a3f'),(.2,'#a8294a'),(.42,'#ea5a3c'),(.62,'#ff9a55'),(.76,'#ffcf96'),(.84,'#fff0d8'),(.93,'#ff9f63'),(1,'#c4453f')],
   water='#1f8a8a', w2='#e2703c', ball=[(0,'#fffdf4'),(.3,'#ffe6b0'),(.56,'#ffbf70'),(.8,'#f0834c'),(1,'#c94a3c')], rim='#ffffff',
   sky=[(0,'#0b1330'),(.6,'#1d3355'),(1,'#3f6f86')], cloud='#5d86a0', orb='#fff3d6', frame='#1d1422', frame2='#4a3a4c', leaf='#1f7f80', leaf2='#0f4a52', spill='#7fc3c4', night=True, line='#1d1422', deep='#d8ecea', gold='#e79a34', stone=['#fff3e4','#e3c7b0','#a98a86']),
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
        ins += f'<circle cx="{num(ox-r*.45)}" cy="{num(oy-r*.2)}" r="{num(r*.86)}" fill="#13203f"/>'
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

def sphere(cx, cy, r, id='m', dur=18):
    defs = rad(id+'b', P['ball'], .5, .5, .62, .36, .3) if kit.T is not None else \
        rad(id+'b', P['ball'], .5, .5, .62, .36, .3).replace('</radialGradient>', osc('fx', '.3', '.46', dur)[1]+osc('fy', '.36', '.26', dur, .25)[1]+'</radialGradient>')
    def sh(p):
        a = np.arange(16)/16*TAU
        k = r*(1+.011*np.sin(2*a+TAU*p)+.009*np.sin(3*a-TAU*p+1))
        return blob_d(np.stack([cx+k*np.cos(a), cy+k*np.sin(a)], 1))
    b = el('path', f'fill="url(#{id}b)"', flow(sh, dur, 12))
    return defs, b
_WORLD = 1
