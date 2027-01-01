"""layouts built from pieces; g.py prices them all. LAY[name] = source"""
import sys, itertools
from pathlib import Path
R=Path('/Users/xxxx/auto-research/gigsy-escrow-research'); sys.path[:0]=[str(R/'lab/c3'),str(R/'lab/r2'),str(R/'lab')]
import json, engine, tohex, c3
from engine import uncbor
_d=json.loads((R/'lab/c3/work/counter.json').read_text()); SC=[[uncbor(bytes.fromhex(c)) for c in r['runs']] for r in _d['rows'] if r['scored']]
OK=[(r['want'],[uncbor(bytes.fromhex(c)) for c in r['runs']]) for r in _d['rows'][:300] if r['runs']]
HERE=Path(__file__).parent
def let(b,*ne):  # let(body, name, expr, ...) as one application of many
    n=ne[0::2]; e=ne[1::2]; return f"[(\\ {' '.join(n)} {b}) {' '.join(e)}]"
def price(name,src,save=True,wrong=True):
    assert all(src.count(a)==src.count(b) for a,b in ('()','[]')),name
    f=HERE/f'{name}.src'; f.write_text(src+'\n'); h=f.with_suffix('.hex'); h.write_text(tohex.tohex(src)+'\n')
    p=engine.Program(str(h)); s=engine.score(p,SC)
    w='' 
    if wrong:
        w=0
        for want,cs in OK:
            for c in cs:
                try: ok=engine.run(p.f,c) is not None
                except engine.Over: ok=False
                w+= ok!=bool(want) if len(cs)==1 else 0
        w=f'{w} wrong of the first 300'
    print(f"{name:14} {'REFUSES' if not s else '%s  %s bytes %s bits %s spare %.1f steps  exact %.0f'%(s['award'],s['bytes'],s['bits'],s['spare'],s['steps'],s['award']-44*(1-0)*0+0-5.5*s['spare'])}  {w}")
    return s
