"""raw.py CONTRACT FILE(.src|.hex)..: price before rounding, bits, mem, cpu, steps. Sorted."""
import sys,json
from pathlib import Path
R=Path(__file__).resolve().parents[4]; sys.path[:0]=[str(R/'lab/r2'),str(R/'lab')]
import engine
from engine import uncbor
def load(c):
    d=json.loads((R/f'lab/c3/work/{c}.json').read_text())
    return [[uncbor(bytes.fromhex(x)) for x in r['runs']] for r in d['rows'] if r['scored']]
def raw(p,S):
    s=engine.score(p,S)
    return None if not s else (s['bytes']*44+s['mem']*.0577+s['cpu']*.0000721,s['bits'],s['mem'],s['cpu'],s['steps'])
if __name__=='__main__':
    S=load(sys.argv[1]); o=[]
    for f in sys.argv[2:]:
        try: r=raw(engine.Program(f),S)
        except Exception as e: print(f,'ERR',type(e).__name__,e); continue
        if r: o.append((*r,f))
        else: print(f,'refused')
    for r in sorted(o): print('%.3f  %d bits  %d mem  %d cpu  %.1f steps  %s'%r)
