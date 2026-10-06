// Buzón sellado (S1): la lógica no depende de Netlify, igual que servidor/boveda.mjs.
// manejar(req, tienda, ahora) → Response. La tienda: get(k) → {data, etag}|null · set(k, data, cond) → {modified} · del(k) · list(prefijo) → [claves].
// Claves: b/<id> = registro del buzón · d/<huella del token de depósito> = {id} (para que el atajo lleve UN solo secreto) · a/<id>/<hora13>-<azar8> = un aviso sellado.
// NUNCA se escribe el cuerpo, los encabezados ni los tokens en ningún registro (no hay console.log aquí).
import { sellar, importarPub, aB64, deB64 } from './sellado.mjs';

const HEX32 = /^[0-9a-f]{32}$/, HEX64 = /^[0-9a-f]{64}$/, NAVISO = /^\d{13}-[0-9a-f]{8}$/;
export const LIMITES = {
  CUERPO: 64 * 1024,                 // bytes del aviso que entra (un correo de BAC mide ~2 KB; con HTML, hasta ~30 KB)
  AVISOS: 100,                       // avisos esperando a la vez por buzón; al llegar el 101 se borra el más viejo
  VIDA: 14 * 24 * 3600 * 1000,       // un aviso sin recoger se borra a los 14 días
  PAGINA: 20,                        // avisos por respuesta de recoger
};
const json = (cuerpo, estado = 200, extra = {}) => new Response(cuerpo === null ? null : JSON.stringify(cuerpo), {
  status: estado, headers: { 'content-type': 'application/json', 'cache-control': 'no-store', 'x-content-type-options': 'nosniff', ...extra } });
async function huella(t) { return [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t)))].map(x => x.toString(16).padStart(2, '0')).join(''); }
function igual(a, b) { if (typeof a !== 'string' || typeof b !== 'string' || a.length !== b.length) return false; let d = 0; for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i); return d === 0; }
const azar8 = () => [...crypto.getRandomValues(new Uint8Array(4))].map(x => x.toString(16).padStart(2, '0')).join('');
const horaDe = (clave) => +clave.split('/')[2].slice(0, 13);

async function leerBytes(req, max) {
  const cl = +req.headers.get('content-length');
  if (cl > max) return null;                         // se corta antes de leer si el encabezado ya dice que es grande
  const b = new Uint8Array(await req.arrayBuffer());
  return b.byteLength > max ? null : b;              // y se vuelve a medir en bytes (el encabezado puede mentir)
}
async function leerJson(req, max = 4096) {
  const b = await leerBytes(req, max); if (!b) return null;
  try { const o = JSON.parse(new TextDecoder().decode(b)); return o && typeof o === 'object' ? o : null; } catch { return null; }
}
async function purgar(tienda, id, ahora) {           // borra los vencidos mirando solo el nombre de la clave: no abre nada
  const todas = (await tienda.list(`a/${id}/`)).sort(), vivas = [];
  for (const k of todas) { if (horaDe(k) + LIMITES.VIDA <= ahora) await tienda.del(k); else vivas.push(k); }
  return vivas;
}

// DEPOSITAR (atajo, correo reenviado): UN secreto, el token de depósito, en el encabezado; el servidor busca a qué buzón pertenece.
async function depositar(req, tienda, ahora) {
  if (req.method !== 'POST') return json({ error: 'metodo' }, 405);
  const token = (req.headers.get('authorization') || '').replace(/^Bearer /, '');
  if (!HEX64.test(token)) return json({ error: 'auth' }, 401);
  const h = await huella(token), ix = await tienda.get(`d/${h}`), reg = ix && await tienda.get(`b/${ix.data.id}`);
  if (!reg || !igual(reg.data.dep, h)) return json({ error: 'auth' }, 401);
  const id = ix.data.id, cuerpo = await leerBytes(req, LIMITES.CUERPO);
  if (!cuerpo || cuerpo.byteLength === 0) return json({ error: 'tamano' }, 413);
  const vivas = await purgar(tienda, id, ahora);
  for (const k of vivas.slice(0, Math.max(0, vivas.length - LIMITES.AVISOS + 1))) await tienda.del(k);   // lleno: sale el más viejo (el nuevo importa más que el de hace dos semanas)
  const n = `${String(ahora).padStart(13, '0')}-${azar8()}`;
  const sobre = await sellar(reg.data.ver, deB64(reg.data.pub), cuerpo, `hc-buzon-v1|${id}|${n}`);   // aquí el aviso existe en claro en memoria, un instante
  const w = await tienda.set(`a/${id}/${n}`, { s: aB64(sobre) }, { onlyIfNew: true });
  return w.modified ? json({ ok: true }, 202) : json({ error: 'reintentar' }, 503);
}

export async function manejar(req, tienda, ahora = Date.now()) {
  const ruta = new URL(req.url).pathname;
  if (/\/api\/depositar$/.test(ruta)) return depositar(req, tienda, ahora);
  const m = ruta.match(/\/api\/buzon\/([0-9a-f]{32})(?:\/(avisos|borrar|dep))?$/);
  if (!m) return json({ error: 'ruta' }, 404);
  const [, id, sub] = m, claveB = `b/${id}`;

  if (!sub && req.method === 'PUT') {                // registrar: la pública del teléfono y las HUELLAS de los dos tokens
    const o = await leerJson(req);
    if (!o || !HEX64.test(o.dep || '') || !HEX64.test(o.rec || '') || o.dep === o.rec || typeof o.pub !== 'string') return json({ error: 'cuerpo' }, 400);
    const ver = +o.ver; let pub;
    try { pub = deB64(o.pub); await importarPub(ver, pub); } catch { return json({ error: 'pub' }, 400); }
    const r = await tienda.set(claveB, { ver, pub: o.pub, dep: o.dep, rec: o.rec, creado: ahora }, { onlyIfNew: true });
    if (!r.modified) return json({ error: 'existe' }, 409);
    const d = await tienda.set(`d/${o.dep}`, { id }, { onlyIfNew: true });
    if (!d.modified) { await tienda.del(claveB); return json({ error: 'existe' }, 409); }
    return json({ ok: true }, 201);
  }

  const token = (req.headers.get('authorization') || '').replace(/^Bearer /, '');
  if (!HEX64.test(token)) return json({ error: 'auth' }, 401);
  const reg = await tienda.get(claveB), h = await huella(token);
  const esRec = !!reg && igual(reg.data.rec, h);

  if (!esRec) return json({ error: 'auth' }, 401);   // todo lo demás: solo el teléfono, con el token de recoger

  if (!sub && req.method === 'GET') { const vivas = await purgar(tienda, id, ahora); return json({ ver: reg.data.ver, pub: reg.data.pub, creado: reg.data.creado, avisos: vivas.length }); }
  if (!sub && req.method === 'DELETE') { for (const k of await tienda.list(`a/${id}/`)) await tienda.del(k); await tienda.del(`d/${reg.data.dep}`); await tienda.del(claveB); return json(null, 204); }
  if (sub === 'dep' && req.method === 'PUT') {      // cambiar el token de depósito (se filtró): el viejo deja de servir al instante
    const o = await leerJson(req);
    if (!o || !HEX64.test(o.dep || '') || o.dep === reg.data.rec) return json({ error: 'cuerpo' }, 400);
    const d = await tienda.set(`d/${o.dep}`, { id }, { onlyIfNew: true });
    if (!d.modified) return json({ error: 'existe' }, 409);
    await tienda.set(claveB, { ...reg.data, dep: o.dep }, { onlyIfMatch: reg.etag });
    await tienda.del(`d/${reg.data.dep}`);            // el token viejo deja de servir al instante
    return json({ ok: true });
  }
  if (sub === 'avisos' && req.method === 'GET') {    // RECOGER: los sobres tal cual; el servidor no los abre
    const vivas = await purgar(tienda, id, ahora), pagina = vivas.slice(0, LIMITES.PAGINA), avisos = [];
    for (const k of pagina) { const r = await tienda.get(k); if (r) avisos.push({ n: k.split('/')[2], t: horaDe(k), s: r.data.s }); }
    return json({ avisos, mas: vivas.length > pagina.length });
  }
  if (sub === 'borrar' && req.method === 'POST') {   // el teléfono confirma que ya guardó estos; se repite sin daño
    const o = await leerJson(req);
    if (!o || !Array.isArray(o.n) || o.n.length > LIMITES.PAGINA || !o.n.every(x => NAVISO.test(x))) return json({ error: 'cuerpo' }, 400);
    for (const n of o.n) await tienda.del(`a/${id}/${n}`);
    return json({ ok: true });
  }
  return json({ error: 'metodo' }, 405);
}

// Tienda en memoria con list(prefijo), para las pruebas. (La de servidor/boveda.mjs no tiene list: hay que agregarla a la interfaz.)
export function tiendaMemoria() {
  const M = new Map(); let n = 0;
  return { M,
    async get(k) { const v = M.get(k); return v ? { data: JSON.parse(v.d), etag: v.e } : null; },
    async set(k, data, c = {}) { const v = M.get(k); if (c.onlyIfNew && v) return { modified: false }; if (c.onlyIfMatch && (!v || v.e !== c.onlyIfMatch)) return { modified: false };
      const e = 'e' + (++n); M.set(k, { d: JSON.stringify(data), e }); return { modified: true, etag: e }; },
    async del(k) { M.delete(k); },
    async list(p) { return [...M.keys()].filter(k => k.startsWith(p)); } };
}
