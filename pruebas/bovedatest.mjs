// La función de Netlify (netlify/functions/sync.mjs) elige la bóveda de Netlify Blobs según dónde corre
// (regla decidida con Wilmer el 6 oct): producción → 'boveda'; rama beta (host beta--…) → 'boveda-beta';
// todo lo demás → 'boveda-prueba'. La respuesta lleva x-hc-boveda con el nombre elegido.
// Sin red: Blobs recibe un contexto falso y un fetch propio que anota a qué tienda se pidió y contesta 404.
// Correr: node pruebas/bovedatest.mjs   (necesita node_modules con @netlify/blobs en la raíz del repo)
import assert from 'node:assert/strict';

// Contexto falso de Blobs: getStore no tira y cualquier pedido pasa por el fetch de abajo, nunca por la red.
process.env.NETLIFY_BLOBS_CONTEXT = Buffer.from(JSON.stringify({
  siteID: 'sitio-prueba', token: 'token-prueba',
  edgeURL: 'http://127.0.0.1:9', uncachedEdgeURL: 'http://127.0.0.1:9', apiURL: 'http://127.0.0.1:9',
})).toString('base64');
const pedidos = [];
globalThis.fetch = async (u) => { pedidos.push(String(u)); return new Response(null, { status: 404 }); };

const mod = await import('../netlify/functions/sync.mjs');
const { nombreBoveda } = mod, handler = mod.default;

const ctx = (c) => ({ deploy: { context: c } });
const casos = [
  ['producción', ctx('production'), 'https://nacatamal.netlify.app/api/sync/v/x', 'boveda'],
  ['producción con host beta--', ctx('production'), 'https://beta--nacatamal.netlify.app/api/sync/v/x', 'boveda'],
  ['rama beta', ctx('branch-deploy'), 'https://beta--nacatamal.netlify.app/api/sync/v/x', 'boveda-beta'],
  ['rama beta-prueba', ctx('branch-deploy'), 'https://beta-prueba--nacatamal.netlify.app/api/sync/v/x', 'boveda-prueba'],
  ['deploy-preview', ctx('deploy-preview'), 'https://deploy-preview-7--nacatamal.netlify.app/api/sync/v/x', 'boveda-prueba'],
  ['dev', ctx('dev'), 'http://localhost:8888/api/sync/v/x', 'boveda-prueba'],
  ['contexto vacío', ctx(''), 'https://nacatamal.netlify.app/api/sync/v/x', 'boveda-prueba'],
  ['contexto vacío con host beta--', ctx(''), 'https://beta--nacatamal.netlify.app/api/sync/v/x', 'boveda-beta'],
  ['contexto desconocido', ctx('otra-cosa'), 'https://nacatamal.netlify.app/api/sync/v/x', 'boveda-prueba'],
  ['context ausente', undefined, 'https://nacatamal.netlify.app/api/sync/v/x', 'boveda-prueba'],
  ['context sin deploy', {}, 'https://nacatamal.netlify.app/api/sync/v/x', 'boveda-prueba'],
  ['deploy null', { deploy: null }, 'https://nacatamal.netlify.app/api/sync/v/x', 'boveda-prueba'],
  ['url rota', ctx('branch-deploy'), 'no es una url', 'boveda-prueba'],
  ['url undefined', ctx('branch-deploy'), undefined, 'boveda-prueba'],
  ['host xbeta-- no es beta', ctx('branch-deploy'), 'https://xbeta--nacatamal.netlify.app/api/sync/v/x', 'boveda-prueba'],
];

const fallas = [], salida = {};
function caso(n, f) {
  try { f(); salida[n] = 'ok'; } catch (e) { salida[n] = 'FALLA: ' + e.message.split('\n')[0]; fallas.push(n); }
}
async function casoA(n, f) {
  try { await f(); salida[n] = 'ok'; } catch (e) { salida[n] = 'FALLA: ' + e.message.split('\n')[0]; fallas.push(n); }
}

caso('exporta nombreBoveda', () => assert.equal(typeof nombreBoveda, 'function', 'nombreBoveda no está exportada'));
for (const [n, c, u, esperado] of casos) {
  caso('nombreBoveda: ' + n, () => {
    assert.equal(typeof nombreBoveda, 'function', 'nombreBoveda no está exportada');
    assert.equal(nombreBoveda(c, u), esperado);
  });
}

// El handler: el encabezado x-hc-boveda en una ruta que servidor/boveda.mjs rechaza antes de tocar la tienda
// ({"error":"ruta"}, 404), y la tienda que de verdad se pide en una ruta válida (GET p/<32 hex>: tienda.get).
const ID = '0123456789abcdef0123456789abcdef';
const enHandler = [
  ['producción', ctx('production'), 'https://nacatamal.netlify.app', 'boveda'],
  ['rama beta', ctx('branch-deploy'), 'https://beta--nacatamal.netlify.app', 'boveda-beta'],
  ['rama beta-prueba', ctx('branch-deploy'), 'https://beta-prueba--nacatamal.netlify.app', 'boveda-prueba'],
  ['context ausente', undefined, 'https://nacatamal.netlify.app', 'boveda-prueba'],
];
for (const [n, c, base, esperado] of enHandler) {
  await casoA('handler, ruta mala: ' + n, async () => {
    const r = await handler(new Request(base + '/api/sync/nada'), c);
    assert.equal(r.status, 404);
    assert.deepEqual(await r.json(), { error: 'ruta' });
    assert.equal(r.headers.get('x-hc-boveda'), esperado, 'x-hc-boveda');
  });
  await casoA('handler, tienda pedida: ' + n, async () => {
    pedidos.length = 0;
    const r = await handler(new Request(base + '/api/sync/p/' + ID), c);
    assert.equal(r.status, 404);
    assert.equal(r.headers.get('x-hc-boveda'), esperado, 'x-hc-boveda');
    assert.ok(pedidos.length > 0, 'no se pidió nada a Blobs');
    const tiendas = pedidos.map(p => decodeURIComponent(p).match(/site:([^/?]+)/)?.[1]);
    assert.deepEqual([...new Set(tiendas)], [esperado], 'tienda pedida: ' + pedidos.join(' '));
  });
}

console.log(JSON.stringify(salida, null, 1));
console.log(fallas.length ? `FALLAN ${fallas.length}: ${fallas.join(' | ')}` : 'todo bien');
process.exit(fallas.length ? 1 : 0);
