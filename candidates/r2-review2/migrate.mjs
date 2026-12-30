// What happens to the app's existing escrow.ts calls once its plutus.json is the new contract, and to bounties locked before the swap. escrow.ts is unedited; the blueprint object is swapped in memory.
import * as App from '@lucid-evolution/lucid';
import bp from '../../third_party/Gigsy/src/bounty-contract/plutus.json';
import { FORMS } from './lib.mjs';
const E = await import('../../third_party/Gigsy/src/utils/escrow.ts');
const p = App.generateEmulatorAccount({ lovelace: 900_000_000n }), q = App.generateEmulatorAccount({ lovelace: 5_000_000n }), em = new App.Emulator([p, q]), lucid = await App.Lucid(em, 'Custom');
Date.now = () => em.now(); lucid.selectWallet.fromSeed(p.seedPhrase);
const t = async (n, f) => { try { await f(); em.awaitBlock(1); console.log('works  ', n); } catch (e) { console.log('fails  ', n, '|', (String(e?.message ?? e) + String(e?.cause ?? '')).replace(/\s+/g, ' ').slice(0, 170)); } };
const dl = em.now() + 3_600_000, before = await E.lockBountyFunds(lucid, p.address, 10, dl); em.awaitBlock(1);
const v = bp.validators.find((x) => x.title === 'escrow.escrow.spend'); v.compiledCode = FORMS.readable.script;
const after = await E.lockBountyFunds(lucid, p.address, 10, dl); em.awaitBlock(1); console.log('works   lock with the new contract');
await t('award a bounty locked before the swap', () => E.awardBounty(lucid, p.address, before.txHash, q.address));
await t('award a new bounty with the app code as it is', () => E.awardBounty(lucid, p.address, after.txHash, q.address));
em.awaitSlot(3600 + 120);
await t('refund a bounty locked before the swap', () => E.refundBounty(lucid, p.address, before.txHash));
await t('refund a new bounty with the app code as it is', () => E.refundBounty(lucid, p.address, after.txHash));
