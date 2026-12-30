import re,subprocess,glob,sys
sys.argv=["x"]; import tok as TK, core, cost
bn=set(re.findall(r'"(\w+)"',re.search(r'BN: .*?= \[(.*?)\];',open('src/term.rs').read(),re.S).group(1)))
F="lead-b/zero-best n1-exotic/UNSAFE-contains-exact n1-exotic/UNSAFE-contains n1-object/UNSAFE-address n1-fusion/UNSAFE-a2-hole n1-object/v12-exact-lov-first r2-ledger/exact-red gigsy-217 lead-b/UNSAFE-c3x-datum lead-b/UNSAFE-redeemer-count r2-onelock/UNSAFE-exact-lov-nolock r2-mine/UNSAFE-wrapcred q11-packed/UNSAFE-H3-cmpK n1-datafold/UNSAFE-exact-g".split()
F=["ram.src"]+[f"../{f}.src" for f in F]+sorted(glob.glob("../orch/*.src")+glob.glob("../n2-*/*.src")+glob.glob("../*/UNSAFE*.src")+glob.glob("../r2-super/found/13159*")+glob.glob("../r2-value/*.src")+glob.glob("../n1-*/*.src")+glob.glob("../r2-onelock/*.src"))
seen=set(); a=[]; b=[]
for f in F:
    try:
        u=cost.load(f); TK.core_names.clear(); TK.names(u); l=" ".join(TK.tok(core.named(u)))
    except Exception as e: continue
    if l in seen or not all(x in bn for x in re.findall(r'\bb (\w+)',l)) or re.search(r' ky x[0-9a-f]',l) or " kd" in l: continue
    seen.add(l); a.append(f); b.append(l)
open("names.lst","w").write("\n".join(a)+"\n"); open("seeds.tok","w").write("\n".join(b)+"\n"); print(len(a))
