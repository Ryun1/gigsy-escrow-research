import sys
t=open(sys.argv[1]).read().split(); p=0
def go():
    global p
    k=t[p]; p+=1
    def nx():
        global p; p+=1; return t[p-1]
    if k=="v": return nx()
    if k=="l": n=nx(); return f"(\\ {n} {go()})"
    if k=="a": f=go(); return f"[{f} {go()}]"
    if k=="c": n=int(nx()); s=go(); return "(case "+" ".join([s]+[go() for _ in range(n)])+")"
    if k=="s": i=nx(); n=int(nx()); return "(constr "+" ".join([i]+[go() for _ in range(n)])+")"
    if k=="b": return "#"+nx()
    if k=="e": return "error"
    if k=="f": return f"(! {go()})"
    if k=="z": return f"(~ {go()})"
    if k=="ki": return nx()
    if k=="ky": nx(); return "$"
    return {"ku":"unit","kt":"true","kf":"false"}[k]
print(go())
