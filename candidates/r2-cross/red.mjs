// red.mjs SEED N FILE.hex..: random transactions from seeds of our own, plus heavier mutation, against the contest's contract on its own machine
import fs from 'node:fs';
const B='../../third_party/Gigsy-round2/scripts/round2/';
const { randomly } = await import(new URL(B+'cases.mjs', import.meta.url)); const W = await import(new URL(B+'world.mjs', import.meta.url)); const J = await import(new URL(B+'judge.mjs', import.meta.url));
const [seed, n, ...fs_] = process.argv.slice(2); const ours = W.load(J.OURS), ps = fs_.map((f) => [f, W.load(fs.readFileSync(f, 'utf8').trim())]);
let i = 0, yes = 0, bad = 0;
for (const { tx, t } of randomly(seed)) { if (i++ >= +n) break; const c = W.contexts(t), want = !!W.run(ours, t, c); yes += want;
  for (const [f, p] of ps) if (!!W.run(p, t, c) !== want) { bad++; if (bad < 4) console.log('DIFF', f, want, JSON.stringify(tx)); } }
console.log(`seed ${seed}: ${i - 1} transactions, ${yes} allowed, ${bad} differences`);
