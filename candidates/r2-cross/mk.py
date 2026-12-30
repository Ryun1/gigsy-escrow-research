"""mk.py F.py: F.py defines programs as name -> pieces; {NAME} in a piece is replaced by that piece. Writes NAME.src and checks."""
import re,subprocess,sys
from pathlib import Path
H=Path(__file__).resolve().parent
def bal(n,s):
    st=[]
    for i,c in enumerate(s):
        if c in "([": st.append(c)
        if c in ")]":
            if not st or (st.pop()=="(")!=(c==")"): sys.exit(f"piece {n}: bad {c} after ...{s[max(0,i-70):i+1]}")
    if st: sys.exit(f"piece {n}: {len(st)} left open: {st}")
def build(p,top="TOP"):
    for k,v in p.items(): bal(k,v)
    s=p[top]
    while re.search(r"\{(\w+)\}",s): s=re.sub(r"\{(\w+)\}",lambda m:p[m[1]],s)
    return re.sub(r"\s+"," ",s).strip()
def run(progs):
    fs=[]
    for n,p in progs.items(): f=H/f"{n}.src"; f.write_text(build(p)+"\n"); fs.append(str(f))
    r=subprocess.run([".venv/bin/python","candidates/r2-cross/chk.py",*fs],capture_output=True,text=True,cwd=H.parent.parent)
    for l in (r.stdout+r.stderr).splitlines():
        if "quick test only" not in l: print(l.replace(str(H)+"/","")[:330])
