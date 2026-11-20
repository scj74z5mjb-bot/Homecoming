// Servidor del respaldo cifrado (spec 6j). Guarda paquetes cerrados: nunca ve números ni nombres.
// Bóveda: v/<id> → { h: huella SHA-256 de la contraseña, ver, ct, iv, ws (2 b), u: día del último uso (2 h), b: día en que se borra (2 g) }. Código para otro teléfono: p/<id> → { ct, iv, vence }.
// La lógica no depende de Netlify: recibe una tienda con get(clave) → {data, etag}|null, set(clave, data, cond) → {modified, etag}, del(clave).
// Spec 6v8.49 (beta, solo tu teléfono): los códigos (p/) responden 404 salvo con op.codigos; una escritura vale solo si se confirma (2 a);
// cada subida puede traer un id al azar (w) y, si llega dos veces, se contesta lo mismo sin escribir otra vez (2 b).
const HEX32 = /^[0-9a-f]{32}$/;
const RECUERDA = 8;               // 6v8.49 2 b: cuántos ids de subida recuerda la bóveda
export const DIAS_SIN_USO = 90;  // 6v8.49 2 h (Wil 20 nov 07:22:07Z): la copia se borra a los 3 meses sin uso
export const DIAS_BORRAR = 8;    // 6v8.49 2 g (Wil 20 nov 07:24:51Z): después de «Borrar todo» la copia queda 8 días
const dia = t => new Date(t).toISOString().slice(0, 10);

// 6v8.49 2 h: borra las bóvedas sin uso en más de DIAS_SIN_USO días, los códigos vencidos (hallazgo 12) y las marcas de días pasados.
// Una bóveda de antes de esta regla (sin «u») toma el día de hoy: no se borra de una vez. La corren sync-limpiar.mjs (@daily) y alDia().
export async function limpiar(tienda, ahora = Date.now()) {
  if (typeof tienda.list !== 'function') return 0;
  const hoy = dia(ahora), limite = dia(ahora - DIAS_SIN_USO * 864e5);
  let borrados = 0, errores = 0;
  // Revisión 20 nov R6: lee otra vez y borra solo si no cambió (una subida que llegó entre la lectura y el borrado no se pierde;
  // delete() de Netlify Blobs no acepta condición, así que la ventana se achica, no se cierra).
  const borrar = async (k, r) => { const c = await tienda.get(k); if (c && c.etag === r.etag) { await tienda.del(k); borrados++; } };
  for (const k of await tienda.list('v/')) {
    try {   // R7: un error con una bóveda no corta la limpieza de las demás
      const r = await tienda.get(k); if (!r) continue;
      if (!r.data.u) { await tienda.set(k, { ...r.data, u: hoy }, { onlyIfMatch: r.etag }); continue; }
      if (r.data.u < limite) { await borrar(k, r); continue; }
      if (r.data.b && r.data.b <= hoy) await borrar(k, r);   // 6v8.49 2 g: marcada por «Borrar todo»; se borra el día b, que es hoy + 9, así quedan 8 días completos (Wil 20 nov, R4)
    } catch (e) { errores++; }
  }
  for (const k of await tienda.list('p/')) { try { const r = await tienda.get(k); if (r && !(r.data.vence > ahora)) { await tienda.del(k); borrados++; } } catch (e) { errores++; } }
  for (const k of await tienda.list('l/')) { try { if (k.slice(2) < hoy) await tienda.del(k); } catch (e) { errores++; } }
  if (errores) console.error('limpieza del respaldo: ' + errores + ' sin limpiar');   // R5: texto fijo, sin la bóveda ni el mensaje del error
  return borrados;
}
// El primer pedido del día (por instancia del servidor, y una sola vez por día en la tienda con l/<día>) corre limpiar(): por si en una
// rama de Netlify no corre la función programada.
let diaLimpio = '';
async function alDia(tienda, ahora) {
  const hoy = dia(ahora);
  if (diaLimpio === hoy || typeof tienda.list !== 'function') return;
  diaLimpio = hoy;
  try { const w = await tienda.set('l/' + hoy, { t: ahora }, { onlyIfNew: true }); if (w && w.modified && w.etag !== '') await limpiar(tienda, ahora); }
  catch (e) { console.error('limpieza del respaldo: falló (' + (e && e.name) + ')'); }   // Revisión 20 nov R5: un rastro fijo, con el tipo de error y sin e.message
}
export function _olvidarDia() { diaLimpio = ''; }   // solo pruebas
const MAX = 1024 * 1024;          // un paquete no pasa de 1 MB
const VIDA_CODIGO = 10 * 60 * 1000;

const json = (cuerpo, estado = 200) => new Response(cuerpo === null ? null : JSON.stringify(cuerpo), {
  status: estado,
  headers: { 'content-type': 'application/json', 'cache-control': 'no-store', 'x-content-type-options': 'nosniff' },
});

async function huella(texto) {
  const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(texto));
  return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
}

function igual(a, b) {             // comparación de tiempo constante
  if (typeof a !== 'string' || typeof b !== 'string' || a.length !== b.length) return false;
  let d = 0;
  for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return d === 0;
}

// 6v8.49 2 a (srv-1): @netlify/blobs 11.1.1 contesta {modified:true} ante cualquier respuesta que no sea 412, con etag "" si no
// vino el encabezado. Una escritura vale solo si trae un etag nuevo y al leer la clave está ese etag (o ya está este id de subida).
async function escrito(tienda, clave, w, antes, wid) {
  if (!w || w.modified !== true || typeof w.etag !== 'string' || !w.etag || w.etag === antes) return false;
  const c = await tienda.get(clave);
  if (!c) return false;
  return c.etag === w.etag || (!!wid && Array.isArray(c.data.ws) && c.data.ws.some(x => x && x.w === wid));
}

async function leerCuerpo(req) {
  const t = await req.text();
  if (t.length > MAX) return null;
  try {
    const o = JSON.parse(t);
    return o && typeof o.ct === 'string' && typeof o.iv === 'string' && o.iv.length <= 32 ? o : null;
  } catch { return null; }
}

export async function manejar(req, tienda, ahora = Date.now(), op = {}) {
  const m = new URL(req.url).pathname.match(/\/api\/sync\/(v|p)\/([^/]+)$/);
  if (!m || !HEX32.test(m[2])) return json({ error: 'ruta' }, 404);
  const [, tipo, id] = m, clave = `${tipo}/${id}`;
  if (op.limpiar !== false) await alDia(tienda, ahora);
  const hoy = dia(ahora);

  if (tipo === 'p') {               // código de un solo uso para conectar otro teléfono
    if (!op.codigos) return json({ error: 'ruta' }, 404);   // 6v8.49 2 e: en la beta no hay códigos
    if (req.method === 'PUT') {
      const o = await leerCuerpo(req);
      if (!o || o.ct.length > 512) return json({ error: 'cuerpo' }, 400);
      const r = await tienda.set(clave, { ct: o.ct, iv: o.iv, vence: ahora + VIDA_CODIGO }, { onlyIfNew: true });
      return r.modified ? json({ ok: true }, 201) : json({ error: 'existe' }, 409);
    }
    if (req.method === 'GET') {
      const r = await tienda.get(clave);
      if (!r) return json({ error: 'no' }, 404);
      await tienda.del(clave);      // sirve una sola vez
      if (!(r.data.vence > ahora)) return json({ error: 'no' }, 404);
      return json({ ct: r.data.ct, iv: r.data.iv });
    }
    return json({ error: 'metodo' }, 405);
  }

  const auth = (req.headers.get('authorization') || '').replace(/^Bearer /, '');
  if (!/^[0-9a-f]{64}$/.test(auth)) return json({ error: 'auth' }, 401);
  const h = await huella(auth), r = await tienda.get(clave);
  if (r && !igual(r.data.h, h)) return json({ error: 'auth' }, 401);

  if (req.method === 'GET') {
    if (!r) return json({ error: 'no' }, 404);
    if (r.data.u !== hoy) { try { await tienda.set(clave, { ...r.data, u: hoy }, { onlyIfMatch: r.etag }); } catch (e) {} }   // 6v8.49 2 h: leerla es usarla (una escritura por día)
    return json(r.data.b ? { ver: r.data.ver, ct: r.data.ct, iv: r.data.iv, b: r.data.b } : { ver: r.data.ver, ct: r.data.ct, iv: r.data.iv });   // 6v8.49 2 g (Wil 20 nov, H8): marcada, contesta b y el otro teléfono la sube una vez
  }
  if (req.method === 'PUT') {
    const o = await leerCuerpo(req);
    if (!o) return json({ error: 'cuerpo' }, 400);
    const base = o.base == null ? null : Number(o.base);
    const wid = typeof o.w === 'string' && HEX32.test(o.w) ? o.w : null;
    const ws = r && Array.isArray(r.data.ws) ? r.data.ws : [];
    if (wid) {                      // 6v8.49 2 b: esta subida ya entró; se contesta lo mismo y no se cuenta dos veces
      const x = ws.find(e => e && e.w === wid);
      if (x) return json({ ver: x.ver });
    }
    const conIds = ver => (wid ? { ws: [...ws, { w: wid, ver }].slice(-RECUERDA) } : ws.length ? { ws } : {});
    if (!r) {
      if (base !== null) return json({ error: 'no' }, 404);
      const w = await tienda.set(clave, { h, ver: 1, ct: o.ct, iv: o.iv, u: hoy, ...conIds(1) }, { onlyIfNew: true });
      return (await escrito(tienda, clave, w, null, wid)) ? json({ ver: 1 }) : json({ error: 'cambio' }, 409);
    }
    if (base !== r.data.ver) return json({ error: 'cambio', ver: r.data.ver }, 409);
    const ver = r.data.ver + 1;
    const w = await tienda.set(clave, { h, ver, ct: o.ct, iv: o.iv, u: hoy, ...conIds(ver) }, { onlyIfMatch: r.etag });
    return (await escrito(tienda, clave, w, r.etag, wid)) ? json({ ver }) : json({ error: 'cambio', ver: r.data.ver }, 409);
  }
  if (req.method === 'POST') {      // 6v8.49 2 g: «Borrar todo» la marca para borrarse en 8 días (b); subir otra vez quita la marca
    if (!r) return json({ error: 'no' }, 404);
    if (r.data.b) return json({ b: r.data.b });   // ya marcada: la fecha no se corre
    const b = dia(ahora + (DIAS_BORRAR + 1) * 864e5);   // b es el día en que se borra (Revisión 20 nov, segundo seguimiento)
    const w = await tienda.set(clave, { ...r.data, b, u: hoy }, { onlyIfMatch: r.etag });   // Revisión 20 nov R7: marcar también es usarla
    return (await escrito(tienda, clave, w, r.etag, null)) ? json({ b }) : json({ error: 'cambio' }, 409);
  }
  if (req.method === 'DELETE') {
    if (r) await tienda.del(clave);
    return json(null, 204);
  }
  return json({ error: 'metodo' }, 405);
}

// Tienda en memoria, para las pruebas y el servidor local.
export function tiendaMemoria() {
  const M = new Map();
  let n = 0;
  return {
    M,
    async get(k) { const v = M.get(k); return v ? { data: JSON.parse(v.d), etag: v.e } : null; },
    async set(k, data, c = {}) {
      const v = M.get(k);
      if (c.onlyIfNew && v) return { modified: false };
      if (c.onlyIfMatch && (!v || v.e !== c.onlyIfMatch)) return { modified: false };
      const e = 'e' + (++n);
      M.set(k, { d: JSON.stringify(data), e });
      return { modified: true, etag: e };
    },
    async del(k) { M.delete(k); },
    async list(prefix = '') { return [...M.keys()].filter(k => k.startsWith(prefix)); },   // spec 6v8.11 g (limpiar el calendario)
  };
}
