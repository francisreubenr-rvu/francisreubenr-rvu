from pieces2 import *
N=96; name=sys.argv[1]; d=f'frames/{name}'; os.makedirs(d,exist_ok=True)
idx=dict(emet=range(0,49),verdict=range(24,73),sentinel=range(0,49),shocktwin=range(0,49),dhristi=range(0,49)).get(name,range(N))
set_stage(*SIZE.get(name,(800,600)),9,name=name); p=ALL[name]()
for i in idx:
    f=f'{d}/{i:03d}.png'
    if os.path.exists(f): continue
    p(i/N); shot(f+'.tmp.png'); os.replace(f+'.tmp.png',f)
print(name,'done',flush=True)
