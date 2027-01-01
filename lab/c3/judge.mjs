// judge.mjs LEVEL SEEDS FILE.hex..   Challenge 3's own judge, then SEEDS more sets of 20,000 random transactions it wouldn't try itself.
// judge.mjs LEVEL dump N OUT.json    the scored transactions and N random ones, as contexts, with the right answers.
// judge.mjs list                     what's open, with our prices to beat
// Run through any.sh. One JSON line for each file.
import fs from 'node:fs';
const G = new URL('../../third_party/Gigsy-round3/scripts/', import.meta.url).href;
const { LEVELS, OURS, PAR, WARMUP, judge, randomly } = await import(`${G}round3/judge.mjs`), { rules, levelOf, make } = await import(`${G}round3/levels.mjs`), { LIMIT, contexts, load, run } = await import(`${G}round2/world.mjs`);
const { hard } = await import('./hard.mjs');
const [, , id, how, ...rest] = process.argv;
if (id === 'levels') { console.log(JSON.stringify([WARMUP, ...LEVELS].map((l, i) => ({ n: l.n ?? i, id: l.id, name: l.name, does: l.does, par: PAR[l.id] })))); process.exit(0); }
if (!id || id === 'list') { for (const l of [WARMUP, ...LEVELS]) console.log(`${l.n}  ${l.id.padEnd(16)} par ${PAR[l.id]}  ${l.does}\n     datum: ${l.datum}\n     redeemer: ${l.redeemer}`); process.exit(0); }
const level = levelOf(id) ?? [WARMUP, ...LEVELS].find((l) => String(l.n) === id); if (!level) { console.log(`"${id}" isn't open`); process.exit(2); }
const ours = load(OURS[level.id]);
if (how === 'dump') {
  const rows = [], add = (t, scored) => { const runs = contexts(t), a = rules(level, t), b = !!run(ours, t, runs); if (a !== b) console.log('the rules and the reference disagree on one'); rows.push({ runs, want: b, scored }); };
  for (const tx of level.score) add(make(tx), true);
  let n = 0; for (const { t } of randomly(level, 'dump')) { if (n++ >= Number(rest[0])) break; add(t, false); }
  n = 0; for (const { t } of hard(level, 'dump')) { if (n++ >= Number(rest[0])) break; const runs = contexts(t), a = rules(level, t); if (a === !!run(ours, t, runs)) rows.push({ runs, want: a, scored: false }); }
  fs.writeFileSync(rest[1], JSON.stringify({ id: level.id, par: PAR[level.id], ours: OURS[level.id], rows })); console.log(`${rows.length} transactions, ${n - 1} of them hard, ${rows.filter((r) => r.want).length} allowed`); process.exit(0);
}
for (const f of rest) {
  const hex = fs.readFileSync(f, 'utf8').trim(); let r; try { r = judge(level.id, hex); } catch (e) { r = { ok: false, why: e.message }; }
  if (r.ok) {
    const p = load(hex); let n = 0, yes = 0, dear = 0;
    for (let s = 0; s < Number(how) && r.ok; s++) for (const { tx, t } of (function* () { let k = 0; for (const x of randomly(level, `${hex} more ${s}`)) { if (k++ >= 20000) return; yield x; } })()) {
      const shown = contexts(t), got = run(p, t, shown), right = rules(level, t); n++; if (right) yes++;
      if (got && (got.mem > Number(LIMIT.mem) || got.cpu > Number(LIMIT.cpu))) dear++;
      if (!!got !== right && !!got !== !!run(ours, t, shown)) { r = { ok: false, why: `extra seed ${s}: ${got ? 'opened, ours refuses' : 'refused, ours allows'}`, tx }; break; }
    }
    let h = 0; if (r.ok) for (const { tx, t, right } of hard(level, `${hex} hard`)) { if (h++ >= Number(process.env.HARD ?? 20000)) break; const shown = contexts(t), got = !!run(p, t, shown); if (got !== right && got !== !!run(ours, t, shown)) { r = { ok: false, why: `hard: ${got ? 'opened, ours refuses' : 'refused, ours allows'}`, tx }; break; } }
    if (r.ok) Object.assign(r, { hard: h - 1, extra: n, allowed: yes, ...(dear && { overBudget: dear }) });
  }
  console.log(JSON.stringify({ file: f, ...r }));
}
