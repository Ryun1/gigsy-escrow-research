"""ctlasm.py PLANT RESULT OUT [open]: puts a control's winner together by rule, inner callers first. Reads only the plant and the control's own result."""
import sys,json,re; import control as C
def assemble(plant,res,out,mode=None):
    import controlo as O
    r=json.load(open(res)); x,h,d=(O.load if mode else C.load)(plant); cs=(O.callers if mode else C.callers)(x,h); kf=O.kept if mode else C.kept
    y=x; w=r["winner"][0]; rd=lambda t:C.binary(C.uplc.read(C.uplc.tokens(t)))
    for ci in sorted(range(len(cs)),key=lambda i:-len(cs[i])):
        q=cs[ci]; ks=kf(x,q,h); env=x[1][0::2]+["NEW"]+C.scope(x,q)[len(x[1])//2:]; t=r["sols"][f"{w}@c{ci}"][0][4]
        # kept parts are numbered by where they stand in the region; variables they need follow in the parentheses
        kt=[C.at(y,k) for k in ks]
        def nm(m):
            i=int(m[1]); return env[i] if i<len(env) else "_" if i==255 else "z%d_%d"%(i,ci)
        t=re.sub(r"\bv(\d+)\b",nm,t)
        def kp(m):
            k=kt[int(m[1])-210]; vs=m[2].split(); s=C.tx(k)
            if vs:
                fr=[n for n in O.free(k) if n not in env]; assert len(fr)==len(vs),(fr,vs)
                for a,b in zip(fr,vs): s=re.sub(r"(?<![\w#])%s(?!\w)"%re.escape(a),b,s)
            return s
        t=re.sub(r"\(constr (21\d)((?: \w+)*)\)",kp,t); y=C.put(y,q,rd(t))
    b=[z for n,e in zip(y[1][0::2],y[1][1::2]) for z in ((h if n==h else n),(rd(r["defs"][w]) if n==h else e))]
    s=C.tx(["let",b,y[2]]); s=re.sub(r"\bNEW\b",h,s); open(out,"w").write(s+"\n"); print(w,r["defs"][w],"->",out)
if __name__=="__main__": assemble(*sys.argv[1:5])
