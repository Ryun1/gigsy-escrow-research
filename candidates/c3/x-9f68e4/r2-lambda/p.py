"""p.py NAME FILE.src..: price before rounding, bits, steps (average of the scored runs), wrong answers (moves.sh --check)"""
import sys,subprocess; from pathlib import Path
R=Path(__file__).resolve().parents[4]; sys.path[:0]=[str(R/'candidates/c3/x-f4d10f/profile'),str(R/'lab'),str(R/'lab/r2')]
import prof,uplc
N=sys.argv[1]; C=prof.scored(N)
for f in sys.argv[2:]:
    p=Path(f).resolve(); t=uplc.parse(p.read_text()); b=uplc.bits(t)
    try: x,fix,_=prof.measure(t,C); st=sum(y.n for y in prof.walk(x))/len(C)+2; run=x.run+fix; pr=44*uplc.size(t)+run
    except Exception as e: st=run=pr=-1; print('  measure failed:',type(e).__name__,str(e)[:100])
    o=subprocess.run([str(R/'lab/c3/moves.sh'),N,str(p),'--check'],capture_output=True,text=True); l=(o.stdout.strip().splitlines() or [o.stderr[-300:]])[-1]
    print(f'{p.name:26} {pr:9.2f} {b} bits {st:6.1f} steps run {run:7.1f} | {l}')
