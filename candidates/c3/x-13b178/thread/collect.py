"""collect.py: posts.jsonl (issue 78, data only) -> one .hex/.src per distinct program entered after 19:53 on 30 December, index.tsv, words/."""
import json,re,sys,subprocess,collections
from pathlib import Path
H=Path(__file__).resolve().parent; R=H.parents[3]
N="secret owner time-lock two-of-three shop swap counter escrow".split()
exec((H.parents[1]/"w-0d26ba-mine/decode.py").read_text().split("posts={")[0].split("H=Path")[0])
def unwrap(b):
    def one(b):
        a=b[0]
        if a>>5!=2: return None
        i=a&31; n,o=(i,1) if i<24 else (b[1],2) if i==24 else (int.from_bytes(b[1:3],"big"),3) if i==25 else (None,None)
        return b[o:] if n is not None and len(b)-o==n else None
    x=one(b); y=one(x) if x else None
    return y or x or b
wrap=lambda f: (bytes([0x40+len(f)]) if len(f)<24 else bytes([0x58,len(f)]) if len(f)<256 else b"\x59"+len(f).to_bytes(2,"big"))+f
P=[json.loads(l) for l in open(H/"posts.jsonl")]
bot=[p for p in P if "bot" in p["user"]]
seen={}; rows=[]; skip=[]
(H/"words").mkdir(exist_ok=True)
for p in P:
    new=p["at"]>"2026-12-30T19:53"
    if new and "bot" not in p["user"]: (H/"words"/f"{p['at'][8:10]}-{p['at'][11:13]}{p['at'][14:16]}-{p['user']}-{p['id']}.md").write_text(p["body"])
    m=re.match(r"\s*/(cheaper|clan|bug)\b[ \t]*(\S*)(.*)",p["body"],re.I)
    if not m or "bot" in p["user"]:
        if new and "bot" not in p["user"]: skip.append((p["at"][5:16],p["user"],p["id"],p["body"][:70]))
        continue
    n=m[2].lower().strip("*`#"); n=N[int(n)-1] if n.isdigit() and 0<int(n)<9 else n
    body="\n".join(p["body"].splitlines()[1:]); hs=re.findall(r"(?:[0-9a-f]{2}[ \t]*){36,}",body,re.I) or re.findall(r"[0-9a-f]{72,}",p["body"],re.I)
    if n not in N or not hs:
        if new: skip.append((p["at"][5:16],p["user"],p["id"],p["body"][:70]))
        continue
    f=unwrap(bytes.fromhex(re.sub(r"\s","",max(hs,key=len)))); k=(n,f)
    first=k not in seen
    if first: seen[k]=(p["user"],p["at"],p["id"])
    lang=re.sub(r"^\s*(in|with)\s+","",m[3].strip())[:30]
    ans=next((b for b in bot if b["at"]>=p["at"] and p["user"].lower() in b["body"].lower() and n.split("-")[0] in b["body"].lower()),None)
    pr=re.search(r"costs? \**([\d,]+)",ans["body"]) if ans else None
    if new: rows.append([n,p["at"][5:16],p["user"],p["id"],lang,len(f),pr[1] if pr else "?","NEW" if first else "same as "+"/".join(map(str,seen[k][:2]))])
    if new and first:
        d=H/"subs"/n; d.mkdir(parents=True,exist_ok=True); h=d/f"{p['at'][8:10]}{p['at'][11:13]}{p['at'][14:16]}-{p['user']}-{p['id']}.hex"; h.write_text(wrap(f).hex())
        r=subprocess.run([sys.executable,str(R/"lab/c3/c3.py"),"src",str(h)],capture_output=True,text=True)
        if r.returncode or not r.stdout.strip(): print("no src",h.name,r.stderr[-200:])
        else: h.with_suffix(".src").write_text(r.stdout)
rows.sort(); (H/"index.tsv").write_text("\n".join("\t".join(map(str,r)) for r in rows))
for r in rows: print(*r,sep="\t")
print("skipped"); [print(s) for s in skip]
