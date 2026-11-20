// Spec 6v8.49 2 h (Wil 20 nov 07:22:07Z): una vez al día borra las bóvedas sin uso en 90 días y los códigos vencidos.
// La lógica está en servidor/boveda.mjs (limpiar), probada en pruebas/v8/boveda49.mjs. Por si lo programado no corre en una rama,
// el primer pedido del día a /api/sync también la corre (alDia).
import { tienda, nombreBoveda } from './sync.mjs';
import { limpiar } from '../../servidor/boveda.mjs';

export default async (req, context) => {
  const n = await limpiar(tienda(nombreBoveda(context, req && req.url)));
  return new Response(JSON.stringify({ borrados: n }), { headers: { 'content-type': 'application/json' } });
};
export const config = { schedule: '@daily' };
