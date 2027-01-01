"""make.py: drafts 4 and 5 (a time lock and a counter that pays back to itself) from plutus.json, in the organiser's format"""
import json
from pathlib import Path
H = Path(__file__).parent; v = {x["title"]: x["compiledCode"] for x in json.loads((H / "plutus.json").read_text())["validators"]}; src = (H / "validators/practice.ak").read_text()
CODE = {4: ("p-later", "later", """export default ({ D, key, parts, whole, change }) => ({ name: 'Practice: later', does: 'the owner, after a time', datum: '[owner, time]', redeemer: 'anything',
 fits: (d) => { const p = parts(d, 2); return !!p && !!key(p[0]) && whole(p[1]); },
 open: (t, i, d) => { const [o, n] = parts(d, 2); return t.from !== null && t.from >= n && t.signed.includes(key(o)); },
 good: ({ pick }) => { const o = pick(['alice', 'bob']), n = pick([0, 60, -3600]); return { spend: [{ lock: pick([2, 100]), datum: D({ key: o }, { time: n }), do: 0 }], signed: pick([[o], [o, 'carol'], ['dave', o]]), from: n + pick([0, 0, 1, 500]) }; },
 score: ['alice', 'bob'].map((o) => ({ spend: [{ lock: 100, datum: D({ key: o }, { time: 0 }), do: 0 }, change], signed: [o, 'dave'], from: 60, until: 600 })) })"""),
 5: ("p-count", "count", """export default ({ whole, same, solid, build, change }) => ({ name: 'Practice: count', does: 'add one, and everything goes back', datum: 'a whole number', redeemer: 'anything',
 fits: whole,
 open: (t, i, d) => { const next = build({ spend: [{ lock: 100, datum: d + 1 }], signed: [] }, true).ins[0].datum; return t.outs.some((o) => o.address.id === i.address.id && !o.hashed && o.datum === next && same(solid(o.value), solid(i.value))); },
 good: ({ pick }) => { const n = pick([0, 1, 7, 1000, -5]), a = pick([2, 100]), tokens = pick([undefined, undefined, { coin: 3 }]), v = { ada: a, ...(tokens && { tokens }) }; return { spend: [{ lock: a, ...(tokens && { tokens }), datum: n, do: 0 }, change], pay: [['script:lock', { ...v, datum: n + 1 }]], signed: ['dave'] }; },
 score: [7, 42].map((n) => ({ spend: [{ lock: 100, datum: n, do: 0 }, change], pay: [['script:lock', { ada: 100, datum: n + 1 }]], signed: ['dave'] })) })"""),
 6: ("p-offer", "offer", """export default ({ D, key, parts, whole, running, lace, change }) => ({ name: 'Practice: offer', does: 'the owner takes it back, or somebody pays them', datum: '[owner, price]', redeemer: 'anything',
 fits: (d) => { const p = parts(d, 2); return !!p && !!key(p[0]) && whole(p[1]) && p[1] > 0; },
 open: (t, i, d) => { const [o, n] = parts(d, 2); return t.signed.includes(key(o)) || (running(t) === 1 && t.outs.some((x) => !x.address.script && x.address.key === key(o) && lace(x) >= BigInt(n))); },
 good: ({ pick, roll }) => { const o = pick(['alice', 'bob']), n = pick([5, 50]), lock = { lock: pick([2, 100]), datum: D({ key: o }, n * 1e6), do: 0 }; return roll(2) ? { spend: [lock], signed: pick([[o], ['dave', o]]) } : { spend: [lock, change], pay: [[o, n]], signed: ['dave'] }; },
 score: [{ spend: [{ lock: 100, datum: D({ key: 'alice' }, 5e6), do: 0 }, change], signed: ['alice'] }, { spend: [{ lock: 100, datum: D({ key: 'bob' }, 5e7), do: 0 }, change], pay: [['bob', 50]], signed: ['dave'] }] })""")}
for n, (i, t, code) in CODE.items(): (H / f"drafts/{n}.json").write_text(json.dumps(dict(id=i, code=code, source=src, ours=v[f"practice.{t}.spend"])))
