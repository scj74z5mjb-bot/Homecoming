// toques-vista.js · lo mismo que toques.js, para la variante data-reac="numeros-a-la-vista" data-reac-pref="vista":
// toques desde Hoy hasta cada función de Ajustes en la v8 de hoy y en la variante, con clics reales, comprobando que abre LO MISMO (misma huella).
// La columna de «Tus números a la vista» (sin variante) sale de datos/toques.json (toques.js). Sale con 1 si una función no llega igual.
// Uso: node toques-vista.js · FALLA=1 node toques-vista.js (sabotaje: la fila «Moneda» deja de recibir toques) → datos/toques-vista[-falla].json y .md
const { chromium } = require('playwright'); const h = require('./h'); const fs = require('fs'), path = require('path');
const FALLA = process.env.FALLA || '', VAR = 'numeros-a-la-vista@vista';
const HUELLA = () => { const N = s => String(s || '').replace(/\s+/g, ' ').trim();
  if (document.getElementById('confirm').classList.contains('open')) return { tipo: 'pregunta', txt: N(document.getElementById('confirmText').textContent).slice(0, 70) };
  if (typeof tourI === 'number' && tourI >= 0) return { tipo: 'recorrido', k: tourTab + ':' + tourI, txt: N(document.getElementById('tour').innerText).slice(0, 70) };
  if (sheetOpen()) { const b = document.getElementById('sheetBody'), h3 = b.querySelector('h3'); return { tipo: document.getElementById('sheet').classList.contains('full') ? 'pantalla' : 'hoja', k: SHCUR ? SHCUR.k : '', titulo: N(h3 ? h3.textContent : ''), campos: [...b.querySelectorAll('input[id],textarea[id]')].map(x => x.id).join(',') }; }
  return { tipo: 'nada' }; };
const CERRAR = () => { if (document.getElementById('confirm').classList.contains('open')) answer(false); if (typeof tourI === 'number' && tourI >= 0) endTour(); if (sheetOpen()) closeSheet(true); if (setScr) setClose(); tab = 'today'; render(); scrollTo(0, 0); };
async function camino(pg, pasos) {
  await pg.evaluate(CERRAR); await pg.waitForTimeout(300); let extra = null;
  for (const s of pasos) { extra = null; const onD = d => { extra = { tipo: 'descarga', archivo: d.suggestedFilename() }; }, onF = () => { extra = { tipo: 'elegir-archivo' }; }; pg.once('download', onD); pg.once('filechooser', onF);
    try { await pg.locator(s).first().click({ timeout: 3000 }); } catch (e) { pg.off('download', onD); pg.off('filechooser', onF); return { tipo: 'NO SE PUDO TOCAR', k: s }; }
    await pg.waitForTimeout(650); pg.off('download', onD); pg.off('filechooser', onF); }
  return extra || await pg.evaluate(HUELLA); }
const G = 'header [data-action=settings]', cab = g => `#view .aj-grupo[data-g="${g}"] .aj-cab`;
const FUN = [['sal', 'num', '[data-action=set-f][data-k=sal]', 'Lo que te llega al mes'], ['pay', 'num', '[data-action=set-f][data-k=pay]', 'Día de pago'], ['hrs', 'num', '[data-action=set-f][data-k=hrs]', 'Horas que trabajás a la semana'],
  ['ess', 'num', '[data-action=set-f][data-k=ess]', 'Lo básico al mes'], ['fund', 'num', '[data-action=set-f][data-k=fund]', 'Ahorro al mes'], ['name', 'app', '[data-action=set-f][data-k=name]', 'Cómo te llamo'],
  ['lang', 'app', '[data-action=set-f][data-k=lang]', 'Idioma'], ['theme', 'app', '[data-action=set-f][data-k=theme]', 'Tema'], ['cur', 'app', '[data-action=cur-sheet]', 'Moneda'],
  ['sync', 'datos', '[data-action=sync-sheet]', 'Tu respaldo (solo con el respaldo encendido)'], ['backup', 'datos', '[data-action=backup]', 'Descargar respaldo'], ['csv', 'datos', '[data-action=csv]', 'Exportar pagos (CSV)'], ['restore', 'datos', '[data-action=restore]', 'Restaurar un respaldo'],
  ['reset', 'datos', '[data-action=reset]', 'Borrar todo y empezar de cero'], ['tour', 'ayuda', '[data-action=tour]', 'Ver el recorrido otra vez'], ['more', 'ayuda', '[data-action=more]', 'Datos de ejemplo'], ['fb', 'ayuda', '[data-action=fb-sheet]', 'Contanos']];
const PASOS = {
  v8: (k, g, s) => [G].concat(g === 'num' ? [] : [cab(g)], [`#view .aj-grupo[data-g="${g}"] ${s}`]),
  [VAR]: (k, g, s) => (g === 'num' || k === 'name') ? [G, `#view .reac-dato[data-k="${k}"]`] : g === 'app' ? [G, `#view .aj-grupo[data-g="app"] ${s}`] : [G, cab(g), `#sheet .reac-pant ${s}`],
};
const DATOS = [['sal', 'num', '#sSal', ['#sheet [data-action=ing-edit]']], ['pay', 'num', '#sPay', []], ['hrs', 'num', '#sHrs', []], ['ess', 'num', '#sEss', []], ['fund', 'num', '#sFund', []], ['name', 'app', '#sName', []],
  ['lang', 'app', '#sheet [data-action=lang]', []], ['theme', 'app', '#sheet [data-action=theme-set]', []], ['cur', 'app', '#sheet [data-action=currency]', []]];
const VER = { v8: (k, g) => [G].concat(g === 'num' ? [] : [cab(g)]), [VAR]: () => [G] };
const selDato = k => `#view .aj-grupo ${k === 'cur' ? '[data-action=cur-sheet]' : `[data-k="${k}"]`} .val`;
const aLaVista = (pg, sel) => pg.evaluate(s => { const e = document.querySelector(s); if (!e || !e.checkVisibility()) return null; const r = e.getBoundingClientRect(); return { txt: e.textContent.trim(), enPantalla: r.top >= 0 && r.bottom <= innerHeight }; }, sel);
(async () => {
  await h.servir(); const br = await chromium.launch(); const out = { funciones: [], datos: [], fallas: [] };
  const eq = (a, b) => JSON.stringify([a.tipo, a.k, a.titulo, a.campos, a.txt, a.archivo]) === JSON.stringify([b.tipo, b.k, b.titulo, b.campos, b.txt, b.archivo]);
  for (const [w, al] of [[440, 956], [320, 568]]) for (const resp of [false, true]) {
    if (resp && w !== 440) continue; const R = {};
    for (const v of ['v8', VAR]) {
      const [ctx, pg] = await h.nuevo(br, w, al, 'v8', { respaldo: resp }); await h.estado(pg, resp ? 'respaldo' : 'base', 'light'); if (resp) await h.activar(pg); await h.capa(pg, v === 'v8' ? null : v);
      if (FALLA && v !== 'v8') await pg.addStyleTag({ content: '#view [data-action=cur-sheet]{pointer-events:none!important}' });
      R[v] = { f: {}, ver: {}, cam: {} };
      for (const [k, g, s] of FUN) { if ((k === 'sync') !== resp) continue; const pasos = PASOS[v](k, g, s); R[v].f[k] = { n: pasos.length, hu: await camino(pg, pasos) }; }
      if (!resp) for (const [k, g, campo, mas] of DATOS) {
        const pv = VER[v](k, g); await camino(pg, pv); R[v].ver[k] = { n: pv.length, ...(await aLaVista(pg, selDato(k)) || { txt: null }) };
        const fila = FUN.find(f => f[0] === k), pc = PASOS[v](k, g, fila[2]).concat(mas); await camino(pg, pc); R[v].cam[k] = { n: pc.length, campo: !!(await pg.evaluate(s => { const e = document.querySelector(s); return e && e.checkVisibility(); }, campo)) };
      }
      R[v].err = pg._err.slice(); await ctx.close();
    }
    for (const [k, g, s, nombre] of FUN) { if ((k === 'sync') !== resp) continue; const a = R.v8.f[k], c = R[VAR].f[k];
      const fila = { w, k, nombre, antes: a.n, variante: c.n, huella: a.hu, igual: eq(a.hu, c.hu) }; out.funciones.push(fila);
      if (a.hu.tipo === 'nada' || /NO SE PUDO/.test(a.hu.tipo)) out.fallas.push(`${w} ${k}: en la v8 de hoy no abrió nada (${JSON.stringify(a.hu)})`);
      if (!fila.igual) out.fallas.push(`${w} ${k} variante: abre otra cosa ${JSON.stringify(c.hu)} ≠ ${JSON.stringify(a.hu)}`); }
    if (!resp) for (const [k] of DATOS) { const f = { w, k }; for (const v of ['v8', VAR]) { f[v] = { ver: R[v].ver[k].n, dato: R[v].ver[k].txt, sinDeslizar: R[v].ver[k].enPantalla, cambiar: R[v].cam[k].n };
        if (R[v].ver[k].txt == null) out.fallas.push(`${w} ${k} ${v}: el dato no está a la vista después de ${R[v].ver[k].n} toques`); if (!R[v].cam[k].campo) out.fallas.push(`${w} ${k} ${v}: el campo no está a la vista después de ${R[v].cam[k].n} toques`); if (R[v].ver[k].txt !== R.v8.ver[k].txt) out.fallas.push(`${w} ${k} ${v}: el dato dice «${R[v].ver[k].txt}» y en la v8 «${R.v8.ver[k].txt}»`); }
      out.datos.push(f); }
    for (const v of Object.keys(R)) if (R[v].err.length) out.fallas.push(`${w} ${v} consola: ${R[v].err.slice(0, 2).join(' | ')}`);
    process.stderr.write(`${w}${resp ? ' respaldo' : ''} listo\n`);
  }
  await br.close(); h.cerrar();
  let T0 = { funciones: [], datos: [] }; try { T0 = JSON.parse(fs.readFileSync(path.join(__dirname, 'datos', 'toques.json'), 'utf8')); } catch (e) {} // la columna de «Tus números a la vista» sin variante
  const nv = k => { const x = T0.funciones.find(f => f.w === 440 && f.k === k); return x ? x.aLaVista : '—'; }, nd = (k, c) => { const x = T0.datos.find(f => f.w === 440 && f.k === k); return x ? x['numeros-a-la-vista'][c] : '—'; };
  const hu = a => a.tipo === 'descarga' ? 'baja `' + a.archivo + '`' : a.tipo === 'elegir-archivo' ? 'selector de archivos' : a.tipo === 'pregunta' ? 'pregunta «' + a.txt.slice(0, 28) + '…»' : a.tipo === 'recorrido' ? 'recorrido ' + a.k : a.tipo + ' `' + a.k + '`';
  let md = '| Función | Qué abre | v8 de hoy | «Tus números a la vista» | Variante | ¿La variante abre lo mismo que la v8? (440 · 320) |\n|---|---|---|---|---|---|\n';
  out.funciones.filter(f => f.w === 440).forEach(f => { const f3 = out.funciones.find(x => x.w === 320 && x.k === f.k); md += `| ${f.nombre} | ${hu(f.huella)} | ${f.antes} | ${nv(f.k)} | ${f.variante} | ${f.igual ? 'sí' : 'NO'}${f3 ? ' · ' + (f3.igual ? 'sí' : 'NO') : ''} |\n`; });
  md += '\n| Dato | VER: v8 de hoy | VER: a la vista | VER: variante | CAMBIAR: v8 de hoy | CAMBIAR: a la vista | CAMBIAR: variante | A 320 × 568, ¿se ve sin deslizar? (v8 · variante) |\n|---|---|---|---|---|---|---|---|\n';
  out.datos.filter(f => f.w === 440).forEach(f => { const g = out.datos.find(x => x.w === 320 && x.k === f.k), sd = x => x ? 'sí' : 'no'; md += `| ${FUN.find(x => x[0] === f.k)[3]} (${f.v8.dato}) | ${f.v8.ver} | ${nd(f.k, 'ver')} | ${f[VAR].ver} | ${f.v8.cambiar} | ${nd(f.k, 'cambiar')} | ${f[VAR].cambiar} | ${sd(g.v8.sinDeslizar)} · ${sd(g[VAR].sinDeslizar)} |\n`; });
  const nf = out.funciones.length, bien = out.funciones.filter(f => f.igual).length;
  md += `\nFunciones que abren lo mismo que en la v8 de hoy (440 y 320, más «Tu respaldo» a 440): variante ${bien} de ${nf}. Fallas: ${out.fallas.length}.\n`;
  const suf = FALLA ? '-falla' : ''; fs.writeFileSync(path.join(__dirname, 'datos', 'toques-vista' + suf + '.json'), JSON.stringify(out, null, 1)); fs.writeFileSync(path.join(__dirname, 'datos', 'toques-vista' + suf + '.md'), md);
  console.log(md); out.fallas.slice(0, 10).forEach(x => console.log('FALLA ' + x.slice(0, 300))); process.exit(out.fallas.length ? 1 : 0);
})();
