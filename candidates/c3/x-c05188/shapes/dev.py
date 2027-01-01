"""dev.py: bits and steps of each way to walk, on a chain of n tag-0/1 records. Run: .venv/bin/python dev.py"""
import sys; sys.path.insert(0,'/Users/xxxx/auto-research/gigsy-escrow-research/lab')
import uplc as U
b=lambda s,free='': U.bits(U.parse(f"(\\ {free} {s})") if free else U.parse(s),0)-4*len(free.split())
D=dict(
 o="(\\ k x (case (case [#unConstrData x] #dropList) k))",
 o_absorb="(\\ k x _ (case (case [#unConstrData x] #dropList) k))",
 u_fields="(\\ x (case [#unConstrData x] #dropList))",
 f_first="(\\ x [#headList (case [#unConstrData x] #dropList)])",
 h_listhead="(\\ l (case [#unConstrData [#headList l]] #dropList))",
 g_second="(\\ p [#unConstrData (case p (\\ _ #headList))])",
 o_cell="(\\ k l (case l (\\ x (case (case [#unConstrData x] #dropList) k))))",
 o_descend="(\\ w k x (case (case [#unConstrData x] #dropList) (\\ a r [#chooseList r [w w k] k a r])))",
 path_loop="(\\ w p x (case p (\\ n q [w w q [#headList [#dropList n (case [#unConstrData x] #dropList)]]]) x))",
 spread="(\\ w k l (case l (\\ a r [w w [k a] r]) k))",
 open_spread="(\\ w k l (case l (\\ a r [w w [k a] r]) k))",
 number_field="(\\ n x [#headList [#dropList n (case [#unConstrData x] #dropList)]])",
 twice="(\\ f x [f [f x]])",
)
for n,s in D.items(): print(f"{n:14} {b(s):4} alone {b(s)+8:4} bound")

# n tag-0 records of one field inside each other, a number at the bottom; the program takes the outermost and gives unit
def dat(n): return ("I",5) if n==0 else ("C",(0,[dat(n-1)]))
def rep(f,n,z):
    for _ in range(n): z=f(z)
    return z
W={
 "inline, first only":       lambda n:f"(\\ c [(\\ z unit) {rep(lambda z:f'[#headList (case [#unConstrData {z}] #dropList)]',n,'c')}])",
 "inline, first only, any tag": lambda n:f"(\\ c [(\\ z unit) {rep(lambda z:f'(case [#unConstrData {z}] (\\ _ #headList))',n,'c')}])",
 "o (continuation)":         lambda n:f"[(\\ o {rep(lambda z:f'[o {z}]',n,'(\\ z '+'_ '*n+'unit)')}) {D['o']}]",
 "f (direct, first only)":   lambda n:f"[(\\ f (\\ c [(\\ z unit) {rep(lambda z:f'[f {z}]',n,'c')}])) {D['f_first']}]",
 "u (direct, all fields)":   lambda n:f"[(\\ u (\\ c [(\\ z unit) {rep(lambda z:f'[#headList [u {z}]]',n,'c')}])) {D['u_fields']}]",
 "h (head of a list, direct)": lambda n:f"[(\\ h (\\ c (case {rep(lambda z:f'[h {z}]',n-1,'(case [#unConstrData c] #dropList)')} (\\ z _ unit)))) {D['h_listhead']}]",

 "path in a loop":           lambda n:f"[(\\ w (\\ c [(\\ z unit) [w w PATH c]])) {D['path_loop']}]",
}
if __name__=="__main__":
    print("\nway, then for n = 1..5 levels: bits/run in lovelace; path's list of numbers added by hand: 21 + 9n bits, 1 step")
    for k,f in W.items():
        if not f: continue
        r=[]
        for n in range(1,6):
            s=f(n)
            if "PATH" in s:
                r.append(f"{b(s.replace('PATH','unit'))-10+21+9*n}"); continue
            t=U.parse(s); v,m,c,st=U.evaluate(t,dat(n))
            r.append(f"{U.bits(t,0)}/{m*.0577+c*.0000721:.0f}")
        print(f"{k:32}"," ".join(f"{x:>9}" for x in r))
