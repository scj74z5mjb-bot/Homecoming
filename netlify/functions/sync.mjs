// Función de Netlify para el respaldo cifrado (spec 6j). La lógica está en servidor/boveda.mjs.
import { getStore } from '@netlify/blobs';
import { manejar } from '../../servidor/boveda.mjs';

function tienda() {
  const s = getStore({ name: 'boveda', consistency: 'strong' });
  return {
    async get(k) { return (await s.getWithMetadata(k, { type: 'json' })) || null; },
    async set(k, data, c) { return s.setJSON(k, data, c); },
    async del(k) { await s.delete(k); },
  };
}

export default async (req) => manejar(req, tienda());
export const config = { path: '/api/sync/*' };
