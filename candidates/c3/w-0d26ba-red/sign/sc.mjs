// sc.mjs FILE: line 1 = names and program hexes (JSON), every other line = one context's CBOR hex. One line out for each: verdict and budget of each program, on the judge's own machine and loader (world.mjs).
import fs from 'node:fs'; import readline from 'node:readline';
const { load } = await import(new URL('../../../../third_party/Gigsy-round3/scripts/round2/world.mjs', import.meta.url).href);
const { PlutusVM } = await import(new URL('../../../../third_party/Gigsy-round3/node_modules/scalus/scalus.js', import.meta.url).href);
const cm = JSON.parse(fs.readFileSync(new URL('../../../../third_party/Gigsy-round3/scripts/round2/v3-costs.json', import.meta.url), 'utf8'));
const vm = new PlutusVM({ plutusVersion: 'PlutusV3', protocolMajorVersion: 11, costModel: cm, maxBudget: { memory: 16_500_000n, steps: 10_000_000_000n } });
let ps = null; const out = [];
for await (const l of readline.createInterface({ input: fs.createReadStream(process.argv[2]) })) {
  if (!ps) { ps = JSON.parse(l).map(load); continue; }
  out.push(JSON.stringify(ps.map((p) => { const r = vm.evaluateScript(p, [l]); return [r.isSuccess ? 1 : 0, Number(r.budget.memory), Number(r.budget.steps)]; })));
}
console.log(out.join('\n'));
