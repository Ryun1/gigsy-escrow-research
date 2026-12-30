// stdin lines: name scriptHex [argCborHex..]; runs each on the judge's Scalus at protocol version 11 with the judge's costs
import fs from 'node:fs';
const G=new URL('../../third_party/Gigsy/',import.meta.url);
const s=await import(new URL('node_modules/scalus/scalus.js',G));
const cm=JSON.parse(fs.readFileSync(new URL('scripts/cheaper/v3-costs.json',G),'utf8'));
const vm=new s.PlutusVM({plutusVersion:'PlutusV3',protocolMajorVersion:11,costModel:cm});
for (const l of fs.readFileSync(0,'utf8').split('\n').filter(Boolean)){
  const [name,hex,...args]=l.split(' ');
  try{const r=vm.evaluateScript(hex,args);console.log(JSON.stringify([name,r.isSuccess,Number(r.budget.memory),Number(r.budget.steps),r.error?.message??'']));}
  catch(e){console.log(JSON.stringify([name,null,0,0,'THROW '+String(e.message).slice(0,160)]));}
}
