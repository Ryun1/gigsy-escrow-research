export default ({ D, key, whole, wallet, parts, running, lace, same, solid, change, who, build, hex, sha, escrowAllows, COIN }) => ({
    id: 'escrow', name: 'The escrow', does: 'Its poster can pay a winner everything inside, or take it back after a deadline.', datum: '`Constr 0 [poster, deadline]`', redeemer: '`Constr 0 [winner]` or `Constr 1 []`',
    fits: (d) => { const p = parts(d, 2); return !!p && !!key(p[0]) && whole(p[1]); },
    all: (t) => escrowAllows({ ...t, ins: t.ins.map((i) => (i.ours && i.says.datum !== undefined ? { ...i, poster: key(i.says.datum.fields[0]), deadline: i.says.datum.fields[1] } : i)) }),
    good: ({ pick, roll }) => { const p = pick(['alice', 'bob']), w = pick(['carol', 'carol*', 'dave']), ada = pick([2, 100]), tokens = roll(3) ? undefined : { [COIN]: 2 }, l = { lock: ada, datum: D({ key: p }, { time: 0 }), ...(tokens && { tokens }) }; return roll(2) ? { spend: [{ ...l, do: { award: w } }], pay: [[w, tokens ? { ada, tokens } : ada]], signed: [p] } : { spend: [{ ...l, do: 'refund' }], pay: [], signed: [p], from: pick([1, 60]) }; },
    score: [{ spend: [{ lock: 100, datum: D({ key: 'alice' }, { time: 0 }), do: { award: 'bob' } }, change], pay: [['bob', 100]], signed: ['alice'] }, { spend: [{ lock: 100, datum: D({ key: 'alice' }, { time: 0 }), do: 'refund' }, change], signed: ['alice'], from: 60 }],
});
