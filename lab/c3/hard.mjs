// Transactions the judge is unlikely to try, for the same rules. The judge has four people, whose keys always sort the same way, and short lists, so a contract
// that only looks at the first two signers can pass it. Here everybody gets a new name (so a new place in every sorted list), and there are many more signers,
// payments, coins and things looked at, in any order. The right answer is still the organiser's: their rules and their contract have to agree, or it isn't used.
const G = new URL('../../third_party/Gigsy-round3/scripts/', import.meta.url).href;
const { randomly } = await import(`${G}round3/judge.mjs`), { rules, sensible, make } = await import(`${G}round3/levels.mjs`), { Impossible } = await import(`${G}round2/world.mjs`), { dice } = await import(`${G}round2/cases.mjs`);
const KEEP = new Set(['lock', 'other']), PEOPLE = ['alice', 'bob', 'carol', 'dave'];
const person = (s, f) => s.replace(/[\w-]+/g, (w) => (w === 'script' || KEEP.has(w) ? w : f(w)));
const rename = (x, f, k = '') => {
  if (Array.isArray(x)) return k === 'pay' ? x.map(([a, v]) => [person(a, f), rename(v, f)]) : k === 'signed' ? x.map((s) => person(s, f)) : x.map((y) => rename(y, f));
  if (!x || typeof x !== 'object') return ['wallet', 'script', 'multisig', 'key', 'address', 'stake', 'change', 'award', 'poster'].includes(k) && typeof x === 'string' ? person(x, f) : x;
  return Object.fromEntries(Object.entries(x).map(([a, v]) => [a, rename(v, f, a)]));
};
export function* hard(level, seed) {
  const d = dice(`${level.id} hard ${seed}`), { pick, roll } = d; let n = 0;
  const stream = randomly(level, `hard ${seed}`);
  for (const { tx: from } of stream) {
    const tx = structuredClone(from), names = new Map(), name = () => `p${roll(1e6)}`;
    const f = (w) => { if (!/^[a-z]+$/.test(w)) return w; if (!names.has(w)) names.set(w, name()); return names.get(w); };
    const out = roll(5) ? rename(tx, f) : tx, who = () => pick([...names.values(), ...PEOPLE, name(), name(), name()]);
    out.signed ??= []; out.pay ??= [];
    const put = (l, x) => l.splice(roll(l.length + 1), 0, x), some = () => pick([0, 0, 1, 2, 3, 5]);
    for (let k = some(); k > 0; k--) out.signed.push(who());
    let extra = 0; for (let k = some(); k > 0 && out.pay.length < 11; k--) { extra++; const p = roll(3) || !out.pay.length ? [pick([who(), `${who()}*`, `script:${who()}`, 'script:lock']), pick([2, 3, 5, '1.5'])] : structuredClone(pick(out.pay)); put(out.pay, p); }
    for (let k = pick([0, 0, 1, 2, 4]); k > 0 && out.spend.length < 10; k--) put(out.spend, { [pick(['wallet', 'wallet', 'wallet', 'multisig', 'script'])]: who(), ada: pick([2, 3, 100]) });
    if (extra && out.spend.length < 12) put(out.spend, { wallet: who(), ada: 1000 });
    if (!roll(4)) for (let k = 1 + roll(3); k > 0; k--) (out.look ??= []).length < 5 && put(out.look, { [pick(['wallet', 'script'])]: who(), ada: 5 });
    // payments that are nearly right, or right with something odd about them: a script kept in it, a datum or only its hash, another staking part, a bit more or less, a token more, twice over
    if (!roll(2)) for (let k = 1 + roll(3); k > 0 && out.pay.length; k--) {
      const n0 = roll(out.pay.length), [to, v] = structuredClone(out.pay[n0]), o = v && typeof v === 'object' ? v : { ada: v }, bare = to.replace(/[*]$|\+.*$/, ''), next = typeof o.datum === 'number' ? o.datum : 1;
      const p = pick([
        () => [to, { ...o, script: true }], () => [to, { ...o, datum: o.datum ?? pick([0, 1, 'aa']) }], () => { const { datum, datumHash, ...r } = o; return [to, { ...r, datumHash: datum ?? 1 }]; }, () => { const { datum, datumHash, ...r } = o; return [to, r]; },
        () => [to, { ...o, datum: next + pick([-1, 1, 2, 256]) }], () => [pick([bare, `${bare}+${who()}`, ...(bare.startsWith('script:') ? [] : [`${bare}*`])]), o], () => [to, { ...o, ada: Number(o.ada) + pick([-0.000001, 0.000001, 1, -1]) }],
        () => [to, { ...o, tokens: { ...o.tokens, [pick(['coin', 'gold', 'aaa'])]: 1 + roll(6) } }], () => { const { tokens, ...r } = o; return [to, r]; }])();
      if (roll(3) || out.pay.length > 10) out.pay[n0] = p; else put(out.pay, p);
      const short = Object.entries(p[1].tokens ?? {}); if (short.length && out.spend.length < 12) put(out.spend, { wallet: who(), ada: 50, tokens: Object.fromEntries(short.map(([t, q]) => [t, Number(q) + roll(3)])) });
    }
    if (!roll(6)) out.change = pick([who(), 'script:lock', `${who()}*`]);
    let t; try { t = make(out); } catch (e) { if (!(e instanceof Impossible)) throw e; continue; }
    if (!sensible(level, t)) continue;
    n++; yield { tx: out, t, right: rules(level, t) };
  }
}
