"""decode.py: raw.json -> subs/CONTRACT/TIME-USER-ID.hex (single wrapped) and .src in our notation, and posts/CONTRACT-TIME-USER.md with the text of each post."""
import json,subprocess,sys
from pathlib import Path
H=Path(__file__).resolve().parent; R=H.parents[2]
def unwrap(b):
    def one(b):
        a=b[0]
        if a>>5!=2: return None
        i=a&31; n,o=(i,1) if i<24 else (b[1],2) if i==24 else (int.from_bytes(b[1:3],"big"),3) if i==25 else (None,None)
        return b[o:] if n is not None and len(b)-o==n else None
    x=one(b); y=one(x) if x else None
    return y or x or b
wrap=lambda f: (bytes([0x40+len(f)]) if len(f)<24 else bytes([0x58,len(f)]) if len(f)<256 else b"\x59"+len(f).to_bytes(2,"big"))+f
posts={p["id"]:p for p in map(json.loads,open(H/"posts.jsonl"))}; (H/"posts").mkdir(exist_ok=True); fs={}
for n,u,t,i,h in json.loads((H/"raw.json").read_text()):
    d=H/"subs"/n; d.mkdir(parents=True,exist_ok=True); f=d/f"{t[11:13]}{t[14:16]}-{u}-{i}.hex"; f.write_text(wrap(unwrap(bytes.fromhex(h))).hex()); fs.setdefault(n,[]).append(f)
    (H/"posts"/f"{n}-{t[11:13]}{t[14:16]}-{u}-{i}.md").write_text(posts[i]["body"])
bad=0
for n,l in fs.items():
    for f in l:
        r=subprocess.run([sys.executable,str(R/"lab/c3/c3.py"),"src",str(f)],capture_output=True,text=True)
        if r.returncode or not r.stdout.strip(): bad+=1; print("no src",f.name,r.stderr[-160:]); continue
        f.with_suffix(".src").write_text(r.stdout)
print("without source:",bad)
