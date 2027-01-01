// official.mjs LEVEL FILE.hex: only the organiser's own judge, none of our tests.
import fs from 'node:fs';
const G = new URL('../../../../third_party/Gigsy-round3/scripts/', import.meta.url).href;
const { judge } = await import(`${G}round3/judge.mjs`);
let r; try { r = judge(process.argv[2], fs.readFileSync(process.argv[3], 'utf8').trim()); } catch (e) { r = { ok: false, why: e.message }; }
console.log(process.argv[3].split('/').pop(), JSON.stringify(r).slice(0, 400));
