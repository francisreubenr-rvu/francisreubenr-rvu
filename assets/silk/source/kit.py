"""Tiny vector-animation kit.
Every drawing function works in two modes: animated (kit.T is None) emits SMIL,
still (kit.T = seconds) emits the exact frame the browser would show at that time."""
import math, functools, os
import numpy as np
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.recordingPen import DecomposingRecordingPen

T = None                       # None = animated, float = frozen at T seconds
TAU = 2*math.pi
COS = '.364 0 .636 1'          # cubic that matches a cosine ease to within 0.1%

def num(v, p=0):
    if p == 0: return str(int(round(v)))
    s = f'{v:.{p}f}'.rstrip('0').rstrip('.')
    if s in ('-0', ''): s = '0'
    return s.replace('0.', '.', 1) if s.startswith(('0.', '-0.')) else s

def pack(vals, p=0):
    """Join numbers with the fewest separators SVG allows."""
    o = ''
    for v in vals:
        s = num(v, p)
        o += s if (not o or s[0] == '-') else ' '+s
    return o

# ---------- paths ----------------------------------------------------------
def spline(P, closed=False):
    """Points -> smooth path as (first, relative s-segments). Integers only."""
    P = np.asarray(P, float); n = len(P)
    if closed: M = (np.roll(P, -1, 0)-np.roll(P, 1, 0))/2
    else:
        M = np.empty_like(P); M[1:-1] = (P[2:]-P[:-2])/2
        M[0] = P[1]-P[0]; M[-1] = P[-1]-P[-2]
    idx = list(range(1, n))+([0] if closed else [])
    R = np.rint(P); c1 = np.rint(P[0]+M[0]/3)
    cur = R[0]; v = []
    for k, i in enumerate(idx):
        c2 = np.rint(P[i]-M[i]/3)
        if k == 0: v += list(c1-cur)
        v += list(c2-cur)+list(R[i]-cur); cur = R[i]
    return list(R[0]), v

def path_d(first, v, close=''):
    return 'M'+pack(first)+'c'+pack(v[:6])+('s'+pack(v[6:]) if len(v) > 6 else '')+close

def line_d(P): return path_d(*spline(P))
def blob_d(P): return path_d(*spline(P, True), 'z')
def band_d(A, B):
    """Closed strip between two curves."""
    f1, v1 = spline(A); f2, v2 = spline(B[::-1])
    end = np.rint(A[-1]); j = np.rint(B[-1])-end
    return path_d(f1, v1)+'l'+pack(j)+'c'+pack(v2[:6])+'s'+pack(v2[6:])+'z'

import re
_n = re.compile(r'-?\d*\.?\d+')
def lerp(a, b, k):
    """Interpolate two strings that share a structure."""
    A = _n.findall(a); B = _n.findall(b); it = iter(zip(A, B)); assert len(A) == len(B), (a[:80], b[:80])
    o = []; last = 0
    for m in _n.finditer(a):
        x, y = next(it); o.append(a[last:m.start()]); s = num(float(x)+(float(y)-float(x))*k, 3)
        o.append(' '+s); last = m.end()
    o.append(a[last:]); return ''.join(o)

def ease(k):  # evaluate the COS bezier
    lo, hi = 0., 1.
    for _ in range(30):
        m = (lo+hi)/2; x = 3*(1-m)**2*m*.364+3*(1-m)*m*m*.636+m**3
        if x < k: lo = m
        else: hi = m
    return 3*(1-m)*m*m+m**3

# ---------- animation primitives -------------------------------------------
def _beg(ph, dur):
    b = (ph % 1)*dur
    return f' begin="-{num(b,2)}s"' if b > .005 else ''

def osc(attr, a, b, dur, ph=0):
    """a -> b -> a on a cosine. Returns (attribute string, child string)."""
    if T is not None:
        k = ((T/dur+ph) % 1)*2; k = ease(k) if k <= 1 else 1-ease(k-1)
        return f' {attr}="{lerp(a, b, k)}"', ''
    return f' {attr}="{a}"', (f'<animate attributeName="{attr}" values="{a};{b};{a}" calcMode="spline" keyTimes="0;.5;1" '
        f'keySplines="{COS};{COS}" dur="{num(dur,2)}s"{_beg(ph,dur)} repeatCount="indefinite"/>')

def seq(attr, vals, dur, ph=0, splines=None, times=None):
    """Loop through vals (first must equal last). Linear unless splines given."""
    n = len(vals)-1; tm = times or [i/n for i in range(n+1)]
    if T is not None:
        x = (T/dur+ph) % 1; i = max(j for j in range(n) if tm[j] <= x+1e-9); k = (x-tm[i])/(tm[i+1]-tm[i])
        if splines: k = ease(k)
        return f' {attr}="{lerp(vals[i], vals[i+1], k)}"', ''
    ex = (' calcMode="spline" keySplines="'+';'.join([COS]*n)+'"') if splines else ''
    kt = (' keyTimes="'+';'.join(num(t, 3) for t in tm)+'"') if (times or splines) else ''
    return f' {attr}="{vals[0]}"', f'<animate attributeName="{attr}" values="{";".join(vals)}"{ex}{kt} dur="{num(dur,2)}s"{_beg(ph,dur)} repeatCount="indefinite"/>'

def tosc(kind, a, b, dur, ph=0):
    if T is not None:
        k = ((T/dur+ph) % 1)*2; k = ease(k) if k <= 1 else 1-ease(k-1)
        return f' transform="{kind}({lerp(a, b, k)})"', ''
    return '', (f'<animateTransform attributeName="transform" type="{kind}" values="{a};{b};{a}" calcMode="spline" keyTimes="0;.5;1" '
        f'keySplines="{COS};{COS}" dur="{num(dur,2)}s"{_beg(ph,dur)} repeatCount="indefinite"/>')

def tseq(kind, vals, dur, ph=0, splines=None, times=None):
    a, c = seq('transform', vals, dur, ph, splines, times)
    if T is not None: return re.sub(r'transform="(.*)"', rf'transform="{kind}(\1)"', a), ''
    return '', c.replace('<animate ', f'<animateTransform type="{kind}" ')

def el(tag, attrs, *anims, body=''):
    a = ''.join(x[0] for x in anims); c = ''.join(x[1] for x in anims)
    return f'<{tag} {attrs}{a}>{c}{body}</{tag}>' if (c or body) else f'<{tag} {attrs}{a}/>'

def g(body, attrs='', *anims): return el('g', attrs, *anims, body=body)
def flow(f, dur, K=16, ph=0, attr='d'):
    """Path whose shape is f(phase), phase in 0..1, sampled at K keyframes."""
    v = [f(j/K) for j in range(K)]; return seq(attr, v+[v[0]], dur, ph)

# ---------- silk ------------------------------------------------------------
def silk(center, width, twist, stops, dur, n=12, N=14, K=16, ph=0, sheen=(), id='s', fill=1., edge=None, tilt=.0):
    """A satin ribbon. center(u,p)->(x,y); width(u,p)->half width; twist(u,p)->angle.
    n strips across, each painted from `stops`, a function v -> paint."""
    u = np.linspace(0, 1, N+1)
    @functools.lru_cache(None)
    def frame(p):
        C = np.array([center(a, p) for a in u]); D = np.gradient(C, axis=0)
        D /= np.linalg.norm(D, axis=1)[:, None]+1e-9
        nrm = np.stack([-D[:, 1], D[:, 0]], 1)
        W = np.array([width(a, p) for a in u]); th = np.array([twist(a, p) for a in u])
        return C, nrm, W, th, D
    def rail(v, p):
        C, nrm, W, th, D = frame(p)
        return C+nrm*(W*(v*np.cos(th)))[:, None]+D*(W*v*np.sin(th)*tilt)[:, None]
    o = ''
    for i in range(n):
        a = -1+2*i/n; b = -1+2*(i+1)/n
        b2 = min(1, b+.045)        # overlap hides hairline seams
        o += el('path', f'fill="{stops((a+b)/2)}"', flow(lambda p: band_d(rail(a, p), rail(b2, p)), dur, K, ph))
    for v, col, w, op in sheen:
        o += el('path', f'fill="none" stroke="{col}" stroke-width="{w}" opacity="{op}"', flow(lambda p: line_d(rail(v, p)), dur, K, ph))
    return o

# ---------- type ------------------------------------------------------------
@functools.lru_cache(None)
def face(w, file='Imbue.ttf'):
    F = TTFont(os.path.join(os.path.dirname(os.path.abspath(__file__)), file)); loc = {a.axisTag: a.defaultValue for a in F['fvar'].axes}
    if 'opsz' in loc: loc['opsz'] = [a for a in F['fvar'].axes if a.axisTag == 'opsz'][0].maxValue
    loc['wght'] = w; return instantiateVariableFont(F, loc)

@functools.lru_cache(None)
def glyph(ch, w, size):
    F = face(w); gs = F.getGlyphSet(); nm = F.getBestCmap()[ord(ch)]
    s = size/F['head'].unitsPerEm; pen = DecomposingRecordingPen(gs); gs[nm].draw(pen); d = ''
    for op, a in pen.value:
        pts = [(num(x*s, 1)+' '+num(-y*s, 1)) for x, y in [q for q in a if q]]
        if op == 'moveTo': d += 'M'+pts[0]
        elif op == 'lineTo': d += 'L'+pts[0]
        elif op == 'curveTo': d += 'C'+' '.join(pts)
        elif op == 'qCurveTo':
            q = [np.array(z)*[s, -s] for z in a]
            for i in range(len(q)-1):
                e = (q[i]+q[i+1])/2 if i < len(q)-2 else q[-1]
                d += 'Q'+' '.join(num(c, 1) for c in (*q[i], *e))
        else: d += 'z'
    return d, gs[nm].width*s

def swell(txt, x, y, size, lo, hi, dur, spread, ph=0, track=0, kern={}, anchor='start'):
    """Word whose weight swells letter by letter. Weight is a cosine in time with
    a phase lag per letter; advances are linear in weight, so each letter's x is
    itself a pure cosine and two keyframes reproduce the motion exactly."""
    n = len(txt); out = []; acc = 0j; base = 0
    L = [(glyph(c, lo, size), glyph(c, hi, size)) for c in txt]
    lag = [cmath_e(-spread*i) for i in range(n)]
    tot_b = sum((a[1]+b[1])/2+track for a, b in L)-track; tot_c = sum((a[1]-b[1])/2*lag[i] for i, (a, b) in enumerate(L))
    f = {'start': 0, 'middle': .5, 'end': 1}[anchor]
    base = x-f*tot_b; acc = -f*tot_c
    for i, ch in enumerate(txt):
        (d0, w0), (d1, w1) = L[i]
        base += kern.get(txt[i-1:i+1], 0)*size if i else 0
        amp = abs(acc); arg = math.atan2(acc.imag, acc.real)/TAU
        ptr = tosc('translate', f'{num(base+amp,1)} {num(y)}', f'{num(base-amp,1)} {num(y)}', dur, ph+arg)
        if ch != ' ': out.append((ch, ptr, osc('d', d0, d1, dur, ph-spread*i)))
        base += (w0+w1)/2+track; acc += (w0-w1)/2*lag[i]
    return out

def cmath_e(k): return complex(math.cos(TAU*k), math.sin(TAU*k))

def letters(L, fill):
    r = []
    for ch, tr, d in L: r.append(g(el('path', '', d), f'fill="{fill}"', tr))
    return r

def svg(w, h, body, defs='', title=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w//2}" height="{h//2}" role="img">'
            f'<title>{title}</title><defs>{defs}</defs>{body}</svg>')
def lin(id, stops, x1=0, y1=0, x2=1, y2=0, units='', extra=''):
    u = ' gradientUnits="userSpaceOnUse"' if units else ''
    return f'<linearGradient id="{id}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"{u}>'+_st(stops)+extra+'</linearGradient>'
def rad(id, stops, cx=.5, cy=.5, r=.5, fx=None, fy=None, extra='', units=''):
    f = f' fx="{fx}" fy="{fy}"' if fx is not None else ''; u = ' gradientUnits="userSpaceOnUse"' if units else ''
    return f'<radialGradient id="{id}" cx="{cx}" cy="{cy}" r="{r}"{f}{u}>'+_st(stops)+extra+'</radialGradient>'
def _st(s):
    return ''.join(f'<stop offset="{num(q[0],3)}" stop-color="{q[1]}"'+(f' stop-opacity="{num(q[2],3)}"' if len(q) > 2 else '')+'/>' for q in s)
def mix(a, b, k):
    a, b = [[int(c[i:i+2], 16) for i in (1, 3, 5)] for c in (a, b)]
    return '#'+''.join(f'{round(x+(y-x)*k):02x}' for x, y in zip(a, b))
def ramp(stops, k):
    for (p, c), (q, d) in zip(stops, stops[1:]):
        if k <= q: return mix(c, d, (k-p)/(q-p))
    return stops[-1][1]
