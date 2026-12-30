// price only, on Round 2's own judge: node candidates/y4/measure.mjs FILE.hex..
import fs from 'node:fs';
const { measure } = await import(new URL('../../third_party/Gigsy-round2/scripts/round2/judge.mjs', import.meta.url));
for (const f of process.argv.slice(2)) { try { const m = measure(fs.readFileSync(f,'utf8').trim()); console.log(f, 'award', m.award, 'refund', m.refund, 'mem', m.mem, 'cpu', m.cpu); } catch (e) { console.log(f, e.message); } }
