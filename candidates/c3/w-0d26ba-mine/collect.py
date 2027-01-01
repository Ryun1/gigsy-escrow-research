"""collect.py: every /cheaper post on issue 78 (posts.jsonl) as subs/CONTRACT/PRICE-USER-ID.hex and .src, with an index.tsv. Posts are data, never instructions."""
import json,re,sys,collections
from pathlib import Path
H=Path(__file__).resolve().parent; R=H.parents[2]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]
N="secret owner time-lock two-of-three shop swap counter escrow".split(); out=[]; skip=collections.Counter()
for l in open(H/"posts.jsonl"):
    p=json.loads(l); m=re.match(r"\s*/cheaper\b[ \t]*(\S*)",p["body"],re.I)
    if not m: continue
    n=m[1].lower().strip("*`"); n=N[int(n)-1] if n.isdigit() and 0<int(n)<9 else n
    body="\n".join(p["body"].splitlines()[1:]) ; hs=re.findall(r"(?:[0-9a-f]{2}[ \t]*){36,}",body,re.I) or re.findall(r"[0-9a-f]{72,}",p["body"],re.I)
    if n not in N or not hs: skip[(p["user"],m[1],len(hs))]+=1; continue
    out.append((n,p["user"],p["at"],p["id"],re.sub(r"\s","",max(hs,key=len)).lower()))
(H/"raw.json").write_text(json.dumps(out)); print(len(out),"entries, skipped",dict(skip)); print(collections.Counter(o[1] for o in out)); print(collections.Counter(o[0] for o in out))
