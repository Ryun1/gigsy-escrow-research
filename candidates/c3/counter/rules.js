export default ({ D, key, whole, wallet, parts, running, lace, same, solid, change, who, build, hex, sha, escrowAllows, COIN }) => ({
    id: 'counter', name: 'The counter', does: 'Anyone can add one to it, and nobody can do anything else.', datum: 'a whole number', redeemer: 'anything',
    fits: whole, open: (t, i, d) => { const back = t.outs.filter((o) => o.address.id === i.address.id); return running(t) === 1 && back.length === 1 && same(solid(back[0].value), solid(i.value)) && !back[0].hashed && back[0].datum === build({ spend: [{ lock: 9, datum: d + 1 }] }, true).ins[0].datum; },
    good: ({ pick, roll }) => { const n = pick([0, 1, 22, 23, 255, -1, 1e6]), ada = pick([2, 100]), tokens = roll(2) ? { [COIN]: 1 } : undefined, stake = roll(3) ? undefined : 'bob'; return { spend: [{ lock: ada, datum: n, ...(tokens && { tokens }), ...(stake && { stake }) }], pay: [[stake ? `script:lock+${stake}` : 'script:lock', { ada, ...(tokens && { tokens }), datum: n + 1 }]], signed: ['dave'] }; },
    score: [0, 41].map((n) => ({ spend: [{ lock: 10, datum: n }, change], pay: [['script:lock', { ada: 10, datum: n + 1 }]], signed: ['dave'] })),
});
