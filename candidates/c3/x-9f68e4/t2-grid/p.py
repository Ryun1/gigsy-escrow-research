"""p.py FILE.src..: price before rounding, bits, steps, wrong answers (moves.sh --check)"""
import sys,subprocess,re,json; from pathlib import Path
R=Path(__file__).resolve().parents[4]; sys.path[:0]=[str(R/'candidates/c3/x-f4d10f/profile'),str(R/'lab'),str(R/'lab/r2')]
import prof,uplc
C=prof.scored('two-of-three')
for f in sys.argv[1:]:
    f=str(Path(f).resolve()); s=Path(f).read_text(); t=uplc.parse(s); b=uplc.bits(t)
    try: x,fix,_=prof.measure(t,C); st=sum(y.n for y in prof.walk(x))/3+2; run=x.run+fix; pr=44*uplc.size(t)+run
    except Exception as e: st=run=pr=-1
    o=subprocess.run([str(R/'lab/c3/moves.sh'),'two-of-three',f,'--check'],capture_output=True,text=True); l=(o.stdout.strip().splitlines() or [o.stderr[-200:]])[-1]
    print(f'{Path(f).name:28} {pr:9.2f} {b} bits {st:6.1f} steps run {run:7.1f} | {l[11:]}')
