import fs from 'node:fs';
const { load, run, LIMIT, build, contexts } = await import(new URL('../../third_party/Gigsy-round2/scripts/round2/world.mjs', import.meta.url));
import { createRequire } from 'node:module';
const w = await import(new URL('../../third_party/Gigsy-round2/node_modules/scalus/scalus.js', import.meta.url)).catch(()=>null);
const cm=JSON.parse(fs.readFileSync(new URL('../../third_party/Gigsy-round2/scripts/round2/v3-costs.json', import.meta.url),'utf8'));
const vm=new w.PlutusVM({plutusVersion:'PlutusV3',protocolMajorVersion:11,costModel:cm,maxBudget:{memory:LIMIT.mem,steps:LIMIT.cpu}});
for(const f of process.argv.slice(2)){const p=load(fs.readFileSync(f,'utf8').trim());const t=performance.now();let r,n=0;do{try{r=vm.evaluateScript(p,['01'])}catch(e){r={isSuccess:'THROW '+e.message,budget:{}}}n++}while(performance.now()-t<1500&&n<200);
 console.log(f.split('/').pop(),r.isSuccess,String(r.budget.memory),String(r.budget.steps),(r.error?.message??'').slice(0,90),((performance.now()-t)/n).toFixed(1)+' ms');}
