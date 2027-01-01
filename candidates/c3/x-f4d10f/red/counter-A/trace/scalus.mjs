import fs from 'node:fs';
const root = new URL('../../../../../../', import.meta.url), { load, run } = await import(new URL('third_party/Gigsy-round3/scripts/round2/world.mjs', root));
const rd = (f) => fs.readFileSync(new URL(f, import.meta.url), 'utf8').trim(), P = [load(rd('../../../../counter/ours.hex')), load(rd('../counter-A.hex'))];
let n = 0, yes = 0, differ = 0, threw = 0, engineWrong = 0;
for (const l of rd('cases.txt').split('\n')) { const [, want, c] = l.split(' ');
  const r = P.map((p) => { try { return run(p, null, [c]) ? 1 : 0; } catch (e) { threw++; return 'threw ' + e.message; } });
  n++; yes += r[0] === 1; if (r[0] !== r[1]) { differ++; console.log('DIFFERENT', r, c.slice(0, 2000)); } if (r[0] !== Number(want)) engineWrong++; }
console.log({ n, yes, differ, threw, engineWrong });
