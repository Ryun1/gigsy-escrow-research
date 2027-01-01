import faulthandler,sys; faulthandler.dump_traceback_later(6, exit=True)
from go1 import *
for n in sys.argv[1:]:
    t=time.time(); c=Contract(n); print(n, c.w,c.fixed,time.time()-t, flush=True); sv=c.solver(); print(len(sv.vals)); r=sv.best(); print(sv.nodes, r, linear(n, sv.write(r[0],c.tree)), r[0][0]+c.fixed, linear(n,meas.best(n).read_text()),time.time()-t); print(sv.write(r[0],c.tree))
