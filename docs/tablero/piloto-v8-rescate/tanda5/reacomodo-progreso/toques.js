// toques.js · cuántos toques hay desde la pestaña Progreso hasta cada función, en la v8 de hoy y en cada propuesta, con CLICS REALES (pg.click),
// y si lo que se abre es LO MISMO (huella: la llave de la hoja, su título y el principio de su texto). Sale con 1 si un clic no se puede dar o la huella cambia.
// También: los pasos del recorrido de Progreso, y si «cuándo termina cada deuda» está en Deudas (v8 de hoy y con la capa de la fila 31).
// FALLA=1: en las propuestas, «Entradas y salidas» abre otra hoja → la huella tiene que fallar.  Uso: node toques.js   (W=320 para otro ancho)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const h = require('./h');
const W = +(process.env.W || 440), FALLA = process.env.FALLA || '';
const AN = k => ['#nav [data-lg-anotar]', `#sheet .an-fila[data-an=${k}]`];
// función · estado · camino de clics en la v8 de hoy · en «Lo que llevás» · en «El camino recorrido» · en «Todo un camino»
const F = [
  ['«Cuánto del camino llevás»', 'base', ['#view [data-action=way]'], ['#view [data-action=way]'], ['#view [data-action=way]'], ['#view [data-action=way]']],
  ['«Ver tus intereses»', 'base', ['#view [data-action=intereses]'], ['#view [data-action=intereses]'], ['#view [data-action=intereses]'], ['#view .rp-ruta [data-action=intereses]']],
  ['«Agregué» (hoja «Agregué a mi ahorro»)', 'base', ['#view [data-action=fund][data-k=add]'], AN('add'), AN('add'), AN('add')],
  ['«Usé» (hoja «Usé mi ahorro»)', 'base', ['#view [data-action=fund][data-k=use]'], AN('use'), AN('use'), AN('use')],
  ['«Siguiente paso»', 'base', ['#view [data-action=sav-next]'], ['#view [data-action=sav-next]'], ['#view [data-action=sav-next]'], ['#view .rp-ruta [data-action=sav-next]']],
  ['«Entradas y salidas»', 'base', ['#view [data-action=fund-log]'], ['#view [data-action=fund-log]'], ['#view .rp-pie [data-action=fund-log]'], ['#view .rp-pie [data-action=fund-log]']],
  ['«Entradas y salidas», tocando una parada del ahorro', 'base', ['#view [data-action=fund-log]'], null, ['#view .rp-ruta .rp-entra .row-btn'], ['#view .rp-ruta .rp-entra .row-btn']],
  ['«¿Querés ahorrar? Acá te ayudo»', 'base', ['#view [data-action=ahorrar]'], ['#view [data-action=sav-next]', '#sheet .rp-cah'], ['#view [data-action=ahorrar]'], ['#view .rp-ruta [data-action=sav-next]', '#sheet .rp-cah']],
  ['«¿Querés ahorrar? Acá te ayudo», sin ahorro ni movimientos', 'nueva', ['#view [data-action=ahorrar]'], ['#view [data-action=ahorrar]'], ['#view [data-action=ahorrar]'], ['#view .rp-ruta [data-action=sav-next]', '#sheet .rp-cah']],
  ['«Tus logros» (el álbum)', 'base', ['#view [data-action=album]'], ['#view [data-action=album]'], ['#view .rp-cabeza [data-action=album]'], ['#view .rp-cabeza [data-action=album]']],
  ['Un sticker de cerca', 'ahorro-3m', ['#view [data-action=album]', '#sheet [data-action=stk-zoom][data-id=fund3]'], ['#view [data-action=album]', '#sheet [data-action=stk-zoom][data-id=fund3]'], ['#view .rp-stk[data-id=fund3]'], ['#view .rp-stk[data-id=fund3]']],
  ['«Historial de pagos»', 'base', ['#view [data-action=pays]'], ['#view [data-action=pays]'], ['#view .rp-pie [data-action=pays]'], ['#view .rp-pie [data-action=pays]']],
  ['El historial de una deuda, desde un pago', 'base', ['#view [data-action=pays]', '#paysList .row-btn[data-p=p4]'], ['#view [data-action=pays]', '#paysList .row-btn[data-p=p4]'], ['#view .rp-ruta .row-btn[data-p=p4]'], ['#view .rp-ruta .row-btn[data-p=p4]']],
  ['«Deshacer el último pago» (la pregunta)', 'base', ['#view [data-action=pays]', '#sheet [data-action=undo-pay]'], ['#view [data-action=pays]', '#sheet [data-action=undo-pay]'], ['#view .rp-pie [data-action=pays]', '#sheet [data-action=undo-pay]'], ['#view .rp-pie [data-action=pays]', '#sheet [data-action=undo-pay]']],
  ['«Deshacer el último» del ahorro (la pregunta)', 'base', ['#view [data-action=fund-log]', '#sheet [data-action=fund-undo]'], ['#view [data-action=fund-log]', '#sheet [data-action=fund-undo]'], ['#view .rp-pie [data-action=fund-log]', '#sheet [data-action=fund-undo]'], ['#view .rp-pie [data-action=fund-log]', '#sheet [data-action=fund-undo]']],
];
const HUELLA = () => { const N = s => String(s || '').replace(/[  ]/g, ' ').replace(/\s+/g, ' ').trim(); const c = document.getElementById('confirm');
  if (c && c.classList.contains('open')) return 'pregunta · ' + N(c.innerText).slice(0, 140);
  if (!sheetOpen()) return 'sin hoja';
  const b = document.getElementById('sheetBody'), cp = b.cloneNode(true); cp.querySelectorAll('.rp-cah,.rp-agregado').forEach(x => x.remove()); const on = b.querySelector('.dh-on');
  return (SHCUR ? SHCUR.k : '(sin llave)') + ' · ' + N((b.querySelector('h3') || {}).textContent) + ' · ' + N(cp.textContent).slice(0, 150) + (on ? ' · resaltado: ' + N(on.textContent) : ''); };
(async () => { await h.servir(); const br = await chromium.launch(); const res = { ancho: W, filas: [], recorrido: {}, tuLista: {} }; let mal = 0;
  const [c0, p0] = await h.nuevo(br, 440, 956, 'v8'); const CACHE = await h.guardarEstados(p0, ['base', 'nueva', 'ahorro-3m']); await c0.close();
  const R = {};
  for (const [ki, k] of [[2, 'v8'], [3, 'lo-que-llevas'], [4, 'camino-recorrido'], [5, 'todo-un-camino']]) {
    const [ctx, pg] = await h.nuevo(br, W, W <= 320 ? 568 : 956, 'v8'); await h.estado(pg, 'base', 'light'); await h.capa(pg, k === 'v8' ? null : k);
    if (FALLA && k !== 'v8') await pg.addScriptTag({ content: 'shFundLog = function(){ shPays(); };' });
    for (const f of F) { const pasos = f[ki]; const key = f[0]; R[key] = R[key] || { st: f[1] }; if (!pasos) { R[key][k] = null; continue; }
      await h.reponer(pg, CACHE[f[1]], 'light'); let err = '';
      for (const s of pasos) { try { await pg.click(s, { timeout: 4000 }); await pg.waitForTimeout(/an-fila|rp-cah/.test(s) ? 1100 : 600); } catch (e) { err = 'no se pudo tocar ' + s + ': ' + String(e.message).split('\n')[0].slice(0, 120); break; } }
      R[key][k] = { toques: pasos.length, huella: err || await pg.evaluate(HUELLA), err: !!err };
      await pg.evaluate(() => { const c = document.getElementById('confirmNo') || document.querySelector('#confirm .btn.soft'); const q = document.getElementById('confirm'); if (q && q.classList.contains('open') && c) c.click(); }); await pg.waitForTimeout(250);
      await pg.evaluate(() => { if (sheetOpen()) closeSheet(true); }); await pg.waitForTimeout(250);
    }
    // el recorrido de Progreso: qué pasos salen
    await h.reponer(pg, CACHE.base, 'light');
    res.recorrido[k] = await pg.evaluate(() => { try { return TIPS.progress().map(x => ({ sel: x.sel, t: t(x.t), sale: !!(document.querySelector(x.sel) || (x.alt && document.querySelector(x.alt))), seVe: (e => !!e && e.checkVisibility())(document.querySelector(x.sel) || (x.alt && document.querySelector(x.alt))) })); } catch (e) { return String(e); } });
    // «cuándo termina cada deuda»: en Progreso (hoy) y en Deudas
    const meses = await pg.evaluate(() => { const T = tlData(); return T ? T.live.filter(x => x.m > 0).map(x => monthShort(x.m, x.sh)) : []; });
    const enProg = await pg.evaluate(m => m.filter(x => document.getElementById('view').innerText.includes(x)).length, meses);
    await pg.click('#nav [data-action=tab][data-tab=debts]'); await pg.waitForTimeout(600);
    const enDeudas = await pg.evaluate(m => m.filter(x => document.getElementById('view').innerText.includes(x)).length, meses);
    res.tuLista[k] = { meses, enProgreso: enProg, enDeudasDeHoy: enDeudas, toquesADeudas: 1 };
    // «Todo un camino»: lo que deja de verse en la pestaña tiene que estar en la hoja que abre su parada, con un toque
    const NT = s => String(s || '').replace(/[  ]/g, ' ').replace(/\s+/g, ' ').trim();
    if (k === 'v8') { await pg.evaluate(() => { tab = 'progress'; render(); }); await pg.waitForTimeout(500); res.textoTuLista = NT(await pg.evaluate(() => (document.getElementById('tuLista') || {}).textContent || '')); }
    if (k === 'todo-un-camino') { await h.reponer(pg, CACHE.base, 'light'); const X = {}; const cerrar = async () => { await pg.evaluate(() => { if (sheetOpen()) closeSheet(true); }); await pg.waitForTimeout(300); };
      const d = await pg.evaluate(() => { const V = minVsPlan(), x = savNext(); return { ahorro: V && V.save > 0 ? money(V.save) : null, faltan: x && x.miss > 0 ? money(x.miss) : null }; });
      await pg.click('#view .rp-ruta [data-action=intereses]'); await pg.waitForTimeout(600); X.ahorroEnLaHojaDeIntereses = { cifra: d.ahorro, pasa: !!d.ahorro && NT(await pg.evaluate(() => document.getElementById('sheetBody').innerText)).includes(d.ahorro) }; await cerrar();
      await pg.click('#view .rp-ruta [data-action=sav-next]'); await pg.waitForTimeout(600); X.faltanEnLaHojaDelAhorro = { cifra: d.faltan, pasa: !!d.faltan && NT(await pg.evaluate(() => document.getElementById('sheetBody').innerText)).includes(d.faltan) }; await cerrar();
      await pg.click('#view [data-action=way]'); await pg.waitForTimeout(600);
      const y = await pg.evaluate(() => { const l = document.querySelector('#sheetBody .rp-lista'); if (!l) return null; const W = innerWidth; let fuera = 0; for (const e of l.querySelectorAll('*')) { if (!e.checkVisibility()) continue; const r = e.getBoundingClientRect(); if (r.width > 0 && (r.right > W + .5 || r.left < -.5)) fuera++; } return { t: l.innerText, tc: l.textContent, fuera }; });
      X.mesesEnLaHojaDelCamino = { meses: meses.length, estan: y ? meses.filter(m => y.t.includes(m)).length : 0, pasa: !!y && meses.length > 0 && meses.every(m => y.t.includes(m)) };
      X.tuListaEnteraEnLaHoja = { pasa: !!y && NT(y.tc) === res.textoTuLista, hoja: y ? NT(y.tc).slice(0, 200) : null, deHoy: res.textoTuLista.slice(0, 200) };
      X.tuListaNoSeSaleDeLaHoja = { fuera: y ? y.fuera : null, pasa: !!y && y.fuera === 0 };
      if (process.env.FOTO !== '0') { const dir = path.join(__dirname, 'capturas'); await pg.screenshot({ path: path.join(dir, `todo-un-camino-hoja-cuanto-del-camino-${W}-dia.png`) }); }
      await cerrar(); res.tercera = X; }
    if (k !== 'v8') { // con la capa de Deudas de la fila 31 («El camino a casa», orden de «Tu lista»)
      await pg.evaluate(() => { document.documentElement.dataset.reac = 'camino'; document.documentElement.dataset.reacOrden = 'lista'; });
      await pg.addStyleTag({ content: fs.readFileSync(path.join(__dirname, '..', 'reacomodo-deudas', 'reac.css'), 'utf8') }); await pg.addScriptTag({ content: fs.readFileSync(path.join(__dirname, '..', 'reacomodo-deudas', 'reac.js'), 'utf8') });
      await pg.evaluate(() => { tab = 'debts'; render(); }); await pg.waitForTimeout(600);
      res.tuLista[k].enDeudasConElCamino = await pg.evaluate(m => m.filter(x => document.getElementById('view').innerText.includes(x)).length, meses);
      res.tuLista[k].ordenDeudasConElCamino = await pg.evaluate(() => [...document.querySelectorAll('#view .rc-ruta .rc-parada .rc-nombre')].map(e => e.textContent.trim()));
      res.tuLista[k].ordenTuLista = await pg.evaluate(() => tlData().live.map(x => x.d.name)); }
    res['errores-' + k] = pg._err.slice(0, 3); await ctx.close();
  }
  await br.close(); h.cerrar();
  console.log('| Función (estado) | v8 de hoy | Lo que llevás | El camino recorrido | ¿Abre lo mismo? |\n|---|---|---|---|---|');
  for (const [key, r] of Object.entries(R)) { const a = r.v8, cmp = k => r[k] == null ? 'no aplica' : r[k].err ? 'FALLA: ' + r[k].huella : r[k].huella === a.huella ? 'sí' : 'NO';
    const m1 = cmp('lo-que-llevas'), m2 = cmp('camino-recorrido'), m3 = cmp('todo-un-camino'); if ((m1 !== 'sí' && m1 !== 'no aplica') || (m2 !== 'sí' && m2 !== 'no aplica') || (m3 !== 'sí' && m3 !== 'no aplica') || a.err) mal++;
    res.filas.push({ funcion: key, estado: r.st, antes: a.toques, ordenada: r['lo-que-llevas'] ? r['lo-que-llevas'].toques : null, camino: r['camino-recorrido'] ? r['camino-recorrido'].toques : null, mismaOrdenada: m1, mismaCamino: m2, huella: a.huella, huellaOrdenada: r['lo-que-llevas'] && r['lo-que-llevas'].huella, huellaCamino: r['camino-recorrido'] && r['camino-recorrido'].huella,
      tercera: r['todo-un-camino'] ? r['todo-un-camino'].toques : null, mismaTercera: m3, huellaTercera: r['todo-un-camino'] && r['todo-un-camino'].huella });
    console.log(`| ${key} (${r.st}) | ${a.toques} | ${r['lo-que-llevas'] ? r['lo-que-llevas'].toques : '—'} | ${r['camino-recorrido'] ? r['camino-recorrido'].toques : '—'} | ordenada: ${m1} · camino: ${m2} · todo un camino (${r['todo-un-camino'] ? r['todo-un-camino'].toques : '—'}): ${m3} |`); }
  console.log('\nrecorrido de Progreso (pasos):'); for (const [k, v] of Object.entries(res.recorrido)) console.log(' ', k, Array.isArray(v) ? v.filter(x => x.sale).map(x => x.t + (x.seVe ? '' : ' (NO SE VE)')).join(' → ') : v);
  console.log('\n«cuándo termina cada deuda»:', JSON.stringify(res.tuLista));
  for (const k of ['v8', 'lo-que-llevas', 'camino-recorrido', 'todo-un-camino']) if (Array.isArray(res.recorrido[k]) && res.recorrido[k].some(x => x.sale && !x.seVe)) { mal++; console.log('FALLA: el recorrido ilumina algo que no se ve en ' + k); }
  const tot = res.filas.reduce((a, f) => a + (f.mismaOrdenada !== 'no aplica' ? 1 : 0) + (f.mismaCamino !== 'no aplica' ? 1 : 0), 0);
  res.resumen = { comprobaciones: tot, bien: tot - res.filas.reduce((a, f) => a + (f.mismaOrdenada !== 'sí' && f.mismaOrdenada !== 'no aplica' ? 1 : 0) + (f.mismaCamino !== 'sí' && f.mismaCamino !== 'no aplica' ? 1 : 0), 0) };
  // «Todo un camino» se cuenta aparte (así el «X de Y» de las dos primeras no cambia): sus 15 caminos y las 5 comprobaciones de lo que pasa a una hoja
  const f3 = res.filas.filter(f => f.mismaTercera !== 'no aplica'), x3 = Object.values(res.tercera || {});
  res.resumenTercera = { comprobaciones: f3.length + x3.length, bien: f3.filter(f => f.mismaTercera === 'sí').length + x3.filter(x => x.pasa).length }; if (x3.some(x => !x.pasa) || !x3.length) mal++;
  console.log('\n«Todo un camino», lo que pasa a una hoja:', JSON.stringify(res.tercera)); console.log(`toques de «Todo un camino»: ${res.resumenTercera.bien} de ${res.resumenTercera.comprobaciones}`);
  console.log(`\ntoques: ${res.resumen.bien} de ${res.resumen.comprobaciones} abren lo mismo` + (FALLA ? ' (sabotaje)' : ''), '· errores de consola', JSON.stringify([res['errores-v8'], res['errores-lo-que-llevas'], res['errores-camino-recorrido']]));
  fs.writeFileSync(path.join(__dirname, 'datos', `toques-${W}${FALLA ? '-falla' : ''}.json`), JSON.stringify(res, null, 1));
  process.exit(mal ? 1 : 0); })();
