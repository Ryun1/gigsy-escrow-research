"""Q77 programs: deletions from 11,038 (what a region is worth at most) and the redeemer read at fixed offsets."""
from pathlib import Path
R=Path(__file__).resolve().parents[2]; B=(R/"candidates/x0/base-11038.src").read_text().strip(); O=R/"candidates/w3"
KEYCASE=B[B.index("(case [#equalsData (case [#unConstrData (case"):B.index(" #chooseList)")+len(" #chooseList)")]
OUTS="(case txr (\\ _ #headList))"
def pay(t): return f"[#equalsData [#constrData {t} [#mkCons w [#mkCons [open (\\ _ #headList) [search [open (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]] [#unListData (data 82d87980d87a80)]]]]]"
assert pay("kt") in KEYCASE and OUTS in KEYCASE
SEARCH=lambda t: f"[search {pay(t)} {OUTS}]"
def put(name,new,b=B): s=b.replace(KEYCASE,new); assert s!=b; (O/f"{name}.src").write_text(s+"\n")
# deletions: the most any replacement can save before it pays for itself
put("UNSAFE-del-credtag", KEYCASE.replace(pay("kt"),pay("tag")))                                                  # checks lost, code hardly smaller: the opener gives the key
put("UNSAFE-del-notposter", f"(case [#unConstrData (case [#unConstrData w] (\\ _ #headList))] (\\ kt _ [(\\ _ #chooseList) {SEARCH('kt')}]))")   # key != poster
put("UNSAFE-del-winner", f"[(\\ _ #chooseList) {SEARCH('tag')}]")                                                   # credential tag and key != poster
# fixed offsets: Constr 0 [Constr 0 [Constr 0 [key], stake]] = d8799f d8799f d8799f 581c key.. ; byte 7 is 121 for a key, 122 for a script; the key starts at 11
S="[#serialiseData red]"
nk=lambda s: f"[#equalsByteString [#unBData poster] [#sliceByteString 11 28 {s}]]"
put("UNSAFE-r1-slice-nocredtag", f"(case {nk(S)} [(\\ _ #chooseList) {SEARCH('tag')}])")
put("r2-slice-index", f"[(\\ s (case {nk('s')} [(\\ _ #chooseList) {SEARCH('[#subtractInteger [#indexByteString s 7] 121]')}])) {S}]")
C="d8799fd8799fd87a"
