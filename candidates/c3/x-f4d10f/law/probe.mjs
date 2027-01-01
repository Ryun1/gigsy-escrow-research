// probe.mjs FILE.json: runs each {name, hex} on the judge's own machine (scalus, as round2/world.mjs sets it up) with the owner contract's first scored transaction
import fs from 'node:fs';
const G = new URL('../../../../third_party/Gigsy-round3/scripts/', import.meta.url).href;
const { contexts, load } = await import(`${G}round2/world.mjs`), { levelOf, make } = await import(`${G}round3/levels.mjs`), { clean } = await import(`${G}round2/judge.mjs`);
const { PlutusVM } = await import('../../../../third_party/Gigsy-round3/node_modules/scalus/scalus.js');
const cost = JSON.parse(fs.readFileSync(new URL('../../../../third_party/Gigsy-round3/scripts/round2/v3-costs.json', import.meta.url), 'utf8'));
const vm = new PlutusVM({ plutusVersion: 'PlutusV3', protocolMajorVersion: 11, costModel: cost, maxBudget: { memory: 16500000n, steps: 10000000000n } });
const c = contexts(make(levelOf('owner').score[0]))[0], out = {};
for (const { name, hex } of JSON.parse(fs.readFileSync(process.argv[2], 'utf8'))) {
  let r; try { r = vm.evaluateScript(load(clean(hex)), [c]); r = r.isSuccess ? `yes ${r.budget.memory} ${r.budget.steps}` : `no: ${String(r.error ?? r.message ?? '').slice(0, 90) || 'fails'}`; } catch (e) { r = `won't read: ${String(e.message ?? e).slice(0, 90)}`; }
  out[name] = r;
}
console.log(JSON.stringify(out));
