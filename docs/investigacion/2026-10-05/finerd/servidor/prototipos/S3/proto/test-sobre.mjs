import assert from 'node:assert/strict';
import { nuevoPar, sellar, abrir } from './sobre.mjs';
const A = await nuevoPar(), B = await nuevoPar();
const msg = 'Monto: CRC 22,000.00 — ñandú ₡';
const s = await sellar(A.pub, msg, 'buzon1/c1');
assert.equal(await abrir(A.priv, s, 'buzon1/c1'), msg);                       // la llave correcta abre
await assert.rejects(abrir(B.priv, s, 'buzon1/c1'));                          // otra llave NO abre
await assert.rejects(abrir(A.priv, s, 'buzon2/c1'));                          // movido a otro buzón NO abre (AAD)
const t = { ...s, ct: s.ct.slice(0, -4) + (s.ct.endsWith('AAAA') ? 'BBBB' : 'AAAA') };
await assert.rejects(abrir(A.priv, t, 'buzon1/c1'));                          // un bit cambiado NO abre
assert.ok(!JSON.stringify(s).includes('22,000'));                             // el sobre no trae el texto
const s2 = await sellar(A.pub, msg, 'buzon1/c1'); assert.notEqual(s.ct, s2.ct); // dos sellos del mismo texto son distintos
console.log('OK test-sobre: abre con la llave, y 4 casos que deben fallar fallan');
