"""escrow_run.py attack|mutants|budget: the escrow attacker's harness (../../escrow), read as it is, with skelA.src as the target, its own scratch folder, and hand mutants made for skelA."""
import sys; from pathlib import Path
what = sys.argv.pop(1); ME_ = Path(__file__).resolve().parent; E = ME_.parents[1] / 'escrow'; sys.path.insert(0, str(E)); import attack
attack.TARGET = ME_ / 'skelA.src'; attack.TMP = ME_ / 'escrow'; sys.stdout.reconfigure(line_buffering=True); NIL = '[#unListData (data 80)]'
HAND = {"payment's constructor is the redeemer's tag": [('[#constrData kt', '[#constrData tag')], 'leftover fields not checked on an award': [('#chooseList', '(\\ rt wr b wr)')], 'award beside other redeemers': [('#chooseList', f'(\\ rt wr b (case rt b {NIL}))')],
 'refund with one leftover field': [('(case fields [open', '(case (case tag fields [#dropList 1 fields]) [open')], 'tag 2 also refunds': [('error unit)', 'error unit unit)')], 'tag 0 without fields also refunds': [('error unit)', 'unit unit)')], 'the poster can win': [('[#equalsData poster (case', '[#equalsData own (case')],
 "the first input's value is taken for ours": [('[#equalsData r own]', '[#equalsData r r]')], 'anyone can sign': [('[search [#equalsData poster]]', '[search (\\ q true)]')], 'refund at the deadline itself': [('#lessThanEqualsInteger', '#lessThanInteger')], 'refund before the deadline too': [('[#headList dl]]] tag)', '[#headList dl]]] tag tag)')]}
if what == 'attack': attack.main([attack.TARGET])
else:
    t = (E / f'{what}.py').read_text()
    if what == 'mutants': i, j = t.index('HAND = {'), t.index('for name, ch in HAND.items()'); t = t[:i] + t[j:]
    exec(compile(t, what, 'exec'), {'__name__': '__main__', '__file__': str(E / f'{what}.py'), 'HAND': HAND})
