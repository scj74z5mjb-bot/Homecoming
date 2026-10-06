// Correo de MUESTRA con datos inventados, con la forma que A4 documenta para BAC (monto después de «Monto»). No es un correo real.
export function correoBAC() {
  const cuerpo = [
    'Notificación de transacción',
    '',
    'Estimado(a) cliente:',
    'Le informamos que se realizó la siguiente transacción con su tarjeta terminada en 1234.',
    '',
    'Comercio: SUPER MERCADO LA ESQUINA',
    'Ciudad y país: SAN JOSE, COSTA RICA',
    'Fecha y hora: 05/10/2026 19:04',
    'Tipo de transacción: COMPRA',
    'Autorización: 481516',
    'Referencia: 6002345678',
    'Monto: CRC 22,000.00',
    '',
    'Si usted no reconoce esta transacción, comuníquese de inmediato con el Centro de Contacto al 2295-9797.',
    '',
  ].join('\n');
  const aviso = 'Este mensaje fue generado automáticamente por BAC Credomatic. Por su seguridad, nunca le solicitaremos claves por correo electrónico. ' +
    'La información contenida en este correo es confidencial y está dirigida exclusivamente a su destinatario. Si usted recibió este mensaje por error, por favor elimínelo. ';
  let t = cuerpo; while (t.length < 2000) t += '\n' + aviso; return t.slice(0, 2000);
}
