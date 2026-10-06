// S4 · pruebas en Node 22: sellado (iii) con http_ece como lector independiente, servidor de avisos, reloj, VAPID. Uso: node prueba-node.mjs  (MUT=nombre para un fallo puesto a propósito)
import { randomBytes, createECDH } from 'node:crypto';
import ece from 'http_ece';
import { manejar, enviarVencidos, nuevoVapid, tiendaMemoria } from './avisos.mjs';
import { pushFalso } from './push-falso.mjs';
await import('./cifrado-push.js'); const H = globalThis.HCPush;
let ok = 0, mal = 0; const t = (n, c, x = '') => { if (c) { ok++; console.log('  ok  ' + n); } else { mal++; console.log('  MAL ' + n + ' ' + x); } };
const lanza = async (f) => { try { await f(); return false; } catch { return true; } };
const receptor = () => { const e = createECDH('prime256v1'); e.generateKeys(); const auth = randomBytes(16); return { e, auth: H.aB64u(auth), p256dh: H.aB64u(e.getPublicKey()) }; };
const abre = (cuerpo, r, auth) => ece.decrypt(Buffer.from(cuerpo), { version: 'aes128gcm', privateKey: r.e, authSecret: auth || r.auth }).toString();

console.log('== 1. Sellado (iii): lo que cierra WebCrypto lo abre http_ece');
const R = receptor(), TEXTO = JSON.stringify({ web_push: 8030, notification: { title: 'Tarjeta BAC', body: '¿Ya pagaste? ₡45 000 vence hoy', navigate: '/?pagar=3' } });
const sellado = await H.cifrarPush(TEXTO, R.p256dh, R.auth);
t('http_ece abre lo que cerró WebCrypto (texto con tildes, ₡ y JSON)', abre(sellado, R) === TEXTO);
t('con el secreto auth equivocado NO abre', await lanza(() => abre(sellado, R, H.aB64u(randomBytes(16)))));
t('con la llave privada de otro receptor NO abre', await lanza(() => abre(sellado, receptor(), R.auth)));
const abrieron = []; for (let i = 0; i < sellado.length; i++) { const x = Uint8Array.from(sellado); x[i] ^= 1; try { abre(x, R); abrieron.push(i); } catch {} }
console.log('  (posiciones que abren aunque se cambie 1 bit: ' + JSON.stringify(abrieron) + ')');
t(`un bit cambiado en cada una de las ${sellado.length} posiciones: solo abren las del tamaño de registro (16 a 19)`, abrieron.every(i => i >= 16 && i <= 19) && abrieron.length > 0, JSON.stringify(abrieron));
t('cambiar el bit en la sal, la llave efímera o el texto cerrado: nunca abre', [...Array(sellado.length).keys()].filter(i => i < 16 || i > 19).every(i => !abrieron.includes(i)));
t('cada aviso usa llave efímera y sal nuevas (dos sellados del mismo texto son distintos)', Buffer.compare(Buffer.from(sellado), Buffer.from(await H.cifrarPush(TEXTO, R.p256dh, R.auth))) !== 0);
t('largo máximo: 3.993 bytes pasan y abren', abre(await H.cifrarPush('a'.repeat(3993), R.p256dh, R.auth), R).length === 3993);
t('3.994 bytes: se rechaza antes de cifrar', await lanza(() => H.cifrarPush('a'.repeat(3994), R.p256dh, R.auth)));
t('3.993 sellados miden exactamente 4.096 bytes (el mínimo que debe aceptar un servicio de push)', (await H.cifrarPush('a'.repeat(3993), R.p256dh, R.auth)).length === 4096);
t('llave pública que no es un punto de la curva: se rechaza', await lanza(() => H.cifrarPush('x', H.aB64u(Uint8Array.from([4, ...randomBytes(64)])), R.auth)));
const conRelleno = await H.cifrarPush('hola', R.p256dh, R.auth, { relleno: 100 });
t('relleno: el sellado de «hola» con 100 bytes de relleno abre igual y pesa 100 más', abre(conRelleno, R) === 'hola' && conRelleno.length === (await H.cifrarPush('hola', R.p256dh, R.auth)).length + 100);

console.log('== 2. Servidor de avisos');
const vapid = await nuevoVapid(); vapid.sub = 'mailto:avisos@example.invalid';
const ps = await pushFalso(vapid.pub); const tienda = tiendaMemoria(); const cfg = { permitidos: [/^http:\/\/127\.0\.0\.1:/] };
const ID = randomBytes(16).toString('hex'), TOK = randomBytes(32).toString('hex'), AHORA = Date.UTC(2026, 9, 10, 14, 0, 0);   // 10 oct 2026, 8:00 en Costa Rica
const llamar = (m, ruta, tok, cuerpo, ahora = AHORA) => manejar(new Request('http://x' + ruta, { method: m, headers: tok ? { authorization: 'Bearer ' + tok } : {}, body: cuerpo === undefined ? undefined : JSON.stringify(cuerpo) }), tienda, ahora, cfg);
const estado = async (p) => (await p).status;
t('sin token: 401', await estado(llamar('PUT', '/api/avisos/' + ID, null, { ep: ps.ep() })) === 401);
t('registro con una dirección que no es de un servicio de push: 400', await estado(llamar('PUT', '/api/avisos/' + ID, TOK, { ep: 'https://169.254.169.254/latest/meta-data' })) === 400);
t('registro con http://localhost (fuera de la lista): 400', await estado(llamar('PUT', '/api/avisos/' + ID, TOK, { ep: 'http://localhost:8080/' })) === 400);
t('registro con una dirección de Apple: 201', await estado(llamar('PUT', '/api/avisos/' + ID, TOK, { ep: 'https://web.push.apple.com/QXYZ' })) === 201);
t('un token distinto no puede cambiar la dirección: 401', await estado(llamar('PUT', '/api/avisos/' + ID, randomBytes(32).toString('hex'), { ep: ps.ep() })) === 401);
t('registro con la dirección de prueba: 200', await estado(llamar('PUT', '/api/avisos/' + ID, TOK, { ep: ps.ep('uno') })) === 200);
t('más de 60 avisos en la cola: 400', await estado(llamar('PUT', `/api/avisos/${ID}/cola`, TOK, { items: Array.from({ length: 61 }, (_, n) => ({ n, a: AHORA })) })) === 400);
t('un aviso sellado de más de 4.096 bytes: 413', await estado(llamar('PUT', `/api/avisos/${ID}/cola`, TOK, { items: [{ n: 1, a: AHORA, c: Buffer.alloc(4097).toString('base64url') }] })) === 413);
t('un aviso con hora que no es número: 400', await estado(llamar('PUT', `/api/avisos/${ID}/cola`, TOK, { items: [{ n: 1, a: 'mañana' }] })) === 400);

const A1 = await H.cifrarPush(JSON.stringify({ web_push: 8030, notification: { title: 'Tarjeta BAC', body: '¿Ya pagaste? ₡45 000', navigate: '/?pagar=1' } }), R.p256dh, R.auth);
const A2 = await H.cifrarPush(JSON.stringify({ web_push: 8030, notification: { title: 'Préstamo del carro', body: '¿Ya pagaste? ₡120 000', navigate: '/?pagar=2' } }), R.p256dh, R.auth);
const cola = [
  { n: 1, a: AHORA, c: H.aB64u(A1), t: 86400 },                 // toca ya
  { n: 2, a: AHORA + 3600e3, c: H.aB64u(A2), t: 86400 },        // dentro de una hora
  { n: 3, a: AHORA, t: 3600 },                                  // sin contenido (formas i y ii)
  { n: 4, a: AHORA - 20 * 3600e3, t: 3600 },                    // de hace 20 horas: llegó muy tarde
];
t('el teléfono sube su cola: 200', await estado(llamar('PUT', `/api/avisos/${ID}/cola`, TOK, { items: cola })) === 200);
const guardado = JSON.stringify([...tienda.M.entries()]);
t('lo guardado NO contiene el texto («Tarjeta BAC», «45 000», «Préstamo»)', !/Tarjeta BAC|45 000|Préstamo|pagar=/.test(guardado));
t('CONTROL: el mismo detector SÍ ve el texto si se guarda en claro', /Tarjeta BAC/.test(JSON.stringify({ c: 'Tarjeta BAC' })));
t('lo guardado no trae las llaves p256dh ni auth del teléfono (el servidor nunca las recibió)', !guardado.includes(R.p256dh) && !guardado.includes(R.auth));

const enviar = (ahora, v = vapid) => { ps.estado.ahora = ahora; return enviarVencidos(tienda, ahora, { vapid: v }); };
let r = await enviar(AHORA);
t('a las 8:00: se mandan 2 (n=1 sellado y n=3 sin contenido); n=2 espera; n=4 se descarta por tardío', r.enviados === 2 && r.descartados === 1, JSON.stringify(r));
const rec1 = ps.recibidos.find(x => x.topic === 'hc1');
t('el servicio de push recibió bytes cerrados con firma VAPID válida (jws la verificó) y TTL 86400', rec1 && rec1.cuerpo.length === A1.length && rec1.ttl === '86400' && rec1.urgency === 'high', JSON.stringify(ps.recibidos.map(x => x.rechazado || x.topic)));
const j = JSON.parse(abre(rec1.cuerpo, R));
t('el «navegador» (http_ece) abre lo que llegó y es el aviso declarativo del teléfono', j.web_push === 8030 && j.notification.body.includes('45 000'));
t('el servicio de push NO vio el texto en claro', !rec1.cuerpo.toString('latin1').includes('Tarjeta') && !rec1.cuerpo.toString('utf8').includes('45 000'));
t('el aviso sin contenido llegó vacío (sin Content-Encoding)', ps.recibidos.find(x => x.topic === 'hc3').vacio === true);
t('el mismo JWT de VAPID sirve para los dos envíos de la corrida y para la siguiente hora (Apple pide no renovarlo más de una vez por hora)', new Set(ps.recibidos.filter(x => x.jwt).map(x => x.jwt)).size === 1);
r = await enviar(AHORA);
t('segunda corrida a la misma hora: no se repite nada', r.enviados === 0, JSON.stringify(r));
r = await enviar(AHORA + 3600e3);
t('una hora después: sale n=2', r.enviados === 1 && ps.recibidos.some(x => x.topic === 'hc2'), JSON.stringify(r));

console.log('== 3. Fallas del servicio de push');
await llamar('PUT', `/api/avisos/${ID}/cola`, TOK, { items: [{ n: 5, a: AHORA + 7200e3, t: 600 }] });
ps.estado.modo = 503; r = await enviar(AHORA + 7200e3);
t('503: no se pierde, queda para la próxima corrida', r.reintentar === 1 && (await tienda.list('dia/')).length === 1, JSON.stringify(r));
ps.estado.modo = 201; const antes = ps.recibidos.length; r = await enviar(AHORA + 7200e3 + 300e3);
t('al volver el servicio, se manda con el mismo Topic (si el primer intento sí llegó, el servicio junta los dos)', r.enviados === 1 && ps.recibidos.slice(antes).every(x => x.topic === 'hc5'));
await llamar('PUT', `/api/avisos/${ID}/cola`, TOK, { items: [{ n: 6, a: AHORA + 9000e3, t: 600 }] });
ps.estado.modo = 410; r = await enviar(AHORA + 9000e3);
t('410 (suscripción vencida): se borra el teléfono y su cola', r.dispositivos_borrados === 1 && !(await tienda.get('dev/' + ID)) && (await tienda.list('dia/')).length === 0, JSON.stringify(r));
ps.estado.modo = 201;
const ID2 = randomBytes(16).toString('hex'), TOK2 = randomBytes(32).toString('hex');
await llamar('PUT', '/api/avisos/' + ID2, TOK2, { ep: ps.ep('dos') }); await llamar('PUT', `/api/avisos/${ID2}/cola`, TOK2, { items: [{ n: 1, a: AHORA, t: 600 }] });
const otraLlave = await nuevoVapid(); const antes2 = ps.recibidos.length;
r = await enviar(AHORA, otraLlave);
t('llave VAPID equivocada: el servicio responde 403, nada se manda y el aviso NO se pierde', r.enviados === 0 && r.error_config === 1 && ps.recibidos.slice(antes2).every(x => x.rechazado === 'llave-distinta') && (await tienda.list('dia/')).length === 1, JSON.stringify(r));
t('borrar el teléfono borra todo lo suyo', await estado(llamar('DELETE', '/api/avisos/' + ID2, TOK2)) === 204 && (await tienda.get('dev/' + ID2)) === null && (await tienda.list('dia/')).length === 0);

console.log('== 4. Lo que el servidor sabe');
await llamar('PUT', '/api/avisos/' + ID, TOK, { ep: ps.ep('uno') }); await llamar('PUT', `/api/avisos/${ID}/cola`, TOK, { items: [{ n: 1, a: Date.UTC(2026, 9, 15, 14), c: H.aB64u(A1) }, { n: 2, a: Date.UTC(2026, 9, 30, 14), c: H.aB64u(A2) }] });
for (const [k, v] of tienda.M) { const o = JSON.parse(v); console.log('  ' + k.replace(ID, '<id>') + ' → ' + (o.ep ? 'dirección ' + new URL(o.ep).host + ', ' + (o.dias || []).length + ' días' : o.map(i => `aviso ${i.n} a las ${new Date(i.a).toISOString()} (${i.c ? Buffer.from(i.c, 'base64url').length + ' bytes cerrados' : 'sin contenido'})`).join('; '))); }
await ps.cerrar();
console.log(`\nresultado: ${ok} ok, ${mal} mal` + (process.env.MUT ? `  [MUT=${process.env.MUT}]` : '')); process.exit(mal ? 1 : 0);
