export default ({ D, key, whole, wallet, parts, running, lace, same, solid, change, who, build, hex, sha, escrowAllows, COIN }) => ({
    id: 'shop', name: 'The shop', does: 'Anyone can take what’s inside, if they pay the seller.', datum: '`Constr 0 [seller, price]`, with the price in lovelace', redeemer: 'anything',
    fits: (d) => { const p = parts(d, 2); return !!p && wallet(p[0]) && whole(p[1]) && p[1] > 0; }, open: (t, i, d) => running(t) === 1 && t.outs.some((o) => o.address.id === who(d.fields[0].address).id && lace(o) >= BigInt(d.fields[1])),
    good: ({ pick, roll }) => { const w = pick(['alice', 'alice*', 'bob', 'bob+carol']), price = pick([2, 5, 100]); return { spend: [{ lock: pick([2, 100]), ...(roll(2) && { tokens: { [COIN]: 1 } }), datum: D({ address: w }, price * 1e6) }], pay: [[w, price + pick([0, 0, 1])]], signed: ['dave'] }; },
    score: [[['alice', 50]], [['carol', 5], ['alice', 50]]].map((pay) => ({ spend: [{ lock: 2, tokens: { [COIN]: 1 }, datum: D({ address: 'alice' }, 50e6) }, change], pay, signed: ['dave'] })),
});
