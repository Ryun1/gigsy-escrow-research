export default ({ D, key, whole, wallet, parts, running, lace, same, solid, change, who, build, hex, sha, escrowAllows, COIN }) => ({
    id: 'owner', name: 'The owner', does: 'Only its owner can open it.', datum: 'the owner’s key hash', redeemer: 'anything',
    fits: (d) => !!key(d), open: (t, i, d) => t.signed.includes(key(d)),
    good: ({ pick, roll }) => { const o = pick(['alice', 'bob']); return { spend: [{ lock: pick([2, 100, 7000]), datum: { key: o } }], signed: [o, ...(roll(2) ? ['carol'] : [])] }; },
    score: [['alice'], ['alice', 'dave']].map((signed) => ({ spend: [{ lock: 100, datum: { key: 'alice' } }, change], signed })),
});
