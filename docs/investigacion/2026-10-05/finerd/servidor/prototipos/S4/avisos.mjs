// S4 · servidor de avisos (prototipo; mismo estilo que servidor/boveda.mjs: la lógica no depende de Netlify).
// Guarda por teléfono: la dirección de su suscripción de push (endpoint) y una cola de avisos con hora de envío.
// Cada aviso puede traer el contenido YA CERRADO por el teléfono (forma iii) o ir sin contenido (formas i y ii).
// El servidor NUNCA recibe p256dh ni auth: no puede cerrar ni abrir nada.
// MUT=nombre activa un fallo puesto a propósito (para ver que las pruebas lo notan).
const MUT = (typeof process !== 'undefined' && process.env.MUT) || '';
const HEX32 = /^[0-9a-f]{32}$/;
const MAX_ITEMS = 60, MAX_BYTES = 4096, GRACIA = 6 * 3600 * 1000;
const b64u = (u8) => Buffer.from(u8).toString('base64url');
const json = (o, s = 200) => new Response(o === null ? null : JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json', 'cache-control': 'no-store' } });
const huella = async (t) => Buffer.from(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t))).toString('hex');
const igual = (a, b) => typeof a === 'string' && typeof b === 'string' && a.length === b.length && [...a].reduce((d, c, i) => d | (c.charCodeAt(0) ^ b.charCodeAt(i)), 0) === 0;
const ymd = (ms) => new Date(ms).toISOString().slice(0, 10).replace(/-/g, '');

// Solo se le habla a servicios de push conocidos (si no, el teléfono podría hacer que el servidor pida cualquier dirección: SSRF).
export const SERVICIOS = [/^https:\/\/[a-z0-9.-]+\.push\.apple\.com\//, /^https:\/\/fcm\.googleapis\.com\//, /^https:\/\/updates\.push\.services\.mozilla\.com\//, /^https:\/\/[a-z0-9.-]+\.notify\.windows\.com\//];
const permitido = (ep, extra) => MUT === 'sin-lista' ? true : (typeof ep === 'string' && ep.length < 1024 && (SERVICIOS.some(r => r.test(ep)) || (extra || []).some(r => r.test(ep))));

export async function manejar(req, tienda, ahora = Date.now(), cfg = {}) {
  const m = new URL(req.url).pathname.match(/\/api\/avisos\/([^/]+)(\/cola)?$/);
  if (!m || !HEX32.test(m[1])) return json({ error: 'ruta' }, 404);
  const id = m[1], cola = !!m[2];
  const auth = (req.headers.get('authorization') || '').replace(/^Bearer /, '');
  if (!/^[0-9a-f]{64}$/.test(auth)) return json({ error: 'auth' }, 401);
  const h = await huella(auth), dev = await tienda.get('dev/' + id);
  if (dev && MUT !== 'sin-token' && !igual(dev.data.h, h)) return json({ error: 'auth' }, 401);

  if (!cola && req.method === 'PUT') {                      // registrar o cambiar la dirección del push
    let o; try { o = await req.json(); } catch { return json({ error: 'cuerpo' }, 400); }
    if (!permitido(o.ep, cfg.permitidos)) return json({ error: 'ep' }, 400);
    await tienda.set('dev/' + id, { h, ep: o.ep, dias: (dev && dev.data.dias) || [] });
    return json({ ok: true }, dev ? 200 : 201);
  }
  if (!cola && req.method === 'DELETE') { if (dev) await borrarTodo(tienda, id); return json(null, 204); }
  if (!dev) return json({ error: 'no' }, 404);
  if (cola && req.method === 'PUT') {                       // el teléfono manda su cola completa; reemplaza la anterior (se puede repetir)
    const txt = await req.text(); if (txt.length > 400000) return json({ error: 'cuerpo' }, 413);
    let o; try { o = JSON.parse(txt); } catch { return json({ error: 'cuerpo' }, 400); }
    const items = o.items;
    if (!Array.isArray(items) || items.length > MAX_ITEMS) return json({ error: 'items' }, 400);
    const porDia = new Map();
    for (const it of items) {
      const c = it.c ? Buffer.from(it.c, 'base64url') : Buffer.alloc(0);
      if (!Number.isFinite(it.a) || !Number.isInteger(it.n) || it.n < 0 || it.n > 1e9) return json({ error: 'item' }, 400);
      if (c.length > MAX_BYTES - (MUT === 'sin-tope' ? 1e9 : 0)) return json({ error: 'grande' }, 413);
      const t = Math.min(Math.max(Math.trunc(it.t || 86400), 60), 7 * 86400);
      const k = ymd(it.a); if (!porDia.has(k)) porDia.set(k, []);
      porDia.get(k).push({ n: it.n, a: it.a, c: it.c || '', t });
    }
    await borrarCola(tienda, id, dev.data);
    for (const [k, v] of porDia) await tienda.set(`dia/${k}/${id}`, v);
    await tienda.set('dev/' + id, { ...dev.data, dias: [...porDia.keys()] });   // así borrar no recorre todo el almacén
    return json({ ok: true, items: items.length });
  }
  return json({ error: 'metodo' }, 405);
}
async function borrarCola(tienda, id, dev) { for (const d of (dev && dev.dias) || []) await tienda.del(`dia/${d}/${id}`); }
async function borrarTodo(tienda, id) { const d = await tienda.get('dev/' + id); await borrarCola(tienda, id, d && d.data); await tienda.del('dev/' + id); }

// ——— VAPID (RFC 8292): el servidor firma con su llave; la suscripción se hizo con la pública. ———
export async function nuevoVapid() {
  const par = await crypto.subtle.generateKey({ name: 'ECDSA', namedCurve: 'P-256' }, true, ['sign']);
  return { priv: await crypto.subtle.exportKey('jwk', par.privateKey), pub: b64u(new Uint8Array(await crypto.subtle.exportKey('raw', par.publicKey))) };
}
const jwtCache = new Map();    // Apple pide no renovar el JWT más de una vez por hora: uno por servicio (aud), válido 12 h
async function vapidHeader(vapid, ep, ahora) {
  const aud = new URL(ep).origin, ck = aud + '|' + vapid.pub, c = jwtCache.get(ck);
  if (c && c.exp > ahora / 1000 + 3600 && MUT !== 'jwt-nuevo') return c.h;
  const exp = Math.floor(ahora / 1000) + 12 * 3600;
  const cab = b64u(Buffer.from(JSON.stringify({ typ: 'JWT', alg: 'ES256' }))), cu = b64u(Buffer.from(JSON.stringify({ aud: MUT === 'sin-aud' ? 'https://x' : aud, exp, sub: vapid.sub || 'mailto:avisos@example.invalid' })));
  const k = await crypto.subtle.importKey('jwk', vapid.priv, { name: 'ECDSA', namedCurve: 'P-256' }, false, ['sign']);
  const firma = b64u(new Uint8Array(await crypto.subtle.sign({ name: 'ECDSA', hash: 'SHA-256' }, k, Buffer.from(cab + '.' + cu))));
  const h = `vapid t=${cab}.${cu}.${firma}, k=${vapid.pub}`;
  jwtCache.set(ck, { h, exp }); return h;
}

// ——— El reloj (función programada): manda lo que ya toca. Devuelve un resumen sin datos. ———
export async function enviarVencidos(tienda, ahora, { fetch: f = fetch, vapid }) {
  const r = { enviados: 0, reintentar: 0, descartados: 0, dispositivos_borrados: 0, error_config: 0 };
  const dias = new Set([ymd(ahora), ymd(ahora - 86400000)]);
  for (const dia of dias) for (const k of await tienda.list(`dia/${dia}/`)) {
    const id = k.split('/')[2], lista = (await tienda.get(k)).data, dev = await tienda.get('dev/' + id);
    if (!dev) { await tienda.del(k); continue; }
    const quedan = [];
    for (const it of lista) {
      if (it.a > ahora && MUT !== 'temprano') { quedan.push(it); continue; }              // todavía no
      if (it.a < ahora - GRACIA && MUT !== 'sin-gracia') { r.descartados++; continue; }       // llegó muy tarde: un «hoy vence» de ayer ya no sirve
      let res;
      try {
        res = await f(dev.data.ep, { method: 'POST', headers: { TTL: String(it.t), Urgency: 'high', Topic: `hc${it.n}`, Authorization: await vapidHeader(vapid, dev.data.ep, ahora), ...(it.c ? { 'Content-Encoding': 'aes128gcm', 'Content-Type': 'application/octet-stream' } : {}) }, body: it.c ? Buffer.from(it.c, 'base64url') : undefined });
      } catch { quedan.push(it); r.reintentar++; continue; }
      if (res.status === 201) { r.enviados++; if (MUT === 'no-borra') quedan.push(it); }
      else if (res.status === 404 || res.status === 410) { await borrarTodo(tienda, id); r.dispositivos_borrados++; quedan.length = 0; break; }   // la suscripción ya no existe
      else if (res.status === 413 || res.status === 400) r.descartados++;
      else if (res.status === 403 || res.status === 401) { quedan.push(it); r.error_config++; }
      else { quedan.push(it); r.reintentar++; }                                          // 429, 5xx: se intenta en la próxima corrida
    }
    if (quedan.length) await tienda.set(k, quedan); else await tienda.del(k);
  }
  return r;
}

export function tiendaMemoria() {
  const M = new Map();
  return { M, async get(k) { const v = M.get(k); return v ? { data: JSON.parse(v) } : null; }, async set(k, d) { M.set(k, JSON.stringify(d)); }, async del(k) { M.delete(k); }, async list(p) { return [...M.keys()].filter(k => k.startsWith(p)); } };
}
