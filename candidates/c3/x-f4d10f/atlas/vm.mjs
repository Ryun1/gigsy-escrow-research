// stdin: JSON list of {hex, args:[cbor hex]}; stdout: JSON list of {ok, mem, cpu, why}. The judge's own machine (scalus, protocol 11, V3 costs).
import fs from 'node:fs'; import { createRequire } from 'node:module';
const R = new URL('../../../../third_party/Gigsy-round3/', import.meta.url);
const { PlutusVM, Program } = await import(new URL('node_modules/scalus/scalus.js', R).href);
const costs = JSON.parse(fs.readFileSync(new URL('scripts/round2/v3-costs.json', R), 'utf8'));
const vm = new PlutusVM({ plutusVersion: 'PlutusV3', protocolMajorVersion: 11, costModel: costs, maxBudget: { memory: 16_500_000n, steps: 10_000_000_000n } });
const out = JSON.parse(fs.readFileSync(0, 'utf8')).map(({ hex, args }) => { try { const r = vm.evaluateScript(new Program(hex), args); return { ok: r.isSuccess, mem: Number(r.budget.memory), cpu: Number(r.budget.steps), why: r.isSuccess ? undefined : String(r.error?.message ?? r.error ?? JSON.stringify(r, (k, v) => typeof v === 'bigint' ? String(v) : v)).slice(0, 200) }; } catch (e) { return { ok: false, threw: true, why: String(e.message ?? e).slice(0, 200) }; } });
console.log(JSON.stringify(out));
