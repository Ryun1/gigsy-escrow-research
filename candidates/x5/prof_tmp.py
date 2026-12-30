import sys, time; sys.argv=["k","8"]; sys.path.insert(0,"candidates/x5")
import knots
for S in ("SDL","SL","SD"):
    g=knots.Gen(tuple(S),None)
    for top in ("PD","DP","PL","LP"):
        for b in range(120,226,6):
            t=time.process_time(); l=g.goal(tuple(top),(),b,"pre"); t=time.process_time()-t
            if l or t>.5: print(S,top,b,len(l),min(l)[0] if l else None,round(t,2),len(g.m),flush=True)
            if l: break
