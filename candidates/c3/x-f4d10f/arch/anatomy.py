"""What each best program's bits and run are spent on. Bits: from the tree. Run: steps against builtins."""
import sys,json,glob,re; sys.path[:0]=["lab/c3","lab/r2","lab"]; sys.setrecursionlimit(100000)
import engine; from pathlib import Path; from engine import uncbor
BEST={"secret":2234,"owner":3307,"time-lock":4996,"two-of-three":5087,"shop":5935,"swap":6230,"counter":7859,"escrow":10289}
def toks(s): return re.findall(r"\(\\|[()\[\]]|[^\s()\[\]]+",s)
FORCE={"headList":1,"tailList":1,"dropList":1,"mkCons":1,"ifThenElse":1,"chooseList":2,"sndPair":2,"fstPair":2}
tot={}
print(f"{'':13}{'bits':>5} | {'names':>6}{'lambda':>7}{'apply':>6}{'case':>5}{'builtin':>8}{'const':>6} | uses of names, distinct binders used once | run: steps, builtins | share of price in bytes")
for l,p in BEST.items():
    f=f"candidates/c3/x-f4d10f/arch/all/{l}-{p}-Ryun1.src"; s=Path(f).read_text().strip(); T=toks(s); B=dict(var=0,lam=0,app=0,case=0,bi=0,const=0); uses={}; i=0; stack=[]
    while i<len(T):
        t=T[i]
        if t=="(\\":
            i+=1; n=0
            while re.fullmatch(r"v\d+",T[i]) and T[i+1]!=")" : B["lam"]+=4; i+=1; n+=1
            stack.append(("lam",0)); continue
        if t=="[": stack.append(["app",0]); i+=1; continue
        if t=="(": stack.append(["case" if T[i+1]=="case" else T[i+1],0]); i+=2; continue
        if t in ")]":
            k=stack.pop()
            if k[0]=="app": B["app"]+=4*(k[1]-1)
            if k[0]=="case": B["case"]+=4+k[1]
            if stack and isinstance(stack[-1],list): stack[-1][1]+=1
            i+=1; continue
        if stack and isinstance(stack[-1],list): stack[-1][1]+=1
        if re.fullmatch(r"v\d+",t): B["var"]+=12; uses[t]=uses.get(t,0)+1
        elif t.startswith("#"): B["bi"]+=11+4*FORCE.get(t[1:],0)
        elif t=="error": B["const"]+=4
        else: B["const"]+={"unit":10,"true":11,"false":11,"nil":21,"$":21}.get(t,18)
        i+=1
    S=[[uncbor(bytes.fromhex(c)) for c in r["runs"]] for r in json.load(open(f"lab/c3/work/{l}.json"))["rows"] if r["scored"]]; pr=engine.Program(Path(f)); r=engine.score(pr,S)
    run=p-44*((r['bits']+8)//8+2); st=r["steps"]*(100*.0577+16000*.0000721); once=sum(1 for v in uses.values() if v==1)
    print(f"{l:13}{r['bits']:5} | {B['var']/r['bits']:6.0%}{B['lam']/r['bits']:7.0%}{B['app']/r['bits']:6.0%}{B['case']/r['bits']:5.0%}{B['bi']/r['bits']:8.0%}{B['const']/r['bits']:6.0%} | {sum(uses.values()):3} uses, {len(uses)} names, {once} used once | {st:5.0f} {run-st:5.0f} | {1-run/p:4.0%}")
