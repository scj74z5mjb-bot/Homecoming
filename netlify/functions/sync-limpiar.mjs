// Spec 6v8.49 2 h (Wil 20 nov 07:22:07Z): una vez al día borra las bóvedas sin uso en 90 días y los códigos vencidos.
// La lógica está en servidor/boveda.mjs (limpiar), probada en pruebas/v8/boveda49.mjs. Por si lo programado no corre en una rama,
// el primer pedido del día a /api/sync también la corre (alDia).
// Revisión 20 nov R3: recorre las tres bóvedas por su nombre. Una función programada puede no saber en qué rama corre, y la de la beta
// (boveda-beta) solo se limpiaría con pedidos. Un error en una no corta las otras; queda un renglón fijo en los registros (R5).
import { tienda } from './sync.mjs';
import { limpiar } from '../../servidor/boveda.mjs';

export const BOVEDAS = ['boveda', 'boveda-beta', 'boveda-prueba'];

export default async () => {
  let n = 0;
  for (const nombre of BOVEDAS) {
    try { n += await limpiar(tienda(nombre)); } catch (e) { console.error('limpieza del respaldo: falló en ' + nombre + ' (' + (e && e.name) + ')'); }
  }
  return new Response(JSON.stringify({ borrados: n }), { headers: { 'content-type': 'application/json' } });
};
export const config = { schedule: '@daily' };
