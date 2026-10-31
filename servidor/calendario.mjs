// Calendario de recordatorios por suscripción (spec 6ab.2, decisión de Wilmer del 31 oct: nombre y fecha, sin montos).
// c/<id> → { h: huella SHA-256 de la llave de escritura, ics }. El texto queda SIN cifrar: el Calendario del iPhone lo tiene que leer.
// GET /api/cal/<id>.ics lo sirve a quien tenga el enlace; PUT y DELETE /api/cal/<id> piden la llave.
// La lógica no depende de Netlify: usa la misma tienda que servidor/boveda.mjs.
const HEX32 = /^[0-9a-f]{32}$/;
const MAX = 64 * 1024;
// Solo las propiedades que escribe remindersICS() en app/index.html. Una línea doblada (RFC 5545) empieza con un espacio.
const PROPS = new Set(['BEGIN', 'END', 'VERSION', 'PRODID', 'CALSCALE', 'METHOD', 'X-WR-CALNAME', 'REFRESH-INTERVAL', 'X-PUBLISHED-TTL',
  'UID', 'DTSTAMP', 'DTSTART', 'DURATION', 'RRULE', 'SUMMARY', 'DESCRIPTION', 'ACTION', 'TRIGGER']);

const cab = { 'cache-control': 'no-store', 'x-content-type-options': 'nosniff', 'x-robots-tag': 'noindex, nofollow', 'referrer-policy': 'no-referrer' };
const json = (cuerpo, estado = 200) => new Response(cuerpo === null ? null : JSON.stringify(cuerpo), {
  status: estado, headers: { 'content-type': 'application/json', ...cab },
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

// Devuelve el texto si es un calendario como el que arma la app; si no, null.
export function valido(t) {
  if (typeof t !== 'string' || !t.length || t.length > MAX) return null;
  if (/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F]/.test(t)) return null;
  const L = t.replace(/\r\n$/, '').split('\r\n');
  if (L[0] !== 'BEGIN:VCALENDAR' || L[L.length - 1] !== 'END:VCALENDAR') return null;
  for (const x of L) {
    if (x.startsWith(' ')) continue;                 // continuación de la línea anterior
    const m = x.match(/^([A-Z-]+)[;:]/);
    if (!m || !PROPS.has(m[1])) return null;
  }
  return t;
}

export async function manejar(req, tienda) {
  const m = new URL(req.url).pathname.match(/\/api\/cal\/([^/]+?)(\.ics)?$/);
  if (!m || !HEX32.test(m[1])) return json({ error: 'ruta' }, 404);
  const clave = `c/${m[1]}`;

  if (req.method === 'GET' || req.method === 'HEAD') {
    if (!m[2]) return json({ error: 'ruta' }, 404);
    const r = await tienda.get(clave);
    if (!r) return json({ error: 'no' }, 404);
    return new Response(req.method === 'HEAD' ? null : r.data.ics, {
      status: 200, headers: { 'content-type': 'text/calendar; charset=utf-8', 'content-disposition': 'inline; filename="homecoming.ics"', ...cab },
    });
  }
  if (m[2]) return json({ error: 'metodo' }, 405);

  const auth = (req.headers.get('authorization') || '').replace(/^Bearer /, '');
  if (!/^[0-9a-f]{64}$/.test(auth)) return json({ error: 'auth' }, 401);
  const h = await huella(auth), r = await tienda.get(clave);
  if (r && !igual(r.data.h, h)) return json({ error: 'auth' }, 401);

  if (req.method === 'PUT') {
    const t = await req.text();
    const ics = valido(t);
    if (!ics) return json({ error: 'cuerpo' }, 400);
    const w = r ? await tienda.set(clave, { h, ics }, { onlyIfMatch: r.etag }) : await tienda.set(clave, { h, ics }, { onlyIfNew: true });
    return w.modified ? json({ ok: true }) : json({ error: 'cambio' }, 409);
  }
  if (req.method === 'DELETE') {
    if (r) await tienda.del(clave);
    return json(null, 204);
  }
  return json({ error: 'metodo' }, 405);
}
