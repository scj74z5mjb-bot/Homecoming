// Buzón de correos del banco reenviados (prototipo S3, diseño (b)): el servidor VE el correo mientras lo revisa
// y lo GUARDA solo sellado con la llave pública del teléfono. Misma forma que servidor/boveda.mjs:
// manejar(req, tienda, config, ahora) con tienda { get, set, del, list }.
import { createRequire } from 'node:module';
import PostalMime from 'postal-mime';
import { sellar } from './sobre.mjs';
const require = createRequire(import.meta.url);
const { authenticate } = require('mailauth');

const ID = /^[a-z2-7]{20}$/;
const HEX64 = /^[0-9a-f]{64}$/;
const MAX_RAW = 256 * 1024;
const MAX_ITEMS = 50;
export const VIDA = 7 * 24 * 3600 * 1000;
const CODIGOS = /(c[oó]digo|clave|contrase[ñn]a|\botp\b|\bpin\b|token|verificaci[oó]n)/i;

const json = (o, st = 200) => new Response(o === null ? null : JSON.stringify(o), { status: st, headers: { 'content-type': 'application/json', 'cache-control': 'no-store' } });
async function sha(t) { const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t)); return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join(''); }
const igual = (a, b) => typeof a === 'string' && typeof b === 'string' && a.length === b.length && [...a].reduce((d, c, i) => d | (c.charCodeAt(0) ^ b.charCodeAt(i)), 0) === 0;
export const aTexto = (h) => h.replace(/<(script|style)[\s\S]*?<\/\1>/gi, ' ').replace(/<br\s*\/?>|<\/(p|div|tr|li|h\d)>/gi, '\n').replace(/<\/t[dh]>/gi, '  ').replace(/<[^>]+>/g, ' ').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/[ \t]+/g, ' ').replace(/\n\s*\n+/g, '\n').trim();
const dominioDe = (dir) => String(dir || '').split('@').pop().toLowerCase();
const dentro = (d, lista) => lista.some(x => d === x || d.endsWith('.' + x));

// Decide si el correo viene del banco (o del aviso de Gmail) mirando lo que DKIM dice, no lo que el correo dice de sí mismo.
export async function revisar(raw, cfg) {
  const a = await authenticate(raw, { mta: cfg.mta || 'recibe.homecoming', resolver: cfg.resolver, disableArc: false });
  const de = a.dmarc?.status?.header?.from || '';
  const alineado = a.dkim.results.some(r => r.status.result === 'pass' && r.status.aligned);
  return { de, alineado, dkim: a.dkim.results[0]?.status.result ?? 'none', dmarc: a.dmarc?.status?.result ?? 'none', arc: a.arc?.status?.result ?? 'none' };
}

export async function manejar(req, tienda, cfg, ahora = Date.now()) {
  const u = new URL(req.url);
  const m = u.pathname.match(/^\/api\/correo\/(m|c|entrada)(?:\/([a-z2-7]{20}))?(?:\/([A-Za-z0-9._-]{1,80}))?$/);
  if (!m) return json({ error: 'ruta' }, 404);
  const [, tipo, id, item] = m;

  // --- Entrada: la llama solo nuestro Worker de Cloudflare, con un secreto compartido.
  if (tipo === 'entrada') {
    if (req.method !== 'POST') return json({ error: 'metodo' }, 405);
    if (!igual(req.headers.get('x-entrada') || '', cfg.secretoEntrada)) return json({ error: 'auth' }, 401);
    const para = (req.headers.get('x-to') || '').toLowerCase();
    const local = para.split('@')[0].split('+')[0];
    if (!ID.test(local)) return json({ error: 'direccion' }, 404);
    const mb = await tienda.get('m/' + local);
    if (!mb) return json({ error: 'direccion' }, 404);                 // el Worker rechaza con 550 y el remitente se entera
    const buf = new Uint8Array(await req.arrayBuffer());
    if (buf.length > MAX_RAW) return json({ error: 'grande' }, 413);
    const raw = Buffer.from(buf);
    const p = await PostalMime.parse(raw);
    const texto = (p.text && p.text.trim()) || aTexto(p.html || '');
    const asunto = p.subject || '';
    const v = await revisar(raw, cfg);
    const dom = dominioDe(p.from?.address);
    let clase = null;
    if (v.alineado && dentro(dom, cfg.confirmaciones)) clase = 'confirmacion';   // el aviso de Gmail al agregar la dirección
    else if (v.alineado && dentro(dom, Object.keys(cfg.bancos))) clase = 'banco';
    if (!clase) { await contar(tienda, 'no-verificado'); await descartar(tienda, local, 'noverificado', ahora); return json({ guardado: false, motivo: 'no-verificado' }, 202); }
    if (clase === 'banco' && CODIGOS.test(asunto + '\n' + texto)) { await contar(tienda, 'codigo'); await descartar(tienda, local, 'codigo', ahora); return json({ guardado: false, motivo: 'codigo' }, 202); }
    // el mismo Message-ID no se guarda dos veces (Gmail puede reenviar repetido; un atacante no puede repetir lo que ya se guardó)
    const mid = p.messageId || '';
    if (mid) {
      const dk = `d/${local}/${await sha(mid)}`;
      const visto = await tienda.get(dk);
      if (visto && visto.vence > ahora) { await contar(tienda, 'repetido'); return json({ guardado: false, motivo: 'repetido' }, 202); }
      await tienda.set(dk, { vence: ahora + VIDA });
    }
    // limpieza perezosa y tope
    const viejos = await tienda.list(`c/${local}/`);
    for (const k of viejos) { const x = await tienda.get(k); if (x && x.vence <= ahora) await tienda.del(k); }
    if ((await tienda.list(`c/${local}/`)).length >= MAX_ITEMS) return json({ guardado: false, motivo: 'lleno' }, 202);
    const clave = `${String(ahora).padStart(14, '0')}-${crypto.randomUUID().slice(0, 8)}`;
    const cuerpo = JSON.stringify({ clase, banco: clase === 'banco' ? cfg.bancos[Object.keys(cfg.bancos).find(b => dentro(dom, [b]))] : 'gmail', de: p.from?.address || '', asunto, fecha: p.date || null, texto, verificado: { dkim: v.dkim, dmarc: v.dmarc, dominio: v.de } });
    const sobre = await sellar(mb.pub, cuerpo, `${local}/${clave}`);
    await tienda.set(`c/${local}/${clave}`, { sobre, vence: ahora + VIDA });
    await contar(tienda, clase);
    return json({ guardado: true, clase }, 201);
  }

  // --- De aquí en adelante: la app, con su token de lectura (64 hex). El servidor guarda solo su SHA-256.
  if (!id) return json({ error: 'ruta' }, 404);
  const auth = (req.headers.get('authorization') || '').replace(/^Bearer /, '');
  if (!HEX64.test(auth)) return json({ error: 'auth' }, 401);
  const h = await sha(auth);
  const mb = await tienda.get('m/' + id);

  if (tipo === 'm') {
    if (req.method === 'PUT') {
      if (mb) return igual(mb.h, h) ? json({ ok: true }) : json({ error: 'auth' }, 401);
      const o = await req.json().catch(() => null);
      const k = o && o.pub;
      if (!k || k.kty !== 'EC' || k.crv !== 'P-256' || typeof k.x !== 'string' || typeof k.y !== 'string') return json({ error: 'cuerpo' }, 400);
      await tienda.set('m/' + id, { h, pub: { kty: 'EC', crv: 'P-256', x: k.x, y: k.y, ext: true }, creado: ahora });
      return json({ ok: true }, 201);
    }
    if (!mb || !igual(mb.h, h)) return json({ error: 'auth' }, 401);
    if (req.method === 'DELETE') { for (const pre of [`c/${id}/`, `d/${id}/`]) for (const k of await tienda.list(pre)) await tienda.del(k); await tienda.del('r/' + id); await tienda.del('m/' + id); return json(null, 204); }
    return json({ error: 'metodo' }, 405);
  }
  if (!mb || !igual(mb.h, h)) return json({ error: 'auth' }, 401);
  if (req.method === 'GET' && !item) {
    const out = [];
    for (const k of await tienda.list(`c/${id}/`)) { const x = await tienda.get(k); if (x && x.vence > ahora) out.push({ clave: k.split('/')[2], sobre: x.sobre }); }
    const dsc = (await tienda.get('r/' + id)) || { noverificado: 0, codigo: 0, desde: ahora };
    return json({ correos: out, descartados: { noverificado: dsc.noverificado, codigo: dsc.codigo, desde: dsc.desde } });
  }
  if (req.method === 'DELETE' && item) { await tienda.del(`c/${id}/${item}`); return json(null, 204); }
  return json({ error: 'metodo' }, 405);
}

// Contadores SIN contenido: cuántos llegaron, cuántos se descartaron y por qué. Sirven para saber si un formato se rompió.
// Por buzón: cuántos llegaron y se tiraron (sin contenido). La app avisa si son muchos: señal de que reenvían todo el correo.
async function descartar(tienda, id, k, ahora) {
  let r = (await tienda.get('r/' + id)) || { noverificado: 0, codigo: 0, desde: ahora };
  if (ahora - r.desde > 24 * 3600 * 1000) r = { noverificado: 0, codigo: 0, desde: ahora };
  r[k] = (r[k] || 0) + 1; await tienda.set('r/' + id, r);
}
async function contar(tienda, k) {
  const dia = new Date().toISOString().slice(0, 10), c = `n/${dia}/${k}`;
  const x = await tienda.get(c); await tienda.set(c, { n: (x?.n || 0) + 1 });
}

export function tiendaMemoria() {
  const M = new Map();
  return {
    M,
    async get(k) { const v = M.get(k); return v ? JSON.parse(v) : null; },
    async set(k, d) { M.set(k, JSON.stringify(d)); },
    async del(k) { M.delete(k); },
    async list(prefijo) { return [...M.keys()].filter(k => k.startsWith(prefijo)).sort(); },
  };
}
