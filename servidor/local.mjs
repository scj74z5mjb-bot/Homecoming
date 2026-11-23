// Servidor local para las pruebas: la misma lógica de servidor/boveda.mjs con tienda en memoria.
// Uso: node servidor/local.mjs [puerto]. Responde CORS porque las pruebas abren la app desde file://.
import http from 'node:http';
import { manejar, tiendaMemoria } from './boveda.mjs';
import { manejar as manejarCal } from './calendario.mjs';   // spec 6ab.2
const TC = tiendaMemoria(), T = tiendaMemoria(), P = +(process.argv[2] || 8787);
// spec 6v8.11 g: las pruebas de la app crean decenas de calendarios desde la misma máquina; el tope se prueba aparte (pruebas/v8/calendario-tope.cjs). CAL_TOPE=1 lo prende aquí.
let reloj = 0;   // /reloj/<ms> adelanta el reloj del servidor (para probar que los códigos vencen)
const cors = { 'access-control-allow-origin': '*', 'access-control-allow-methods': 'GET,HEAD,PUT,POST,DELETE,OPTIONS', 'access-control-allow-headers': 'authorization,content-type' };
http.createServer(async (q, s) => {
  if (q.method === 'OPTIONS') { s.writeHead(204, cors); return s.end(); }
  const u = new URL(q.url, `http://localhost:${P}`);
  if (u.pathname.startsWith('/reloj/')) { reloj += +u.pathname.slice(7); s.writeHead(200, cors); return s.end('ok'); }
  const trozos = []; for await (const c of q) trozos.push(c);
  const cuerpo = Buffer.concat(trozos);
  const req = new Request(u, { method: q.method, headers: q.headers, body: ['GET', 'HEAD', 'DELETE'].includes(q.method) ? undefined : cuerpo });
  const r = u.pathname.startsWith('/api/cal/') ? await manejarCal(req, TC, { sinTope: process.env.CAL_TOPE !== '1' }) : await manejar(req, T, Date.now() + reloj, { codigos: process.env.CODIGOS === '1' });   // 6v8.49 2 e: sin códigos, como en la beta; CODIGOS=1 los prende
  s.writeHead(r.status, { ...Object.fromEntries(r.headers), ...cors });
  s.end(Buffer.from(await r.arrayBuffer()));
}).listen(P, () => console.log('listo ' + P));
