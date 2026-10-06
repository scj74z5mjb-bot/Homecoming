// Pruebas del prototipo S2. Los textos de aviso son INVENTADOS (no hay muestras reales de SMS de bancos ticos).
import http from 'node:http';
import { writeFileSync } from 'node:fs';
import assert from 'node:assert/strict';
import { manejar, tiendaMemoria, parDesdeSemilla, abrir, sha, hex, filtrar } from './buzon.mjs';

const tienda = tiendaMemoria();
let ahora = Date.parse('2026-10-06T16:00:00Z');
const srv = http.createServer(async (rq, rs) => {          // adaptador mínimo: Node http -> Request/Response
  const chunks = []; for await (const c of rq) chunks.push(c);
  const req = new Request('http://localhost' + rq.url, { method: rq.method, headers: rq.headers, body: ['GET', 'HEAD'].includes(rq.method) ? undefined : Buffer.concat(chunks) });
  const r = await manejar(req, tienda, ahora, { maxItems: 5 });
  rs.writeHead(r.status, Object.fromEntries(r.headers)); rs.end(await r.text());
});
await new Promise(r => srv.listen(0, r));
const base = 'http://localhost:' + srv.address().port;
const resultados = [];
const ok = (nombre, cond, extra = '') => { assert.ok(cond, nombre + ' ' + extra); resultados.push('PASA   ' + nombre); };

// --- La app: semilla (en producción, HKDF de la clave de rescate) -> par X25519; tokens; registro ---
const semilla = crypto.getRandomValues(new Uint8Array(32));
const { priv, pubHex } = await parDesdeSemilla(semilla);
const id = hex(crypto.getRandomValues(new Uint8Array(16)));
const tokEscritura = hex(crypto.getRandomValues(new Uint8Array(16)));    // 32 hex: lo lleva el atajo
const tokLectura = hex(crypto.getRandomValues(new Uint8Array(32)));      // 64 hex: solo la app
let r = await fetch(`${base}/api/buzon/${id}`, { method: 'PUT', body: JSON.stringify({ pub: pubHex, rh: await sha(tokLectura), wh: await sha(tokEscritura) }) });
ok('registro del buzón (201)', r.status === 201);
r = await fetch(`${base}/api/buzon/${id}`, { method: 'PUT', body: JSON.stringify({ pub: pubHex, rh: await sha(tokLectura), wh: await sha(tokEscritura) }) });
ok('registrar otra vez el mismo buzón: 409', r.status === 409);

// --- El atajo: un POST con JSON a la dirección que lleva el código (id + token de escritura) ---
const codigo = id + tokEscritura;                                         // 64 hex: lo que la persona pega una vez
const post = (cod, cuerpo) => fetch(`${base}/api/aviso/${cod}`, { method: 'POST', headers: { 'content-type': 'application/json' }, body: typeof cuerpo === 'string' ? cuerpo : JSON.stringify(cuerpo) });

r = await post(codigo, { fuente: 'sms', remitente: 'BANCO-X', hora: '2026-10-06 10:15', texto: 'Recibiste ₡15.000 por SINPE Móvil de FULANO. Ref 123456. (texto inventado)' });
ok('SMS de SINPE (inventado): 201 y guardado', r.status === 201);
r = await post(codigo, { fuente: 'correo', remitente: 'notificacion@banco.example', hora: '2026-10-06 10:20', texto: 'Notificación de transacción TIENDA 06-10-2026 - 10:20 Monto: CRC 22,000.00 (inventado)' });
ok('correo de compra (inventado): 201', r.status === 201);
r = await post(codigo, { fuente: 'wallet', comercio: 'TIENDA', monto: '8500', hora: '2026-10-06 10:25' });
ok('Apple Pay (campos sueltos): 201', r.status === 201);

// --- Lo que debe fallar ---
r = await post(id + 'f'.repeat(32), { fuente: 'sms', texto: '₡1.000' });
ok('token de escritura equivocado: 401', r.status === 401);
r = await post('0'.repeat(64), { fuente: 'sms', texto: '₡1.000' });
ok('buzón que no existe: 401', r.status === 401);
r = await post(codigo, { fuente: 'sms', texto: 'Su código de verificación es 482913. No lo comparta. (inventado)' });
ok('código de seguridad sin monto: 202 y NO guardado', r.status === 202 && (await r.json()).guardado === false);
r = await post(codigo, { fuente: 'sms', texto: 'Código 482913 para confirmar la compra por ₡15.000 en TIENDA. (inventado)' });
ok('código de seguridad CON monto: 202 y NO guardado', r.status === 202);
r = await post(codigo, { fuente: 'sms', texto: 'Promoción: llevá 3 al precio de 2 hoy. (inventado)' });
ok('publicidad sin monto: 202 y NO guardado', r.status === 202);
r = await post(codigo, 'esto no es json');
ok('cuerpo que no es JSON: 400', r.status === 400);
r = await post(codigo, { fuente: 'sms', texto: '₡1.000 ' + 'x'.repeat(9000) });
ok('cuerpo de 9 KB: 413', r.status === 413);
r = await post(codigo, { fuente: 'voz', texto: '₡1.000' });
ok('fuente desconocida: 400', r.status === 400);
r = await fetch(`${base}/api/aviso/${codigo}`, { method: 'GET' });
ok('GET al buzón de escritura: 405 (el token de escritura no lee)', r.status === 405);
r = await fetch(`${base}/api/buzon/${id}`, { headers: { authorization: 'Bearer ' + tokEscritura.padEnd(64, '0') } });
ok('leer con el token de escritura: 401', r.status === 401);
r = await fetch(`${base}/api/buzon/${id}`);
ok('leer sin token: 401', r.status === 401);

// --- La app recoge, abre y borra ---
r = await fetch(`${base}/api/buzon/${id}`, { headers: { authorization: 'Bearer ' + tokLectura } });
const { items } = await r.json();
ok('la app ve 3 sobres', r.status === 200 && items.length === 3, JSON.stringify(items.map(x => x.n)));
const crudo = JSON.stringify(items);
ok('el sobre guardado no trae texto legible (ni «SINPE», ni «22,000», ni «TIENDA»)', !/SINPE|22,000|TIENDA|15\.000|FULANO/.test(crudo));
const guardado = JSON.stringify([...tienda.M.entries()].filter(([k]) => k.startsWith('a/')));
ok('lo guardado en la tienda tampoco', !/SINPE|22,000|TIENDA|15\.000|FULANO/.test(guardado));
const abiertos = [];
for (const s of items) abiertos.push(await abrir(priv, pubHex, id, s));
ok('con la llave correcta se abren los 3', abiertos.length === 3);
ok('el contenido volvió entero', abiertos.some(a => /₡15\.000 por SINPE/.test(a.t)) && abiertos.some(a => a.f === 'wallet' && a.m === '8500'));

// Caso que debe fallar: otra semilla no abre
const otra = await parDesdeSemilla(crypto.getRandomValues(new Uint8Array(32)));
let fallo = false; try { await abrir(otra.priv, otra.pubHex, id, items[0]); } catch { fallo = true; }
ok('con la llave de otro teléfono NO abre', fallo);
// Sobre alterado
const alterado = { ...items[0], ct: items[0].ct.slice(0, -2) + (items[0].ct.slice(-2) === '00' ? '01' : '00') };
fallo = false; try { await abrir(priv, pubHex, id, alterado); } catch { fallo = true; }
ok('un sobre alterado NO abre', fallo);
// Sobre pegado en el buzón de otra persona (AAD = id del buzón)
fallo = false; try { await abrir(priv, pubHex, 'f'.repeat(32), items[0]); } catch { fallo = true; }
ok('el mismo sobre presentado como de otro buzón NO abre', fallo);

for (const s of items) { const d = await fetch(`${base}/api/buzon/${id}/${s.n}`, { method: 'DELETE', headers: { authorization: 'Bearer ' + tokLectura } }); assert.equal(d.status, 204); }
r = await fetch(`${base}/api/buzon/${id}`, { headers: { authorization: 'Bearer ' + tokLectura } });
ok('después de borrar, el buzón queda vacío', (await r.json()).items.length === 0);

// Tope por buzón (en la prueba, 5)
let ult; for (let i = 0; i < 7; i++) ult = await post(codigo, { fuente: 'sms', texto: `₡${1000 + i} (inventado)` });
ok('buzón lleno: 429 (tope 5 en la prueba)', ult.status === 429);
// Vencimiento a 14 días
ahora += 15 * 24 * 3600 * 1000;
r = await fetch(`${base}/api/buzon/${id}`, { headers: { authorization: 'Bearer ' + tokLectura } });
ok('lo no recogido en 14 días se descarta', (await r.json()).items.length === 0);

// Filtro solo: tabla de casos inventados
const casos = [
  [{ fuente: 'sms', texto: 'Su clave dinámica es 123456' }, 'codigo'],
  [{ fuente: 'sms', texto: 'Tu PIN: 4455. ₡1.000' }, 'codigo'],
  [{ fuente: 'sms', texto: 'Recibiste ₡15.000 de MARIA' }, null],
  [{ fuente: 'sms', texto: 'Se debitó 4,000.00 Colones de su cuenta' }, null],
  [{ fuente: 'sms', texto: 'Hola, mañana pasamos' }, 'sin-monto'],
  [{ fuente: 'wallet', comercio: 'TIENDA', monto: '8500' }, null],
  [{ fuente: 'wallet', comercio: 'TIENDA' }, 'sin-monto'],
];
for (const [a, esperado] of casos) assert.equal(filtrar(a), esperado, JSON.stringify(a));
resultados.push('PASA   tabla del filtro (7 casos inventados)');

// Para la prueba en el navegador: un sobre fresco y la semilla
ahora = Date.parse('2026-10-06T16:00:00Z');
await post(codigo, { fuente: 'sms', remitente: 'BANCO-X', hora: '10:15', texto: 'Recibiste ₡15.000 por SINPE Móvil (inventado)' });
r = await fetch(`${base}/api/buzon/${id}`, { headers: { authorization: 'Bearer ' + tokLectura } });
const sobres = (await r.json()).items;
writeFileSync(new URL('./sobre.json', import.meta.url), JSON.stringify({ id, pubHex, semilla: hex(semilla), otraSemilla: hex(crypto.getRandomValues(new Uint8Array(32))), sobre: sobres[0] }));
console.log(resultados.join('\n'));
console.log('TOTAL', resultados.length, 'pruebas');
srv.close();
