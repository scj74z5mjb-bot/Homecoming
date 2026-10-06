// Servidor de prueba: la misma función manejar() detrás de http (como servidor/local.mjs) + la «página del teléfono».
import http from 'node:http';
import fs from 'node:fs';
import { manejar, tiendaMemoria } from './buzon.mjs';
import { cfg, bancoFirmado, reenviar, falso, conCodigo, confirmacionGmail } from './cfg-demo.mjs';
const T = tiendaMemoria();
const archivos = { '/sobre.mjs': 'text/javascript', '/lector.mjs': 'text/javascript', '/telefono.html': 'text/html' };
http.createServer(async (rq, rs) => {
  const u = new URL(rq.url, 'http://127.0.0.1:8799');
  if (archivos[u.pathname]) { rs.writeHead(200, { 'content-type': archivos[u.pathname] }); return rs.end(fs.readFileSync('.' + u.pathname)); }
  if (u.pathname === '/__muestras') {   // correos de prueba firmados con las llaves de ESTE proceso
    const o = { ok: reenviar(await bancoFirmado()), falso: await falso(), fwd: reenviar(await bancoFirmado()).replace('Subject: Notificación', 'Subject: Fwd: Notificación'), codigo: reenviar(await conCodigo()), gmail: await confirmacionGmail() };
    rs.writeHead(200, { 'content-type': 'application/json' }); return rs.end(JSON.stringify(o));
  }
  if (u.pathname === '/__estado') { rs.writeHead(200); return rs.end(JSON.stringify([...T.M.entries()])); }
  const chunks = []; for await (const c of rq) chunks.push(c);
  const body = chunks.length ? Buffer.concat(chunks) : undefined;
  const req = new Request(u, { method: rq.method, headers: rq.headers, body: ['GET', 'HEAD'].includes(rq.method) ? undefined : body });
  const r = await manejar(req, T, cfg);
  rs.writeHead(r.status, Object.fromEntries(r.headers)); rs.end(Buffer.from(await r.arrayBuffer()));
}).listen(8799, '127.0.0.1', () => console.log('listo 8799'));
