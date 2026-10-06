// Servidor HTTP de prueba: sirve pagina.html y sellado.mjs y pasa /api/buzon/* a manejar() con tienda en memoria.
// /_t/almacen devuelve lo guardado (solo para la prueba: comprobar que no hay texto legible).
import http from 'node:http'; import fs from 'node:fs';
import { manejar, tiendaMemoria } from './buzon.mjs';
const T = tiendaMemoria(), P = +(process.argv[2] || 8791);
const tipos = { '.html': 'text/html', '.mjs': 'text/javascript' };
http.createServer(async (q, s) => {
  try {
    const u = new URL(q.url, 'http://localhost:' + P);
    if (u.pathname === '/_t/almacen') { s.writeHead(200, { 'content-type': 'application/json' }); return s.end(JSON.stringify([...T.M.entries()].map(([k, v]) => [k, v.d]))); }
    if ((u.pathname.startsWith('/api/buzon/') || u.pathname === '/api/depositar')) {
      const trozos = []; for await (const c of q) trozos.push(c);
      const req = new Request(u, { method: q.method, headers: q.headers, body: ['GET', 'HEAD', 'DELETE'].includes(q.method) ? undefined : Buffer.concat(trozos) });
      const r = await manejar(req, T); s.writeHead(r.status, Object.fromEntries(r.headers)); return s.end(Buffer.from(await r.arrayBuffer()));
    }
    if (u.pathname === '/favicon.ico') { s.writeHead(204); return s.end(); }
    const f = { '/': 'pagina.html', '/sellado.mjs': 'sellado.mjs' }[u.pathname];
    if (!f) { s.writeHead(404); return s.end(); }
    s.writeHead(200, { 'content-type': tipos[f.slice(f.lastIndexOf('.'))] }); s.end(fs.readFileSync(new URL(f, import.meta.url)));
  } catch (e) { s.writeHead(500); s.end(); }
}).listen(P, '127.0.0.1', () => console.log('listo ' + P));
