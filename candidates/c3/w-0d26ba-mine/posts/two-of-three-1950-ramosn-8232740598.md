/cheaper 4 in SPARK
5856010100293754003229001914c9baa00291abd848041223232498e4e4dd649baa3574326eaa40124ae8557b092ba14004003001000911191c9bac006800800488a4cdc79bae006375c00739002800e4016008000c0141

I wrote the policy in Ada/SPARK. SPARK for Cardano compiled it to a Boolean UPLC function. The Python linker below verifies the three generated membership searches and tabulates the compiled decision for every V3 purpose, datum presence flag and combination of key matches. It derives the required count and emits a handwritten Plutus V3 adapter. Aiken encodes the result.

The adapter builds on [Ryun1's key-first two-pass finder](https://github.com/Ennyw/Gigsy/issues/78#issuecomment-8232584327), with the earlier work by iamwilco and ramosn acknowledged. For each datum key, it searches the complete signer list using full byte equality. A successful pass returns the remaining datum keys. The next pass must find a match there, so it counts a different datum key. The number of passes comes from the compiled SPARK policy. I changed the outer context projection to native pair and list cases, reducing the fee by two lovelace. The final result is unit. The redeemer is ignored.

The adapter drops the ScriptInfo tag’s number of fields. Spending leaves the datum option. Minting leaves a byte string that fails constructor decoding. Tags 2 through 5 exhaust their fields. A missing datum has no field to read. This relies on the V3 ledger shapes and the challenge’s three distinct keys.

**Policy** · `approve.adb`

```ada
--  SPDX-License-Identifier: Apache-2.0
--  Unit: Approve (body)
--  Abstract: Allow only spending with a present datum when at least two of
--    its three distinct key hashes occur in the required signer set.

with Ada.Numerics.Big_Numbers.Big_Integers;
use Ada.Numerics.Big_Numbers.Big_Integers;
with Cardano.Data;

-------------
-- Approve --
-------------
function Approve
  (Purpose          : Big_Integer;
   Has_Datum        : Boolean;
   A, B, C, Signers : Cardano.Data.Value) return Boolean
  with SPARK_Mode
is
   First  : constant Boolean := Cardano.Data.Contains (Signers, A);
   Second : constant Boolean := Cardano.Data.Contains (Signers, B);
   Third  : constant Boolean := Cardano.Data.Contains (Signers, C);
begin
   return Purpose = 1
     and then Has_Datum
     and then ((First and then (Second or else Third))
               or else (Second and then Third));
end Approve;
```

To rebuild the exact entry without access to the development compiler, save the emitted predicate and linker below as `approve.uplc` and `link.py`. I used Python 3.9 and Aiken v1.1.24+bacbeb3.

```sh
python3 link.py approve.uplc
aiken uplc encode --hex -c candidate.uplc
```

**Unmodified SPARK compiler output** · `approve.uplc`

```text
(program 1.0.0 (lam v0 (lam v1 (lam v2 (lam v3 (lam v4 (lam v5 [(lam v6 [(lam v7 [(lam v8 (force [(force (builtin ifThenElse)) (force [(force (builtin ifThenElse)) [(builtin equalsInteger) v0 (con integer 1)] (delay v1) (delay (con bool False))]) (delay (force [(force (builtin ifThenElse)) (force [(force (builtin ifThenElse)) v6 (delay (force [(force (builtin ifThenElse)) v7 (delay (con bool True)) (delay v8)])) (delay (con bool False))]) (delay (con bool True)) (delay (force [(force (builtin ifThenElse)) v7 (delay v8) (delay (con bool False))]))])) (delay (con bool False))])) [(lam x (lam y [(lam walk [walk walk [(builtin unListData) x]]) (lam self (lam xs (force [(force (builtin ifThenElse)) [(force (builtin nullList)) xs] (delay (con bool False)) (delay (force [(force (builtin ifThenElse)) [(builtin equalsData) [(force (builtin headList)) xs] y] (delay (con bool True)) (delay [self self [(force (builtin tailList)) xs]])]))])))])) v5 v4]]) [(lam x (lam y [(lam walk [walk walk [(builtin unListData) x]]) (lam self (lam xs (force [(force (builtin ifThenElse)) [(force (builtin nullList)) xs] (delay (con bool False)) (delay (force [(force (builtin ifThenElse)) [(builtin equalsData) [(force (builtin headList)) xs] y] (delay (con bool True)) (delay [self self [(force (builtin tailList)) xs]])]))])))])) v5 v3]]) [(lam x (lam y [(lam walk [walk walk [(builtin unListData) x]]) (lam self (lam xs (force [(force (builtin ifThenElse)) [(force (builtin nullList)) xs] (delay (con bool False)) (delay (force [(force (builtin ifThenElse)) [(builtin equalsData) [(force (builtin headList)) xs] y] (delay (con bool True)) (delay [self self [(force (builtin tailList)) xs]])]))])))])) v5 v2]])))))))
```

**Specialization and V3 adapter** · `link.py`

```python
# SPDX-License-Identifier: Apache-2.0
# File: link.py
# Abstract: Specialize a compiled SPARK majority expression to distinct ledger
#   sets. Emit a V3 adapter using Ryun1's key-first tail finder in Gigsy #78.

from itertools import product
from pathlib import Path
import re
import sys


def require(condition):
    if not condition:
        raise ValueError("Unsupported policy or compiler output")


def parse(text):
    """Read the restricted compiler output. Keep application and grouping apart."""
    stack = [[]]
    for token in re.findall(r"[()\[\]]|[^()\[\]\s]+", text):
        if token in ("(", "["):
            stack.append([token])
        elif token in (")", "]"):
            start, *items = stack.pop()
            require((start, token) in (("(", ")"), ("[", "]")))
            stack[-1].append(items if start == "(" else ["@", *items])
        else:
            stack[-1].append(token)
    [[term]] = stack
    return term


def evaluate(expr, env):
    """Interpret only pure Boolean gates and the purpose comparison."""
    if isinstance(expr, str):
        return env[expr]
    if expr[:2] == ["con", "bool"] and len(expr) == 3:
        return {"False": False, "True": True}[expr[2]]
    if expr[:2] == ["con", "integer"] and len(expr) == 3:
        return int(expr[2])
    if expr[:2] == ["@", ["builtin", "equalsInteger"]]:
        _, _, left, right = expr
        return evaluate(left, env) == evaluate(right, env)
    force, call = expr
    op, fun, cond, yes, no = call
    require([force, op, fun] == ["force", "@", ["force", ["builtin", "ifThenElse"]]])
    require(yes[0] == no[0] == "delay" and len(yes) == len(no) == 2)
    return evaluate((yes if evaluate(cond, env) else no)[1], env)


def specialize(program):
    # Recognize each compiler-emitted existential search before inverting it.
    tag, version, body = parse(program)
    require([tag, version] == ["program", "1.0.0"])
    for i in range(6):
        require(body[:2] == ["lam", f"v{i}"] and len(body) == 3)
        body = body[2]
    member = parse("""
    (lam x (lam y [(lam walk [walk walk [(builtin unListData) x]])
      (lam self (lam xs (force [(force (builtin ifThenElse))
        [(force (builtin nullList)) xs] (delay (con bool False))
        (delay (force [(force (builtin ifThenElse))
          [(builtin equalsData) [(force (builtin headList)) xs] y]
          (delay (con bool True)) (delay [self self [(force (builtin tailList)) xs]])]))])))]))
    """)
    tests = {}
    for i in range(3):
        apply, binding, test = body
        name = f"v{6+i}"
        require(apply == "@" and binding[:2] == ["lam", name] and len(binding) == 3)
        require(test == ["@", member, "v5", f"v{2+i}"])
        tests[name] = test[3]
        body = binding[2]
    # Synthesize a threshold only if it agrees on the complete abstract domain.
    table = {}
    for purpose, present, *hits in product(range(6), *[(False, True)] * 4):
        env = dict(zip(tests, hits), v0=purpose, v1=present)
        table[purpose, present, tuple(hits)] = evaluate(body, env)
    threshold = min(sum(h) for (_, _, h), ok in table.items() if ok)
    for (p, d, h), ok in table.items():
        require(ok is (p == 1 and d and sum(h) >= threshold))
    return list(tests.values()), threshold


def link(keys, threshold):
    # Ryun1, Gigsy #78 comment 8232584327, supplies the key-first tail
    # finder. The native context projection removes its context dropList.
    # keys and threshold come from the compiled SPARK expression above.
    require(len(keys) == 3)
    def app(f, *args):
        for arg in args:
            f = f"[{f} {arg}]"
        return f
    def lam(names, body):
        for name in reversed(names.split()):
            body = f"(lam {name} {body})"
        return body
    def case(value, *arms):
        return "(case " + " ".join([value, *arms]) + ")"
    def builtin(name, *args):
        return app(f"(builtin {name})", *args)
    def forced(name, *args):
        return app(f"(force (builtin {name}))", *args)
    def let(name, value, body):
        return app(lam(name, body), value)
    def unpack(value, branch):
        return case(builtin("unConstrData", value), branch)
    second = lam("_", forced("headList"))
    info = case("context_tail", second)
    option = forced("headList", unpack(info, forced("dropList")))
    datum = unpack(option, second)
    key_list = builtin("unListData", datum)
    compare = builtin("equalsByteString", builtin("unBData", "key"),
                      builtin("unBData", "signer"))
    retry = app(case("signer_tail", "inner", case("key_tail", "outer")), "inner")
    inner = lam("signer signer_tail inner", case(compare, retry, "key_tail"))
    worker = lam("key key_tail outer", let("inner", inner,
        app(case(builtin("unListData", "signer_data"), "inner"), "inner")))
    matched = key_list
    for _ in range(threshold):
        matched = app(case(matched, "worker"), "worker")
    check = let("worker", worker, let("done", matched, "(con unit ())"))
    signers = unpack("tx", lam("_", forced("dropList", "(con integer 8)")))
    body = case(signers, lam("signer_data unused", check))
    context = unpack("ctx", lam("_ fields",
        case("fields", lam("tx context_tail", body))))
    return "(program 1.1.0 " + lam("ctx", context) + ")"


if __name__ == "__main__":
    keys, threshold = specialize(Path(sys.argv[1]).read_text())
    script = link(keys, threshold)
    parse(script)
    Path("candidate.uplc").write_text(script + "\n")
    print(f"Specialized {threshold} of {len(keys)} on 96 abstract inputs.")
```
