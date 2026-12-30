import { readFileSync } from 'node:fs';
import { judge } from './judge.mjs';
for (const f of process.argv.slice(2)) { const t = Date.now(), r = judge(readFileSync(f, 'utf8').trim()); console.log(f.split('/').pop(), JSON.stringify(r).slice(0, 420), Math.round((Date.now() - t) / 1000) + 's'); }
