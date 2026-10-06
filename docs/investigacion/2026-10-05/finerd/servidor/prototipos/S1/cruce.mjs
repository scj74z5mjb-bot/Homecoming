// Ayudante para la prueba de Chromium: Node sella o abre con lo que le pasa el navegador (JSON por stdin → JSON por stdout).
import nodeCrypto from 'node:crypto';
import { sellar, abrir, aB64, deB64 } from './sellado.mjs';
const e = JSON.parse(await new Promise(r => { let t = ''; process.stdin.on('data', d => t += d); process.stdin.on('end', () => r(t)); }));
if (e.op === 'sellar') { const s = await sellar(e.ver, deB64(e.pub), new TextEncoder().encode(e.texto), e.aad); console.log(JSON.stringify({ sobre: aB64(s) })); }
if (e.op === 'abrir-independiente') { // con node:crypto, sin WebCrypto ni sellado.mjs
  const sobre = Buffer.from(e.sobre, 'base64'), ver = sobre[0], largo = ver === 1 ? 65 : 32, ef = sobre.subarray(1, 1 + largo), ct = sobre.subarray(1 + largo), pub = Buffer.from(e.pub, 'base64');
  let secreto;
  if (ver === 1) { const c = nodeCrypto.createECDH('prime256v1'); c.setPrivateKey(Buffer.from(e.jwk.d, 'base64url')); secreto = c.computeSecret(ef); }
  else secreto = nodeCrypto.diffieHellman({ privateKey: nodeCrypto.createPrivateKey({ key: e.jwk, format: 'jwk' }), publicKey: nodeCrypto.createPublicKey({ key: { kty: 'OKP', crv: 'X25519', x: ef.toString('base64url') }, format: 'jwk' }) });
  const bits = Buffer.from(nodeCrypto.hkdfSync('sha256', secreto, Buffer.concat([ef, pub]), Buffer.from('homecoming-buzon-v1|' + (ver === 1 ? 'P-256' : 'X25519')), 44));
  const d = nodeCrypto.createDecipheriv('aes-256-gcm', bits.subarray(0, 32), bits.subarray(32), { authTagLength: 16 });
  d.setAAD(Buffer.from(e.aad)); d.setAuthTag(ct.subarray(ct.length - 16));
  try { console.log(JSON.stringify({ texto: Buffer.concat([d.update(ct.subarray(0, ct.length - 16)), d.final()]).toString() })); } catch (x) { console.log(JSON.stringify({ error: String(x.message) })); }
}
