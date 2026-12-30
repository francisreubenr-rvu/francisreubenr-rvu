"""Draws every image in the folder above, in four versions each:
dark and light, moving and still. Usage: pip install fonttools numpy && python3 build.py"""
import os, sys, world, kit, hero, strips, objects
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
if len(sys.argv) > 1: OUT = sys.argv[1]
JOBS = {'hero': (hero.hero, (), 3.5), 'river': (strips.river, (), 4), 'hello': (strips.foot, (), 3)}
JOBS |= {f'head-{k}': (strips.head, (k,), 3) for k in strips.H}
JOBS |= {n: (getattr(objects, f), (), t) for n, f, t in (('emet','emet',2.6),('verdict-room','verdict',7.5),('suzune','suzune',3),('quorum','quorum',3),
    ('coders-zone','coders',3.4),('strings-guitar','strings',3),('marque','marque',3),('stonks','stonks',3))}
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); tot = 0
    for th in ('dark', 'light'):
        world.use(th)
        for m in (world, hero, strips, objects): m.P = world.P
        for name, (f, a, t) in JOBS.items():
            for suffix, T in (('', None), ('-still', t)):
                kit.T = T; s = f(*a); open(os.path.join(OUT, f'{name}-{th}{suffix}.svg'), 'w').write(s)
                if T is None: print(f'{name}-{th}', len(s)//1024, 'KB'); tot += len(s)
    print('total animated', tot//1024, 'KB')
