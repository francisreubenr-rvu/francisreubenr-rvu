from hero import *
N=120; d='frames/hero'; os.makedirs(d,exist_ok=True); p=set_hero(1280,960,10)
for i in range(N):
    f=f'{d}/{i:03d}.png'
    if os.path.exists(f): continue
    p(i/N); shot(f+'.tmp.png'); os.replace(f+'.tmp.png',f)
print('hero done',flush=True)
