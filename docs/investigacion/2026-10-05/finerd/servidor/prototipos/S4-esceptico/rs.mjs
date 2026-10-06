import { createRequire } from 'node:module';
const req = createRequire('/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/servidor-proto/S4/package.json');
const ece = req('http_ece');
import { randomBytes, createECDH } from 'node:crypto';
await import('/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/servidor-proto/S4/cifrado-push.js'); const H = globalThis.HCPush;
const e = createECDH('prime256v1'); e.generateKeys(); const auth = H.aB64u(randomBytes(16));
for (const largo of [20, 3993]) {
const s = await H.cifrarPush('a'.repeat(largo), H.aB64u(e.getPublicKey()), auth);
const res = [];
for (let i = 16; i <= 19; i++) for (let b = 0; b < 8; b++) { const x = Buffer.from(s); x[i] ^= (1 << b); let r; try { r = ece.decrypt(x, { version: 'aes128gcm', privateKey: e, authSecret: auth }).toString() === 'a'.repeat(largo) ? 'abre' : 'distinto'; } catch (err) { r = 'NO:' + err.message.slice(0,40); } res.push(`${i}.${b}=${x.readUInt32BE(16)}:${r}`); }
console.log('largo', largo, 'sellado', s.length); console.log(res.filter(r=>!r.includes(':abre')).join('\n'));
console.log('abren', res.filter(r=>r.includes(':abre')).length, 'de 32');
}
