// arena.mjs COUNT SEED FILE.hex..: the arena's attack (same generator, own seeds) on several contracts at once.
import { readFileSync } from 'node:fs';
const R = new URL('../../third_party/Gigsy-round2/scripts/round2/', import.meta.url).href;
const { randomly } = await import(R + 'cases.mjs'), { allowed, contexts, load, run } = await import(R + 'world.mjs');
const [count, seed, ...files] = process.argv.slice(2), ps = files.map((f) => [f, load(readFileSync(f, 'utf8').trim()), 0]);
let from, yes = 0; const t0 = Date.now();
for (let n = 0; n < +count; n++) {
  if (n % 5000 === 0) { from = randomly(`${seed} ${n / 5000}`); if (n && n % 50000 === 0) console.log(n, 'done', yes, 'allowed', ps.map((p) => p[2]).join('/'), 'different', Math.round((Date.now() - t0) / 1000) + 's'); }
  const { tx, t } = from.next().value, shown = contexts(t), want = allowed(t); yes += want;
  for (const p of ps) if (!!run(p[1], t, shown) !== want) { if (!p[2]++) console.log('DIFFERENT', p[0], 'should be', want, JSON.stringify(tx)); }
}
console.log('END', count, 'transactions,', yes, 'allowed;', ps.map((p) => `${p[0].split('/').pop()}: ${p[2]} different`).join(', '), Math.round((Date.now() - t0) / 1000) + 's');
