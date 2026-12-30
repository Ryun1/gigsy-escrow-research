"""Copies the kept exact alternatives (one file for each different program) from equal/new to equal/, judged by fast.sh; wrong ones get UNSAFE-."""
import sys,re,subprocess; from pathlib import Path
H=Path(__file__).resolve().parents[1]; R=H.parents[1]; old={p.read_text().strip() for p in (H/"equal").glob("*.src")}
new={}
for p in sorted((H/"equal/new").glob("*-*.src")):
    m=re.match(r"(\d+)-(\d+)-(w|k|wl|kr|wr|kl|e|ek)-",p.name)
    if not m: continue
    t=p.read_text().strip()
    if t in old or t in new: continue
    new[t]=p
fs=list(new.values()); print(len(fs),"new")
for i in range(0,len(fs),20):
    o=subprocess.run(["candidates/x0/fast/fast.sh"]+[str(p.relative_to(R)) for p in fs[i:i+20]],cwd=R,capture_output=True,text=True).stdout
    for l in o.splitlines():
        m=re.search(r"equal/new/(\S+?\.src)",l)
        if not m: continue
        p=H/"equal/new"/m[1]; n=("" if l.startswith("0 WRONG") else "UNSAFE-")+p.name; (H/"equal"/n).write_text(p.read_text()); print(l[:150])
