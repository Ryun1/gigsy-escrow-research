// node candidates/x-red/rob.mjs FILE.hex.. : the contest's own `rob` on described transactions: a hand-made cross product, then hostile random ones.
import fs from 'node:fs';
const base = new URL('../../third_party/Gigsy-round2/scripts/round2/', import.meta.url);
const { rob, OURS } = await import(new URL('judge.mjs', base)); const { build, contexts, load, run, Impossible } = await import(new URL('world.mjs', base));
const files = process.argv.slice(2), hexes = files.map((f) => fs.readFileSync(f, 'utf8').trim()), progs = hexes.map(load), ours = load(OURS);
let tried = 0, impossible = 0, passed = 0, dearer = 0, worst = files.map(() => [0, 0]), refWorst = [0, 0]; const broken = files.map(() => 0);
const go = (tx) => {
  let t, shown; try { t = build(tx); shown = contexts(t); } catch (e) { if (e instanceof Impossible) { impossible++; return; } throw e; }
  if (JSON.stringify(tx).length > 2000) return;
  tried++; const want = run(ours, t, shown); if (want) { passed++; refWorst = [Math.max(refWorst[0], want.mem), Math.max(refWorst[1], want.cpu)]; }
  progs.forEach((p, i) => { const g = run(p, t, shown);
    if (!!g !== !!want) { if (broken[i]++ < 3) console.log('ROBBED', files[i], JSON.stringify(rob(hexes[i], tx)), JSON.stringify(tx)); }
    else if (g) { worst[i] = [Math.max(worst[i][0], g.mem), Math.max(worst[i][1], g.cpu)]; if (g.mem > want.mem || g.cpu > want.cpu) dearer++; } });
};
const lock = (x = {}) => ({ lock: 100, poster: 'alice', do: { award: 'bob' }, ...x }), coin = { wallet: 'alice', ada: 250 }, D = (constr, ...fields) => ({ constr, fields });
const the = ['datum', 'ref', 'output', 'address', 'value', 'inputs', 'outputs', 'signed', 'time'].map((p) => ({ the: p }));
const who = ['bob', 'bob*', 'bob+carol', 'bob+script:carol', 'alice', 'alice*', 'alice+bob', 'script:bob', 'script:other', 'script:lock'];
const h32 = '07'.repeat(32), bits = [D(0), D(1), D(1, h32), D(2, D(0)), { key: 'alice' }, { key: 'bob' }, h32, 0, 1, '', [], { map: [] }, { address: 'bob' }, ...the];
// 1. the lead, in the contest's words: redeemer pieces against outputs with a datum or a script
for (const w of who) for (const more of [{}, { datum: D(0) }, { datum: h32 }, { datum: [] }, { script: true }, { datum: D(1), script: true }])
  for (const tag of [0, 1, 2, 7, 999]) for (const e of [[], ...bits.map((b) => [b]), [D(0), D(1)], [{ the: 'value' }, D(0), D(1)]])
    go({ spend: [lock({ do: D(tag, { address: w }, ...e) }), coin], pay: [[w, { ada: 100, ...more }]], signed: ['alice'], from: 60 });
// 2. any piece as the whole redeemer, as the winner, and as a key inside a made-up address, for award and refund times
for (const b of bits) for (const from of [undefined, 0, 1, 60]) for (const pay of [[], [['bob', 100]], [['script:lock', { ada: 100, datum: D(0, { key: 'alice' }, 0) }]]]) for (const datum of [undefined, 'hash', 'none'])
  for (const x of [b, D(0, b), D(1, b), D(0, D(0, b, D(1))), D(0, D(0, D(0, b), D(1))), D(0, D(0, D(1, b), D(1))), D(0, D(0, D(0, { key: 'bob' }), b)), D(0, D(0, D(0, { key: 'bob' }, b), D(1))), [b], { map: [[b, b]] }])
    go({ spend: [lock({ do: x, ...(datum && { datum }) }), coin], pay, signed: ['alice'], ...(from !== undefined && { from }) });
// 3. the contract used for something else as well, alone and beside a spend
for (const as of ['mint', 'withdraw']) for (const x of ['refund', { award: 'bob' }, ...bits]) for (const spend of [[coin], [lock({ do: 'refund' }), coin], [lock(), coin]]) for (const from of [undefined, 60])
  { go({ spend, pay: [['bob', 100]], signed: ['alice'], also: [{ as, do: x }], ...(from && { from }) }); go({ spend, pay: [['bob', 100]], signed: ['alice'], also: [{ as, by: 'other' }], ...(from && { from }) }); }
// 4. as big as it goes: twelve inputs, payments and signers, the lock and the payment last, many tokens
const names = [...'abcdefghijkl'].map((c) => `p${c}`);
for (const n of [0, 5, 11]) for (const m of [0, 5, 11]) for (const toks of [0, 1, 6]) for (const signed of [['alice'], ['alice', ...names.slice(0, 11)]]) {
  const tokens = Object.fromEntries(names.slice(0, toks).map((t) => [t, 5])), T = toks ? { tokens } : {};
  const w = names.slice(0, n).map((x) => ({ wallet: x, ada: 100, ...T })), p = names.slice(0, m).map((x) => [x, 3]);
  go({ spend: [...w, lock(T)], pay: [...p, ['bob', { ada: 100, ...T }]], signed }); go({ spend: [...w, lock({ ...T, do: D(0, { address: 'bob' }, ...Array(20).fill({ the: 'inputs' })) })], pay: [...p, ['bob', { ada: 100, ...T }]], signed });
  go({ spend: Array.from({ length: n + 1 }, () => lock({ do: 'refund', ...T })), pay: p, signed, from: 60 }); go({ spend: [...Array.from({ length: n }, () => lock({ do: 'refund' })), lock()], pay: [...p, ['bob', 100]], signed, from: 60 });
  go({ spend: [...names.slice(0, n).map((x) => ({ multisig: x, ada: 100 })), lock()], pay: [...p, ['bob', 100]], signed }); go({ spend: [...names.slice(0, n).map((x) => ({ script: x, ada: 100 })), lock()], pay: [...p, ['bob', 100]], signed });
}
console.log(`by hand: ${tried} tried, ${passed} allowed, ${impossible} not possible`);
// 5. hostile random ones: every part of the description, chosen to be nearly right
let s = 12345; const R = (n) => { s = (Math.imul(s, 1103515245) + 12345) >>> 0; return (s >>> 8) % n; }, pick = (l) => l[R(l.length)], maybe = (p, x) => (R(100) < p ? x() : {});
const deep = (d = 0) => (d > 2 || R(3) ? pick(bits) : pick([() => D(R(3), ...Array.from({ length: R(4) }, () => deep(d + 1))), () => [deep(d + 1)], () => ({ map: [[deep(d + 1), deep(d + 1)]] })])());
const act = () => pick([() => ({ award: pick(['bob', 'bob', 'bob*', 'bob+carol', 'alice', 'script:bob']) }), () => 'refund', () => D(R(3), { address: pick(who) }, ...Array.from({ length: R(3) }, () => pick(bits))), () => deep()])();
const start = Date.now();
for (let i = 0; i < 25000 && Date.now() - start < 60000; i++) {
  const ada = pick([100, 100, 100, 50]), T = R(5) ? {} : { tokens: { coin: 5 } };
  const one = () => lock({ lock: ada, do: act(), ...T, ...maybe(20, () => ({ deadline: pick([-60, 60, 1, -1]) })), ...maybe(15, () => ({ datum: pick(['hash', 'none']) })), ...maybe(15, () => ({ stake: 'bob' })), ...maybe(10, () => ({ poster: 'bob' })) });
  const other = () => pick([() => coin, () => ({ wallet: 'bob', ada: 100 }), () => ({ script: 'other', ada: 100, datum: D(0, { key: 'alice' }, 0) }), () => ({ multisig: 'dave', ada: 100 })])();
  const spend = [one(), ...(R(4) ? [] : [one()]), ...Array.from({ length: 1 + R(2) }, other)]; for (let k = spend.length - 1; k; k--) { const j = R(k + 1); [spend[k], spend[j]] = [spend[j], spend[k]]; }
  go({ spend, pay: Array.from({ length: R(4) }, () => [pick(['bob', 'bob', 'bob*', 'bob+carol', 'carol', 'script:bob', 'script:other']), { ada, ...T, ...maybe(15, () => ({ datum: pick(bits.slice(0, 12)) })), ...maybe(10, () => ({ script: true })) }]),
    signed: pick([['alice'], ['alice'], ['alice', 'bob'], ['bob'], []]), ...maybe(60, () => ({ from: pick([-60, 0, 1, 60, 120]) })), ...maybe(10, () => ({ until: 200 })), ...maybe(8, () => ({ also: [pick([{ as: 'mint', by: 'other' }, { as: 'withdraw', by: 'other' }, { as: 'mint', do: act() }, { as: 'withdraw', do: 'refund' }])] })), ...maybe(10, () => ({ look: [lock()] })) });
}
console.log(`all: ${tried} tried, ${passed} allowed, ${impossible} not possible, ${dearer} dearer than the reference; most the reference used ${refWorst}`);
files.forEach((f, i) => console.log(`${f}: ${broken[i] ? `ROBBED ${broken[i]}` : 'HOLDS'}, most used ${worst[i]}`));
