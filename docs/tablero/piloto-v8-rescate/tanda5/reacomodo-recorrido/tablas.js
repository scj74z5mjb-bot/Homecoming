// Arma las tablas de MEDIDAS desde datos/sondeo.json (v8 de hoy) y datos/pasos*.json (lo que midió medir.js). Escribe datos/tablas.md.
// Palabras: pedazos separados por espacio que traen una letra o un número (título + texto de cada paso).
const fs = require('fs'), path = require('path');
const D = path.join(__dirname, 'datos'), S = JSON.parse(fs.readFileSync(D + '/sondeo.json', 'utf8'));
const lee = f => fs.existsSync(D + '/' + f) ? JSON.parse(fs.readFileSync(D + '/' + f, 'utf8')) : [];
const P = process.env.PASOS ? lee(process.env.PASOS) : lee('pasos.json').concat(lee('pasos-al-dia.json'), lee('pasos-por-paradas.json'));
const src = fs.readFileSync(path.join(__dirname, 'reac.js'), 'utf8');
const NUEVAS = {}; for (const lang of ['es', 'en']) { const blk = src.split('Object.assign(I18N.' + lang + ',{')[1].split('});')[0]; for (const m of blk.matchAll(/(rec_\w+):'((?:[^'\\]|\\.)*)'/g)) { NUEVAS[m[1]] = NUEVAS[m[1]] || {}; NUEVAS[m[1]][lang] = m[2]; } }
const T = Object.assign({}, S.textos, NUEVAS);
const pal = s => (s || '').split(/\s+/).filter(x => /[\p{L}\p{N}]/u.test(x)).length;
const tx = (k, lang) => (T[k] || {})[lang] || '¿' + k + '?';
const ESTADOS = ['nueva', 'base', 'una', 'cero', 'sin-deudas', 'cuotas', 'pro'], TABS = ['today', 'debts', 'savings', 'progress', 'pro'];
const NOM = { today: 'Hoy', debts: 'Deudas', savings: 'Tu plata', progress: 'Progreso', pro: 'PRO (en Tu plata)' };
// el id de cada corrida es «<propuesta> <caso> <ancho> <día|noche>[ inglés][ con movimiento] · <recorrido>[ (nota)]»
const busca = (prop, st, que, w, extra) => { const cab = `${prop} ${st} ${w || 440} día${extra || ''}`; const x = P.find(p => { const [c, r] = p.id.split(' · '); return c === cab && (r === que || r.startsWith(que + ' (')); });
  return x ? (que === 'savings' ? x.pasos.filter(p => !/^pro_/.test(p.kt)) : x.pasos) : null; };
let o = '';
// 1 · cuántos pasos por caso
o += '### Cuántos pasos salen en cada caso (440, de día)\n\n| Caso | Recorrido | v8 de hoy | con las capas con voto, sin tocar el recorrido | «al día» | «por paradas» |\n|---|---|---|---|---|---|\n';
for (const st of ESTADOS) {
  for (const tb of TABS) { const h = S.hoy[st][tb].pasos, c = S.capas[st][tb].pasos, a = busca('al-dia', st, tb); if (!h.length && !(a && a.length)) continue;
    const rotos = c.filter(p => !p.elVisible || !p.el || p.el.w < 2).length;
    o += `| ${st} | ${NOM[tb]} | ${h.length} | ${c.length}${rotos ? ` (${rotos} sin nada que iluminar)` : ''} | ${a ? a.length : 'no medido'} | ${tb === 'today' || tb === 'debts' ? (x => x ? x.length + ' (por el «?»)' : 'igual que «al día»')(busca('por-paradas', st, tb === 'today' ? '«?» de Hoy' : '«?» de Deudas')) : 'igual que «al día» (por el «?»)'} |\n`; }
  const v = busca('por-paradas', st, 'viaje'); o += `| ${st} | **El viaje (sale solo)** | no existe | no existe | no existe | ${v ? v.length + ' pasos en 5 paradas' : 'no medido'} |\n`;
}
// 2 · paso por paso, base
o += '\n### Paso por paso, antes y después (ejemplo «base», 440, de día)\n\n| Recorrido | Paso | v8 de hoy: ilumina | Título y texto de hoy | «al día»: ilumina | Título y texto «al día» | Qué cambia |\n|---|---|---|---|---|---|---|\n';
for (const tb of TABS) { const st = tb === 'pro' ? 'pro' : 'base'; const h = S.hoy[st][tb].pasos, a = busca('al-dia', st, tb) || []; const n = Math.max(h.length, a.length); let j = 0;
  for (let i = 0; i < a.length || j < h.length; i++) { const y = a[i], x = y && h[j] && h[j].kt !== y.kt && !a.slice(i).some(q => q.kt === h[j].kt) ? h[j] : (y && h[j] && h[j].kt === y.kt ? h[j] : null);
    const xx = y ? h.find(q => q.kt === y.kt) : h[j]; if (xx) j = h.indexOf(xx) + 1; else if (!y) j++;
    const cambia = !y ? 'ya no sale' : !xx ? '**paso nuevo**' : [xx.sel !== y.sel ? 'ilumina otra cosa' : '', xx.kb !== y.kb ? 'frase nueva' : ''].filter(Boolean).join(' y ') || 'igual';
    o += `| ${NOM[tb]} | ${i + 1} | ${xx ? '`' + xx.sel + '`' : '—'} | ${xx ? '**' + xx.titulo + '** · ' + xx.texto : '—'} | ${y ? '`' + y.sel + '`' : '—'} | ${y ? '**' + y.titulo + '** · ' + y.texto : '—'} | ${cambia} |\n`; }
}
// 3 · el viaje
o += '\n### «Por paradas»: el viaje, parada por parada\n\n| Caso | Paso | Parada | Pestaña | Ilumina | Título y texto |\n|---|---|---|---|---|---|\n';
for (const st of ESTADOS) { const v = busca('por-paradas', st, 'viaje') || []; v.forEach((p, i) => { o += `| ${st} | ${i + 1} | ${p.parada} de 5 | ${NOM[p.tab]} | \`${p.sel}\` | **${p.titulo}** · ${p.texto} |\n`; }); }
const ven = busca('por-paradas', 'base', 'viaje', 440, ' inglés'); if (ven) ven.forEach((p, i) => { o += `| base (inglés) | ${i + 1} | ${p.parada} de 5 | ${NOM[p.tab]} | \`${p.sel}\` | **${p.titulo}** · ${p.texto} |\n`; });
// 4 · palabras
const suma = (L, lang) => L.reduce((u, p) => u + pal(tx(p.kt, lang)) + pal(tx(p.kb, lang)), 0);
o += '\n### Palabras (título + texto de cada paso; ejemplo «base»; el del PRO, con el PRO encendido)\n\n| Recorrido | v8 de hoy: pasos | palabras ES | palabras EN | «al día»: pasos | palabras ES | palabras EN |\n|---|---|---|---|---|---|---|\n';
let th = [0, 0, 0], ta = [0, 0, 0];
for (const tb of TABS) { const st = tb === 'pro' ? 'pro' : 'base'; const h = S.hoy[st][tb].pasos, a = busca('al-dia', st, tb) || [];
  o += `| ${NOM[tb]} | ${h.length} | ${suma(h, 'es')} | ${suma(h, 'en')} | ${a.length} | ${suma(a, 'es')} | ${suma(a, 'en')} |\n`;
  if (tb !== 'pro') { th = [th[0] + h.length, th[1] + suma(h, 'es'), th[2] + suma(h, 'en')]; ta = [ta[0] + a.length, ta[1] + suma(a, 'es'), ta[2] + suma(a, 'en')]; } }
o += `| **Los cuatro de las pestañas, sumados** | **${th[0]}** | **${th[1]}** | **${th[2]}** | **${ta[0]}** | **${ta[1]}** | **${ta[2]}** |\n`;
const v = busca('por-paradas', 'base', 'viaje') || [];
o += `\n| Lo que una persona nueva lee la primera vez | pasos | palabras ES | palabras EN |\n|---|---|---|---|\n| v8 de hoy: los cuatro recorridos (salen solos, uno por pestaña) | ${th[0]} | ${th[1]} | ${th[2]} |\n| «al día»: los cuatro recorridos | ${ta[0]} | ${ta[1]} | ${ta[2]} |\n| «por paradas»: el viaje | ${v.length} | ${suma(v, 'es')} | ${suma(v, 'en')} |\n`;
// 5 · frases
const usadasHoy = new Set(), usadasA = new Set(), usadasV = new Set();
for (const st of ESTADOS) for (const tb of TABS) { S.hoy[st][tb].pasos.forEach(p => { usadasHoy.add(p.kt); usadasHoy.add(p.kb); }); (busca('al-dia', st, tb) || []).forEach(p => { usadasA.add(p.kt); usadasA.add(p.kb); }); }
for (const st of ESTADOS) (busca('por-paradas', st, 'viaje') || []).forEach(p => { usadasV.add(p.kt); usadasV.add(p.kb); });
o += '\n### Frases\n\n| Clave | Español | Inglés | palabras ES | v8 de hoy | «al día» | viaje de «por paradas» | Qué es |\n|---|---|---|---|---|---|---|---|\n';
for (const k of [...new Set([...usadasHoy, ...usadasA, ...usadasV])]) { const nueva = /^rec_/.test(k), enHoy = usadasHoy.has(k);
  const que = nueva ? '**NUEVA, por votar**' : !enHoy ? 'ya existe en la app; aquí se usa en un paso nuevo' : !usadasA.has(k) ? 'sale del recorrido' : 'se reusa';
  o += `| \`${k}\` | ${tx(k, 'es').replace(/\n/g, ' ')} | ${tx(k, 'en').replace(/\n/g, ' ')} | ${pal(tx(k, 'es'))} | ${enHoy ? 'sí' : '—'} | ${usadasA.has(k) ? 'sí' : '—'} | ${usadasV.has(k) ? 'sí' : '—'} | ${que} |\n`; }
fs.writeFileSync(D + '/tablas.md', o); console.log(o.length, 'caracteres en datos/tablas.md');
