// Función de Netlify para el calendario de recordatorios (spec 6ab.2). La lógica está en servidor/calendario.mjs.
import { getStore } from '@netlify/blobs';
import { manejar } from '../../servidor/calendario.mjs';

function tienda() {
  const s = getStore({ name: 'calendario', consistency: 'strong' });
  return {
    async get(k) { return (await s.getWithMetadata(k, { type: 'json' })) || null; },
    async set(k, data, c) { return s.setJSON(k, data, c); },
    async del(k) { await s.delete(k); },
    async list(prefix) { const { blobs } = await s.list({ prefix }); return blobs.map(b => b.key); },   // spec 6v8.11 g
  };
}

export { tienda };
// spec 6v8.11 g: context.ip es el IP de quien pide (Netlify); el tope de calendarios nuevos usa solo su huella. rateLimit: 60 pedidos por minuto por IP.
export default async (req, context) => manejar(req, tienda(), { ip: context && context.ip });
export const config = { path: '/api/cal/*', rateLimit: { windowLimit: 60, windowSize: 60, aggregateBy: ['ip', 'domain'] } };
