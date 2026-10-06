// Prototipo S2: buzón de avisos para atajos de iPhone, diseño (b): el servidor ve el aviso en tránsito y lo guarda sellado.
// NO es código de producción. Mismo estilo que servidor/boveda.mjs (manejar(req, tienda, ahora)).
//
// Rutas:
//   PUT    /api/buzon/<id32>          la app registra su buzón: { pub, rh, wh }  (pub = clave pública X25519 en hex; rh/wh = SHA-256 de los tokens)
//   POST   /api/aviso/<id32><tok32>   el atajo manda el aviso (escritura sola): { fuente, texto, remitente, hora }
//   GET    /api/buzon/<id32>          la app pide lo que llegó (Bearer = token de lectura de 64 hex)
//   DELETE /api/buzon/<id32>/<n>      la app borra lo que ya recogió
const HEX32 = /^[0-9a-f]{32}$/;
const HEX64 = /^[0-9a-f]{64}$/;
export const MAX_CUERPO = 8 * 1024;       // un aviso no pasa de 8 KB
export const MAX_ITEMS = 200;             // tope de avisos esperando por buzón
const VIDA = 14 * 24 * 3600 * 1000;       // lo no recogido se descarta a los 14 días

const json = (c, e = 200) => new Response(c === null ? null : JSON.stringify(c), {
  status: e,
  headers: { 'content-type': 'application/json', 'cache-control': 'no-store', 'x-content-type-options': 'nosniff' },
});
const hex = (u8) => [...u8].map(x => x.toString(16).padStart(2, '0')).join('');
const unhex = (s) => Uint8Array.from(s.match(/../g).map(h => parseInt(h, 16)));
async function sha(texto) { return hex(new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(texto)))); }
function igual(a, b) {
  if (typeof a !== 'string' || typeof b !== 'string' || a.length !== b.length) return false;
  let d = 0; for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i); return d === 0;
}

// ---- Filtro del servidor (segunda barrera; la primera va dentro del atajo) ----
// Palabras de códigos de seguridad. Lista de ejemplo, no completa.
const DENEGAR = /(c[oó]digo|clave|token|otp|\bpin\b|contrase[nñ]a|verificaci[oó]n|no (lo )?comparta|one.?time)/i;
// Un aviso de pago trae una moneda junto a un número.
const MONTO = /((₡|¢|CRC|USD|\$)\s?\d[\d.,]*|\d[\d.,]*\s?(CRC|USD|colones|d[oó]lares))/i;
export function filtrar(a) {
  const t = String(a.texto ?? '') + ' ' + String(a.comercio ?? '');
  if (DENEGAR.test(t)) return 'codigo';
  if (a.fuente === 'wallet') return (a.monto != null && String(a.monto).length <= 24) ? null : 'sin-monto';
  if (!MONTO.test(t)) return 'sin-monto';
  return null;
}

// ---- Sellado: X25519 efímera + HKDF-SHA256 + AES-GCM-256. El servidor solo tiene la clave pública. ----
const enc = new TextEncoder();
async function claveAes(secreto, epk, pub) {
  const base = await crypto.subtle.importKey('raw', secreto, 'HKDF', false, ['deriveKey']);
  return crypto.subtle.deriveKey(
    { name: 'HKDF', hash: 'SHA-256', salt: new Uint8Array(0), info: enc.encode('hc-aviso-v1:' + epk + ':' + pub) },
    base, { name: 'AES-GCM', length: 256 }, false, ['encrypt', 'decrypt']);
}
export async function sellar(pubHex, buzon, objeto) {
  const pub = await crypto.subtle.importKey('raw', unhex(pubHex), { name: 'X25519' }, false, []);
  const eph = await crypto.subtle.generateKey({ name: 'X25519' }, true, ['deriveBits']);
  const epk = hex(new Uint8Array(await crypto.subtle.exportKey('raw', eph.publicKey)));
  const secreto = await crypto.subtle.deriveBits({ name: 'X25519', public: pub }, eph.privateKey, 256);
  const k = await claveAes(secreto, epk, pubHex);
  const iv = crypto.getRandomValues(new Uint8Array(12));
  const ct = await crypto.subtle.encrypt({ name: 'AES-GCM', iv, additionalData: enc.encode(buzon) }, k, enc.encode(JSON.stringify(objeto)));
  return { epk, iv: hex(iv), ct: hex(new Uint8Array(ct)) };
}
// Lado de la app (en producción corre en el teléfono, con la semilla derivada de la clave de rescate).
const PKCS8_X25519 = Uint8Array.from([0x30, 0x2e, 0x02, 0x01, 0x00, 0x30, 0x05, 0x06, 0x03, 0x2b, 0x65, 0x6e, 0x04, 0x22, 0x04, 0x20]);
export async function parDesdeSemilla(semilla32) {       // semilla: 32 bytes, p. ej. HKDF de la clave de rescate
  const pk8 = new Uint8Array(48); pk8.set(PKCS8_X25519); pk8.set(semilla32, 16);
  const priv = await crypto.subtle.importKey('pkcs8', pk8, { name: 'X25519' }, true, ['deriveBits']);
  const jwk = await crypto.subtle.exportKey('jwk', priv);
  const x = Uint8Array.from(atob(jwk.x.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0));
  return { priv, pubHex: hex(x) };
}
export async function abrir(priv, pubHex, buzon, sobre) {
  const epk = await crypto.subtle.importKey('raw', unhex(sobre.epk), { name: 'X25519' }, false, []);
  const secreto = await crypto.subtle.deriveBits({ name: 'X25519', public: epk }, priv, 256);
  const k = await claveAes(secreto, sobre.epk, pubHex);
  const pt = await crypto.subtle.decrypt({ name: 'AES-GCM', iv: unhex(sobre.iv), additionalData: enc.encode(buzon) }, k, unhex(sobre.ct));
  return JSON.parse(new TextDecoder().decode(pt));
}

// ---- Rutas ----
export async function manejar(req, tienda, ahora = Date.now(), opc = {}) {
  const url = new URL(req.url);
  const maxItems = opc.maxItems ?? MAX_ITEMS;

  let m = url.pathname.match(/^\/api\/aviso\/([0-9a-f]{64})$/);
  if (m) {                                           // la manda el atajo
    if (req.method !== 'POST') return json({ error: 'metodo' }, 405);
    const id = m[1].slice(0, 32), tok = m[1].slice(32);
    const b = await tienda.get('b/' + id);
    if (!b || !igual(b.data.wh, await sha(tok))) return json({ error: 'auth' }, 401);
    const texto = await req.text();
    if (texto.length > MAX_CUERPO) return json({ error: 'grande' }, 413);
    let a; try { a = JSON.parse(texto); } catch { return json({ error: 'cuerpo' }, 400); }
    if (!a || typeof a !== 'object' || !['sms', 'correo', 'wallet'].includes(a.fuente)) return json({ error: 'cuerpo' }, 400);
    const por = filtrar(a);
    if (por) return json({ ok: true, guardado: false }, 202);   // se descarta sin guardar ni anotar el texto
    const n = (await tienda.lista('a/' + id + '/')).length;
    if (n >= maxItems) return json({ error: 'lleno' }, 429);
    const objeto = { f: a.fuente, t: String(a.texto ?? '').slice(0, 2000), r: String(a.remitente ?? '').slice(0, 64),
      h: String(a.hora ?? '').slice(0, 40), c: String(a.comercio ?? '').slice(0, 120), m: a.monto != null ? String(a.monto).slice(0, 24) : null, v: ahora };
    const sobre = await sellar(b.data.pub, id, objeto);
    const num = String(ahora).padStart(13, '0') + '-' + hex(crypto.getRandomValues(new Uint8Array(4)));
    await tienda.set('a/' + id + '/' + num, { ...sobre, v: ahora });
    return json({ ok: true, guardado: true }, 201);
  }

  m = url.pathname.match(/^\/api\/buzon\/([0-9a-f]{32})(?:\/([0-9a-f-]{22}))?$/);
  if (!m) return json({ error: 'ruta' }, 404);
  const [, id, num] = m;

  if (req.method === 'PUT' && !num) {                // la app registra su buzón
    let o; try { o = JSON.parse(await req.text()); } catch { return json({ error: 'cuerpo' }, 400); }
    if (!o || !HEX64.test(o.pub || '') || !HEX64.test(o.rh || '') || !HEX64.test(o.wh || '')) return json({ error: 'cuerpo' }, 400);
    const r = await tienda.set('b/' + id, { pub: o.pub, rh: o.rh, wh: o.wh }, { onlyIfNew: true });
    return r.modified ? json({ ok: true }, 201) : json({ error: 'existe' }, 409);
  }
  const auth = (req.headers.get('authorization') || '').replace(/^Bearer /, '');
  const b = await tienda.get('b/' + id);
  if (!HEX64.test(auth) || !b || !igual(b.data.rh, await sha(auth))) return json({ error: 'auth' }, 401);
  if (req.method === 'GET' && !num) {
    const items = [];
    for (const k of await tienda.lista('a/' + id + '/')) {
      const r = await tienda.get(k);
      if (!r) continue;
      if (ahora - r.data.v > VIDA) { await tienda.del(k); continue; }
      items.push({ n: k.split('/')[2], epk: r.data.epk, iv: r.data.iv, ct: r.data.ct });
    }
    return json({ items });
  }
  if (req.method === 'DELETE' && num) { await tienda.del('a/' + id + '/' + num); return json(null, 204); }
  return json({ error: 'metodo' }, 405);
}

export function tiendaMemoria() {
  const M = new Map(); let n = 0;
  return {
    M,
    async get(k) { const v = M.get(k); return v ? { data: JSON.parse(v.d), etag: v.e } : null; },
    async set(k, data, c = {}) {
      const v = M.get(k);
      if (c.onlyIfNew && v) return { modified: false };
      M.set(k, { d: JSON.stringify(data), e: 'e' + (++n) }); return { modified: true };
    },
    async del(k) { M.delete(k); },
    async lista(prefijo) { return [...M.keys()].filter(k => k.startsWith(prefijo)).sort(); },
  };
}
export { sha, hex, unhex };
