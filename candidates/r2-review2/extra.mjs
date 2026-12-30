// Cases submitted to the chain end to end, and the ones comparing with the contract Gigsy runs today.
import { world, outcome, FORMS, R1, ADA, L } from './lib.mjs';
const { Data, Constr } = L, W = 100n * ADA;
for (const [form, g] of Object.entries({ ...FORMS, today: R1 })) {
  const old = form === 'today', w = await world(g), { lucid, P, key, chain } = w, a = await w.lock(), b = await w.lock();
  const addrData = (u) => { const d = L.getAddressDetails(u), c = (x) => new Constr(x.type === 'Key' ? 0 : 1, [x.hash]); return new Constr(0, [c(d.paymentCredential), d.stakeCredential ? new Constr(0, [new Constr(0, [c(d.stakeCredential)])]) : new Constr(1, [])]); };
  const awardR = (to) => old ? Data.to(new Constr(0, [addrData(to)])) : w.pos(), refundR = old ? Data.to(new Constr(1, [])) : w.past;
  const bal = async (p) => (await lucid.utxosAt(P[p].address)).reduce((n, u) => n + u.assets.lovelace, 0n), B = P.builder.address;
  const sub = async (n, f, signers) => { try { await w.submit(await f(), signers); console.log(form, '| submitted |', n); return true; } catch (e) { console.log(form, '| refused   |', n, /failed/.test(String(e?.message)) ? '' : String(e?.message ?? e).slice(0, 160)); return false; } };
  w.as('poster');
  const nat = L.scriptFromNative({ type: 'sig', keyHash: key('builder') }), multi = L.validatorToAddress('Custom', nat);
  await sub("honest award to the builder's multisig (a script address)", () => w.spend(b, awardR(multi)).pay.ToAddress(multi, { lovelace: W }).addSignerKey(key('poster')));
  // near miss: builder's own coin funds the payout, builder signs
  const coin = (await lucid.utxosAt(B))[0], before = await bal('builder');
  if (await sub("KNOWN: builder's own ADA funds the payout and the builder signs", () => w.spend(a, awardR(B)).collectFrom([coin]).pay.ToAddress(B, old ? coin.assets : { lovelace: W }).pay.ToAddress(old ? P.poster.address : B, old ? { lovelace: W } : { ...coin.assets, lovelace: coin.assets.lovelace - W }).addSignerKey(key('poster')), ['builder'])) console.log('     builder ends', (await bal('builder')) - before, 'lovelace better off');
  const c = await w.lock(), p0 = await bal('poster'); chain.awaitSlot(49 * 3600);
  if (await sub('refund after the deadline', () => w.spend(c, refundR).addSignerKey(key('poster')).validFrom(w.deadline + 1000))) console.log('     poster gets back', (await bal('poster')) - p0);
}
