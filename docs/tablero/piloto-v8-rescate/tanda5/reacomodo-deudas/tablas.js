// tablas.js — arma las tablas de MEDIDAS desde datos/medir.json, permitidos.json, datos/toques.json y datos/cuadros.json. Escribe datos/tablas.md.
const fs = require('fs'), path = require('path'); const J = f => JSON.parse(fs.readFileSync(path.join(__dirname, f), 'utf8'));
const M = J('datos/medir.json'), P = J('permitidos.json'); let md = '';
const ST = ['base', 'una', 'ocho', 'pagada', 'no-termina', 'vacio', 'poliza', 'nieve', 'avalancha'];
const get = (r, st, w, th) => M.find(c => c.r === r && c.st === st && c.w === w && c.th === th);
md += '### Largo (alto total de la pantalla en px y bloques que se ven), de día\n\n| Estado | Ancho | v8 de hoy | Una lista, un plan | El camino a casa |\n|---|---|---|---|---|\n';
for (const st of ST) for (const w of [440, 320]) { const a = get('orden', st, w, 'light'), b = get('camino', st, w, 'light'); if (!a) continue;
  md += `| ${st} | ${w} | ${a.v8.largo.alto} px · ${a.v8.largo.bloques} (${a.v8.largo.nombres.join(', ')}) | ${a.largo.alto} px · ${a.largo.bloques} | ${b.largo.alto} px · ${b.largo.bloques} (${b.largo.nombres.join(', ')}) |\n`; }
md += '\nDos pantallas a 440 × 956 = 1912 px.\n\n### Cifras repetidas en Deudas (440 de día): cuántas veces sale cada monto en la pantalla\n\n';
for (const st of ['base', 'ocho', 'pagada', 'poliza']) { const a = get('orden', st, 440, 'light'), b = get('camino', st, 440, 'light');
  const ks = [...new Set([...Object.keys(a.v8.cifras), ...Object.keys(a.cifras), ...Object.keys(b.cifras)])].filter(k => (a.v8.cifras[k] || 0) > 1 || (a.cifras[k] || 0) > 1 || (b.cifras[k] || 0) > 1 || (a.v8.cifras[k] || 0) !== (a.cifras[k] || 0) || (a.v8.cifras[k] || 0) !== (b.cifras[k] || 0));
  md += `**${st}** (solo las que salen más de una vez o cambian)\n\n| Monto | v8 de hoy | Una lista, un plan | El camino a casa |\n|---|---|---|---|\n`;
  for (const k of ks) md += `| ${k} | ${a.v8.cifras[k] || 0} | ${a.cifras[k] || 0} | ${b.cifras[k] || 0} |\n`;
  const tot = o => Object.values(o).reduce((x, y) => x + y, 0); md += `| **todas las cifras ₡** | ${tot(a.v8.cifras)} | ${tot(a.cifras)} | ${tot(b.cifras)} |\n\n`; }
md += '### «No se pierde nada»: lista EXACTA de lo que sale (−) o entra (+) contra la v8 de hoy, por estado (permitidos.json; la prueba falla si cambia una sola cuenta)\n\n';
for (const k of Object.keys(P).sort()) { const v = P[k]; const n = Object.keys(v).length; md += `<details><summary>${k} · ${n} renglones</summary>\n\n`; for (const [x, c] of Object.entries(v)) md += `- ${c > 0 ? '+' : ''}${c} ${x.replace(/\|/g, '¦')}\n`; md += '\n</details>\n\n'; }
fs.writeFileSync(path.join(__dirname, 'datos', 'tablas.md'), md); console.log(md.slice(0, 6000));
