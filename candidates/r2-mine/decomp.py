"""decomp.py FILE.hex [names,comma]: print in lab notation; names given in binding order."""
import sys; sys.path.insert(0,'/Users/xxxx/auto-research/gigsy-escrow-research/lab')
import uplc,cost
def dec(t,names=None):
    n=[0]; names=names or []
    def nm():
        n[0]+=1; return names[n[0]-1] if n[0]<=len(names) else f"a{n[0]}"
    def go(t,env):
        k=t[0]
        if k=="var": return env[-1-t[1]]
        if k=="lam":
            vs=[]
            while t[0]=="lam": v=nm(); vs.append(v); t=t[1]
            return "(\\ "+" ".join(vs)+" "+go(t,env+vs)+")"
        if k=="app":
            f,a=t[1],t[2]
            if f[0]=="lam":
                v=nm(); b=[(v,a)]; e2=env+[v]; body=f[1]
                # keep binding order names: value names come after
                out=[(v,go(a,env))]
                while body[0]=="app" and body[1][0]=="lam":
                    v=nm(); out.append((v,go(body[2],e2))); e2=e2+[v]; body=body[1][1]
                return "(let ("+"\n   ".join(f"{v} {x}" for v,x in out)+")\n "+go(body,e2)+")"
            args=[]
            while t[0]=="app": args.append(t[2]); t=t[1]
            if t[0]=="lam": 
                # partially nested: [(\x..) a b]
                pass
            return "["+" ".join([go(t,env)]+[go(a,env) for a in reversed(args)])+"]"
        if k=="force":
            i=0; u=t
            while u[0]=="force": u=u[1]; i+=1
            if u[0]=="builtin" and uplc.FORCES.get(u[1],0)==i: return "#"+u[1]
            return "(! "+go(t[1],env)+")"
        if k=="delay": return "(~ "+go(t[1],env)+")"
        if k=="builtin": return "#"+t[1]
        if k=="error": return "error"
        if k=="case": return "(case "+" ".join([go(t[1],env)]+[("\n  " if i or len(t[2])<2 else "")+go(b,env) for i,b in enumerate(t[2])])+")"
        if k=="constr": return "(constr "+" ".join([str(t[1])]+[go(b,env) for b in t[2]])+")"
        ty,v=t[1],t[2]
        return {"int":str(v),"bytes":"$" if v==b"" else "0x"+(v.hex() if ty=="bytes" else ""),"unit":"unit","bool":str(v).lower()}.get(ty,f"<{ty} {v}>")
    return go(t,[])
if __name__=="__main__":
    t=cost.load(sys.argv[1]); s=dec(t,sys.argv[2].split(",") if len(sys.argv)>2 else None); print(s)
    try: assert uplc.bits(uplc.parse(s))==uplc.bits(t),"roundtrip"
    except Exception as e: print("; roundtrip:",repr(e))
