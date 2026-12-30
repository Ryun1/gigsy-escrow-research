// Does the redeemer in the FINISHED transaction name the lock's real place, when the wallet is a mess of small and token-heavy coins?
import * as Old from '@lucid-evolution/lucid'; import * as New from 'lucid-judge';
import { createScalusEvaluator } from '@lucid-evolution/scalus-uplc';
import { FORMS, PARAMS, ADA } from './lib.mjs';
const { bountyDatum } = await import('../../third_party/Gigsy/src/utils/escrow.ts');
const N = +process.argv[2] || 40, rnd = (a, b) => a + Math.random() * (b - a);
for (const [lib, L, form, cfg, params] of [['app Lucid 0.4.27', Old, 'readable'], ['Lucid 0.8.9', New, 'compact', { evaluator: createScalusEvaluator({ protocolMajorVersion: 11 }) }, PARAMS]]) {
  const t = { right: 0, wrong: 0, notFirst: 0, refused: {} }, used = {};
  for (let i = 0; i < N; i++) {
    const { Emulator, Lucid, generateEmulatorAccount, paymentCredentialOf, validatorToAddress, Data } = L, script = FORMS[form];
    const pol = Array.from({ length: 30 }, (_, k) => (k + 16).toString(16).repeat(28) + '74');
    const p = generateEmulatorAccount({ lovelace: 400n * ADA, ...Object.fromEntries(pol.map((u) => [u, 100n])) }), q = generateEmulatorAccount({ lovelace: 5n * ADA }), em = new Emulator([p, q], params), lucid = await Lucid(em, 'Custom', cfg);
    lucid.selectWallet.fromSeed(p.seedPhrase); const at = validatorToAddress('Custom', script);
    const send = async (x) => { const h = await (await (await x.complete()).sign.withWallet().complete()).submit(); em.awaitBlock(1); return h; };
    const h = await send(lucid.newTx().pay.ToContract(at, { kind: 'inline', value: bountyDatum(paymentCredentialOf(p.address).hash, em.now() + 3_600_000) }, { lovelace: 100n * ADA }));
    const coins = []; for (let k = 0; k < 6; k++) { const n = (Math.random() < .5 ? 0 : 1), as = Object.fromEntries(pol.slice(k * 5, k * 5 + n).map((u) => [u, 1n])); const x = await send(lucid.newTx().pay.ToAddress(p.address, { lovelace: BigInt(Math.floor(rnd(1.0 + n * .16, 1.25 + n * .16) * 1e6)), ...as })); coins.push(x); }
    const all = await lucid.utxosAt(p.address), small = all.filter((u) => u.assets.lovelace < 4n * ADA); lucid.overrideUTxOs(small);
    const u = (await lucid.utxosAt(at)).find((x) => x.txHash === h);
    try {
      const done = (await lucid.newTx().collectFrom([u], { kind: 'self', makeRedeemer: (n) => Data.to(BigInt(n)) }).attach.SpendingValidator(script).pay.ToAddress(q.address, u.assets).addSigner(p.address).complete({ setCollateral: 1_000_000n })).toTransaction(), b = done.body();
      const ins = Array.from({ length: b.inputs().len() }, (_, j) => b.inputs().get(j)).map((x) => [x.transaction_id().to_hex(), Number(x.index())]).sort((a, c) => a[0] < c[0] ? -1 : a[0] > c[0] ? 1 : a[1] - c[1]);
      const place = ins.findIndex((x) => x[0] === u.txHash && x[1] === u.outputIndex), js = done.witness_set().redeemers().to_json(), got = Number((js.match(/"int(?:eger)?":\s*"?(\d+)/i) ?? js.match(/"Integer":\s*"?(\d+)/) ?? [])[1]);
      if (Number.isNaN(got)) { console.log(js.slice(0, 400)); process.exit(1); }
      place === got ? t.right++ : t.wrong++; used[ins.length - 1] = (used[ins.length - 1] ?? 0) + 1;
      if (b.outputs().get(0).address().to_bech32() !== q.address) t.notFirst++;
    } catch (e) { const w = String(e?.message ?? e).replace(/\s+/g, ' ').slice(0, 130); t.refused[w] = (t.refused[w] ?? 0) + 1; }
  }
  console.log(lib, form, JSON.stringify(t), 'coins used', JSON.stringify(used));
}
