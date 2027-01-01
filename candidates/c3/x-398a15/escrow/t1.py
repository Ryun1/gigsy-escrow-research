import glue,time,sys
glue.NAMED=False
S=glue.AFTER; t=time.time(); b=glue.h(S)+50
print("h",glue.h(S),{k:round(v) for k,v in glue.HM.items()})
while time.time()-t<20:
    v=glue.solve(S,b); print(round(b),round(v,1),len(glue.MV),round(time.time()-t,1),flush=True)
    if v<=b: break
    b=max(b+60,v)
if v<=b: print(next(glue.plans(S,v+.01)))
