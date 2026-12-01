// Cajas claras · junta las corridas de barrer.js hechas por partes (ETQ=p-base y ETQ=p-resto, o con PREFIJO=d- las del arreglo) en datos/barrido.json
// (o datos/barrido-<SALIDA>.json) y copia a capturas/ las capturas recortadas de cada hallazgo (cajas y rayas). Sale con 1 si hay hallazgos.
// Uso: node tanda2/cajas-claras/juntar.js [p-base p-resto] [SALIDA]
const fs = require('fs'), path = require('path'); const O = __dirname;
const partes = process.argv.slice(2).filter(x => !x.startsWith('salida=')); const sal = (process.argv.find(x => x.startsWith('salida=')) || 'salida=').slice(7);
const P = (partes.length ? partes : ['p-base', 'p-resto']).map(e => [e, JSON.parse(fs.readFileSync(path.join(O, 'datos', `barrido-${e}.json`), 'utf8'))]);
const out = { resumen: { partes: P.map(([e, d]) => d.resumen) }, hallazgos: [], excepciones: [], oscurasEnPestanas: [] };
for (const [e, d] of P) { out.hallazgos.push(...d.hallazgos); out.excepciones.push(...d.excepciones); out.oscurasEnPestanas.push(...d.oscurasEnPestanas); }
const H = out.hallazgos; const hoja = f => f.estado + ' | ' + f.hoja;
out.resumen.total = { rutas: P.reduce((a, [, d]) => a + d.resumen.rutas, 0), abiertas: P.reduce((a, [, d]) => a + d.resumen.abiertas, 0), noAbiertas: P.flatMap(([, d]) => d.resumen.noAbiertas),
  hallazgos: H.length, hojasConHallazgos: new Set(H.map(hoja)).size, porTipo: H.reduce((a, f) => (a[f.tipo] = (a[f.tipo] || 0) + 1, a), {}),
  distintos: new Set(H.map(f => [f.tipo, hoja(f), f.selector, f.tipo === 'contraste' ? f.texto : ''].join('|'))).size,
  excepciones: out.excepciones.length, oscurasEnPestanas: out.oscurasEnPestanas.length, errores: P.flatMap(([, d]) => d.resumen.errores) };
fs.writeFileSync(path.join(O, 'datos', `barrido${sal ? '-' + sal : ''}.json`), JSON.stringify(out, null, 1));
// nombre de la captura recortada: el mismo que arma barrer.js (<hoja>-<selector corto>-<ancho>-<dia|noche>[-estado][-variante].png)
const slug = s => (s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 40);
for (const f of H) if (f.tipo === 'caja clara' || f.tipo === 'raya de día') f.captura = `${slug(f.hoja.split(' › ').pop())}-${slug(f.selector.replace(/\[.*$/, '')).slice(0, 24)}-${f.ancho}-${f.tema === 'light' ? 'dia' : 'noche'}${f.estado !== 'base' ? '-' + f.estado : ''}${f.variante !== 'normal' ? '-' + f.variante : ''}.png`;
fs.writeFileSync(path.join(O, 'datos', `barrido${sal ? '-' + sal : ''}.json`), JSON.stringify(out, null, 1));
if (!sal) { fs.mkdirSync(path.join(O, 'capturas'), { recursive: true }); let n = 0;
  for (const [e] of P) { const dir = path.join(process.env.HC_SCRATCH, 'cajas-tmp', e, 'cap'); for (const f of H) if (f.captura && fs.existsSync(path.join(dir, f.captura)) && !fs.existsSync(path.join(O, 'capturas', f.captura))) { fs.copyFileSync(path.join(dir, f.captura), path.join(O, 'capturas', f.captura)); n++; } }
  out.resumen.total.capturasCopiadas = n; }
console.log(JSON.stringify(out.resumen.total, null, 1));
// tabla corta por hallazgo distinto: tipo | hoja | selector | texto | fondo | lum | en qué anchos y temas
const g = new Map(); for (const f of H) { const k = [f.tipo, hoja(f), f.variante, f.selector, f.tipo === 'contraste' ? f.texto : (f.texto || '').slice(0, 40)].join(' | '); const v = g.get(k) || { n: 0, conf: new Set(), f }; v.n++; v.conf.add(f.ancho + '-' + (f.tema === 'light' ? 'día' : 'noche')); g.set(k, v); }
for (const [k, v] of g) console.log(k + ' | ' + (v.f.fondo || v.f.color) + ' | ' + (v.f.luminancia ?? v.f.ratio) + ' | tokens ' + (v.f.tokens || []).join(',') + ' | ' + [...v.conf].join(' '));
process.exitCode = H.length ? 1 : 0;
