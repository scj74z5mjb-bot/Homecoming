// Tanda 2 · arte · tablas para MEDIDAS-arte.md, sacadas de datos/medir.json (no abre el navegador). Uso: node tanda2/arte/tabla.js
const fs = require('fs'), path = require('path'); const C = require('./comun');
const { res } = JSON.parse(fs.readFileSync(path.join(C.B, 'datos', 'medir.json'), 'utf8'));
const f = x => x == null ? '—' : String(Math.round(x));
console.log('### Lo primero que importa (px desde el borde de arriba de la hoja) y alto de la hoja, de día\n');
console.log('| Hoja | qué se mide | ancho | 7.114 | ' + 'versión 2 | versión 3 |'); console.log('|---|---|---|---|---|---|');
for (const h of Object.keys(C.HOJAS)) for (const w of [440, 320]) { const r = res[`${h}-${w}-dia`]; if (!r) { console.log(`| ${h} | | ${w} | sin dato | | |`); continue; } const [, v2, v3] = C.versiones(h);
  const c = v => r[v] ? `${f(r[v].importa && r[v].importa.desdeArriba)} · alto ${f(r[v].alto)}` : '—';
  console.log(`| ${C.HOJAS[h].nombre} | ${C.HOJAS[h].importaQue || (r.app.importa && r.app.importa.id) || ''} | ${w} | ${c('app')} | ${v2}: ${c(v2)} | ${v3}: ${c(v3)} |`); }
console.log('\n### «Al lado» contra «sin dibujo»: cuánto baja lo primero que importa (px), por ancho, de día\n');
const W = C.ANCHOS.map(x => x[0]); console.log('| Hoja | ' + W.join(' | ') + ' |'); console.log('|---|' + W.map(() => '---').join('|') + '|');
for (const h of Object.keys(C.HOJAS).filter(h => !C.HOJAS[h].gasto)) console.log(`| ${C.HOJAS[h].nombre} | ` + W.map(w => { const r = res[`${h}-${w}-dia`]; if (!r || !r['al-lado'] || !r['sin-dibujo'] || !r['al-lado'].importa || !r['sin-dibujo'].importa) return '—'; return f(r['al-lado'].importa.desdeArriba - r['sin-dibujo'].importa.desdeArriba); }).join(' | ') + ' |');
console.log('\n### Líneas del título en «al-lado» (día; noche igual salvo que se diga), por ancho\n');
console.log('| Hoja | ' + W.join(' | ') + ' |'); console.log('|---|' + W.map(() => '---').join('|') + '|');
for (const h of Object.keys(C.HOJAS).filter(h => !C.HOJAS[h].gasto)) console.log(`| ${C.HOJAS[h].nombre} | ` + W.map(w => { const a = res[`${h}-${w}-dia`], b = res[`${h}-${w}-noche`]; const x = a && a['al-lado'] && a['al-lado'].titulo ? a['al-lado'].titulo.lineas : '—'; const y = b && b['al-lado'] && b['al-lado'].titulo ? b['al-lado'].titulo.lineas : '—'; const s = a && a['sin-dibujo'] && a['sin-dibujo'].titulo ? a['sin-dibujo'].titulo.lineas : '—'; return (x === y ? x : x + '/' + y) + (s !== x ? ` (sin: ${s})` : ''); }).join(' | ') + ' |');
console.log('\n### Tamaño del dibujo (px de CSS) a 440 y 320, de día\n');
for (const h of Object.keys(C.HOJAS)) { const t = [440, 320].map(w => { const r = res[`${h}-${w}-dia`]; return w + ': ' + C.versiones(h).map(v => r && r[v] && r[v].dibujo ? `${v} ${f(r[v].dibujo.w)}×${f(r[v].dibujo.h)}` : `${v} —`).join(', '); }).join(' · '); console.log(`- ${C.HOJAS[h].nombre}: ${t}`); }
