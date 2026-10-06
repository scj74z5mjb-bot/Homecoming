// Configuración y DNS de PRUEBA (dominios inventados). En producción: DNS real y la lista de dominios de los bancos.
import { par, crudo, firmar, CRLF } from './muestras.mjs';
export const llaves = { banco: par(), atacante: par(), google: par() };
export const DNS = {
  's1._domainkey.banco-demo.example': [llaves.banco.txt], '_dmarc.banco-demo.example': ['v=DMARC1; p=reject'],
  'x1._domainkey.atacante.example': [llaves.atacante.txt], '_dmarc.atacante.example': ['v=DMARC1; p=none'],
  'g1._domainkey.google-demo.example': [llaves.google.txt], '_dmarc.google-demo.example': ['v=DMARC1; p=reject'],
};
export const resolver = async (n, rr) => { const v = DNS[n.toLowerCase()]; if (!v) { const e = new Error('ENOTFOUND'); e.code = 'ENOTFOUND'; throw e; } return rr === 'TXT' ? v.map(x => [x]) : v; };
export const cfg = { secretoEntrada: 'secreto-del-worker-de-prueba', bancos: { 'banco-demo.example': 'BAC' }, confirmaciones: ['google-demo.example'], resolver };
export const ID = 'k7q2m5x4abcd2345wxyz';
export const direccion = `${ID}@entrada.homecoming.example`;

export const bancoFirmado = (o = {}) => firmar(crudo({ para: 'persona@gmail.example', ...o }), 'banco-demo.example', 's1', llaves.banco.priv);
export const reenviar = (m) => CRLF(`Received: by fwd.example with SMTP id z1; Sun, 30 Nov 2025 09:09:12 -0600\nX-Forwarded-To: ${direccion}\n`) + m;
export const falso = () => firmar(crudo({ para: 'persona@gmail.example' }), 'atacante.example', 'x1', llaves.atacante.priv);
export const conCodigo = () => firmar(crudo({ asunto: 'Código de verificación', cuerpo: CRLF('Su código de verificación es 123456. No lo comparta.\n') }), 'banco-demo.example', 's1', llaves.banco.priv);
export const confirmacionGmail = () => firmar(CRLF(`Date: Sun, 30 Nov 2025 09:00:00 -0600
From: Equipo de Gmail <forwarding-noreply@google-demo.example>
To: ${direccion}
Subject: Confirmación de reenvío de Gmail - Recibir correo de persona@gmail.example
Message-ID: <conf1@google-demo.example>
MIME-Version: 1.0
Content-Type: text/plain; charset=utf-8

persona@gmail.example ha solicitado reenviar el correo a tu dirección.
Código de confirmación: 123456789
Para permitirlo, abrí este enlace: https://mail-settings.google-demo.example/mail/vf-DEMO
`), 'google-demo.example', 'g1', llaves.google.priv);
