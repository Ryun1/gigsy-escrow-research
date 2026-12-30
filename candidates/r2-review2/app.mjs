// The app's own awardBounty/refundBounty with only the redeemer and script swapped, on the app's own Lucid (0.4.27) and default evaluator, then on 0.8.9.
import * as Old from '@lucid-evolution/lucid';
import * as New from 'lucid-judge';
import { createScalusEvaluator } from '@lucid-evolution/scalus-uplc';
import { FORMS, PARAMS, ADA } from './lib.mjs';
const { bountyDatum } = await import('../../third_party/Gigsy/src/utils/escrow.ts');
for (const [lib, L, cfg, params] of [['app Lucid 0.4.27, default evaluator', Old, undefined, undefined], ['app Lucid 0.4.27, default evaluator, PV11 costs', Old, undefined, { ...Old.PROTOCOL_PARAMETERS_DEFAULT, costModels: PARAMS.costModels }], ['Lucid 0.8.9, default evaluator', New, undefined, PARAMS], ['Lucid 0.8.9, Scalus PV10', New, { evaluator: createScalusEvaluator({ protocolMajorVersion: 10 }) }, PARAMS], ['Lucid 0.8.9, Scalus PV11', New, { evaluator: createScalusEvaluator({ protocolMajorVersion: 11 }) }, PARAMS]])
  for (const [form, script] of Object.entries(FORMS)) for (const kind of ['award', 'refund']) {
    const { Emulator, Lucid, generateEmulatorAccount, paymentCredentialOf, validatorToAddress, Data } = L; let ok = 0, why = '';
    for (let i = 0; i < 6; i++) try {
      const p = generateEmulatorAccount({ lovelace: 500n * ADA }), q = generateEmulatorAccount({ lovelace: 5n * ADA }), em = new Emulator([p, q], params), lucid = await Lucid(em, 'Custom', cfg);
      lucid.selectWallet.fromSeed(p.seedPhrase); const at = validatorToAddress('Custom', script), dl = em.now() + 3_600_000;
      const send = async (t) => { const h = await (await (await t.complete()).sign.withWallet().complete()).submit(); em.awaitBlock(1); return h; };
      for (let k = 0; k < 3; k++) await send(lucid.newTx().pay.ToAddress(p.address, { lovelace: 30n * ADA }));
      const h = await send(lucid.newTx().pay.ToContract(at, { kind: 'inline', value: bountyDatum(paymentCredentialOf(p.address).hash, dl) }, { lovelace: 100n * ADA }));
      const u = (await lucid.utxosAt(at)).find((x) => x.txHash === h);
      if (kind === 'award') await send(lucid.newTx().collectFrom([u], { kind: 'self', makeRedeemer: (n) => Data.to(BigInt(n)) }).attach.SpendingValidator(script).pay.ToAddress(q.address, u.assets).addSigner(p.address));
      else { em.awaitSlot(3600 + 120); await send(lucid.newTx().collectFrom([u], Data.to(9999n)).attach.SpendingValidator(script).pay.ToAddress(p.address, { lovelace: u.assets.lovelace }).addSigner(p.address).validFrom(Math.max(dl + 1000, em.now() - 30_000))); }
      ok++;
    } catch (e) { why = (String(e?.message ?? e) + ' ' + String(e?.cause ?? '')).replace(/\s+/g, ' ').slice(0, 230); }
    console.log(`${lib} | ${form} ${kind}: ${ok}/6 ${why}`);
  }
