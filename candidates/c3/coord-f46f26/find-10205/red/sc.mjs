// sc.mjs FILE: line 1 = program hexes (JSON), every other line = one context's CBOR. Prints, for each, verdict and budget of every program on the judge's own machine.
import fs from 'node:fs'; import readline from 'node:readline';
const base = new URL('../../../../../third_party/Gigsy-round3/', import.meta.url);
const { load, LIMIT } = await import(new URL('scripts/round2/world.mjs', base).href);
const { PlutusVM } = await import(new URL('node_modules/scalus/scalus.js', base).href);
const costModel = JSON.parse(fs.readFileSync(new URL('scripts/round2/v3-costs.json', base), 'utf8'));
const vm = new PlutusVM({ plutusVersion: 'PlutusV3', protocolMajorVersion: 11, costModel, maxBudget: { memory: LIMIT.mem, steps: LIMIT.cpu } });
let ps = null, out = [];
for await (const l of readline.createInterface({ input: fs.createReadStream(process.argv[2]) })) {
  if (!ps) { ps = JSON.parse(l).map(load); continue; }
  out.push(ps.map((p) => { try { const r = vm.evaluateScript(p, [l]); return `${r.isSuccess ? 1 : 0},${r.budget.memory},${r.budget.steps}`; } catch (e) { return `threw ${String(e.message).slice(0, 60).replace(/[\s,]/g, '_')}`; } }).join(' '));
  if (out.length > 5000) { process.stdout.write(out.join('\n') + '\n'); out = []; }
}
process.stdout.write(out.join('\n') + '\n');
