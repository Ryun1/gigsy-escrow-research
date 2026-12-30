"""padof.py FILES: real bits (padding inside byte constants taken out), the padding itself, and the bytes each padding would give"""
import sys; from pathlib import Path
R=Path(__file__).resolve().parents[2]; sys.path[:0]=[str(R/"lab")]; sys.setrecursionlimit(100000)
import uplc
for f in sys.argv[1:]:
    t=uplc.parse(Path(f).read_text()); L=[uplc.bits(t,24+k)-(24+k) for k in range(8)]
    lo=min(L); p=L[0]-lo+1; print(f"{f.split('candidates/')[1]:55s} total {L[0]} real {lo-1} pad {p}  best possible {lo} by offset {L}")
