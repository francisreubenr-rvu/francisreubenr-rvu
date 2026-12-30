from feather import *
N=128; d='frames/feather'; os.makedirs(d,exist_ok=True); p=set_feather(1280,480,9)
for i in range(N):
    f=f'{d}/{i:03d}.png'
    if os.path.exists(f): continue
    p(i/N); shot(f+'.tmp.png'); os.replace(f+'.tmp.png',f)
print('feather done',flush=True)
