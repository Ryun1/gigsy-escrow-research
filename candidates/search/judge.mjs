import fs from 'node:fs';
const { judgeApart } = await import(process.cwd() + '/scripts/cheaper/entry.mjs');
console.log(JSON.stringify(await judgeApart(fs.readFileSync(process.argv[2], 'utf8').trim(), 600000)));
