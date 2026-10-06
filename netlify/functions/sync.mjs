// Función de Netlify para el respaldo cifrado (spec 6j). La lógica está en servidor/boveda.mjs.
import { getStore } from '@netlify/blobs';
import { manejar } from '../../servidor/boveda.mjs';

// Bóveda según dónde corre: producción, la real; la rama beta (beta--…), la de beta;
// todo lo demás (otras ramas, vistas previas, netlify dev, sin datos), la de prueba.
export function nombreBoveda(context, url) {
  const ctx = context && context.deploy ? context.deploy.context : '';
  if (ctx === 'production') return 'boveda';
  let host = '';
  try { host = new URL(url).hostname; } catch (e) { host = ''; }
  return host.startsWith('beta--') ? 'boveda-beta' : 'boveda-prueba';
}

function tienda(nombre) {
  const s = getStore({ name: nombre, consistency: 'strong' });
  return {
    async get(k) { return (await s.getWithMetadata(k, { type: 'json' })) || null; },
    async set(k, data, c) { return s.setJSON(k, data, c); },
    async del(k) { await s.delete(k); },
  };
}

export default async (req, context) => {
  const nombre = nombreBoveda(context, req && req.url);
  const r = await manejar(req, tienda(nombre));
  const h = new Headers(r.headers);
  h.set('x-hc-boveda', nombre);
  return new Response(r.body, { status: r.status, statusText: r.statusText, headers: h });
};
export const config = { path: '/api/sync/*' };
