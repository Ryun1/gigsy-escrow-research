"""jobs.py PROG.tok B [LO HI]: every connected piece of the program of at most B bits that can't be grown inside B, as REGION:0:KEEPS. Leaves (variables, builtins, constants) are part of the piece or kept whole only if over 12 bits."""
import sys
sys.setrecursionlimit(9999); tk=open(sys.argv[1]).read().split(); B=int(sys.argv[2]); N=[]
C={"headList":15,"tailList":15,"dropList":15,"mkCons":15,"nullList":15,"ifThenElse":15,"chooseList":19}
p=0
def parse():
    global p
    i=len(N); N.append(None); t=tk[p]; p+=1; ch=[]
    if t=="v": p+=1; own=12
    elif t=="l": own=4; ch=[parse()]
    elif t=="a": own=4; ch=[parse(),parse()]
    elif t=="b": own=C.get(tk[p],11); p+=1
    elif t=="e": own=4
    elif t=="c": n=int(tk[p]); p+=1; own=5+n; ch=[parse() for _ in range(n+1)]
    elif t=="s": n=int(tk[p+1]); p+=2; own=13+n; ch=[parse() for _ in range(n)]
    elif t=="kd": p+=1; own=89
    else: own={"ki":18,"ku":10,"kt":11,"kf":11}[t]; p+=t=="ki"
    N[i]=(own,ch); return i
parse(); par={c:i for i,(o,ch) in enumerate(N) for c in ch}
size=lambda i:N[i][0]+sum(size(c) for c in N[i][1])
SZ=[size(i) for i in range(len(N))]
out=set()
def grow(r,own,keeps,frontier):
    # enumerate frontier decisions: each frontier node is opened or kept
    if not frontier:
        # maximal? no kept node can be opened, and the root can't move up
        if any(own+N[k][0]<=B for k in keeps): return
        if r in par:
            q=par[r]; extra=N[q][0]
            if own+extra<=B: return
        out.add((own,r,tuple(sorted(keeps)))); return
    x=frontier[0]; rest=frontier[1:]
    if own+N[x][0]<=B: grow(r,own+N[x][0],keeps,N[x][1]+rest)
    grow(r,own,keeps+[x],rest)
if __name__=="__main__":
    for r in range(len(N)):
        if N[r][0]<=B: grow(r,N[r][0],[],list(N[r][1]))
    J=sorted(out); mk=int(sys.argv[3]) if len(sys.argv)>3 else 99
    J=[j for j in J if len(j[2])<=mk]
    if len(sys.argv)>4: 
        for o,r,k in J: print(":".join(map(str,(r,0,*k))))
    else:
        from collections import Counter; print(len(J),Counter(len(k) for o,r,k in J),Counter(o for o,r,k in J))
