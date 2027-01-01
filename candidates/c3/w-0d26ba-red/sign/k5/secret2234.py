"""secret best-2234: every context of ../attack.py's secret() plus more redeemer sizes, all on scalus, and mutants made for this program."""
import sys, json, subprocess, tempfile
from pathlib import Path
sys.argv = ['attack.py', 'none']; K = Path(__file__).resolve().parent; sys.path.insert(0, str(K.parent)); import attack as A, engine
from attack import B, I, L, C, M, ctx, spend, sha, cbor
sys.stdout.reconfigure(line_buffering=True)
SRC = (A.C3 / 'secret/best-2234.src').read_text(); ref = engine.Program(A.C3 / 'secret/ours.hex'); p = A.prog(SRC)
def more():
    for n in (0, 1, 2, 31, 32, 33, 63, 64, 65, 66, 128, 129, 2000, 4096, 5000, 9000, 15_000):
        for fill in (0, 7, 255):
            w = bytes([fill]) * n
            for h in (sha(w), sha(sha(w)), sha(w)[::-1]):
                for r in (B(w), B(h), L([B(w)]), C(0, B(w)), I(int.from_bytes(w[:64], 'big')), M([(B(w), B(h))])): yield 1, ctx(spend(B(h)), r, [], dat=B(h)); yield 1, ctx(spend(None), r, [])
        w = bytes(n)
        for ok, i in A.others(B(sha(w)), [A.KEYS[0]]): yield ok, ctx(i, B(w), [A.KEYS[0]], dat=B(sha(w)))
seen = {}
for g in (A.secret(), more()):
    for ok, c in g: b = cbor(c); seen[b] = seen.get(b, 0) or int(ok)
R = [(b, ok, engine.uncbor(b)) for b, ok in seen.items()]; t = [A.ans(ref, c) is not None for _, _, c in R]; o = [A.ans(p, c) is not None for _, _, c in R]
f = Path(tempfile.mkdtemp()) / 'x'; f.write_text(json.dumps([ref.hex, A.tohex.tohex(SRC)]) + '\n' + '\n'.join(b.hex() for b, _, _ in R) + '\n')
S = [json.loads(l) for l in subprocess.run(['node', str(A.H / 'sc.mjs'), str(f)], capture_output=True, text=True, check=True).stdout.split('\n') if l]; assert len(S) == len(R)
d = [i for i, s in enumerate(S) if s[0][0] != s[1][0]]; both = [s for s in S if s[0][0] and s[1][0]]
print(f'{len(R)} contexts, all on scalus, {sum(r[1] for r in R)} possible, {sum(s[0][0] for s in S)} opened by theirs. HOLES {sum(R[i][1] for i in d)}, notes {sum(1 - R[i][1] for i in d)}. engine against scalus: {sum((s[0][0], s[1][0]) != (a, b) for s, a, b in zip(S, t, o))} different. opened and ours dearer: {sum(s[1][1] > s[0][1] or s[1][2] > s[0][2] for s in both)}')
k = {}
for (b, ok, c), s in zip(R, S):
    if ok: q = k.setdefault(c.v[1][2].v[0] if c.v[1][2].v[0] != 1 or c.v[1][2].v[1][1].v[0] == 0 else 'spend without a datum', [0, 0, 0]); q[0] += 1; q[1] += s[0][0]; q[2] += s[1][0]
print('   possible ones by purpose (0 mint 1 spend 2 withdraw 3 certificate 4 vote 5 proposal): [contexts, theirs opens, ours opens]', k)
EQ = SRC[SRC.index('[#equalsByteString'):SRC.index('))]])) error unit') + 4]; assert SRC.count(EQ) == 1 and EQ.count('[') == EQ.count(']'), EQ
OP = '[#headList (case [#unConstrData [#headList v2]] #dropList)]'; DT = f'[#unBData (case [#unConstrData {OP}] (\\ v3 #headList))]'; assert EQ == f'[#equalsByteString [#sha2_256 [#unBData v1]] {DT}]', EQ
MUT = [('no hash comparison (word against hash)', '[#sha2_256 [#unBData v1]]', '[#unBData v1]'), ('compares the wrong side (hashes the datum)', EQ, f'[#equalsByteString [#unBData v1] [#sha2_256 {DT}]]'),
       ('not a spend opens', EQ, '(case (case [#unConstrData [#headList v2]] #dropList) (\\ q u [#equalsByteString [#sha2_256 [#unBData v1]] [#unBData (case [#unConstrData q] (\\ v3 #headList))]]) true)'),
       ('takes the last field, whatever the purpose', '#dropList', '(\\ q u (case u (\\ a b (case b (\\ x y b) u))))'), ('first field, whatever the purpose', '#dropList', '(\\ q u u)'),
       ('takes a missing datum', EQ, f'(case [#unConstrData {OP}] (\\ q u (case u (\\ a b [#equalsByteString [#sha2_256 [#unBData v1]] [#unBData a]]) true)))'),
       ('accepts a redeemer that isn\'t bytes', EQ, f'(! [#chooseData v1 (~ true) (~ true) (~ true) (~ true) (~ {EQ})])'), ('looks inside a wrapped redeemer', EQ, f'(! [#chooseData v1 (~ [#equalsByteString [#sha2_256 [#unBData (case [#unConstrData v1] (\\ q #headList))]] {DT}]) (~ false) (~ false) (~ false) (~ {EQ})])'),
       ('answers swapped', 'error unit', 'unit error'), ('smaller counts as equal', '#equalsByteString', '#lessThanEqualsByteString')]
for nm, a, b in MUT:
    s = SRC.replace(a, b, 1); assert s != SRC; m = A.prog(s); w = [i for i, r in enumerate(R) if (A.ans(m, r[2]) is not None) != t[i]]; q = [i for i in w if R[i][1]]
    print(f"   mutant {'caught' if q else 'MISSED'}: {nm}: {len(q)} possible, {len(w) - len(q)} notes, opens wrongly on {sum(not t[i] for i in q)}")
