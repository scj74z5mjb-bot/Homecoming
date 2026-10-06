// Correos de PRUEBA con un banco inventado (banco-demo.example). Formato tomado de A4-bancos-ticos.md §4 con marcadores.
import crypto from 'node:crypto';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { dkimSign } = require('mailauth/lib/dkim/sign');

export function par() {
  const { publicKey, privateKey } = crypto.generateKeyPairSync('rsa', { modulusLength: 2048 });
  const pub = publicKey.export({ type: 'spki', format: 'der' }).toString('base64');
  return { priv: privateKey.export({ type: 'pkcs8', format: 'pem' }), txt: `v=DKIM1; k=rsa; p=${pub}` };
}

export const CRLF = (s) => s.replace(/\r?\n/g, '\r\n');

export function cuerpoBAC({ comercio = 'COMERCIO DEMO', monto = 'CRC 22,000.00', tipo = 'COMPRA' } = {}) {
  return CRLF(`Comercio: ${comercio}   Ciudad y país: SAN JOSE, Costa Rica
Fecha: Nov 30, 2025, 09:09   VISA ***********1234   Autorización: 000000
Referencia: 123456   Tipo de Transacción: ${tipo}
Monto: ${monto}
Este comprobante de su transacción hace referencia al artículo 18 y 19 del
reglamento del sistema de tarjetas de pago establecidos por el BCCR.
`);
}

export function crudo({ de = 'notificacion@banco-demo.example', para = 'persona@gmail.example', asunto = 'Notificación de transacción COMERCIO DEMO 30-11-2025 - 09:09', cuerpo = cuerpoBAC(), id = '<abc123@banco-demo.example>' } = {}) {
  return CRLF(`Date: Sun, 30 Nov 2025 09:09:10 -0600
From: Banco Demo <${de}>
To: ${para}
Subject: ${asunto}
Message-ID: ${id}
MIME-Version: 1.0
Content-Type: text/plain; charset=utf-8
Content-Transfer-Encoding: 8bit

`) + cuerpo;
}

export async function firmar(msg, dominio, selector, priv) {
  const r = await dkimSign(msg, { signatureData: [{ signingDomain: dominio, selector, privateKey: priv }], headerList: 'from:to:subject:date:message-id:mime-version:content-type' });
  if (r.errors.length) throw r.errors[0].err;
  return r.signatures + msg;
}
