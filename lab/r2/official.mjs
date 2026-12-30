// node lab/r2/official.mjs FILE.hex.. [--random N]: Round 2's own judge (third_party/Gigsy-round2), with its price and its verdict. 50,000 random transactions unless told otherwise.
import fs from 'node:fs';
const { judge, measure, BadEntry } = await import(new URL('../../third_party/Gigsy-round2/scripts/round2/judge.mjs', import.meta.url));
const a = process.argv.slice(2), i = a.indexOf('--random'), n = i < 0 ? undefined : Number(a.splice(i, 2)[1]);
for (const f of a) {
  try {
    const hex = fs.readFileSync(f, 'utf8').trim(), m = measure(hex), t = Date.now(), r = judge(hex, [], n);
    console.log(`${f}: award ${m.award ?? '-'} refund ${m.refund ?? '-'} ${hex.length / 2}B mem ${m.mem} cpu ${m.cpu} | ${r.ok ? `SAFE on ${r.checks}` : `NO: ${r.why}\n   ${JSON.stringify(r.tx)}`} [${((Date.now() - t) / 1000).toFixed(1)}s]`);
  } catch (e) { console.log(`${f}: ${e instanceof BadEntry ? e.message : e.stack}`); }
}
