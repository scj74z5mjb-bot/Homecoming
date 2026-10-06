import assert from 'node:assert/strict';
import { leerMonto, leer } from './lector.mjs';
const M = (s) => leerMonto(s);
// Formatos de monto vistos en A4 §4
assert.deepEqual(M('CRC 22,000.00'), { moneda: 'CRC', valor: 22000 });
assert.deepEqual(M('5.000,00 CRC'), { moneda: 'CRC', valor: 5000 });
assert.deepEqual(M('4,000.00 Colones'), { moneda: 'CRC', valor: 4000 });
assert.deepEqual(M('CRC 3525,00'), { moneda: 'CRC', valor: 3525 });
assert.deepEqual(M('USD 3.39'), { moneda: 'USD', valor: 3.39 });
assert.deepEqual(M('CRC: 1,234.00'), { moneda: 'CRC', valor: 1234 });
assert.deepEqual(M('₡25,000.00'), { moneda: 'CRC', valor: 25000 });
assert.equal(M('1.234').ambiguo, true);                  // 1.234 puede ser 1234 o 1,234: se pregunta, no se adivina
assert.equal(M('hola'), null);
const R = (banco, texto, asunto = '') => leer({ banco, texto, asunto });
// BAC compra: el monto va después de «Monto», no al final
let r = R('BAC', 'Comercio: SODA DEMO   Ciudad y país: SAN JOSE, Costa Rica\nFecha: Nov 30, 2025, 09:09 VISA ***1234 Autorización: 000000\nReferencia: 123456   Tipo de Transacción: COMPRA\nMonto: CRC 22,000.00\nreglamento 18 y 19 ... 2506 0000');
assert.deepEqual(r, { ok: true, banco: 'BAC', tipo: 'compra', moneda: 'CRC', monto: 22000, comercio: 'SODA DEMO' });
// BAC transferencia recibida: es ENTRADA, no un pago de deuda
r = R('BAC', 'BAC Credomatic le comunica que JUAN realizó una transferencia electrónica a su cuenta N° *****1234.\nLa transferencia se realizó el día 30-11-2025 a las 09:09:10 horas; por un monto de 5.000,00 CRC,\npor concepto de: alquiler  El número de referencia es 123');
assert.equal(r.tipo, 'entrada'); assert.equal(r.monto, 5000);
// BAC pago de tarjeta (moneda detrás del número)
r = R('BAC', 'Comprobante de Pago de Tarjeta\nMonto: 99,999.99 CRC');
assert.equal(r.tipo, 'pago-tarjeta'); assert.equal(r.monto, 99999.99);
// BN
r = R('BN', 'comprobante de Compra realizada en TIENDA DEMO el 29 de Agosto de 2026 ...\nTOTAL: CRC 3525,00\nAgo 29, 2026 - 08:28');
assert.equal(r.monto, 3525); assert.equal(r.comercio, 'TIENDA DEMO');
// Promerica
r = R('Promerica', 'Comercio  PULPERIA DEMO\nFecha/hora  2026-08-29 08:28\nMonto  CRC: 1,234.00');
assert.equal(r.monto, 1234);
// BCR SINPE
r = R('BCR', 'Nombre cliente Destino: ANA\nEsta transacción fue realizada el 29/08/2026 a las 08:28 PM\nMonto: 1,234.00');
assert.equal(r.ok, false); assert.equal(r.razon, 'sin-moneda');   // sin moneda en el texto: no se inventa; se pregunta
// Casos que DEBEN fallar: sin monto, ambiguo
assert.equal(R('BAC', 'Su estado de cuenta está listo').ok, false);
assert.equal(R('BAC', 'Monto: CRC 1.234').razon, 'ambiguo');
console.log('OK test-lector: 8 formatos de monto + 6 correos de formato conocido; 3 casos deben dudar y dudan');
import { leerConfirmacion } from './lector.mjs';
let q = leerConfirmacion('Código de confirmación: 123456789\nAbrí https://mail-settings.google-demo.example/mail/vf-DEMO', ['google-demo.example']);
assert.deepEqual(q, { codigo: '123456789', enlace: 'https://mail-settings.google-demo.example/mail/vf-DEMO' });
q = leerConfirmacion('Confirmation code: 987654321 http://google.com/x https://evil.example/google.com https://google.com.evil.example/x');
assert.deepEqual(q, { codigo: '987654321', enlace: null });   // http, host ajeno o con «google.com» de adorno: no se ofrece
console.log('OK test-lector (confirmación de Gmail): código y enlace; 3 enlaces falsos rechazados');
