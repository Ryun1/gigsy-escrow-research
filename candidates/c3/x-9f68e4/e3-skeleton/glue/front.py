"""front.py LIMIT [SECS]   every distinct state in which the poster's key and our own reference have just been reached, by any order of early steps, with the least cost to get there.
Kept if that cost plus the planner's bound for the rest is within LIMIT (early-w: 7875.3 from the context). Writes front.jsonl. Paths that part before the signature is checked are left out: both need that check, so it would be written twice, at least 43 bits (236 lovelace)."""
import sys, json, heapq, time, whole as g
g.NAMED=False; LIM=float(sys.argv[1]); SECS=float(sys.argv[2]) if len(sys.argv)>2 else 8
def reached(st):
    env,stack,p,F=st; k=lambda m:any(m in g.sides(v,p) for v in env)
    return k("C") and k("own")
t0=time.process_time(); best={g.START:0.0}; Q=[(0.0,0,g.START)]; n=0; front={}; cut=0; tick=0; early=0; parted=0
while Q:
    c,_,st=heapq.heappop(Q)
    if c>best[st]+1e-9: continue
    if reached(st): front[st]=c; continue
    if time.process_time()-t0>SECS: early=1; break
    n+=1
    for t,b,m,nx in g.moves(st):
        if not nx: continue
        if len(nx)>1: parted+=1; continue    # parting before the signature is checked: left out, see the note at the top
        d=c+m; x=nx[0]
        if d+g.h(x)>LIM: cut+=1; continue
        if d<best.get(x,1e9)-1e-9: best[x]=d; tick+=1; heapq.heappush(Q,(d,tick,x))
rows=sorted((round(c+g.h(s),2),round(c,2),s) for s,c in front.items())
open("front.jsonl","w").write("".join(json.dumps([a,c,sorted(s[0]),list(s[1]),s[2],sorted(s[3])])+"\n" for a,c,s in rows))
print("limit",LIM,"| finished" if not early else "| STOPPED EARLY, list incomplete","| opened",n,"| left in the queue",len(Q),"| cut by the bound",cut,"| parted early",parted,"| frontier",len(rows),"|",round(time.process_time()-t0,1),"s")
af=g.tr(g.AFTER); print("the usual order's state is in it:",af in front, front.get(af) and round(front[af],2))
for a,c,s in rows[:12]: print(a,c,sorted(s[0]),s[1],s[2],sorted(s[3]))
