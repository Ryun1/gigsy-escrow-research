export default ({ D, key, whole, wallet, parts, running, lace, same, solid, change, who, build, hex, sha, escrowAllows, COIN }) => ({
    id: 'time-lock', name: 'The time lock', does: 'Its owner can open it, but not before a set time.', datum: '`Constr 0 [owner, opens]`', redeemer: 'anything',
    fits: (d) => { const p = parts(d, 2); return !!p && !!key(p[0]) && whole(p[1]); }, open: (t, i, d) => t.signed.includes(key(d.fields[0])) && t.from !== null && t.from >= d.fields[1],
    good: ({ pick, roll }) => { const o = pick(['alice', 'bob']), time = roll(200) - 100; return { spend: [{ lock: pick([2, 100, 7000]), datum: D({ key: o }, { time }) }], signed: [o], from: time + pick([0, 0, 1, 60, 5000]) }; },
    score: [{ from: 60 }, { from: 3600, until: 7200 }].map((x) => ({ spend: [{ lock: 100, datum: D({ key: 'alice' }, { time: 0 }) }, change], signed: ['alice'], ...x })),
});
