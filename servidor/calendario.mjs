// Calendario de recordatorios por suscripción (spec 6ab.2, decisión de Wilmer del 31 oct: nombre y fecha, sin montos).
// c/<id> → { h: huella SHA-256 de la llave de escritura, ics }. El texto queda SIN cifrar: el Calendario del iPhone lo tiene que leer.
// GET /api/cal/<id>.ics lo sirve a quien tenga el enlace; PUT y DELETE /api/cal/<id> piden la llave.
// La lógica no depende de Netlify: usa la misma tienda que servidor/boveda.mjs.
const HEX32 = /^[0-9a-f]{32}$/;
const MAX = 64 * 1024;
// spec 6v8.11 g (S2 de la revisión de seguridad, 14 nov): topes a los calendarios NUEVOS y borrado sin uso. Actualizar o borrar uno que existe no cuenta.
// Muchos teléfonos de Costa Rica salen por el mismo IP del operador: el tope por IP no puede ser muy bajo; el del día es el que frena llenar la tienda.
export const TOPE = { porIpHora: 20, porDia: 300, diasSinUso: 90 };
const dia = ms => new Date(ms).toISOString().slice(0, 10), hora = ms => new Date(ms).toISOString().slice(0, 13);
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
  if (typeof t !== 'string' || !t.length || new TextEncoder().encode(t).length > MAX) return null;   // revisor v7.85 H7: el tope es en bytes
  if (/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F]/.test(t)) return null;
  const L = t.replace(/\r\n$/, '').split('\r\n');
  if (L[0] !== 'BEGIN:VCALENDAR' || L[L.length - 1] !== 'END:VCALENDAR' || !L.includes('BEGIN:VEVENT')) return null;
  for (const x of L) {
    if (/[\r\n]/.test(x)) return null;              // revisor v7.85 H1: un CR o LF suelto abriría otra línea con otra propiedad
    if (x.startsWith(' ')) continue;                 // continuación de la línea anterior
    const m = x.match(/^([A-Z-]+)(;VALUE=DURATION)?:(.*)$/);   // H8: el único parámetro que escribe la app es el de REFRESH-INTERVAL
    if (!m || !PROPS.has(m[1]) || (m[2] && m[1] !== 'REFRESH-INTERVAL')) return null;
    if (m[1] === 'ACTION' && m[3] !== 'DISPLAY') return null;
  }
  return t;
}

// Suma uno al contador k si no pasó de tope; devuelve false si ya estaba lleno. Con etag, para que dos a la vez no cuenten uno.
async function contar(tienda, k, tope) {
  for (let i = 0; i < 4; i++) {
    const r = await tienda.get(k), n = r ? r.data.n : 0;
    if (n >= tope) return false;
    const w = r ? await tienda.set(k, { n: n + 1 }, { onlyIfMatch: r.etag }) : await tienda.set(k, { n: 1 }, { onlyIfNew: true });
    if (w.modified) return true;
  }
  return false;
}
// La huella del IP (arreglo del 14 nov, hallado por el segundo constructor): un SHA-256 sin secreto se revierte probando los 4 mil millones de IP.
// Por eso es un HMAC con una sal de 32 bytes al azar que cambia cada día. La sal vive en la tienda (s/<día>), nunca en el repo,
// y se borra al día siguiente: después de eso nadie, ni quien tenga la tienda, puede saber de qué IP era una huella.
const aHex = b => [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
async function sal(tienda, ahora) {
  const k = `s/${dia(ahora)}`;
  for (let i = 0; i < 4; i++) {
    const r = await tienda.get(k);
    if (r && r.data && /^[0-9a-f]{64}$/.test(r.data.s)) return r.data.s;
    const s = aHex(crypto.getRandomValues(new Uint8Array(32)));
    const w = await tienda.set(k, { s }, { onlyIfNew: true });
    if (w.modified) { await limpiarHuellas(tienda, ahora); return s; }   // la primera del día borra las de antes aunque no corra la limpieza programada
  }
  throw new Error('sal');
}
async function huellaIp(tienda, ip, ahora) {
  const s = await sal(tienda, ahora), b = new Uint8Array(s.match(/../g).map(x => parseInt(x, 16)));
  const llave = await crypto.subtle.importKey('raw', b, { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return aHex(await crypto.subtle.sign('HMAC', llave, new TextEncoder().encode('ip:' + (ip || 'sin-ip')))).slice(0, 32);
}
async function hayCupo(tienda, ip, ahora) {
  const ipH = await huellaIp(tienda, ip, ahora);   // el IP no se guarda: solo su huella con la sal del día
  const kd = `n/d/${dia(ahora)}`, kh = `n/h/${hora(ahora)}/${ipH}`;
  const d = await tienda.get(kd), h = await tienda.get(kh);
  if ((d && d.data.n >= TOPE.porDia) || (h && h.data.n >= TOPE.porIpHora)) return false;
  return (await contar(tienda, kh, TOPE.porIpHora)) && (await contar(tienda, kd, TOPE.porDia));
}

// Borra los calendarios sin uso en más de TOPE.diasSinUso días, los contadores que ya pasaron y las sales de días anteriores. La corre cal-limpiar.mjs una vez al día.
// Un calendario de antes de esta regla (sin «u») toma el día de hoy: no se borra de una vez.
export async function limpiar(tienda, ahora = Date.now()) {
  const hoy = dia(ahora), limite = dia(ahora - TOPE.diasSinUso * 864e5);
  let borrados = 0;
  for (const k of await tienda.list('c/')) {
    const r = await tienda.get(k); if (!r) continue;
    if (!r.data.u) { await tienda.set(k, { ...r.data, u: hoy }, { onlyIfMatch: r.etag }); continue; }
    if (r.data.u < limite) { await tienda.del(k); borrados++; }
  }
  await limpiarHuellas(tienda, ahora);
  return borrados;
}
// Los contadores de días y horas que ya pasaron y las sales de días que ya pasaron. Una huella vive, a lo más, hasta la limpieza del día siguiente.
async function limpiarHuellas(tienda, ahora) {
  const hoy = dia(ahora), hh = hora(ahora);
  for (const k of await tienda.list('n/d/')) if (k.slice(4) < hoy) await tienda.del(k);
  for (const k of await tienda.list('n/h/')) if (k.slice(4, 17) < hh) await tienda.del(k);
  for (const k of await tienda.list('s/')) if (k.slice(2) < hoy) await tienda.del(k);
}

export async function manejar(req, tienda, op = {}) {
  const ahora = op.ahora || Date.now(), hoy = dia(ahora);
  const m = new URL(req.url).pathname.match(/\/api\/cal\/([^/]+?)(\.ics)?$/);
  if (!m || !HEX32.test(m[1])) return json({ error: 'ruta' }, 404);
  const clave = `c/${m[1]}`;

  if (req.method === 'GET' || req.method === 'HEAD') {
    if (!m[2]) return json({ error: 'ruta' }, 404);
    const r = await tienda.get(clave);
    if (!r) return json({ error: 'no' }, 404);
    if (r.data.u !== hoy) { try { await tienda.set(clave, { ...r.data, u: hoy }, { onlyIfMatch: r.etag }); } catch (e) {} }   // 6v8.11 g: leerlo es usarlo (una escritura por día)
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
    // revisor v7.85 H2: un PUT a un calendario que no existe solo lo crea si viene marcado (?nuevo=1, el primer «Agregar»);
    // así una subida rezagada después de «Borrar todo» no lo vuelve a crear.
    if (!r && new URL(req.url).searchParams.get('nuevo') !== '1') return json({ error: 'no' }, 404);
    if (!r && !op.sinTope && !(await hayCupo(tienda, op.ip, ahora))) return json({ error: 'tope' }, 429);   // 6v8.11 g (sinTope: solo servidor/local.mjs, para las pruebas de la app)
    const w = r ? await tienda.set(clave, { h, ics, u: hoy }, { onlyIfMatch: r.etag }) : await tienda.set(clave, { h, ics, u: hoy }, { onlyIfNew: true });
    return w.modified ? json({ ok: true }) : json({ error: 'cambio' }, 409);
  }
  if (req.method === 'DELETE') {
    if (r) await tienda.del(clave);
    return json(null, 204);
  }
  return json({ error: 'metodo' }, 405);
}
