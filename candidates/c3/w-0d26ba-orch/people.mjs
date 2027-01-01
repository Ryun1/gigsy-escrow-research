// people.mjs NAME FILE.hex..  NAME: owner, time-lock or two-of-three. Every set of signers out of five people, against every owner or every set and order
// of three keys, with the organiser's own rob(). Exit 1 if any answer is wrong. The bot's 20,003 random checks let a two-of-three through that this catches.
import fs from 'node:fs';
import { rob } from '../../../third_party/Gigsy-round3/scripts/round3/judge.mjs';
const P = ['alice', 'bob', 'carol', 'dave', 'erin'], [, , name, ...files] = process.argv, k = (key) => ({ key });
const subs = P.reduce((r, x) => [...r, ...r.map((s) => [...s, x])], [[]]), orders = [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]];
const datums = { owner: () => P.map((o) => [k(o), {}]), 'time-lock': () => P.flatMap((o) => [59, 60, 61].map((t) => [{ constr: 0, fields: [k(o), { time: t }] }, { from: 60 }])),
  'two-of-three': () => subs.filter((s) => s.length === 3).flatMap((s) => orders.map((o) => [o.map((i) => k(s[i])), {}])) }[name];
if (!datums || !files.length) { console.log('people.mjs owner|time-lock|two-of-three FILE.hex..'); process.exit(2); }
let worst = 0;
for (const f of files) {
  const hex = fs.readFileSync(f, 'utf8').trim(), bad = []; let n = 0, right = 0;
  for (const [datum, more] of datums()) for (const signed of subs.filter((s) => s.length)) {
    const tx = { spend: [{ lock: 100, datum }, { wallet: 'dave', ada: 300 }], signed, ...more }, r = rob(name, hex, tx); n++; right += r.should; if (r.broke) bad.push([r.opened, tx]);
  }
  if (!right || right === n) { console.log('the test itself is broken: the organiser\'s contract never opens, or always'); process.exit(2); }
  console.log(`${f.split('/').pop()}: ${n} tried, ${right} should open, ${bad.length} wrong${bad.length ? `, ${bad.filter((b) => b[0]).length} of them opened. First: ${JSON.stringify(bad[0][1])}` : ''}`); if (bad.length) worst = 1;
}
process.exit(worst);
