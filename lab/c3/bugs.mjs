// bugs.mjs BUGS.json NAME FILE.hex..: replays the thread's accepted /bug transactions for NAME with the organiser's own rob(). Exit 1 if any answer is wrong, 2 if there's no bug to replay.
import fs from 'node:fs'; import { rob } from '../../third_party/Gigsy-round3/scripts/round3/judge.mjs';
const [, , bugs, name, ...files] = process.argv, list = JSON.parse(fs.readFileSync(bugs, 'utf8')).filter((b) => b.id === name); if (!list.length) { console.log(`no bugs for ${name}`); process.exit(2); }
let bad = 0; for (const f of files) for (const b of list) { const r = rob(name, fs.readFileSync(f, 'utf8').trim(), b.tx); console.log(`${f.split('/').slice(-2).join('/')}: should open ${r.should}, opened ${r.opened}, ${r.broke ? 'WRONG' : 'right'}`); if (r.broke) bad = 1; } process.exit(bad);
