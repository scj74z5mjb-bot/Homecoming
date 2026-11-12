// Prueba del servidor del respaldo cifrado (spec 6j) sin Netlify: la misma lógica con tienda en memoria.
// Uso: node pruebas/servidor_unidad.mjs → imprime JSON; synctest.py lo corre y revisa.
import { manejar, tiendaMemoria } from '../servidor/boveda.mjs';
const T = tiendaMemoria(), id = 'a'.repeat(32), tok = 'b'.repeat(64), U = 'https://x/api/sync/v/' + id;
const q = (m, u, b, a = tok) => manejar(new Request(u, { method: m, headers: { authorization: 'Bearer ' + a }, body: b ? JSON.stringify(b) : undefined }), T);
const R = {};
R.get_missing = (await q('GET', U)).status === 404;
R.create = (await q('PUT', U, { ct: 'x', iv: 'y', base: null })).status === 200;
R.create_twice_conflict = (await q('PUT', U, { ct: 'x2', iv: 'y', base: null })).status === 409;
R.update = (await (await q('PUT', U, { ct: 'x2', iv: 'y', base: 1 })).json()).ver === 2;
R.stale_conflict = (await q('PUT', U, { ct: 'x3', iv: 'y', base: 1 })).status === 409;
R.wrong_token = (await q('GET', U, null, 'c'.repeat(64))).status === 401 && (await q('PUT', U, { ct: 'z', iv: 'y', base: 2 }, 'c'.repeat(64))).status === 401;
R.no_token = (await manejar(new Request(U), T)).status === 401;
const g = await (await q('GET', U)).json();
R.get = g.ver === 2 && g.ct === 'x2';
R.stores_no_token = ![...T.M.values()].some(v => v.d.includes(tok));
const P = 'https://x/api/sync/p/' + 'd'.repeat(32), put = (t) => manejar(new Request(P, { method: 'PUT', body: JSON.stringify({ ct: 'k', iv: 'i' }) }), T, t);
R.code_put = (await put(0)).status === 201;
R.code_once = (await manejar(new Request(P), T, 1000)).status === 200 && (await manejar(new Request(P), T, 1000)).status === 404;
await put(0);
R.code_expires = (await manejar(new Request(P), T, 11 * 60 * 1000)).status === 404;
R.bad_body = (await q('PUT', U, 'nada')).status === 400;
R.too_big = (await q('PUT', U, { ct: 'x'.repeat(1100000), iv: 'y', base: 2 })).status === 400;
R.delete = (await q('DELETE', U)).status === 204 && (await q('GET', U)).status === 404;
R.bad_route = (await manejar(new Request('https://x/api/sync/v/zz'), T)).status === 404;
console.log(JSON.stringify(R));
