// Servidor estático mínimo para las pruebas del navegador (localhost cuenta como contexto seguro). Uso: node servir.mjs PUERTO
import http from 'node:http'; import { readFileSync } from 'node:fs'; import { dirname, join } from 'node:path'; import { fileURLToPath } from 'node:url';
const aqui = dirname(fileURLToPath(import.meta.url)), tipos = { '.js': 'text/javascript', '.html': 'text/html' };
http.createServer((q, s) => {
  const ruta = new URL(q.url, 'http://x').pathname.replace(/^\/+/, '') || 'pagina.html';
  if (ruta === 'favicon.ico') { s.writeHead(204); return s.end(); }
  if (!['pagina.html', 'cifrado-push.js', 'sw.js'].includes(ruta)) { s.writeHead(404); return s.end(); }
  s.writeHead(200, { 'content-type': tipos[ruta.slice(ruta.lastIndexOf('.'))] + '; charset=utf-8', 'cache-control': 'no-store', ...(ruta === 'sw.js' ? { 'service-worker-allowed': '/' } : {}) }); s.end(readFileSync(join(aqui, ruta)));
}).listen(+process.argv[2], '127.0.0.1', () => console.log('listo'));
