// Servidor del respaldo cifrado (spec 6j). Guarda paquetes cerrados: nunca ve números ni nombres.
// Bóveda: v/<id> → { h: huella SHA-256 de la contraseña, ver, ct, iv }. Código para otro teléfono: p/<id> → { ct, iv, vence }.
// La lógica no depende de Netlify: recibe una tienda con get(clave) → {data, etag}|null, set(clave, data, cond) → {modified}, del(clave).
const HEX32 = /^[0-9a-f]{32}$/;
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

async function leerCuerpo(req) {
  const t = await req.text();
  if (t.length > MAX) return null;
  try {
    const o = JSON.parse(t);
    return o && typeof o.ct === 'string' && typeof o.iv === 'string' && o.iv.length <= 32 ? o : null;
  } catch { return null; }
}

export async function manejar(req, tienda, ahora = Date.now()) {
  const m = new URL(req.url).pathname.match(/\/api\/sync\/(v|p)\/([^/]+)$/);
  if (!m || !HEX32.test(m[2])) return json({ error: 'ruta' }, 404);
  const [, tipo, id] = m, clave = `${tipo}/${id}`;

  if (tipo === 'p') {               // código de un solo uso para conectar otro teléfono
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
    if (!r) {
      if (base !== null) return json({ error: 'no' }, 404);
      const w = await tienda.set(clave, { h, ver: 1, ct: o.ct, iv: o.iv }, { onlyIfNew: true });
      return w.modified ? json({ ver: 1 }) : json({ error: 'cambio' }, 409);
    }
    if (base !== r.data.ver) return json({ error: 'cambio', ver: r.data.ver }, 409);
    const ver = r.data.ver + 1;
    const w = await tienda.set(clave, { h, ver, ct: o.ct, iv: o.iv }, { onlyIfMatch: r.etag });
    return w.modified ? json({ ver }) : json({ error: 'cambio', ver: r.data.ver }, 409);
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
