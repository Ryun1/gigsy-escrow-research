// scalus.mjs FILE..: counter.ref.hex and counter-A.hex on the judge's own machine. Lines: name wanted cbor, or: budget name refmem refcpu ourmem ourcpu cbor
import fs from 'node:fs'; import { createHash } from 'node:crypto';
const root = new URL('../../../../../../', import.meta.url), { load, run } = await import(new URL('third_party/Gigsy-round3/scripts/round2/world.mjs', root));
const hx = fs.readFileSync(new URL('../counter-A.hex', import.meta.url), 'utf8').trim(), sha = createHash('sha256').update(hx).digest('hex');
if (sha !== 'a2178ffb5815fce5fa42971db18e95b2cdacd47a491bda816d50a098d7cf4c74') throw new Error('another file');
const P = [load(fs.readFileSync(new URL('lab/c3/work/counter.ref.hex', root), 'utf8').trim()), load(hx)];
const go = (p, c) => { try { return run(p, null, [c]); } catch (e) { return `threw ${String(e.message).slice(0, 80)}`; } };
const s = { contexts: 0, allowed: 0, differ: 0, engineWrong: 0, dearer: 0, threw: 0, costApart: 0, maxMem: 0, maxCpu: 0 };
const EVERY = Number(process.env.EVERY ?? 1);
for (const file of process.argv.slice(2)) {
  let i = 0;
  for (const l of fs.readFileSync(file, 'utf8').split('\n')) {
    const w = l.split(' '); if (w.length < 3) continue; if (i++ % EVERY) continue;
    const c = w.at(-1), r = P.map((p) => go(p, c)), ok = r.map((x) => typeof x === 'string' ? x : x ? 1 : 0); s.contexts++;
    if (ok[0] === 1) s.allowed++; if (ok.some((x) => typeof x === 'string')) s.threw++;
    if (ok[0] !== ok[1]) { s.differ++; if (s.differ < 6) console.log('DIFFERENT', ok, c.slice(0, 3000)); }
    if (ok[0] === 1 && ok[1] === 1) { if (r[1].mem > r[0].mem || r[1].cpu > r[0].cpu) s.dearer++; s.maxMem = Math.max(s.maxMem, r[1].mem / r[0].mem); s.maxCpu = Math.max(s.maxCpu, r[1].cpu / r[0].cpu); }
    if (w[0] === 'budget') { const x = [r[0]?.mem, r[0]?.cpu, r[1]?.mem, r[1]?.cpu]; if (x.join() !== w.slice(2, 6).join()) { s.costApart++; console.log('cost apart', w.slice(1, 6), x); } }
    else if (ok[0] !== (w[1] === '1' ? 1 : 0)) { s.engineWrong++; if (s.engineWrong < 3) console.log('engine disagrees', w[1], ok, c.slice(0, 1500)); }
  }
}
console.log(process.argv.slice(2).length, 'files', JSON.stringify(s));
