// Las cargas de la ronda A. Cada una: [etiqueta, texto].
const X = '<img src=x onerror=__x++>';
module.exports.NUM = [
  ['neg', '-500'], ['cero', '0'], ['menos0', '-0'], ['1e308', '1e308'], ['16nueves', '9999999999999999'], ['1e-9', '1e-9'],
  ['NaN', 'NaN'], ['Infinity', 'Infinity'], ['1,5', '1,5'], ['1.5', '1.5'], ['millon', '1.000.000,50'], ['espacios', '   '], ['vacio', ''],
  ['emoji', '🏠💸'], ['rtl', '‮005‬'], ['arabe', '٥٠٠'], ['largo', '9'.repeat(10000)], ['saltos', '500\n000'], ['zw', '5​0‍0'],
  ['xss', X], ['xss2', '"><svg onload=__x++>'], ['js', 'javascript:__x++'], ['tpl', '{{7*7}}'], ['tpl2', '${7*7}'], ['uno', '1'], ['300dig', '9'.repeat(308)],
  ['0.0..1', '0.' + '0'.repeat(300) + '1'], ['punto', '.'], ['hex', '0x1F'], ['mas', '+500'], ['coma-sola', ','],
];
module.exports.TXT = [
  ['vacio', ''], ['espacios', '    '], ['emoji', '🏠💸'], ['rtl', '‮anaid‬'], ['arabe', 'بنك الائتمان'], ['largo', 'A'.repeat(10000)],
  ['saltos', 'BAC\nCredix\r\nX'], ['zw', '​‌‍﻿'], ['xss', X], ['xss2', '"><svg onload=__x++>'], ['js', 'javascript:__x++'],
  ['tpl', '{{7*7}}'], ['tpl2', '${7*7}'], ['null', 'null'], ['zalgo', 'Z̴̡̛̖͓̈́a̵̧̛͙l̸̢̛g̷o̵' + '́'.repeat(200)], ['tab', '\t\t'], ['proto', '__proto__'], ['ent', '&lt;b&gt;&amp;'],
];
module.exports.FECHA = [['31feb', '2026-02-31'], ['30feb', '2026-02-30'], ['ceros', '0000-00-00'], ['9999', '9999-12-31'], ['1900', '1900-01-01'], ['futuro', '2027-01-01'], ['basura', 'hola'], ['vacio', '']];
module.exports.GRANDE = [['150M', '150000000'], ['999M', '999999999'], ['9mil-M', '9999999999'], ['99mil-M', '99999999999'], ['999mil-M', '999999999999']];
module.exports.NUMC = module.exports.NUM.filter(([e]) => ['neg', 'cero', '1e308', '16nueves', '1e-9', 'NaN', 'Infinity', '1,5', 'millon', 'espacios', 'vacio', 'emoji', 'largo', 'saltos', 'zw', 'xss', 'xss2', 'tpl2', 'uno', '300dig', '0.0..1'].includes(e));
module.exports.NUMH = module.exports.NUM.filter(([e]) => ['neg', 'cero', '1e308', '16nueves', 'NaN', '1,5', 'millon', 'vacio', 'emoji', 'xss', 'uno', '300dig'].includes(e));
module.exports.TXTH = module.exports.TXT.filter(([e]) => ['vacio', 'espacios', 'emoji', 'rtl', 'largo', 'saltos', 'zw', 'xss', 'xss2', 'tpl2'].includes(e));
