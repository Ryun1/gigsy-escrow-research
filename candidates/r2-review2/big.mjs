import { world, outcome, FORMS, ADA, L } from './lib.mjs';
for (const [form, g] of Object.entries(FORMS)) { const w = await world(g), a = await w.lock(); w.as('poster');
  for (const n of [1n, 999n, 100000n, 4_000_000n, 6_000_000n, 2n ** 63n, 10n ** 30n]) { const o = await outcome(() => w.spend(a, L.Data.to(n)).addSignerKey(w.key('poster')).validFrom(w.deadline + 1000)); console.log(form, 'refund, position', n, o.r, o.r === 'open' ? 'fee ' + o.d.toTransaction().body().fee() : o.why.replace(/\s+/g, ' ').slice(0, 150)); } }
