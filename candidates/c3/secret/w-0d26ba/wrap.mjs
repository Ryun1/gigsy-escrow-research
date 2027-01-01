// The bot's own path: findHex, clean, judge. Usage: node .. wrap.mjs FILE.hex ..
import fs from 'node:fs';
const R = '/Users/xxxx/auto-research/gigsy-escrow-research/third_party/Gigsy-round3/scripts/';
const { findHex } = await import(R + 'round2/words.mjs'), { clean } = await import(R + 'round2/judge.mjs'), { judge } = await import(R + 'round3/judge.mjs');
for (const f of process.argv.slice(2)) {
  const t = fs.readFileSync(f, 'utf8'), h = findHex('\n' + t); if (!h) { console.log(f, 'NOT FOUND by findHex:', t.trim().length, 'characters'); continue; }
  const v = judge('secret', h); console.log(f, h.length / 2, 'bytes pasted,', clean(h).length / 2, 'charged', JSON.stringify(v).slice(0, 300));
}
