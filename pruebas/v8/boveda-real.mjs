// Spec 6v8.49 2 a, b y e contra Netlify de verdad (no corre sola: pide la URL). Crea una bóveda al azar en la bóveda de prueba y la borra al final.
// Uso (desde pruebas/): SITIO=https://beta-prueba--nacatamal.netlify.app node v8/boveda-real.mjs
// Mide: la función responde con x-hc-boveda = boveda-prueba (nunca boveda ni boveda-beta); crear da 200 {ver:1}; dos PUT con la misma
// base dan un 200 y un 409 (srv-1: con @netlify/blobs 11.1.1 el 409 solo sale si el servidor confirma con el etag); la misma subida
// repetida contesta lo mismo y no sube la versión (syn-02); GET trae la versión final; los códigos dan 404; DELETE 204 y después GET 404.
import assert from 'node:assert/strict';
import { randomBytes } from 'node:crypto';

const SITIO = process.env.SITIO;
if (!SITIO || !/^https:\/\/[a-z0-9-]+--[a-z0-9-]+\.netlify\.app$/.test(SITIO) || SITIO.startsWith('https://beta--')) {
  console.log('SITIO tiene que ser un enlace de rama de Netlify que no sea la beta, por ejemplo https://beta-prueba--nacatamal.netlify.app'); process.exit(2);
}
const hex = n => randomBytes(n).toString('hex');
const ID = hex(16), TOK = hex(32), U = `${SITIO}/api/sync/v/${ID}`;
const pk = extra => JSON.stringify({ ct: Buffer.from('prueba 6v8.49 ' + Date.now()).toString('base64'), iv: randomBytes(12).toString('base64'), ...extra });
const pide = async (m, u, cuerpo, tok = TOK) => {
  const r = await fetch(u, { method: m, headers: { 'content-type': 'application/json', ...(tok ? { authorization: 'Bearer ' + tok } : {}) }, body: cuerpo });
  const t = await r.text(); return { s: r.status, b: t ? JSON.parse(t) : null, bov: r.headers.get('x-hc-boveda') };
};
const salida = {}, fallas = [];
async function caso(n, f) { try { await f(); salida[n] = 'ok'; } catch (e) { salida[n] = 'FALLA: ' + String(e.message).split('\n')[0]; fallas.push(n); } }

let creada = false;
await caso('crear: 200 ver 1 en boveda-prueba', async () => {
  const r = await pide('PUT', U, pk({ w: hex(16) }));
  assert.equal(r.bov, 'boveda-prueba', 'x-hc-boveda = ' + r.bov);
  assert.deepEqual([r.s, r.b], [200, { ver: 1 }]); creada = true;
});
await caso('2a dos PUT con la misma base: un 200 y un 409', async () => {
  const a = await pide('PUT', U, pk({ base: 1, w: hex(16) })), b = await pide('PUT', U, pk({ base: 1, w: hex(16) }));
  assert.deepEqual([a.s, b.s], [200, 409], JSON.stringify([a, b]));
});
await caso('2b la misma subida dos veces contesta lo mismo', async () => {
  const w = hex(16), a = await pide('PUT', U, pk({ base: 2, w })), b = await pide('PUT', U, pk({ base: 2, w }));
  assert.deepEqual([a.s, a.b, b.s, b.b], [200, { ver: 3 }, 200, { ver: 3 }], JSON.stringify([a, b]));
  const g = await pide('GET', U); assert.equal(g.b && g.b.ver, 3, 'GET ver ' + JSON.stringify(g.b));
});
await caso('otra clave: 401', async () => assert.equal((await pide('GET', U, undefined, hex(32))).s, 401));
await caso('2e códigos: 404', async () => assert.equal((await pide('GET', `${SITIO}/api/sync/p/${hex(16)}`, undefined, null)).s, 404));
await caso('borrar: 204 y después 404', async () => {
  assert.equal((await pide('DELETE', U)).s, 204); creada = false;
  assert.equal((await pide('GET', U)).s, 404);
});
if (creada) await pide('DELETE', U).catch(() => {});
console.log(JSON.stringify({ ...salida, total: `${Object.keys(salida).length - fallas.length} de ${Object.keys(salida).length}`, sitio: SITIO }, null, 1));
process.exit(fallas.length ? 1 : 0);
