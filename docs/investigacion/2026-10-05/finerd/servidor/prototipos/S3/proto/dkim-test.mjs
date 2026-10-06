import { createRequire } from 'node:module';
import assert from 'node:assert/strict';
import { par, crudo, firmar, CRLF } from './muestras.mjs';
const require = createRequire(import.meta.url);
const { authenticate } = require('mailauth');

const banco = par(), atacante = par();
const DNS = {
  's1._domainkey.banco-demo.example': [banco.txt],
  '_dmarc.banco-demo.example': ['v=DMARC1; p=reject'],
  'banco-demo.example': ['v=spf1 ip4:203.0.113.0/24 -all'],
  'x1._domainkey.atacante.example': [atacante.txt],
  '_dmarc.atacante.example': ['v=DMARC1; p=none'],
  'atacante.example': ['v=spf1 ip4:192.0.2.0/24 -all'],
};
const resolver = async (name, rr) => {
  const v = DNS[name.toLowerCase()];
  if (!v) { const e = new Error('ENOTFOUND'); e.code = 'ENOTFOUND'; throw e; }
  return rr === 'TXT' ? v.map(x => [x]) : v;
};

async function veredicto(msg, { ip, sender }) {
  const r = await authenticate(msg, { ip, helo: 'fwd.example', sender, mta: 'recibe.homecoming.example', resolver });
  return { dkim: r.dkim.results[0]?.status.result ?? 'none', dkimDom: r.dkim.results[0]?.signingDomain, spf: r.spf.status.result, dmarc: r.dmarc.status.result, dmarcPol: r.dmarc.policy };
}

const original = await firmar(crudo(), 'banco-demo.example', 's1', banco.priv);
const out = {};

// 1. Directo del banco: pasa todo.
out['1 directo del banco'] = await veredicto(original, { ip: '203.0.113.9', sender: 'bounce@banco-demo.example' });
assert.equal(out['1 directo del banco'].dmarc, 'pass');

// 2. Reenviado SIN tocar (lo que hace un filtro de reenvío): agrega Received y X-Forwarded-To, otra IP, otro sobre.
const reenv = CRLF(`Received: by fwd.example with SMTP id z1; Sun, 30 Nov 2025 09:09:12 -0600
X-Forwarded-To: k7q2m9x4@entrada.homecoming.example
`) + original;
out['2 reenviado sin tocar'] = await veredicto(reenv, { ip: '198.51.100.7', sender: 'persona@gmail.example' });
assert.equal(out['2 reenviado sin tocar'].dkim, 'pass');
assert.notEqual(out['2 reenviado sin tocar'].spf, 'pass');   // SPF se rompe al reenviar
assert.equal(out['2 reenviado sin tocar'].dmarc, 'pass');    // pero DMARC pasa por DKIM

// 3. Reenviado CAMBIANDO el asunto (tipo «Fwd:»): DKIM y DMARC fallan.
const fwd = reenv.replace('Subject: Notificación', 'Subject: Fwd: Notificación');
out['3 reenviado con Fwd: en el asunto'] = await veredicto(fwd, { ip: '198.51.100.7', sender: 'persona@gmail.example' });
assert.equal(out['3 reenviado con Fwd: en el asunto'].dkim, 'fail');
assert.equal(out['3 reenviado con Fwd: en el asunto'].dmarc, 'fail');

// 4. Reenviado con el cuerpo cambiado (re-codificado / monto distinto): falla.
const cambiado = reenv.replace('CRC 22,000.00', 'CRC 220,000.00');
out['4 monto cambiado en el camino'] = await veredicto(cambiado, { ip: '198.51.100.7', sender: 'persona@gmail.example' });
assert.notEqual(out['4 monto cambiado en el camino'].dkim, 'pass'); assert.notEqual(out['4 monto cambiado en el camino'].dmarc, 'pass');

// 5. Falso: dice ser del banco pero firmado con la llave del atacante (otro dominio).
const falso = await firmar(crudo(), 'atacante.example', 'x1', atacante.priv);
out['5 falso firmado por otro dominio'] = await veredicto(falso, { ip: '192.0.2.5', sender: 'x@atacante.example' });
assert.notEqual(out['5 falso firmado por otro dominio'].dmarc, 'pass');

// 6. Falso sin firma.
out['6 falso sin firma'] = await veredicto(crudo(), { ip: '192.0.2.5', sender: 'x@atacante.example' });
assert.notEqual(out['6 falso sin firma'].dmarc, 'pass');

console.log(JSON.stringify(out, null, 1));
console.log('OK dkim-test: 6 casos, 3 deben fallar y fallan');
