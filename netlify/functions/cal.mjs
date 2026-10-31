// Función de Netlify para el calendario de recordatorios (spec 6ab.2). La lógica está en servidor/calendario.mjs.
import { getStore } from '@netlify/blobs';
import { manejar } from '../../servidor/calendario.mjs';

function tienda() {
  const s = getStore({ name: 'calendario', consistency: 'strong' });
  return {
    async get(k) { return (await s.getWithMetadata(k, { type: 'json' })) || null; },
    async set(k, data, c) { return s.setJSON(k, data, c); },
    async del(k) { await s.delete(k); },
  };
}

export default async (req) => manejar(req, tienda());
export const config = { path: '/api/cal/*' };
