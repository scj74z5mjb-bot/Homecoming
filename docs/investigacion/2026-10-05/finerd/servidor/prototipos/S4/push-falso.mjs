// Un «servicio de push» de mentira (como el de Apple o Google) para las pruebas: verifica la firma VAPID con una biblioteca independiente (jws)
// y guarda lo que recibe. El «navegador» (receptor) vive en la prueba: abre con http_ece.
import http from 'node:http';
import { createPublicKey } from 'node:crypto';
import jws from 'jws';
export function pushFalso(vapidPubB64u) {
  const recibidos = [], estado = { modo: 201 };
  const pem = createPublicKey({ key: { kty: 'EC', crv: 'P-256', x: vapidPubB64u.slice(1, 44) ? Buffer.from(vapidPubB64u, 'base64url').subarray(1, 33).toString('base64url') : '', y: Buffer.from(vapidPubB64u, 'base64url').subarray(33, 65).toString('base64url') }, format: 'jwk' }).export({ type: 'spki', format: 'pem' });
  const srv = http.createServer((req, res) => {
    const trozos = []; req.on('data', d => trozos.push(d)); req.on('end', () => {
      const cuerpo = Buffer.concat(trozos), a = req.headers.authorization || '';
      const m = a.match(/^vapid t=([^,]+), k=(.+)$/);
      let motivo = '';
      if (!m) motivo = 'sin-vapid';
      else if (m[2] !== vapidPubB64u) motivo = 'llave-distinta';
      else if (!jws.verify(m[1], 'ES256', pem)) motivo = 'firma-mala';
      else {
        const c = JSON.parse(Buffer.from(m[1].split('.')[1], 'base64url').toString());
        const origen = 'http://127.0.0.1:' + srv.address().port;
        if (c.aud !== origen) motivo = 'aud:' + c.aud; else if (!(c.exp > (estado.ahora || Date.now()) / 1000)) motivo = 'vencido'; else if (c.exp - (estado.ahora || Date.now()) / 1000 > 86400) motivo = 'exp>24h';
      }
      if (motivo) { recibidos.push({ rechazado: motivo }); res.writeHead(403); return res.end(); }
      if (cuerpo.length > 4096) { recibidos.push({ rechazado: '413' }); res.writeHead(413); return res.end(); }
      if (cuerpo.length && req.headers['content-encoding'] !== 'aes128gcm') { res.writeHead(400); return res.end(); }
      if (estado.modo !== 201) { recibidos.push({ estado: estado.modo }); res.writeHead(estado.modo); return res.end(); }
      recibidos.push({ jwt: m[1], topic: req.headers.topic, ttl: req.headers.ttl, urgency: req.headers.urgency, cuerpo, vacio: cuerpo.length === 0 });
      res.writeHead(201); res.end();
    });
  });
  return new Promise(ok => srv.listen(0, '127.0.0.1', () => ok({ srv, recibidos, estado, ep: (ruta = 'x') => `http://127.0.0.1:${srv.address().port}/push/${ruta}`, cerrar: () => new Promise(r => srv.close(r)) })));
}
