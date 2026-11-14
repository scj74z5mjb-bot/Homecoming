// spec 6v8.11 g (S2 de la revisión de seguridad, 14 nov): una vez al día borra los calendarios sin uso en 90 días y los contadores viejos.
// La lógica está en servidor/calendario.mjs (limpiar), probada en pruebas/v8/calendario-tope.cjs.
import { tienda } from './cal.mjs';
import { limpiar } from '../../servidor/calendario.mjs';

export default async () => { const n = await limpiar(tienda()); return new Response(JSON.stringify({ borrados: n }), { headers: { 'content-type': 'application/json' } }); };
export const config = { schedule: '@daily' };
