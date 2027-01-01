export default ({ D, key, whole, wallet, parts, running, lace, same, solid, change, who, build, hex, sha, escrowAllows, COIN }) => ({
    id: 'swap', name: 'The swap', does: 'Anyone can take what’s inside, if they pay the maker in the token they asked for.', datum: '`Constr 0 [maker, policy, name, amount]`', redeemer: 'anything',
    fits: (d) => { const p = parts(d, 4); return !!p && wallet(p[0]) && /^[0-9a-f]{56}$/.test(p[1]) && typeof p[2] === 'string' && p[2].length <= 64 && whole(p[3]) && p[3] > 0; },
    open: (t, i, d) => { const [to, policy, name, n] = d.fields; return running(t) === 1 && t.outs.some((o) => o.address.id === who(to.address).id && (name === hex('token') ? o.value.get(policy) ?? 0n : 0n) >= BigInt(n)); },
    good: ({ pick, roll }) => { const w = pick(['alice', 'alice*', 'bob']), n = 1 + roll(9), t = pick([COIN, 'gold']), more = roll(2) ? { silver: 3, zinc: 2 } : {}; return { spend: [{ lock: pick([2, 100]), datum: D({ address: w }, { token: t }, { name: 'token' }, n) }], pay: [[w, { ada: 3, tokens: { [t]: n + pick([0, 0, 1]), ...more } }]], mint: { [t]: n + 1, ...more }, signed: ['dave'] }; },
    score: [{ [COIN]: 5 }, { [COIN]: 5, gold: 1 }].map((tokens) => ({ spend: [{ lock: 100, datum: D({ address: 'alice' }, { token: COIN }, { name: 'token' }, 5) }, { ...change, tokens }], pay: [['alice', { ada: 2, tokens }]], signed: ['dave'] })),
});
