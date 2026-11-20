// Spec 6v8.49 (respaldo en la beta, solo tu teléfono), puntos 1 y 2 a, b, d, e: el servidor de la bóveda, sin navegador ni red.
// Correr desde pruebas/: node v8/boveda49.mjs   (la parte de la función necesita node_modules con @netlify/blobs en la raíz del repo)
// BOVEDA=ruta prueba otro servidor/boveda.mjs (la versión de antes, 4e03d6da, tiene que fallar). MUTANTE=1 quita la lectura de
// confirmación de 2 a; MUTANTE=2 quita la respuesta repetida de 2 b; MUTANTE=3 deja los códigos abiertos. Sale con 1 si algo falla.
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
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'boveda49-'));
fs.writeFileSync(path.join(tmp, 'boveda.mjs'), fuente);
const { manejar, tiendaMemoria } = await import(pathToFileURL(path.join(tmp, 'boveda.mjs')).href);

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
  assert.equal(T.M.size, 0);
});
await caso('2e con op.codigos siguen como antes (control para después de la beta)', async () => {
  const T = tiendaMemoria();
  assert.equal((await manejar(pedir('PUT', URLP, paquete(), null), T, Date.now(), { codigos: true })).status, 201);
  assert.equal((await manejar(pedir('GET', URLP, null, null), T, Date.now(), { codigos: true })).status, 200);
});

// ---- 1 y 2 d: la función de Netlify (sin red: Blobs con contexto falso y un fetch que anota)
const mods = path.join(raiz, 'node_modules', '@netlify', 'blobs');
if (!fs.existsSync(mods)) { salida['función (1, 2 d, 2 e)'] = 'SIN CORRER: falta node_modules/@netlify/blobs en la raíz'; fallas.push('función sin correr'); }
else {
  process.env.NETLIFY_BLOBS_CONTEXT = Buffer.from(JSON.stringify({ siteID: 'sitio-prueba', token: 'token-prueba',
    edgeURL: 'http://127.0.0.1:9', uncachedEdgeURL: 'http://127.0.0.1:9', apiURL: 'http://127.0.0.1:9' })).toString('base64');
  const pedidos = [];
  globalThis.fetch = async (u) => { pedidos.push(String(u)); return new Response(null, { status: 404 }); };
  const f = await import(pathToFileURL(path.join(raiz, 'netlify', 'functions', 'sync.mjs')).href);
  await caso('1 la función está en netlify/functions y atiende /api/sync/*', async () => {
    assert.equal(f.config.path, '/api/sync/*');
    assert.equal(typeof f.default, 'function');
    assert.ok(!fs.existsSync(path.join(raiz, 'servidor', 'pausa', 'sync.mjs')), 'sigue la copia en servidor/pausa');
  });
  await caso('2d tope de pedidos por IP como el calendario', async () => {
    const cal = await import(pathToFileURL(path.join(raiz, 'netlify', 'functions', 'cal.mjs')).href);
    assert.deepEqual(f.config.rateLimit, cal.config.rateLimit);
    assert.ok(f.config.rateLimit && f.config.rateLimit.aggregateBy.includes('ip'));
  });
  const ctx = c => ({ deploy: { context: c } });
  const nombres = [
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
