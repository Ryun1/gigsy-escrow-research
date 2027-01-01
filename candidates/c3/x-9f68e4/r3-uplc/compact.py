"""compact.py FILE.uplc: prints a textual UPLC program (data only) in our short notation, reads builtin forces as one #name."""
import re,sys
F={"headList":1,"tailList":1,"dropList":1,"mkCons":1,"ifThenElse":1,"fstPair":2,"sndPair":2,"nullList":1,"chooseUnit":1,"chooseList":2,"chooseData":1,"trace":1}
s=open(sys.argv[1]).read(); s=re.sub(r"--[^\n]*","",s)
ts=re.findall(r'"(?:\\.|[^"])*"|[()\[\]]|[^\s()\[\]]+',s); i=0
def rd():
    global i
    t=ts[i]; i+=1
    if t in "([":
        o=["APP"] if t=="[" else []
        while ts[i] not in ")]": o.append(rd())
        i+=1; return o
    return t
names={}
def nm(x):
    if x not in names: names[x]="v%d"%len(names)
    return names[x]
def out(t):
    if isinstance(t,str): return nm(t)
    h=t[0]
    if h=="APP": return "["+" ".join(map(out,t[1:]))+"]"
    if h=="lam":
        n=[]
        while isinstance(t,list) and t[0]=="lam": n.append(nm(t[1])); t=t[2]
        return "(\\ "+" ".join(n)+" "+out(t)+")"
    if h=="force":
        k=0; u=t
        while isinstance(u,list) and u[0]=="force": k+=1; u=u[1]
        if isinstance(u,list) and u[0]=="builtin" and F.get(u[1],0)==k: return "#"+u[1]
        return "(! "+out(t[1])+")"
    if h=="delay": return "(~ "+out(t[1])+")"
    if h=="builtin": return "#"+t[1]
    if h=="error": return "error"
    if h=="case": return "(case "+" ".join(map(out,t[1:]))+")"
    if h=="constr": return "(constr "+t[1]+" "+" ".join(map(out,t[2:]))+")"
    if h=="con": return str(t[2]) if t[1] in("integer","bool") else "<"+re.sub(r"[\[\]',]","",str(t[1:]))[:60]+">"
    return "?"+str(t)[:50]
p=rd(); print(out(p[2]))
