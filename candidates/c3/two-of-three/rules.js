export default ({ D, key, whole, wallet, parts, running, lace, same, solid, change, who, build, hex, sha, escrowAllows, COIN }) => ({
    id: 'two-of-three', name: 'Two of three', does: 'Any two of three people can open it together.', datum: 'a list of three different key hashes', redeemer: 'anything',
    fits: (d) => Array.isArray(d) && d.length === 3 && d.every(key) && new Set(d.map(key)).size === 3, open: (t, i, d) => d.filter((k) => t.signed.includes(key(k))).length >= 2,
    good: ({ pick, roll }) => { const three = pick([['alice', 'bob', 'carol'], ['carol', 'alice', 'bob'], ['bob', 'dave', 'alice']]), skip = roll(4); return { spend: [{ lock: pick([2, 100, 7000]), datum: three.map((k) => ({ key: k })) }], signed: [...three.filter((_, i) => i !== skip), ...(roll(3) ? [] : ['eve'])] }; },
    score: [['alice', 'bob'], ['bob', 'carol'], ['alice', 'carol']].map((signed) => ({ spend: [{ lock: 100, datum: ['alice', 'bob', 'carol'].map((k) => ({ key: k })) }, change], signed })),
});
