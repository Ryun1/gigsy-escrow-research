"""owner2: variants of 0d26ba's 3,350 that keep the work for each extra signer low. Prints price, bits, mem, cpu."""
import sys; from pathlib import Path
R=Path(__file__).resolve().parents[4]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]
import engine, json; from engine import uncbor
S=[[uncbor(bytes.fromhex(c)) for c in r["runs"]] for r in json.loads((R/"lab/c3/work/owner.json").read_text())["rows"] if r["scored"]]
INFO="(case rest (\\ t #headList))"; INFO2="(case rest (\\ t i (case i (\\ i _ i))))"
SIG=lambda h: f"[#unListData {h}]"
sig={"hd":"[#unListData [#headList (case [#unConstrData tx] (\\ t [#dropList 8]))]]","cs":"[#unListData (case (case [#unConstrData tx] (\\ t [#dropList 8])) (\\ a _ a))]","nest":"[#unListData [#headList (case [#unConstrData tx] (\\ t f [#dropList 8 f]))]]"}
key={"hd":"(case [#unConstrData d] (\\ t #headList))","cs":"(case (case [#unConstrData d] (\\ t f f)) (\\ a _ a))","tag":"[#headList (case [#unConstrData d] #dropList)]"}
loop={"g":lambda L,T:f"[(\\ g (case {L} [g g])) (\\ s x r (case {T} (case r [s s]) unit))]","in":lambda L,T:f"(case {L} [(\\ g [g g]) (\\ s x r (case {T} (case r [s s]) unit))])",
 "ct":lambda L,T:f"(case {L} (case (constr 0 (\\ s x r (case {T} (case r [s s]) unit))) (\\ g [g g])))"}
opt={"drop":"(case (case [#unConstrData %s] #dropList) (\\ d n %s))","let":"[(\\ d %s) [#headList (case [#unConstrData %s] #dropList)]]","key":"(case (case [#unConstrData [#headList (case [#unConstrData %s] #dropList)]] #dropList) (\\ d n %s))"}
top={"drop":"(\\ c (case (case [#unConstrData c] #dropList) (\\ tx rest %s)))","nm":"(\\ c (case [#unConstrData c] (\\ t f (case f (\\ tx rest %s)))))","flip":"(\\ c (case [#unConstrData c] (\\ t f (case f (\\ tx rest %s)))))"}
out=[]
for a,sg in sig.items():
 for b,k in key.items():
  for l,lp in loop.items():
   for o,op in opt.items():
    for t,tp in list(top.items())[:2]:
     for i,inf in (("a",INFO),("b",INFO2)):
      T=f"[#equalsData x {'d' if o=='key' else k}]"; B=lp(sg,T)
      body=op%((B,inf) if o=="let" else (inf,B)); src=tp%body; f=Path(__file__).parent/"t.src"; f.write_text(src)
      p=engine.Program(str(f)); s=engine.score(p,S)
      if s: out.append((44*s["bytes"]+.0577*s["mem"]+.0000721*s["cpu"],s["bits"],s["spare"],(a,b,l,o,t,i),src))
out.sort(); seen=set()
for x in out[:14]: print(round(x[0],2),*x[1:4])
(Path(__file__).parent/"best.src").write_text(out[0][4])
