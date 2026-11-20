// Spec 6v8.49 (respaldo en la beta, solo tu teléfono), puntos 1 y 2 a, b, d, e: el servidor de la bóveda, sin navegador ni red.
// Correr desde pruebas/: node v8/boveda49.mjs   (la parte de la función necesita node_modules con @netlify/blobs en la raíz del repo)
// BOVEDA=ruta prueba otro servidor/boveda.mjs (la versión de antes, 4e03d6da, tiene que fallar). MUTANTE=1 quita la lectura de
// confirmación de 2 a; MUTANTE=2 quita la respuesta repetida de 2 b; MUTANTE=3 deja los códigos abiertos; MUTANTE=4 leer no cuenta como uso;
// MUTANTE=5 no borra lo viejo (2 h); MUTANTE=6 no borra lo marcado por «Borrar todo», 7 corre la fecha al marcar otra vez y 8 deja la
// marca al subir (2 g). Revisión 20 nov: MUTANTE=9 borra sin leer otra vez (R6), 10 un error corta la limpieza (R7), 11 marcar no
// escribe u (R7), 12 la limpieza del primer pedido falla sin rastro (R5), 16 la borra el día b (R4, entre 7 y 8 días), 13 la función programada limpia solo «boveda» (R3), 14 sin el try por
// bóveda en la función y 15 con su catch mudo (H7 de Revisión).
// Sale con 1 si algo falla.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const aqui = path.dirname(fileURLToPath(import.meta.url)), raiz = path.resolve(aqui, '..', '..');
let fuente = fs.readFileSync(process.env.BOVEDA || path.join(raiz, 'servidor', 'boveda.mjs'), 'utf8');
const M = process.env.MUTANTE || '';
function cambia(a, b) { if (!fuente.includes(a)) throw new Error('MUTANTE ' + M + ': no encuentro ' + a); fuente = fuente.replace(a, b); }
if (M === '1') cambia('const c = await tienda.get(clave);', 'return true; const c = await tienda.get(clave);');
if (M === '2') cambia('if (x) return json({ ver: x.ver });', '');
if (M === '3') cambia("if (!op.codigos) return json({ error: 'ruta' }, 404);", '');
if (M === '4') cambia('if (r.data.u !== hoy) { try {', 'if (false) { try {');
if (M === '5') cambia('if (r.data.u < limite) { await borrar(k, r); continue; }', '');
if (M === '6') cambia('if (r.data.b && r.data.b <= hoy) await borrar(k, r);', '');
if (M === '16') cambia('(DIAS_BORRAR + 1) * 864e5', 'DIAS_BORRAR * 864e5');   // la regla de antes de R4: b = hoy + 8 y se borra ese día, entre 7 y 8 días
if (M === '18') cambia('return json(r.data.b ? { ver: r.data.ver, ct: r.data.ct, iv: r.data.iv, b: r.data.b } :', 'return json(false ? 0 :');   // el GET no contesta b (H8)
if (M === '17') cambia('r.data.b <= hoy', 'r.data.b < hoy');   // un día tarde: entre 9 y 10 días, y b ya no es el día en que se borra
if (M === '9') cambia('const c = await tienda.get(k); if (c && c.etag === r.etag) { await tienda.del(k); borrados++; }', 'await tienda.del(k); borrados++;');
if (M === '10') cambia('    } catch (e) { errores++; }\n  }\n  for (const k of await tienda.list(\'p/\'))', '    } finally {}\n  }\n  for (const k of await tienda.list(\'p/\'))');
if (M === '11') cambia('{ ...r.data, b, u: hoy }', '{ ...r.data, b }');
if (M === '12') cambia("catch (e) { console.error('limpieza del respaldo: falló (' + (e && e.name) + ')'); }", 'catch (e) {}');
if (M === '7') cambia('if (r.data.b) return json({ b: r.data.b });', '');
if (M === '8') cambia('const w = await tienda.set(clave, { h, ver, ct: o.ct, iv: o.iv, u: hoy, ...conIds(ver) }', 'const w = await tienda.set(clave, { ...r.data, h, ver, ct: o.ct, iv: o.iv, u: hoy, ...conIds(ver) }');
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'boveda49-'));
fs.writeFileSync(path.join(tmp, 'boveda.mjs'), fuente);
const { manejar, tiendaMemoria, limpiar, _olvidarDia } = await import(pathToFileURL(path.join(tmp, 'boveda.mjs')).href);

const ID = '0123456789abcdef0123456789abcdef', TOK = 'ab'.repeat(32), W1 = 'c'.repeat(32), W2 = 'd'.repeat(32);
const URLV = 'https://x.netlify.app/api/sync/v/' + ID, URLP = 'https://x.netlify.app/api/sync/p/' + ID;
const pedir = (m, u, cuerpo, tok = TOK) => new Request(u, { method: m, headers: tok ? { authorization: 'Bearer ' + tok } : {}, body: cuerpo ? JSON.stringify(cuerpo) : undefined });
const paquete = (extra = {}) => ({ ct: 'Y2VycmFkbw==', iv: 'aXY=', ...extra });
async function res(r) { const t = await r.text(); return { s: r.status, b: t ? JSON.parse(t) : null }; }

// Tiendas que mienten como @netlify/blobs 11.1.1 ante un 5xx/403/409: {modified:true} sin escribir (srv-1, hallazgo 4).
function mentirosa(modo) {
  const T = tiendaMemoria();
  return { ...T, async set(k, d, c) {
    if (modo === 'sin-etag') return { modified: true, etag: '' };                  // no vino el encabezado etag
    if (modo === 'etag-falso') return { modified: true, etag: 'e-falso' };         // etag que no quedó guardado
    return T.set(k, d, c);
  } };
}

const fallas = [], salida = {};
async function caso(n, f) { try { await f(); salida[n] = 'ok'; } catch (e) { salida[n] = 'FALLA: ' + String(e.message).split('\n')[0]; fallas.push(n); } }

// ---- 2 a: una escritura vale solo si se confirma
for (const modo of ['sin-etag', 'etag-falso']) {
  await caso(`2a crear con tienda ${modo} da 409`, async () => {
    const T = mentirosa(modo), r = await res(await manejar(pedir('PUT', URLV, paquete()), T));
    assert.equal(r.s, 409, 'dijo ' + r.s + ' sin guardar nada');
    assert.equal(T.M.size, 0);
  });
  await caso(`2a cambiar con tienda ${modo} da 409`, async () => {
    const T = mentirosa(modo);
    const buena = tiendaMemoria();
    assert.equal((await res(await manejar(pedir('PUT', URLV, paquete()), buena))).s, 200);
    for (const [k, v] of buena.M) T.M.set(k, v);                                  // la bóveda ya existe con ver 1
    const r = await res(await manejar(pedir('PUT', URLV, paquete({ base: 1 })), T));
    assert.equal(r.s, 409, 'dijo ' + r.s + ' sin guardar nada');
    assert.equal(JSON.parse(T.M.get('v/' + ID).d).ver, 1);
  });
}
await caso('2a dos PUT con la misma base: un 200 y un 409', async () => {
  const T = tiendaMemoria();
  assert.equal((await res(await manejar(pedir('PUT', URLV, paquete()), T))).s, 200);
  const a = await res(await manejar(pedir('PUT', URLV, paquete({ base: 1, w: W1 })), T));
  const b = await res(await manejar(pedir('PUT', URLV, paquete({ base: 1, w: W2 })), T));
  assert.deepEqual([a.s, b.s], [200, 409]);
  assert.deepEqual([a.b.ver, b.b.ver], [2, 2]);
});
await caso('2a con la tienda buena todo sigue igual (control)', async () => {
  const T = tiendaMemoria();
  assert.deepEqual(await res(await manejar(pedir('PUT', URLV, paquete()), T)), { s: 200, b: { ver: 1 } });
  assert.deepEqual(await res(await manejar(pedir('PUT', URLV, paquete({ base: 1 })), T)), { s: 200, b: { ver: 2 } });
  const g = await res(await manejar(pedir('GET', URLV), T));
  assert.equal(g.s, 200); assert.equal(g.b.ver, 2);
  assert.equal((await res(await manejar(pedir('GET', URLV, null, 'ff'.repeat(32)), T))).s, 401);
});

// ---- 2 b: la misma subida dos veces no cuenta dos veces
await caso('2b repetir un PUT (respuesta perdida) contesta lo mismo y no sube la versión', async () => {
  const T = tiendaMemoria();
  await manejar(pedir('PUT', URLV, paquete()), T);
  const a = await res(await manejar(pedir('PUT', URLV, paquete({ base: 1, w: W1 })), T));
  const b = await res(await manejar(pedir('PUT', URLV, paquete({ base: 1, w: W1 })), T));
  assert.deepEqual(a, { s: 200, b: { ver: 2 } });
  assert.deepEqual(b, { s: 200, b: { ver: 2 } }, 'la repetida dijo ' + JSON.stringify(b));
  assert.equal(JSON.parse(T.M.get('v/' + ID).d).ver, 2);
});
await caso('2b repetir el PUT que creó la bóveda', async () => {
  const T = tiendaMemoria();
  const a = await res(await manejar(pedir('PUT', URLV, paquete({ w: W1 })), T));
  const b = await res(await manejar(pedir('PUT', URLV, paquete({ w: W1 })), T));
  assert.deepEqual([a, b], [{ s: 200, b: { ver: 1 } }, { s: 200, b: { ver: 1 } }]);
});
await caso('2b otro id con la base vieja sí es un cambio (409)', async () => {
  const T = tiendaMemoria();
  await manejar(pedir('PUT', URLV, paquete({ w: W1 })), T);
  await manejar(pedir('PUT', URLV, paquete({ base: 1, w: W2 })), T);
  assert.equal((await res(await manejar(pedir('PUT', URLV, paquete({ base: 1, w: 'e'.repeat(32) })), T))).s, 409);
});
await caso('2b recuerda las últimas 8 subidas', async () => {
  const T = tiendaMemoria();
  await manejar(pedir('PUT', URLV, paquete({ w: '0'.repeat(32) })), T);
  for (let i = 1; i <= 9; i++) await manejar(pedir('PUT', URLV, paquete({ base: i, w: (i.toString(16)).repeat(32) })), T);
  const ws = JSON.parse(T.M.get('v/' + ID).d).ws;
  assert.equal(ws.length, 8);
  assert.deepEqual(ws.map(x => x.ver), [3, 4, 5, 6, 7, 8, 9, 10]);
});
await caso('2b con otra clave no se entera de las subidas (401)', async () => {
  const T = tiendaMemoria();
  await manejar(pedir('PUT', URLV, paquete({ w: W1 })), T);
  assert.equal((await res(await manejar(pedir('PUT', URLV, paquete({ w: W1 }), 'ff'.repeat(32)), T))).s, 401);
});

// ---- 2 e: sin códigos en la beta
await caso('2e PUT y GET de un código dan 404 y no tocan la tienda', async () => {
  const T = tiendaMemoria();
  const a = await res(await manejar(pedir('PUT', URLP, paquete(), null), T));
  const b = await res(await manejar(pedir('GET', URLP, null, null), T));
  assert.deepEqual([a.s, b.s], [404, 404]);
  assert.deepEqual([...T.M.keys()].filter(k => !k.startsWith('l/')), []);
});
await caso('2e con op.codigos siguen como antes (control para después de la beta)', async () => {
  const T = tiendaMemoria();
  assert.equal((await manejar(pedir('PUT', URLP, paquete(), null), T, Date.now(), { codigos: true })).status, 201);
  assert.equal((await manejar(pedir('GET', URLP, null, null), T, Date.now(), { codigos: true })).status, 200);
});

// ---- 2 h: la copia se borra a los 90 días sin uso; leerla o subirle algo es usarla
const DIA = 864e5, T0 = Date.parse('2026-11-20T12:00:00Z');
const leeU = T => JSON.parse(T.M.get('v/' + ID).d).u;
await caso('2h subir anota el día de uso', async () => {
  const T = tiendaMemoria();
  await manejar(pedir('PUT', URLV, paquete()), T, T0);
  assert.equal(leeU(T), '2026-11-20');
  await manejar(pedir('PUT', URLV, paquete({ base: 1 })), T, T0 + 10 * DIA);
  assert.equal(leeU(T), '2026-11-30');
});
await caso('2h leer también es usar (una vez por día)', async () => {
  const T = tiendaMemoria();
  await manejar(pedir('PUT', URLV, paquete()), T, T0);
  const g = await res(await manejar(pedir('GET', URLV), T, T0 + 40 * DIA));
  assert.equal(g.s, 200); assert.equal(g.b.ver, 1);
  assert.equal(leeU(T), '2026-12-30');
  const e = T.M.get('v/' + ID).e;
  await manejar(pedir('GET', URLV), T, T0 + 40 * DIA + 3600e3);
  assert.equal(T.M.get('v/' + ID).e, e, 'leer dos veces el mismo día escribió dos veces');
});
await caso('2h a los 90 días sin uso se borra; a los 89 no', async () => {
  const T = tiendaMemoria();
  await manejar(pedir('PUT', URLV, paquete()), T, T0);
  assert.equal(await limpiar(T, T0 + 89 * DIA), 0);
  assert.ok(T.M.has('v/' + ID), 'se borró a los 89 días');
  assert.equal(await limpiar(T, T0 + 91 * DIA), 1);
  assert.ok(!T.M.has('v/' + ID), 'sigue a los 91 días');
});
await caso('2h quien solo lee no la pierde', async () => {
  const T = tiendaMemoria();
  await manejar(pedir('PUT', URLV, paquete()), T, T0);
  await manejar(pedir('GET', URLV), T, T0 + 80 * DIA);
  assert.equal(await limpiar(T, T0 + 150 * DIA), 0);
  assert.ok(T.M.has('v/' + ID));
});
await caso('2h una bóveda de antes (sin u) no se borra de una vez', async () => {
  const T = tiendaMemoria();
  await T.set('v/' + ID, { h: 'x', ver: 3, ct: 'a', iv: 'b' }, {});
  assert.equal(await limpiar(T, T0), 0);
  assert.equal(leeU(T), '2026-11-20');
  assert.equal(await limpiar(T, T0 + 91 * DIA), 1);
});
await caso('2h códigos vencidos y marcas de días pasados se borran', async () => {
  const T = tiendaMemoria();
  await T.set('p/' + ID, { ct: 'a', iv: 'b', vence: T0 - 1 }, {});
  await T.set('p/' + 'f'.repeat(32), { ct: 'a', iv: 'b', vence: T0 + 60e3 }, {});
  await T.set('l/2026-11-19', { t: 1 }, {}); await T.set('l/2026-11-20', { t: 1 }, {});
  assert.equal(await limpiar(T, T0), 1);
  assert.deepEqual([...T.M.keys()].sort(), ['l/2026-11-20', 'p/' + 'f'.repeat(32)]);
});
await caso('2h el primer pedido del día limpia, una sola vez', async () => {
  const T = tiendaMemoria();
  await manejar(pedir('PUT', URLV, paquete()), T, T0);
  _olvidarDia();
  const otro = 'https://x.netlify.app/api/sync/v/' + 'a'.repeat(32);
  await manejar(pedir('GET', otro), T, T0 + 91 * DIA);
  assert.ok(!T.M.has('v/' + ID), 'el primer pedido del día no limpió');
  assert.ok(T.M.has('l/' + new Date(T0 + 91 * DIA).toISOString().slice(0, 10)));
  await manejar(pedir('PUT', URLV, paquete()), T, T0 + 91 * DIA);
  _olvidarDia();   // otra instancia el mismo día: la marca l/<día> ya está y no limpia otra vez
  const n = T.M.size; await manejar(pedir('GET', otro), T, T0 + 91 * DIA + 60e3);
  assert.equal(T.M.size, n);
});

// ---- 2 g: «Borrar todo» marca la copia (POST); se puede traer 8 días; subir otra vez quita la marca
const leeB = T => (T.M.has('v/' + ID) ? JSON.parse(T.M.get('v/' + ID).d).b : 'sin bóveda');
await caso('2g marcar deja el día de borrado (hoy + 9: 8 días completos) y la copia se sigue trayendo', async () => {
  const T = tiendaMemoria();
  await manejar(pedir('PUT', URLV, paquete()), T, T0);
  const p = await res(await manejar(pedir('POST', URLV), T, T0));
  assert.deepEqual([p.s, p.b], [200, { b: '2026-11-29' }]);
  const g = await res(await manejar(pedir('GET', URLV), T, T0 + 3 * DIA));
  assert.deepEqual([g.s, g.b && g.b.ver, g.b && g.b.ct], [200, 1, paquete().ct]);
  assert.equal(leeB(T), '2026-11-29', 'leer quitó la marca');
});
await caso('2g H8 el GET contesta b solo si está marcada, y el otro teléfono que sube una vez la salva (Wil 20 nov)', async () => {
  const T = tiendaMemoria();
  await manejar(pedir('PUT', URLV, paquete()), T, T0);
  const g0 = await res(await manejar(pedir('GET', URLV), T, T0 + DIA));
  assert.deepEqual(Object.keys(g0.b).sort(), ['ct', 'iv', 'ver'], 'sin marca contesta algo más');
  await manejar(pedir('POST', URLV), T, T0 + DIA);
  const g = await res(await manejar(pedir('GET', URLV), T, T0 + 2 * DIA));
  assert.deepEqual([g.b.ver, g.b.b], [1, '2026-11-30']);
  const u = await res(await manejar(pedir('PUT', URLV, paquete({ base: g.b.ver })), T, T0 + 2 * DIA));   // lo que hace el teléfono: subir tal cual con base = ver
  assert.deepEqual([u.s, u.b], [200, { ver: 2 }]);
  const g2 = await res(await manejar(pedir('GET', URLV), T, T0 + 3 * DIA));
  assert.equal(g2.b.b, undefined, 'sigue contestando b después de subir');
  for (let i = 4; i <= 12; i++) await limpiar(T, T0 + i * DIA);
  assert.ok(T.M.has('v/' + ID), 'se borró aunque el otro teléfono la subió');
});
await caso('2g marcar otra vez no corre la fecha', async () => {
  const T = tiendaMemoria();
  await manejar(pedir('PUT', URLV, paquete()), T, T0);
  await manejar(pedir('POST', URLV), T, T0);
  const p = await res(await manejar(pedir('POST', URLV), T, T0 + 5 * DIA));
  assert.deepEqual([p.s, p.b], [200, { b: '2026-11-29' }]);
});
await caso('2g la limpieza la borra el día b (hoy + 9), no antes', async () => {
  const T = tiendaMemoria();
  await manejar(pedir('PUT', URLV, paquete()), T, T0);
  await manejar(pedir('POST', URLV), T, T0);
  assert.equal(await limpiar(T, T0 + 8 * DIA), 0);
  assert.ok(T.M.has('v/' + ID), 'se borró el día antes de b');
  assert.equal(await limpiar(T, T0 + 9 * DIA), 1);
  assert.ok(!T.M.has('v/' + ID), 'sigue el día b');
});
await caso('2g R4 la copia queda 8 días completos sea la hora que sea (Wil 20 nov, «El código cumple 8 días»)', async () => {
  const quedo = [];
  for (const h of [0, 6, 12, 18, 23.99]) {   // hora UTC de «Borrar todo»; 23.99 UTC = 5:59 p. m. en Costa Rica
    const T = tiendaMemoria(), t = Date.UTC(2026, 10, 20) + h * 3600e3;
    await manejar(pedir('PUT', URLV, paquete()), T, t, { limpiar: false });
    await manejar(pedir('POST', URLV), T, t, { limpiar: false });
    let tt = Date.UTC(2026, 10, 21); while (T.M.has('v/' + ID) && tt < t + 20 * DIA) { await limpiar(T, tt); if (T.M.has('v/' + ID)) tt += 3600e3; }   // la limpieza cada hora
    quedo.push(+((tt - t) / DIA).toFixed(3));
  }
  assert.ok(quedo.every(x => x >= 8 && x <= 9), 'días que quedó (0, 6, 12, 18 y 23:59 UTC): ' + quedo.join(', '));
});
await caso('2g subir otra vez quita la marca y ya no se borra a los 8 días', async () => {
  const T = tiendaMemoria();
  await manejar(pedir('PUT', URLV, paquete()), T, T0);
  await manejar(pedir('POST', URLV), T, T0);
  const u = await res(await manejar(pedir('PUT', URLV, paquete({ base: 1 })), T, T0 + 2 * DIA));
  assert.deepEqual([u.s, u.b], [200, { ver: 2 }]);
  assert.equal(leeB(T), undefined, 'la marca sigue después de subir');
  assert.equal(await limpiar(T, T0 + 9 * DIA), 0);
  assert.ok(T.M.has('v/' + ID));
});
await caso('2g marcar pide la clave (401) y la bóveda (404)', async () => {
  const T = tiendaMemoria();
  assert.equal((await manejar(pedir('POST', URLV), T, T0)).status, 404);
  await manejar(pedir('PUT', URLV, paquete()), T, T0);
  assert.equal((await manejar(pedir('POST', URLV, undefined, 'ef'.repeat(32)), T, T0)).status, 401);
  assert.equal((await manejar(pedir('POST', URLV, undefined, null), T, T0)).status, 401);
  assert.equal(leeB(T), undefined, 'otra clave la marcó');
});

// ---- Revisión 20 nov (R5, R6, R7): cómo limpia
const consola = async f => { const l = [], e0 = console.error; console.error = (...a) => l.push(a.map(String).join(' ')); try { await f(); } finally { console.error = e0; } return l; };
await caso('2h R6 una subida que llega entre la lectura y el borrado no se pierde', async () => {
  const T = tiendaMemoria(), get0 = T.get;
  await manejar(pedir('PUT', URLV, paquete()), T, T0);
  await manejar(pedir('POST', URLV), T, T0);
  let subio = null, una = true;
  T.get = async k => { const v = await get0(k); if (una && k === 'v/' + ID) { una = false; subio = await res(await manejar(pedir('PUT', URLV, paquete({ base: 1, ct: 'bnVldm8=' })), { ...T, get: get0 }, T0 + 9 * DIA, { limpiar: false })); } return v; };
  await limpiar(T, T0 + 9 * DIA);   // el día b: sin la subida en medio, la borraría
  assert.deepEqual([subio && subio.s, subio && subio.b], [200, { ver: 2 }]);
  assert.ok(T.M.has('v/' + ID), 'la limpieza borró la copia que acababa de subir');
  assert.equal(JSON.parse(T.M.get('v/' + ID).d).ct, 'bnVldm8=');
});
await caso('2h R7 si borrar una bóveda falla, la limpieza sigue con las demás y deja un renglón fijo', async () => {
  const T = tiendaMemoria(), del0 = T.del, ID2 = 'b'.repeat(32);
  await manejar(pedir('PUT', URLV, paquete()), T, T0);
  await manejar(pedir('PUT', 'https://x.netlify.app/api/sync/v/' + ID2, paquete(), 'cd'.repeat(32)), T, T0);
  T.del = async k => { if (k === 'v/' + ID) throw new Error('Blobs contestó 500 con ' + ID); return del0(k); };
  let n = -1; const l = await consola(async () => { n = await limpiar(T, T0 + 91 * DIA); });
  assert.ok(!T.M.has('v/' + ID2), 'la otra bóveda vencida quedó');
  assert.equal(n, 1);
  assert.deepEqual(l, ['limpieza del respaldo: 1 sin limpiar']);
});
await caso('2g R7 marcar también es usarla: con u de 85 días no se borra antes de los 8', async () => {
  const T = tiendaMemoria();
  await manejar(pedir('PUT', URLV, paquete()), T, T0);
  await manejar(pedir('POST', URLV), T, T0 + 85 * DIA);
  assert.equal(JSON.parse(T.M.get('v/' + ID).d).u, '2027-02-13');
  for (let i = 1; i <= 8; i++) await limpiar(T, T0 + (85 + i) * DIA);   // hasta el día antes de b (b = hoy + 9)
  assert.ok(T.M.has('v/' + ID), 'se borró antes de los 8 días completos');
  await limpiar(T, T0 + 94 * DIA);
  assert.ok(!T.M.has('v/' + ID), 'sigue el día b');
});
await caso('2h R5 si la limpieza del primer pedido falla, contesta igual y queda un renglón fijo sin el mensaje', async () => {
  const T = tiendaMemoria();
  await manejar(pedir('PUT', URLV, paquete()), T, T0);
  const R = { ...T, async list() { throw new TypeError('Blobs contestó 500 con ' + ID); } };
  _olvidarDia(); let s = 0;
  const l = await consola(async () => { s = (await manejar(pedir('GET', URLV), R, T0 + 3 * DIA)).status; });
  assert.equal(s, 200);
  assert.deepEqual(l, ['limpieza del respaldo: falló (TypeError)']);
});

// La función programada que se mide: la de la rama, o con MUTANTE=13 (solo «boveda»), 14 (sin el try por bóveda) o 15 (catch mudo).
function rutaLimpiar() {
  const orig = path.join(raiz, 'netlify', 'functions', 'sync-limpiar.mjs');
  const cambios = { 13: ["['boveda', 'boveda-beta', 'boveda-prueba']", "['boveda']"],
    14: ["try { n += await limpiar(tienda(nombre)); } catch (e) { console.error('limpieza del respaldo: falló en ' + nombre + ' (' + (e && e.name) + ')'); }", 'n += await limpiar(tienda(nombre));'],
    15: ["catch (e) { console.error('limpieza del respaldo: falló en ' + nombre + ' (' + (e && e.name) + ')'); }", 'catch (e) {}'] }[M];
  if (!cambios) return orig;
  let t = fs.readFileSync(orig, 'utf8'); if (!t.includes(cambios[0])) throw new Error('MUTANTE ' + M + ': no encuentro ' + cambios[0]);
  t = t.replace(cambios[0], cambios[1]).replace("'./sync.mjs'", "'" + pathToFileURL(path.join(raiz, 'netlify', 'functions', 'sync.mjs')).href + "'")
    .replace("'../../servidor/boveda.mjs'", "'" + pathToFileURL(path.join(raiz, 'servidor', 'boveda.mjs')).href + "'");
  const ruta = path.join(tmp, 'sync-limpiar-m' + M + '.mjs'); fs.writeFileSync(ruta, t); return ruta;
}

// ---- 1 y 2 d: la función de Netlify (sin red: Blobs con contexto falso y un fetch que anota)
const mods = path.join(raiz, 'node_modules', '@netlify', 'blobs');
if (!fs.existsSync(mods)) { salida['función (1, 2 d, 2 e)'] = 'SIN CORRER: falta node_modules/@netlify/blobs en la raíz'; fallas.push('función sin correr'); }
else {
  process.env.NETLIFY_BLOBS_CONTEXT = Buffer.from(JSON.stringify({ siteID: 'sitio-prueba', token: 'token-prueba',
    edgeURL: 'http://127.0.0.1:9', uncachedEdgeURL: 'http://127.0.0.1:9', apiURL: 'http://127.0.0.1:9' })).toString('base64');
  const pedidos = [];
  globalThis.fetch = async (u) => { pedidos.push(String(u)); return new Response(null, { status: 404 }); };
  const f = await import(pathToFileURL(path.join(raiz, 'netlify', 'functions', 'sync.mjs')).href);
  const ctx = c => ({ deploy: { context: c } });
  const nombresTodos = [
    ['producción', ctx('production'), 'https://nacatamal.netlify.app/api/sync/v/x', 'boveda'],
    ['producción con host beta--', ctx('production'), 'https://beta--nacatamal.netlify.app/api/sync/v/x', 'boveda'],
    ['rama beta', ctx('branch-deploy'), 'https://beta--nacatamal.netlify.app/api/sync/v/x', 'boveda-beta'],
    ['rama beta-prueba', ctx('branch-deploy'), 'https://beta-prueba--nacatamal.netlify.app/api/sync/v/x', 'boveda-prueba'],
    ['deploy-preview', ctx('deploy-preview'), 'https://deploy-preview-7--nacatamal.netlify.app/api/sync/v/x', 'boveda-prueba'],
    ['dev', ctx('dev'), 'http://localhost:8888/api/sync/v/x', 'boveda-prueba'],
    ['context ausente', undefined, 'https://nacatamal.netlify.app/api/sync/v/x', 'boveda-prueba'],
    ['url rota', ctx('branch-deploy'), 'no es una url', 'boveda-prueba'],
    ['host xbeta-- no es beta', ctx('branch-deploy'), 'https://xbeta--nacatamal.netlify.app/api/sync/v/x', 'boveda-prueba'],
  ];
  await caso('1 la función está en netlify/functions y atiende /api/sync/*', async () => {
    assert.equal(f.config.path, '/api/sync/*');
    assert.equal(typeof f.default, 'function');
    assert.ok(!fs.existsSync(path.join(raiz, 'servidor', 'pausa', 'sync.mjs')), 'sigue la copia en servidor/pausa');
  });
  await caso('2h la función programada limpia cada día', async () => {
    const l = await import(pathToFileURL(path.join(raiz, 'netlify', 'functions', 'sync-limpiar.mjs')).href);
    assert.equal(l.config.schedule, '@daily');
    assert.equal(typeof l.default, 'function');
  });
  await caso('2h R3 la función programada limpia las tres bóvedas por su nombre, sin contexto', async () => {
    const l = await import(pathToFileURL(rutaLimpiar()).href);
    pedidos.length = 0;
    const r = await l.default(new Request('https://nacatamal.netlify.app/.netlify/functions/sync-limpiar', { method: 'POST' }));
    assert.equal(r.status, 200);
    const tiendas = new Set(pedidos.map(p => decodeURIComponent(p).match(/site:([^/?]+)/)?.[1]));
    assert.deepEqual([...tiendas].sort(), ['boveda', 'boveda-beta', 'boveda-prueba']);
    const salen = new Set(nombresTodos.map(([, c, u]) => f.nombreBoveda(c, u)));
    assert.deepEqual([...salen].sort(), [...tiendas].sort(), 'nombreBoveda da una bóveda que la limpieza no recorre');
  });
  await caso('2h R3 R5 R7 si una bóveda da error, la función sigue con las otras y deja un renglón (H7 de Revisión, anexo a aa2e2179)', async () => {
    const l = await import(pathToFileURL(rutaLimpiar()).href), f0 = globalThis.fetch, vistos = [];
    globalThis.fetch = async u => { const t = decodeURIComponent(String(u)); vistos.push(t); return new Response(null, { status: /site:boveda[/?]/.test(t) ? 500 : 404 }); };
    let r = null; const lin = await consola(async () => { try { r = await l.default(new Request('https://nacatamal.netlify.app/.netlify/functions/sync-limpiar', { method: 'POST' })); } finally { globalThis.fetch = f0; } });
    assert.equal(r && r.status, 200);
    const tiendas = new Set(vistos.map(p => p.match(/site:([^/?]+)/)?.[1]));
    assert.ok(tiendas.has('boveda-beta') && tiendas.has('boveda-prueba'), 'no siguió con las otras: ' + [...tiendas].join(', '));
    assert.equal(lin.length, 1, 'renglones: ' + JSON.stringify(lin));
    assert.match(lin[0], /^limpieza del respaldo: falló en boveda \(\w+\)$/);
  });
  await caso('2d tope de pedidos por IP como el calendario', async () => {
    const cal = await import(pathToFileURL(path.join(raiz, 'netlify', 'functions', 'cal.mjs')).href);
    assert.deepEqual(f.config.rateLimit, cal.config.rateLimit);
    assert.ok(f.config.rateLimit && f.config.rateLimit.aggregateBy.includes('ip'));
  });
  const nombres = nombresTodos;
  for (const [n, c, u, e] of nombres) await caso('1 bóveda: ' + n, async () => assert.equal(f.nombreBoveda(c, u), e));
  for (const [n, c, base, e] of [['producción', ctx('production'), 'https://nacatamal.netlify.app', 'boveda'],
    ['rama beta', ctx('branch-deploy'), 'https://beta--nacatamal.netlify.app', 'boveda-beta'],
    ['rama beta-prueba', ctx('branch-deploy'), 'https://beta-prueba--nacatamal.netlify.app', 'boveda-prueba']]) {
    await caso('1 la función pide a la bóveda de ' + n + ' y lo dice en x-hc-boveda', async () => {
      pedidos.length = 0;
      const r = await f.default(pedir('GET', base + '/api/sync/v/' + ID), c);
      assert.equal(r.headers.get('x-hc-boveda'), e);
      const tiendas = pedidos.map(p => decodeURIComponent(p).match(/site:([^/?]+)/)?.[1]);
      assert.ok(pedidos.length > 0, 'no se pidió nada a Blobs');
      assert.deepEqual([...new Set(tiendas)], [e]);
    });
    await caso('2e la función no abre códigos en ' + n, async () => {
      pedidos.length = 0;
      const r = await f.default(new Request(base + '/api/sync/p/' + ID, { method: 'GET' }), c);
      assert.equal(r.status, 404);
      assert.equal(pedidos.length, 0, 'se pidió a Blobs: ' + pedidos.join(' '));
    });
  }
}

fs.rmSync(tmp, { recursive: true, force: true });
const n = Object.keys(salida).length;
console.log(JSON.stringify({ ...salida, total: `${n - fallas.length} de ${n}`, mutante: M || null, boveda: process.env.BOVEDA || null }, null, 1));
process.exit(fallas.length ? 1 : 0);
