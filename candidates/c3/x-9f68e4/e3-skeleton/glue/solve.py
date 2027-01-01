"""solve.py LIMIT SECS   takes the pieces of front.jsonl, lowest bound first, and asks the planner for each whether the whole can be had within LIMIT.
Appends [LIMIT, total or null, cost so far, state] to done.jsonl after every piece, and skips what's there already (for the same LIMIT). Stops at SECS of CPU or 3 GB."""
import sys, json, time, resource, os, whole as g
g.NAMED=False; LIM=float(sys.argv[1]); SECS=float(sys.argv[2]); t0=time.process_time()
key=lambda e,s,p,F:json.dumps([sorted(e),list(s),p,sorted(F)])
done={}
if os.path.exists("done.jsonl"):
    for l in open("done.jsonl"):
        r=json.loads(l)
        if r[0]==LIM: done[json.dumps(r[3])]=r[1]
rows=[json.loads(l) for l in open("front.jsonl")]; n=0; why="all pieces done"
usual=json.dumps([sorted(["C","ins","own","red","txr"]),["dl","n1","n2","n3"],"B",[]])
with open("done.jsonl","a") as out:
    for a,c,e,s,p,F in rows:
        k=key(e,s,p,F)
        if k in done: continue
        if time.process_time()-t0>SECS: why="out of time"; break
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>3e9: why="out of memory allowance"; break
        v=g.solve((frozenset(e),tuple(s),p,frozenset(F)),LIM-c); tot=round(c+v,2) if v<=LIM-c else None
        out.write(json.dumps([LIM,tot,c,json.loads(k)])+"\n"); out.flush(); done[k]=tot; n+=1
        if tot is not None or k==usual: print("piece",n,"total",tot,"| usual order" if k==usual else "",k[:200],round(time.process_time()-t0,1),"s",flush=True)
left=sum(key(*r[2:]) not in done for r in rows)
ok=[v for v in done.values() if v is not None]
print(why,"| solved now",n,"| solved in all",len(done),"of",len(rows),"| left",left,"| least",min(ok) if ok else None,"| usual order",done.get(usual,"not solved yet"),"| states",len(g.MV),"|",round(time.process_time()-t0,1),"s",flush=True)
