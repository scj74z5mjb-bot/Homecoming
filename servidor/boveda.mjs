// Servidor del respaldo cifrado (spec 6j). Guarda paquetes cerrados: nunca ve números ni nombres.
// Bóveda: v/<id> → { h: huella SHA-256 de la contraseña, ver, ct, iv }. Código para otro teléfono: p/<id> → { ct, iv, vence }.
// La lógica no depende de Netlify: recibe una tienda con get(clave) → {data, etag}|null, set(clave, data, cond) → {modified, etag}, del(clave).
// Spec 6v8.49 (beta, solo tu teléfono): los códigos (p/) responden 404 salvo con op.codigos; una escritura vale solo si se confirma (2 a);
// cada subida puede traer un id al azar (w) y, si llega dos veces, se contesta lo mismo sin escribir otra vez (2 b).
const HEX32 = /^[0-9a-f]{32}$/;
const RECUERDA = 8;               // 6v8.49 2 b: cuántos ids de subida recuerda la bóveda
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
    return json({ ver: r.data.ver, ct: r.data.ct, iv: r.data.iv });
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
      const w = await tienda.set(clave, { h, ver: 1, ct: o.ct, iv: o.iv, ...conIds(1) }, { onlyIfNew: true });
      return (await escrito(tienda, clave, w, null, wid)) ? json({ ver: 1 }) : json({ error: 'cambio' }, 409);
    }
    if (base !== r.data.ver) return json({ error: 'cambio', ver: r.data.ver }, 409);
    const ver = r.data.ver + 1;
    const w = await tienda.set(clave, { h, ver, ct: o.ct, iv: o.iv, ...conIds(ver) }, { onlyIfMatch: r.etag });
    return (await escrito(tienda, clave, w, r.etag, wid)) ? json({ ver }) : json({ error: 'cambio', ver: r.data.ver }, 409);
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
