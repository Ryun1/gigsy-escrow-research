# every argument order of each protocol, to the budget at which it would tie the base (170 bits without the hit result)
import subprocess,itertools,sys
P=[("tr",0,0),("str",16,0),("tl",15,0),("stl",31,0),("thu",17,0),("sthu",33,0),("wr",24,0)]
for a,ex,d in P:
    b=170-3*ex-d
    if a=="tr": b=int(sys.argv[1])
    for perm in sorted(set(itertools.permutations(a))):
        p="".join(perm)
        if 'h' in a and p.index('h')>p.index('u'): continue
        r=subprocess.run(["nice","-n","15","./syn3",p,str(b),"280"],capture_output=True,text=True)
        print(r.stderr.strip(),flush=True)
        for l in sorted(set(r.stdout.split("\n")))[:4]:
            if l: print("   ",l)
