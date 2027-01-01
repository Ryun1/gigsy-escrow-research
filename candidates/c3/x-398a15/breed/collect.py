"""collect.py OUT.tsv : every distinct program in the .src, .tok and log files, one a line: mtime (earliest), hint (contract by path), path, tok"""
import sys, re, os
from pathlib import Path
R = Path(__file__).resolve().parents[4]; sys.path[:0] = [str(R / "lab/c3"), str(R / "lab/r2"), str(R / "lab")]
import uplc, cases
sys.setrecursionlimit(100000)
OK = set("headList tailList unConstrData unListData unIData unBData equalsData dropList lookupCoin unValueData lessThanEqualsInteger lessThanInteger equalsInteger listData iData bData constrData mkCons fstPair sndPair nullList equalsByteString chooseUnit ifThenElse chooseList unMapData addInteger subtractInteger lessThanEqualsByteString lessThanByteString mkNilData sha2_256 valueContains multiplyInteger divideInteger".split())
N = "two-of-three time-lock secret owner shop swap counter escrow".split()
ME = str(R / "candidates/c3/x-398a15")
D = {}; st = dict(files=0, bad=0, progs=0)
V = re.compile(r"(?:[abcelsv]|ki|ky|kd|ku|kt|kf|kn|-?\d+|x[0-9a-f]*|[0-9a-f]+)$")
def good(tok):
    w = tok.split(); return all(V.match(x) or x in OK for x in w) and len(w) < 1500 and all(w[i + 1] in OK for i in range(len(w) - 1) if w[i] == "b") and "unConstrData" in tok
def add(tok, m, p):
    st["progs"] += 1
    if not good(tok): st["bad"] += 1; return
    h = next((n for n in N if n in str(p)), "-"); o = D.get(tok)
    if o is None or m < o[0]: D[tok] = (m, h if h != "-" or o is None else o[1], str(p.relative_to(R)))
def src(s, m, p):
    try: add(cases.tok(uplc.parse(s)), m, p)
    except (Exception, SystemExit): st["bad"] += 1
def grab(line):
    i = 0
    while i < len(line):
        if line[i] in "[(" and re.match(r"\[\(|\(\\|\(case|\[#|\[\[", line[i:i + 5]):
            d = 0
            for j in range(i, len(line)):
                if line[j] in "[(": d += 1
                elif line[j] in "])":
                    d -= 1
                    if d == 0: break
            else: return
            s = line[i:j + 1]
            if s.count("#") >= 4 and "#unConstrData" in s and len(s) < 6000: yield s
            i = j + 1
        else: i += 1
seen = set()
for root in [R / "candidates", R / "lab/c3/work", *[d for d in (R / "candidates/c3/x-398a15").iterdir() if d.is_dir() and d.name not in ("breed", ".slots")]]:
    for dp, dn, fn in os.walk(root):
        if dp.startswith(ME) and root == R / "candidates": dn[:] = []; continue
        dn[:] = [d for d in dn if d not in ("target", "node_modules", "__pycache__", ".git")]
        for f in fn:
            p = Path(dp) / f; e = p.suffix
            if e not in (".src", ".tok", ".log", ".txt", ".out", ".json", ".jsonl", ".md", ".tsv"): continue
            try:
                s = p.stat()
                if s.st_size > 12_000_000: continue
                t = p.read_text(errors="replace")
            except OSError: continue
            m = int(s.st_mtime); st["files"] += 1
            if e == ".src": src(t, m, p)
            elif e == ".tok":
                for l in t.splitlines():
                    w = l.split()
                    if len(w) > 20 and w[0] in "acvlb": add(" ".join(w), m, p)
            elif "#unConstrData" in t:
                for l in t.splitlines():
                    if "#unConstrData" not in l: continue
                    for s_ in grab(l.replace("\\\\", "\\")):
                        if s_ in seen: continue
                        seen.add(s_); src(s_, m, p)
with open(sys.argv[1], "w") as f:
    for tok, (m, h, p) in D.items(): f.write(f"{m}\t{h}\t{p}\t{tok}\n")
from collections import Counter
print(st, len(D), Counter(v[1] for v in D.values()))
