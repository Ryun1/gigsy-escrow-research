import sys; from attack import *
T2={f'{k} outputs, ours {w}':ctx(outs=([W]*(k-1)+[good]) if w=='last' else [good]+[W]*(k-1),extra=[wal]*3) for k in (200,400) for w in('first','last')}
T2['200 outputs, a second one of ours last']=ctx(outs=[good]+[W]*198+[good])
for f in sys.argv[1:]:
    p=engine.Program(f)
    for n,c in T2.items(): g,co=run(p,c); print(p.name,n,'allowed' if g else 'refused','mem',co//engine.MEM,'cpu',co%engine.MEM)
