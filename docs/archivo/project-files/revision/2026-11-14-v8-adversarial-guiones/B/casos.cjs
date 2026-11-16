// Arma los archivos de respaldo raros a partir del respaldo real de la v8 (f/v8_base.json, hecho con bkDownload).
const fs = require('fs'); const W = __dirname; const D = W + '/f/raros/'; fs.mkdirSync(D, { recursive: true });
const base = () => JSON.parse(fs.readFileSync(W + '/f/v8_base.json', 'utf8'));
const X1 = '<img src=x onerror=__x++>', X2 = '"><svg onload=__x++>', X3 = "'><script data-x>__x++</script>";
const C = {};
const put = (k, v) => { C[k] = v; };
const js = o => JSON.stringify(o);
put('json_invalido', '{"debts":[{"id":"a"');
put('vacio_objeto', '{}');
put('cero_bytes', '');
put('binario', Buffer.from(Array.from({ length: 4096 }, (_, i) => (i * 7919 + 13) % 256)));
{ const b = '﻿' + js(base()); const u = Buffer.from(b, 'utf16le'); put('utf16le_bom', u); }
put('utf8_bom', Buffer.concat([Buffer.from([0xEF, 0xBB, 0xBF]), Buffer.from(js(base()))]));
put('null', 'null'); put('arreglo', '[]'); put('numero', '42'); put('texto', '"hola"');
{ const o = base(); o.debts = { a: o.debts[0] }; put('debts_objeto', js(o)); }
{ const o = base(); o.payments = {}; put('payments_objeto', js(o)); }
{ const o = base(); o.debts[0].balance = '1e9'; put('monto_texto', js(o)); }
{ const o = base(); o.debts[0].apr = 'abc'; put('apr_abc', js(o)); }
{ const o = base(); delete o.debts[0].apr; put('apr_ausente', js(o)); }
{ const o = base(); o.debts[0].apr = null; put('apr_null', js(o)); }
{ const o = base(); o.debts[0].balance = -5000; put('balance_negativo', js(o)); }
{ const o = base(); o.salary = -1; put('salario_negativo', js(o)); }
{ const o = base(); o.debts[0].min = 0; o.debts[0].apr = 999; put('apr_999_min_0', js(o)); }
{ const o = base(); put('balance_1e999', js(o).replace('"balance":' + o.debts[0].balance, '"balance":1e999')); }
{ const o = base(); const s = js(o); const t = o.payments[0].total; put('pago_total_1e999', s.replace('"total":' + t, '"total":1e999')); }
{ const o = base(); put('salario_1e308', js(o).replace('"salary":' + o.salary, '"salary":1e308')); }
{ const o = base(); o.debts[0].balance = 1e15; put('balance_1e15', js(o)); }
{ const o = base(); o.payments[0].date = '2026-13-45'; put('fecha_mes13', js(o)); }
{ const o = base(); o.payments[0].date = '0000-00-00'; put('fecha_ceros', js(o)); }
{ const o = base(); o.payments[0].date = '99999-99-99'; put('fecha_99999', js(o)); }
{ const o = base(); o.payments[0].date = '1/2/3'; put('fecha_barras', js(o)); }
{ const o = base(); o.payments[0].date = ''; put('fecha_vacia', js(o)); }
{ const o = base(); o.payments[0].date = '2030-01-01'; put('fecha_futura', js(o)); }
{ const o = base(); o.payments.forEach(p => p.date = '2026-02-31'); put('fecha_31feb_todos', js(o)); }
{ const o = base(); (o.yearly || []).forEach(y => y.paid = '2026-99-99'); put('yearly_paid_roto', js(o)); }
{ const o = base(); o.start = { fecha: 'mañana', deuda: 'x', salario: null }; put('start_roto', js(o)); }
{ const o = base(); o.payday = 45.7; o.debts[0].due = -3; put('dias_fuera', js(o)); }
{ const o = base(); o.debts[1].id = o.debts[0].id; put('ids_repetidos', js(o)); }
{ const o = base(); o.payments.forEach(p => p.debt = 'nadie'); put('pagos_huerfanos', js(o)); }
{ const o = base(); const d0 = o.debts[0]; o.debts = Array.from({ length: 10000 }, (_, i) => ({ ...d0, id: 'd' + i, name: 'Deuda ' + i, balance: 1000 + i, min: 100 })); o.payments = []; put('diez_mil_deudas', js(o)); }
put('proto_arriba', js(base()).replace(/^\{/, '{"__proto__":{"polluted":"si","isAdmin":true},'));
put('proto_deuda', (() => { const s = js(base()); return s.replace('"debts":[{', '"debts":[{"__proto__":{"polluted":"si"},'); })());
put('proto_desconocida', js(base()).replace(/^\{/, '{"extra":{"__proto__":{"polluted":"si"}},'));
put('proto_nudge', (() => { const o = base(); delete o.nudge; return js(o).replace(/^\{/, '{"nudge":{"__proto__":{"polluted":"si"},"bk":"2026-11-01"},'); })());
put('proto_pro', (() => { const o = base(); delete o.pro; return js(o).replace(/^\{/, '{"pro":{"on":true,"__proto__":{"polluted":"si"}},'); })());
put('proto_start', (() => { const o = base(); delete o.start; return js(o).replace(/^\{/, '{"start":{"__proto__":{"polluted":"si"}},'); })());
put('proto_dismissed', (() => { const o = base(); delete o.dismissed; return js(o).replace(/^\{/, '{"dismissed":{"__proto__":{"polluted":"si"}},'); })());
put('constructor_prototype', js(base()).replace(/^\{/, '{"constructor":{"prototype":{"polluted":"si"}},"prototype":{"polluted":"si"},'));
put('id_constructor', (() => { const o = base(); o.debts[0].id = 'constructor'; o.payments.forEach(p => { if (p.debt === base().debts[0].id) p.debt = 'constructor'; }); return js(o); })());
put('id_proto', (() => { const o = base(); o.debts[0].id = '__proto__'; return js(o); })());
{ const o = base(); o.lang = 'xx'; put('lang_xx', js(o)); }
{ const o = base(); o.lang = 'EN'; put('lang_EN', js(o)); }
{ const o = base(); o.theme = 'neon'; put('theme_neon', js(o)); }
{ const o = base(); o.cur = '<b>'; put('cur_html', js(o)); }
{ const o = base(); o.cur = 'BTC'; put('cur_btc', js(o)); }
{ const o = base(); o.method = 'loco'; put('method_loco', js(o)); }
{ const o = base(); o.name = X1.slice(0, 30); o.debts.forEach((d, i) => { d.name = [X1, X2, X3][i % 3]; d.type = d.type; }); o.payments.forEach((p, i) => p.name = [X2, X3, X1][i % 3]); (o.yearly || []).forEach((y, i) => y.name = [X3, X1, X2][i % 3]);
  o.pro = { on: true, q: { on: false, a: 0 }, g: [{ id: 'gx1', d: X2, a: 5000, k: 'otros', m: '2026-11' }], grp: [{ id: 'gr1', n: X1, a: 0, c: 0 }] }; o.fund.log = [{ date: '2026-11-01', amount: 1000, note: X1 }]; o.extraX = X1; put('xss_todos', js(o)); }
{ const o = base(); o.debts[0].type = 'card<x>'; put('type_html', js(o)); }
{ const o = base(); o.version = 99; o.app = 'v99'; o.nuevaCosa = { a: [1, 2, 3], b: 'x' }; o.debts[0].campoFuturo = { x: 1 }; put('version_futura', js(o)); }
{ const o = base(); o.relleno = 'x'.repeat(6e6); put('clave_6M_R1', js(o)); }
{ const o = base(); o.relleno = 'x'.repeat(50 * 1024 * 1024); put('clave_50MB', js(o)); }
{ const o = base(); o.debts[0].name = 'x'.repeat(5e6); put('nombre_5M', js(o)); }
{ const o = base(); o.name = 'Ana María José Fernández Solís'; put('nombre_31', js(o)); }
{ const o = base(); o.debts = []; o.payments = []; put('sin_deudas', js(o)); }
{ const o = base(); o.onboarded = false; put('onboarded_false', js(o)); }
{ const o = base(); o.onboarded = 'si'; put('onboarded_texto', js(o)); }
{ const o = base(); o.debts[0].color = 99; put('color_99', js(o)); }
{ const o = base(); o.debts[0].type = 'cuotas'; o.debts[0].apr = 0; put('cuotas_sin_n', js(o)); }
const idx = {};
for (const [k, v] of Object.entries(C)) { const fn = D + k + '.json'; fs.writeFileSync(fn, v); idx[k] = fs.statSync(fn).size; }
fs.writeFileSync(D + 'indice.json', JSON.stringify(idx, null, 1));
console.log(Object.keys(idx).length, 'archivos');
// XSS campo por campo (para que cada uno pase la revisión y llegue a pantalla)
const X = '<img src=x onerror=__x++>';
const xs = {
  xss_nombre: o => { o.name = '<svg onload=__x++>'; },
  xss_deudas: o => { o.debts.forEach((d, i) => d.name = (i % 2 ? X : '"><svg onload=__x++>').slice(0, 40)); },
  xss_pagos: o => { o.payments.forEach(p => p.name = X); },
  xss_yearly: o => { o.yearly.forEach(y => y.name = X); },
  xss_pro: o => { o.pro = { on: true, q: { on: false, a: 0 }, g: [{ id: 'gx1', d: X, a: 5000, k: 'otros', m: '2026-11' }], grp: [{ id: 'gr1', n: X, a: 0, c: 0 }] }; },
  xss_fundlog: o => { o.fund.log.forEach(x => x.note = X); },
  xss_desconocida: o => { o.extraX = X; o.debts[0].extraX = X; },
  xss_onbGone: o => { o.onbGone = { id: 'og1', name: X, balance: 1000, min: 100, apr: 10, due: 5, o0: 1000, m0: 0 }; },
};
for (const [k, f] of Object.entries(xs)) { const o = base(); f(o); fs.writeFileSync(D + k + '.json', js(o)); }
console.log('xss por campo', Object.keys(xs).length);
