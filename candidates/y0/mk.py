from pathlib import Path
R=Path("/Users/xxxx/auto-research/gigsy-escrow-research"); s=(R/"guides/round2-blind-prompt.txt").read_text()
def rep(a,b):
    global t; assert a in t,a; t=t.replace(a,b)
H={"y9":("Q61","AT MOST ONE NAMED HELPER in the whole program: one thing may be bound to a name and used more than once as a function; everything else is written where it is used, or arrives as an argument that the structure passes along anyway. That one helper may do several jobs (a loop, an opener, both), take functions as arguments, return functions, or pass itself on."),
   "y10":("Q62","NO NAMED HELPERS THAT TAKE A FUNCTION AS ARGUMENT, and every variable is used once wherever you can manage it. So: first-order helpers only (data in, data or boolean out), few names, values flowing straight from where they are produced to where they are used, by ordering the work so that each value is needed exactly when it appears. A value that seems to be needed twice is a prompt to compare once or to restructure.")}
for n,(q,c) in H.items():
    t=s
    rep("NAME",n); rep("ENTRY",q); rep("Stop by 22:45 UTC","Stop by 00:20 UTC"); rep("--full if","--full if") if "--full if" in t else None
    rep("`lab/r2/judge2.sh FILE.src`","`candidates/y0/run.sh judge FILE.src`"); rep("`.venv/bin/python lab/r2/check.py round2 FILE.src`","`candidates/y0/run.sh check FILE.src` (and `run.sh price FILE.src`, instant, use it most; `run.sh full FILE.src` for the complete tests)")
    rep("anything in candidates/ except your own directory","anything in candidates/ except your own directory and candidates/y0/run.sh"); rep(" Add --full for the complete tests once you have a serious result.","")
    t+=f"\nYOUR SPECIAL CONSTRAINT, on purpose, to push you somewhere others didn't go: {c} Build at least three different programs that obey it, and golf the best. When you have finished those, and only then, you may build one version that relaxes the constraint where it hurts most, and say what that gained.\nThe machine is overloaded, so checks wait in a queue: think with bit counts first.\n"
    (R/f"candidates/{n}/TASK.txt").write_text(t)
