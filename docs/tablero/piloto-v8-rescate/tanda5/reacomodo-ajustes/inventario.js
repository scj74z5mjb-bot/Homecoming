// inventario.js · la tabla de TODAS las filas de Ajustes en la v8 de hoy (sin capa), con clics reales.
// Por fila: grupo, texto, el dato que enseña, qué abre (huella: llave de la hoja y su título, o lo que pasa), y si lo mismo se alcanza desde otra pantalla.
// Estados: base · pro · respaldo (activado con el servidor de las pruebas, en este proceso) · en. Salida: datos/inventario.json y datos/inventario.md
const { chromium } = require('playwright'); const h = require('./h'); const fs = require('fs'), path = require('path');
const N = s => String(s || '').replace(/\s+/g, ' ').trim();
// huella de lo que quedó abierto después de un toque
const HUELLA = () => { const N = s => String(s || '').replace(/\s+/g, ' ').trim();
  if (document.getElementById('confirm').classList.contains('open')) return { tipo: 'pregunta', txt: N(document.getElementById('confirmText').textContent).slice(0, 70) };
  if (typeof tourI === 'number' && tourI >= 0) return { tipo: 'recorrido', k: tourTab + ':' + tourI, txt: N(document.getElementById('tour').innerText).slice(0, 70) };
  if (sheetOpen()) { const b = document.getElementById('sheetBody'), h3 = b.querySelector('h3'); return { tipo: document.getElementById('sheet').classList.contains('full') ? 'pantalla' : 'hoja', k: SHCUR ? SHCUR.k : '', titulo: N(h3 ? h3.textContent : ''), campos: [...b.querySelectorAll('input[id],textarea[id]')].map(x => x.id).join(',') }; }
  return { tipo: 'nada', enAjustes: !!setScr, tab }; };
const CERRAR = () => { if (document.getElementById('confirm').classList.contains('open')) answer(false); if (typeof tourI === 'number' && tourI >= 0) endTour(); if (sheetOpen()) closeSheet(true); if (setScr) setClose(); tab = 'today'; render(); };
async function tocar(pg, sel) { // clic real; baja o archivo cuentan como huella
  let extra = null; const onD = d => { extra = { tipo: 'descarga', archivo: d.suggestedFilename() }; }, onF = () => { extra = { tipo: 'elegir-archivo' }; };
  pg.once('download', onD); pg.once('filechooser', onF);
  await pg.locator(sel).first().click({ timeout: 4000 }); await pg.waitForTimeout(650);
  pg.off('download', onD); pg.off('filechooser', onF); return extra;
}
(async () => {
  await h.servir(); const br = await chromium.launch(); const out = {};
  for (const st of ['base', 'pro', 'respaldo', 'en']) {
    const [ctx, pg] = await h.nuevo(br, 440, 956, 'v8', { respaldo: st === 'respaldo' }); await h.estado(pg, st, 'light'); if (st === 'respaldo') await h.activar(pg);
    await h.capa(pg, null);
    // 1 · las filas (todos los grupos abiertos para leerlas)
    await h.entrar(pg);
    const forma = await pg.evaluate(() => [...document.querySelectorAll('#view .aj-cab')].map(b => b.textContent + (b.getAttribute('aria-expanded') === 'true' ? ' (abierto)' : ' (cerrado)')));
    const filas = await pg.evaluate(() => { const N = s => String(s || '').replace(/\s+/g, ' ').trim(); document.querySelectorAll('#view .aj-cab').forEach(b => { if (b.getAttribute('aria-expanded') !== 'true') b.click(); });
      return [...document.querySelectorAll('#view .aj-grupo')].flatMap(g => [...g.querySelectorAll('.aj-filas > *, .aj-borrar')].map(f => { const dl = f.querySelector('.dl'), sm = f.querySelector('small'), r = f.getBoundingClientRect();
        return { g: g.dataset.g, grupo: N(g.querySelector('.aj-cab').textContent), act: f.dataset.action, k: f.dataset.k || '', texto: N(dl ? [...dl.childNodes].filter(n => n.nodeType === 3).map(n => n.nodeValue).join('') : f.textContent), sub: N(sm && sm.textContent), dato: N((f.querySelector('.val') || {}).textContent), flecha: !!f.querySelector('.chev') && getComputedStyle(f.querySelector('.chev')).display !== 'none', alto: Math.round(r.height) }; })); });
    const frases = await pg.evaluate(() => [...document.querySelectorAll('#view .aj-frase')].map(p => p.textContent.replace(/\s+/g, ' ').trim()));
    // 2 · qué abre cada fila (clic real desde Ajustes recién abierto)
    for (const f of filas) {
      await pg.evaluate(CERRAR); await pg.waitForTimeout(250); await h.entrar(pg);
      const abierto = await pg.evaluate(g => document.querySelector(`#view .aj-grupo[data-g="${g}"] .aj-cab`).getAttribute('aria-expanded') === 'true', f.g);
      if (!abierto) { await pg.click(`#view .aj-grupo[data-g="${f.g}"] .aj-cab`); await pg.waitForTimeout(200); }
      const sel = `#view .aj-grupo[data-g="${f.g}"] [data-action="${f.act}"]` + (f.k ? `[data-k="${f.k}"]` : '');
      const extra = await tocar(pg, sel); f.abre = extra || await pg.evaluate(HUELLA); f.toquesHoy = 2 + (abierto ? 0 : 1);
    }
    // 3 · lo mismo desde otra pantalla (clic real desde Hoy): [fila, pasos]
    const OTROS = [
      ['sal', 'Tu plata → fila «Te llega al mes»', ['.tabs [data-action=tab][data-tab=savings]', '#payOrder [data-action=settings][data-f=sSal]']],
      ['pay', 'Tu plata → cajita «Hasta tu día de pago»', ['.tabs [data-action=tab][data-tab=savings]', '#mnDays']],
      ['pay', 'Ajustes → «Lo que te llega al mes» → «Cambiar» (el campo del día está ahí)', ['header [data-action=settings]', '#view [data-action=set-f][data-k=sal]', '#sheet [data-action=ing-edit]']],
      ['ess', 'Tu plata → fila «Lo básico»', ['.tabs [data-action=tab][data-tab=savings]', '#payOrder [data-action=ess]']],
      ['fund', 'Progreso → «¿Querés ahorrar? Acá te ayudo»', ['.tabs [data-action=tab][data-tab=progress]', '#view [data-action=ahorrar]']],
      ['tour', '«?» de la barra de arriba (en Hoy)', ['header [data-action=tour]']],
    ];
    const otros = [];
    for (const [k, nombre, pasos] of OTROS) {
      await pg.evaluate(CERRAR); await pg.waitForTimeout(250); let extra = null, falla = '';
      for (const s of pasos) { try { extra = await tocar(pg, s); } catch (e) { falla = 'no se pudo tocar ' + s; break; } }
      const hu = falla ? { tipo: 'falla', txt: falla } : (extra || await pg.evaluate(HUELLA));
      hu.acciones = falla ? '' : await pg.evaluate(() => sheetOpen() ? [...document.querySelectorAll('#sheetBody [data-action]')].map(b => b.dataset.action + (b.dataset.k ? '[' + b.dataset.k + ']' : '') + (b.dataset.f ? '{' + b.dataset.f + '}' : '')).join(' ') : '');
      const fila = filas.find(f => (f.k || f.act) === k); const misma = !!fila && JSON.stringify([fila.abre.tipo, fila.abre.k, fila.abre.titulo, fila.abre.campos, fila.abre.txt]) === JSON.stringify([hu.tipo, hu.k, hu.titulo, hu.campos, hu.txt]);
      otros.push({ k, nombre, toquesDesdeHoy: pasos.length, abre: hu, mismaHuella: misma });
    }
    // 4 · dónde más se VE cada dato sin entrar a Ajustes (el mismo texto del dato, en cada pestaña)
    const seVe = {};
    for (const tb of ['today', 'debts', 'savings', 'progress']) { await pg.evaluate(CERRAR); await pg.evaluate(t => { tab = t; render(); }, tb); await pg.waitForTimeout(350);
      const txt = await pg.evaluate(() => document.querySelector('#view').innerText.replace(/\s+/g, ' ') + ' ' + document.querySelector('header').innerText);
      { const pay = filas.find(f => f.k === 'pay'); if (pay && new RegExp('(hasta el|until the|until) ' + pay.dato + '(\\D|$)').test(txt)) (seVe.pay = seVe.pay || []).push(tb); } // el día de pago: solo cuando la pestaña dice «hasta el N»
      for (const f of filas) if (f.dato && f.dato.length >= 3 && f.dato !== '—') { const re = new RegExp('(^|[^\\d,])' + f.dato.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '($|[^\\d,])'); if (re.test(txt)) (seVe[f.k || f.act] = seVe[f.k || f.act] || []).push(tb); } }
    out[st] = { forma, frases, filas, otros, seVe, errores: pg._err.slice() }; await ctx.close();
    process.stderr.write(st + ' listo\n');
  }
  await br.close(); h.cerrar();
  fs.writeFileSync(path.join(__dirname, 'datos', 'inventario.json'), JSON.stringify(out, null, 1));
  // tabla en Markdown
  const hu = a => a.tipo === 'descarga' ? 'baja `' + a.archivo + '`' : a.tipo === 'elegir-archivo' ? 'abre el selector de archivos' : a.tipo === 'pregunta' ? 'pregunta: «' + a.txt + '»' : a.tipo === 'recorrido' ? 'recorrido ' + a.k + ': «' + a.txt.slice(0, 40) + '…»' : a.tipo === 'nada' ? 'nada abierto' : a.tipo + ' `' + a.k + '` «' + a.titulo + '»' + (a.campos ? ' (campos: ' + a.campos + ')' : '');
  let md = '';
  for (const [st, d] of Object.entries(out)) {
    md += `\n### Estado «${st}» · al entrar: ${d.forma.join(' · ')}\n\n| # | Grupo | Fila | Dato que enseña | Alto | Qué abre (huella) | Toques desde una pestaña |\n|---|---|---|---|---|---|---|\n`;
    d.filas.forEach((f, i) => { md += `| ${i + 1} | ${f.grupo} | ${f.texto}${f.sub ? ' · «' + f.sub + '»' : ''} | ${f.dato || '(ninguno)'} | ${f.alto} | ${hu(f.abre)} | ${f.toquesHoy} |\n`; });
    md += `\nFrases dentro de los grupos: ${d.frases.map(x => '«' + x + '»').join(' · ') || '(ninguna)'}\n\nLo mismo desde otra pantalla (clic real, contando desde Hoy):\n\n| Dato o función | Camino | Toques | Qué abre | ¿La misma hoja que la fila de Ajustes? |\n|---|---|---|---|---|\n`;
    d.otros.forEach(o => { md += `| ${o.k} | ${o.nombre} | ${o.toquesDesdeHoy} | ${hu(o.abre)} | ${o.mismaHuella ? 'sí' : 'no'} |\n`; });
    md += `\nDónde más se lee el dato sin entrar a Ajustes (mismo texto en la pestaña): ${Object.entries(d.seVe).map(([k, v]) => k + ': ' + v.join(', ')).join(' · ') || '(en ninguna)'}\n\nErrores de consola: ${d.errores.length}\n`;
  }
  fs.writeFileSync(path.join(__dirname, 'datos', 'inventario.md'), md); console.log(md);
})();
