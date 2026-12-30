"""Draws every image in the folder above: moving dark, moving light, and one still
that holds both and picks by colour scheme, for people who ask for reduced motion.
Usage: pip install fonttools numpy && python3 build.py"""
import os, re, sys, world, kit, hero, strips, objects
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
JOBS = {'hero': (hero.hero, (), 3.5), 'river': (strips.river, (), 4), 'hello': (strips.foot, (), 3)}   # name: function, args, second to freeze
JOBS |= {f'head-{k}': (strips.head, (k,), 3) for k in strips.H}
JOBS |= {n: (getattr(objects, f), (), t) for n, f, t in (('emet','emet',2.6),('verdict-room','verdict',7.5),('suzune','suzune',3),('quorum','quorum',3),
    ('coders-zone','coders',3.4),('strings-guitar','strings',3),('marque','marque',3),('stonks','stonks',3))}

def draw(name, th, T):
    f, a, t = JOBS[name]; world.use(th); kit.T = t if T else None
    for m in (world, hero, strips, objects): m.P = world.P
    return f(*a)

def still(name):
    """Both frozen versions in one file, ids kept apart by a prefix."""
    parts = []
    for c, th in (('l', 'light'), ('k', 'dark')):
        s = draw(name, th, True); head, body = re.match(r'(<svg[^>]*><title>.*?</title>)(.*)</svg>$', s, re.S).groups()
        body = re.sub(r'\bid="', f'id="{c}-', body); body = body.replace('url(#', f'url(#{c}-').replace('href="#', f'href="#{c}-')
        parts.append(f'<g class="{c}">{body}</g>')
    return head+'<style>.k{display:none}@media(prefers-color-scheme:dark){.k{display:inline}.l{display:none}}</style>'+''.join(parts)+'</svg>'

if __name__ == '__main__':
    for name in JOBS:
        for th in ('dark', 'light'): open(os.path.join(OUT, f'{name}-{th}.svg'), 'w').write(draw(name, th, False))
        open(os.path.join(OUT, f'{name}-still.svg'), 'w').write(still(name))
