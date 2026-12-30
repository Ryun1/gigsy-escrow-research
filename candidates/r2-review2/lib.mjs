// Practice chain for the second review. PV11 cost model and evaluator, as the project's own judge uses.
import fs from 'node:fs';
import * as L from 'lucid-judge';
import { createScalusEvaluator } from '@lucid-evolution/scalus-uplc';
export { L };
const { Constr, Data, Emulator, Lucid, PROTOCOL_PARAMETERS_DEFAULT, credentialToAddress, generateEmulatorAccount, paymentCredentialOf, stakeCredentialOf, validatorToAddress } = L;
const G = new URL('../../third_party/Gigsy/', import.meta.url);
const V3 = JSON.parse(fs.readFileSync(new URL('scripts/cheaper/v3-costs.json', G), 'utf8'));
export const PARAMS = { ...PROTOCOL_PARAMETERS_DEFAULT, maxTxExMem: 16_500_000n, costModels: { ...PROTOCOL_PARAMETERS_DEFAULT.costModels, PlutusV3: V3 } };
export const ADA = 1_000_000n, HOUR = 3_600_000, TOKEN = 'ab'.repeat(28) + '746f6b656e';
const hex = (f) => fs.readFileSync(new URL(f, import.meta.url), 'utf8').trim();
export const FORMS = { readable: { type: 'PlutusV3', script: hex('../r2-review/fixed-readable.hex') }, compact: { type: 'PlutusV3', script: hex('../r2-review/fixed.hex') } };
export const R1 = { type: 'PlutusV3', script: JSON.parse(fs.readFileSync(new URL('src/bounty-contract/plutus.json', G), 'utf8')).validators.find((v) => v.title === 'escrow.escrow.spend').compiledCode };
export const PAST = 9999n;
export const world = async (guard, extra = {}) => {
  const P = Object.fromEntries(['poster', 'builder', 'thief'].map((p) => [p, generateEmulatorAccount({ lovelace: 50_000n * ADA, [TOKEN]: 1000n })]));
  const chain = new Emulator([...Object.values(P), ...(extra.accounts ?? [])], PARAMS); chain.time = 1_800_000_000_000;
  const lucid = await Lucid(chain, 'Custom', { evaluator: createScalusEvaluator({ protocolMajorVersion: extra.pv ?? 11 }) });
  const w = { P, chain, lucid, guard, addr: (v) => validatorToAddress('Custom', v), key: (p) => paymentCredentialOf(P[p].address).hash, stake: (p) => stakeCredentialOf(P[p].address).hash };
  w.deadline = chain.now() + 48 * HOUR;
  w.as = (p) => lucid.selectWallet.fromSeed(P[p].seedPhrase);
  w.submit = async (tx, signers = []) => { let s = (await tx.complete()).sign.withWallet(); for (const p of signers) s = s.sign.withPrivateKey(L.walletFromSeed(P[p].seedPhrase, { network: 'Custom' }).paymentKey); const h = await (await s.complete()).submit(); chain.awaitBlock(1); return h; };
  w.datum = (o = {}) => Data.to(new Constr(0, [o.creator ?? w.key('poster'), BigInt(o.deadline ?? w.deadline)]));
  w.lock = async (o = {}) => {
    w.as('poster'); const g = o.guard ?? guard, a = o.address ?? w.addr(g);
    const h = await w.submit(lucid.newTx().pay.ToAddressWithData(a, o.none ? undefined : { kind: o.kind ?? 'inline', value: o.datum ?? w.datum(o) }, o.assets ?? { lovelace: 100n * ADA }));
    return (await lucid.utxosAt(a)).find((u) => u.txHash === h);
  };
  w.pos = (d = 0) => ({ kind: 'self', makeRedeemer: (i) => Data.to(BigInt(i) + BigInt(d)) });
  w.past = Data.to(PAST);
  w.spend = (u, red = w.pos()) => lucid.newTx().collectFrom([u], red).attach.SpendingValidator(guard);
  w.keyAddr = (h, st) => credentialToAddress('Custom', { type: 'Key', hash: h }, st);
  return w;
};
/** 'open', 'refused' (a script said no) or 'setup: why' */
export const outcome = async (make) => {
  try { const t = await make(); const d = t.complete && !t.toTransaction ? await t.complete() : t; return { r: 'open', d }; }
  catch (e) { const why = String(e?.message ?? e) + ' ' + String(e?.cause?.message ?? ''); return { r: /\b\w+\[\d+\] failed|failed script execution/i.test(why) ? 'refused' : 'setup', why: why.slice(0, 260) }; }
};
