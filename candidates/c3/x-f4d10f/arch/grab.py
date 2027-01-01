"""Every accepted /cheaper entry on the thread: player, contract, price, hex. Data only."""
import json,re,subprocess,sys; from pathlib import Path
A=Path(__file__).parent; sys.path[:0]=["lab/c3","lab/r2","lab"]; sys.setrecursionlimit(100000)
import c3,engine
N="secret owner time-lock two-of-three shop swap counter escrow".split(); W={"secret":"secret","owner":"owner","time lock":"time-lock","two of three":"two-of-three","shop":"shop","swap":"swap","counter":"counter","escrow":"escrow"}
C=json.load(open(A/"thread.json"))["comments"]; posts=[]; out=[]
for c in C:
    b=c["body"]; who=c["author"]["login"]
    m=re.search(r"^/cheaper\s+(\d)",b,re.M)
    if m: h=max(re.findall(r"[0-9a-f]{60,}",b),key=len,default=None); posts.append((who,N[int(m[1])-1],h,c["createdAt"])); continue
    m=re.search(r"\*\*([\w-]+)\*\*, (?:the )?(.+?) works in",b); p=re.search(r"costs \*\*([\d,]+) lovelace",b)
    if m and p and m[2] in W:
        for q in reversed(posts):
            if q[0]==m[1] and q[1]==W[m[2]] and q[2]: out.append((q[1],int(p[1].replace(",","")),q[0],q[3][11:16],q[2])); break
seen=set(); rows=[]
for l,p,w,t,h in sorted(set(out),key=lambda x:(N.index(x[0]),x[1],x[3])):
    if (l,w) in seen: continue
    seen.add((l,w)); f=A/"all"/f"{l}-{p}-{w}.hex"; f.write_text(h)
    try: s=c3.show(engine.Program(f).t)
    except Exception as e: s="?"+str(e)[:50]
    f.with_suffix(".src").write_text(s+"\n"); rows.append((l,p,w,t)); print(l,p,w,t)
