"""scan.py F..: raw bits (padding out), padding, bytes"""
import sys; from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent)); import route
r=[]
for f in sys.argv[1:]:
    try: p=route.P(Path(f).read_text()); w=route.waste(p.term); r.append((p.bits-w,w,p.size,f))
    except Exception: pass
for x in sorted(r)[:45]: print(*x)
