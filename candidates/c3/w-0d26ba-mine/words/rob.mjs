// tries one transaction on somebody's contract with the organiser's own code: who signs decides where the owner is in the list
import { readFileSync } from 'node:fs';
import { rob } from '../../../../third_party/Gigsy-round3/scripts/round3/judge.mjs';
const S = new URL('../subs/', import.meta.url), P = ['alice', 'bob', 'carol', 'dave'];
for (const [id, f, d] of [['owner', '1913-Ennyw-8231800975', (o) => ({ key: o })], ['time-lock', '1913-Ennyw-8231802083', (o) => ({ constr: 0, fields: [{ key: o }, { time: 0 }] })]]) {
  const hex = readFileSync(new URL(`${id}/${f}.hex`, S), 'utf8').trim();
  for (const signed of [P, ...P.map((x) => P.filter((y) => y !== x))]) for (const o of signed) {
    const tx = { spend: [{ lock: 100, datum: d(o) }, { wallet: 'dave', ada: 300 }], signed, ...(id === 'time-lock' && { from: 60 }) };
    const r = rob(id, hex, tx); if (r.broke) console.log(id, JSON.stringify(r), JSON.stringify(tx));
  }
}
