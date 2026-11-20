// Función de Netlify para el respaldo cifrado (spec 6j). La lógica está en servidor/boveda.mjs.
// Spec 6v8.49 punto 1 (Wil 20 nov, «Solo tu teléfono»): vuelve al sitio (deshace 6bl.5 punto 1 y K072).
import { getStore } from '@netlify/blobs';
import { manejar } from '../../servidor/boveda.mjs';

// Bóveda según dónde corre (6j «Beta y bóveda», Wilmer 6 oct): producción, la real; la rama beta (beta--…), la de beta;
// todo lo demás (otras ramas, vistas previas, netlify dev, sin datos), la de prueba. Viene de beta-prueba (087c583c).
export function nombreBoveda(context, url) {
  const ctx = context && context.deploy ? context.deploy.context : '';
  if (ctx === 'production') return 'boveda';
  let host = '';
  try { host = new URL(url).hostname; } catch (e) { host = ''; }
  return host.startsWith('beta--') ? 'boveda-beta' : 'boveda-prueba';
}

export function tienda(nombre) {
  const s = getStore({ name: nombre, consistency: 'strong' });
  return {
    async get(k) { return (await s.getWithMetadata(k, { type: 'json' })) || null; },
    async set(k, data, c) { return s.setJSON(k, data, c); },   // 6v8.49 2 a: boveda.mjs confirma con el etag y leyendo otra vez
    async del(k) { await s.delete(k); },
    async list(prefix) { const { blobs } = await s.list({ prefix }); return blobs.map(b => b.key); },   // 6v8.49 2 h (limpiar)
  };
}

export default async (req, context) => {
  const nombre = nombreBoveda(context, req && req.url);
  const r = await manejar(req, tienda(nombre), Date.now(), { codigos: false });   // 6v8.49 2 e: sin códigos en la beta
  const h = new Headers(r.headers);
  h.set('x-hc-boveda', nombre);
  return new Response(r.body, { status: r.status, statusText: r.statusText, headers: h });
};
// 6v8.49 2 d (cri-08): el mismo tope que el calendario, 60 pedidos por minuto por IP.
export const config = { path: '/api/sync/*', rateLimit: { windowLimit: 60, windowSize: 60, aggregateBy: ['ip', 'domain'] } };
