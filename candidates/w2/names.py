import sys; sys.path[:0]=["lab"]; import uplc
from pathlib import Path
def w(t):
    if t[0]=="lam": print(t[2] if len(t)>2 else "_"); w(t[1])
    elif t[0] in("app",): w(t[1]); w(t[2])
    elif t[0]=="case": w(t[1]); [w(b) for b in t[2]]
    elif t[0]=="constr": [w(b) for b in t[2]]
sys.setrecursionlimit(9999); w(uplc.parse(Path(sys.argv[1]).read_text()))
