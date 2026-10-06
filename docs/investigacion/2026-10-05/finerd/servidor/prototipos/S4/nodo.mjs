// Ayudante de Node para la prueba del navegador. gen | abrir | cifrar-webpush. Lee JSON de stdin, escribe JSON en stdout.
import { createECDH, randomBytes } from 'node:crypto'; import ece from 'http_ece'; import webpush from 'web-push';
const b64u = (b) => Buffer.from(b).toString('base64url'); const [, , cmd] = process.argv;
let entrada = ''; for await (const c of process.stdin) entrada += c; const i = entrada ? JSON.parse(entrada) : {};
if (cmd === 'gen') { const e = createECDH('prime256v1'); e.generateKeys(); console.log(JSON.stringify({ priv: b64u(e.getPrivateKey()), p256dh: b64u(e.getPublicKey()), auth: b64u(randomBytes(16)) })); }
else if (cmd === 'abrir') {
  const e = createECDH('prime256v1'); e.setPrivateKey(Buffer.from(i.priv, 'base64url'));
  try { console.log(JSON.stringify({ ok: ece.decrypt(Buffer.from(i.cuerpo, 'base64url'), { version: 'aes128gcm', privateKey: e, authSecret: i.auth }).toString() })); } catch (x) { console.log(JSON.stringify({ error: x.message })); }
} else if (cmd === 'cifrar-webpush') {   // la biblioteca de referencia (web-push) cierra un aviso para una suscripción cuyas llaves vive en el navegador
  const d = webpush.generateRequestDetails({ endpoint: 'https://web.push.apple.com/x', keys: { p256dh: i.p256dh, auth: i.auth } }, i.texto, { TTL: 60 });
  console.log(JSON.stringify({ cuerpo: b64u(d.body), cabeceras: d.headers }));
}
