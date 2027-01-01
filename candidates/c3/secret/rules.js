export default ({ D, key, whole, wallet, parts, running, lace, same, solid, change, who, build, hex, sha, escrowAllows, COIN }) => ({
    id: 'secret', name: 'The secret', does: 'Whoever knows the word can open it.', datum: 'the SHA-256 of the word', redeemer: 'the word',
    fits: (d) => typeof d === 'string' && d.length === 64, open: (t, i, d) => typeof i.do === 'string' && /^([0-9a-f]{2})*$/.test(i.do) && sha(i.do) === d,
    good: ({ pick, roll }) => { const word = pick(['open sesame', 'gigsy', '', 'a', 'cardano', 'x'.repeat(60)]); return { spend: [{ lock: pick([2, 100, 7000]), datum: { secret: word }, do: { word } }], signed: roll(2) ? ['bob'] : [] }; },
    score: [['open sesame', 100], ['ada', 7000]].map(([word, lock]) => ({ spend: [{ lock, datum: { secret: word }, do: { word } }, change], signed: ['dave'] })),
});
