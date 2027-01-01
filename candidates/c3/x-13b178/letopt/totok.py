"""lib/NAME.tsv -> lib/NAME.tok, the cheapest program of each core"""
import sys; from pathlib import Path
R = Path("/Users/xxxx/auto-research/gigsy-escrow-research"); sys.path[:0] = [str(R / "lab"), str(R / "lab/c3")]
import uplc; uplc.ARITY["sha2_256"] = 1; sys.setrecursionlimit(9999); from cases import tok
for f in sys.argv[1:]:
    r = [l.rstrip("\n").split("\t") for l in open(f)]; Path(f).with_suffix(".tok").write_text("".join(tok(uplc.parse(x[3])) + "\n" for x in r if x[2] == "new")); print(f, sum(x[2] == "new" for x in r))
