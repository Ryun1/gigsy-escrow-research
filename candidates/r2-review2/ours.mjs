// The project's own attacks (scripts/challenge/our-attempts.mjs, unedited) and its fairness check, against the new contract.
// Their award/refund redeemers are translated: award -> the lock's position, refund -> past the end.
import { ATTEMPTS, NEAR_MISS } from '../../third_party/Gigsy/scripts/challenge/our-attempts.mjs';
import { broken } from '../../third_party/Gigsy/scripts/challenge/fair.mjs';
import * as App from '@lucid-evolution/lucid';
import { world, outcome, FORMS, ADA, L } from './lib.mjs';
const list = (l) => Array.from({ length: l?.len() ?? 0 }, (_, i) => l.get(i));
for (const [form, guard] of Object.entries(FORMS)) for (const how of ['translated', 'old redeemers']) {
  const n = {}; for (const [name, attack] of [...ATTEMPTS, NEAR_MISS]) {
    const w = await world(guard); const { chain, lucid, P, key } = w;
    const lock = await w.lock({ assets: { lovelace: 500n * ADA } }), otherLock = await w.lock(); w.as('thief');
    const a = { lucid, lock, otherLock, contract: guard, contractAddress: w.addr(guard), me: P.thief, poster: P.poster, builder: P.builder, deadline: w.deadline, wait: (ms) => chain.awaitSlot(Math.ceil(ms / 1000)),
      award: () => how === 'translated' ? w.pos() : App.Data.to(new App.Constr(0, [new App.Constr(0, [new App.Constr(0, [key('builder')]), new App.Constr(1, [])])])), refund: () => how === 'translated' ? w.past : App.Data.to(new App.Constr(1, [])) };
    if (/exact moment|after the deadline/.test(name)) { /* their clock allows 7 days, ours 2 */ }
    const o = await outcome(() => attack(a)); let v = o.r;
    if (o.r === 'open') { const b = o.d.toTransaction().body(), ins = list(b.inputs()).map((i) => `${i.transaction_id().to_hex()}#${i.index()}`); const s = b.validity_interval_start();
      v = broken({ signers: list(b.required_signers()).map((k) => k.to_hex()), spent: [lock, otherLock].filter((l) => ins.includes(`${l.txHash}#${l.outputIndex}`)).map((l) => ({ lovelace: l.assets.lovelace, creator: key('poster'), deadline: w.deadline })), outputs: list(b.outputs()).map((x) => ({ cred: L.paymentCredentialOf(x.address().to_bech32()).hash, lovelace: BigInt(x.amount().coin()) })), from: s === undefined ? null : Infinity }) ? 'BROKEN' : 'fair'; }
    n[v] = (n[v] ?? 0) + 1; if (v === 'setup' || v === 'BROKEN' || v === 'fair') console.log('  ', form, how, v, name, o.why ?? '');
  }
  console.log(form, how, JSON.stringify(n));
}
