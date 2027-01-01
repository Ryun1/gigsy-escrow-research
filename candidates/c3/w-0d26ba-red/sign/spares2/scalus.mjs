// scalus.mjs FILE..: every context in the files, on the judge's own machine (world.mjs load and run, its costs and its limits). Lines: name wanted cbor
import fs from 'node:fs'; import { execFileSync } from 'node:child_process';
const root = new URL('../../../../../', import.meta.url), { load, run } = await import(new URL('third_party/Gigsy-round3/scripts/round2/world.mjs', root));
const src = { swap: 'swap/w2-0d26ba/g-maker', shop: 'shop/w-0d26ba/best-6118', counter: 'counter/w-0d26ba/X1' }, P = {};
for (const [n, f] of Object.entries(src)) {
  const hex = execFileSync('.venv/bin/python', ['-c', `import sys;sys.path.insert(0,"lab/r2");import tohex;print(tohex.tohex(open("candidates/c3/${f}.src").read()))`], { cwd: root }).toString().trim();
  P[n] = [load(fs.readFileSync(new URL(`candidates/c3/${n}/ours.hex`, root), 'utf8').trim()), load(hex)];
}
for (const file of process.argv.slice(2)) {
  const s = {};
  for (const l of fs.readFileSync(file, 'utf8').split('\n')) {
    const w = l.split(' '); if (w[0] === 'DIFF') w.shift(); if (w.length < 3) continue;
    const [n, want, c] = w, r = P[n].map((p) => { try { return run(p, null, [c]) ? 1 : 0; } catch (e) { return `threw ${String(e.message).slice(0, 80)}`; } });
    const t = (s[n] ??= { contexts: 0, allowed: 0, differ: 0, engineWrong: 0 }); t.contexts++; if (r[0] === 1) t.allowed++;
    if (r[0] !== r[1]) { t.differ++; if (t.differ < 4) console.log('DIFFERENT', n, r, c.slice(0, 3000)); }
    if (r[0] !== (want === '1' ? 1 : 0)) { t.engineWrong++; if (t.engineWrong < 3) console.log('engine disagrees', n, want, r, c.slice(0, 1500)); }
  }
  console.log(file, JSON.stringify(s));
}
