// 6v8.1 fila 23 · Un solo «Anotar» en Hoy. Para cada fila de «¿Qué querés anotar?»: abre lo MISMO que su botón de hoy (misma pestaña,
// mismo título, mismo texto entero), no deja «¿Qué querés anotar?» debajo, y Atrás deja lo mismo que tocando el botón. También: el acceso dice
// «Anotar» / «Log» (diccionario, ES y EN), «Anotar un pago extra» ya no se ve en Hoy, los rótulos de las filas son el texto de su botón,
// la hoja no se sale de la pantalla y cada fila mide 44 px o más; sin deudas no hay «Anotar».
// Uso (desde pruebas/): node v8/anotar.cjs   (APP=ruta para otra versión; ANCHOS=390,320; sale con 1 si algo falla)
const { chromium } = require('playwright'); const path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const ANCHOS = (process.env.ANCHOS || '320,390,440').split(',').map(Number);
const ALTO = { 320: 568, 360: 780, 390: 844, 440: 956 };
const EST = () => { const sh = document.querySelector('#sheet.open'); const tit = sh ? ((sh.querySelector('#sheetT') || sh.querySelector('#sheetBody h3') || {}).textContent || '').trim() : '';
  const body = sh ? (sh.querySelector('#sheetBody') || sh).innerText.replace(/\s+/g, ' ').trim() : ''; let n = 0; for (const c of body) n = (n * 31 + c.charCodeAt(0)) | 0;
  return { tab, hoja: tit, huella: body.length + ':' + n, anotar: !!document.querySelector('#sheet .an-filas') }; };
(async () => { const br = await chromium.launch({ executablePath: process.env.CHROME || undefined }); const fallas = []; let casos = 0;
  const nueva = async (w, th, lang, est) => { const ctx = await br.newContext({ viewport: { width: w, height: ALTO[w] || 844 }, serviceWorkers: 'block', reducedMotion: 'reduce' }); const pg = await ctx.newPage(); pg.__err = []; pg.on('pageerror', e => pg.__err.push(String(e.message).slice(0, 150)));
    await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function', null, { timeout: 20000 });
    await pg.evaluate(([th, lang, est]) => { loadDemo(est); S.toured = true; S.tips = { today: true, debts: true, money: true, progress: true }; S.proTour = 0; S.theme = th; S.lang = lang; save(true); applyTheme(); tab = 'today'; render(); }, [th, lang, est]);
    await pg.goto('about:blank'); await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function', null, { timeout: 20000 }); await pg.waitForTimeout(700); return [ctx, pg]; };
  const quieto = pg => pg.waitForTimeout(1300);
  for (const w of ANCHOS) for (const th of ['light', 'dark']) for (const lang of ['es', 'en']) {
    const k0 = `${w} ${th} ${lang}`;
    let [ctx, pg] = await nueva(w, th, lang, 'base');
    const hoy = await pg.evaluate(() => { const a = document.querySelector('#view [data-an-acceso]'); const ex = document.querySelector('#view [data-action=extra]'); const vis = e => !!e && e.getBoundingClientRect().width > 0 && getComputedStyle(e).visibility !== 'hidden';
      return { acceso: a ? a.innerText.trim() : null, esperado: t('an_door'), extraVisible: vis(ex), es: I18N.es.an_door, en: I18N.en.an_door, hes: I18N.es.an_h, hen: I18N.en.an_h, enHoy: document.getElementById('view').innerText.includes(t('extra_door')) }; });
    casos++;
    if (hoy.acceso !== hoy.esperado) fallas.push(`${k0}: el acceso dice «${hoy.acceso}», se esperaba «${hoy.esperado}»`);
    if (hoy.extraVisible || hoy.enHoy) fallas.push(`${k0}: «Anotar un pago extra» se sigue viendo en Hoy`);
    if (hoy.es !== 'Anotar' || hoy.en !== 'Log' || hoy.hes !== '¿Qué querés anotar?' || hoy.hen !== 'What do you want to log?') fallas.push(`${k0}: textos del diccionario ${JSON.stringify(hoy)}`);
    // la hoja
    await pg.click('#view [data-an-acceso]'); await quieto(pg);
    const H = await pg.evaluate(() => { const sh = document.querySelector('#sheet.open'); const filas = [...document.querySelectorAll('#sheet .an-fila')].map(b => { const r = b.getBoundingClientRect(); return { k: b.dataset.an, t: b.querySelector('.an-t').textContent, alto: r.height, der: r.right, izq: r.left }; });
      const esperado = { pay: t('paid_btn'), extra: t('extra_door'), yearly: t('yv_paid_btn'), hand: t('pf_hand'), ess: S.essentials > 0 ? t('st_ess_t') : t('until_add_ess'), add: t('sav_add'), use: t('sav_use') };
      return { abierta: !!sh, titulo: (sh.querySelector('#sheetBody h3') || {}).textContent, tituloEsperado: t('an_h'), filas, esperado, ancho: document.documentElement.scrollWidth <= innerWidth, W: innerWidth }; });
    if (!H.abierta || H.titulo !== H.tituloEsperado) fallas.push(`${k0}: la hoja no abrió con su título (${H.titulo})`);
    for (const f of H.filas) { if (f.t !== H.esperado[f.k]) fallas.push(`${k0}: la fila ${f.k} dice «${f.t}», su botón dice «${H.esperado[f.k]}»`); if (f.alto < 44) fallas.push(`${k0}: la fila ${f.k} mide ${f.alto} px`); if (f.der > H.W || f.izq < 0) fallas.push(`${k0}: la fila ${f.k} se sale`); }
    if (H.filas.length < 6) fallas.push(`${k0}: solo ${H.filas.length} filas en el ejemplo base`);
    if (!H.ancho) fallas.push(`${k0}: la página es más ancha que la pantalla`);
    await ctx.close();
    // cada fila contra su botón (solo 390 de día en español e inglés, y 320 de noche en español: es lo que más cuesta)
    if (!((w === 390 && th === 'light') || (w === 320 && th === 'dark' && lang === 'es'))) continue;
    for (const f of H.filas) {
      casos++;
      // camino A: la fila
      [ctx, pg] = await nueva(w, th, lang, 'base');
      await pg.click('#view [data-an-acceso]'); await quieto(pg); await pg.click(`#sheet .an-fila[data-an=${f.k}]`); await quieto(pg);
      const a = await pg.evaluate(EST); await pg.goBack().catch(() => {}); await quieto(pg); const aAtras = await pg.evaluate(EST); const errA = pg.__err.slice(); await ctx.close();
      // camino B: su botón de hoy
      [ctx, pg] = await nueva(w, th, lang, 'base');
      const sel = { pay: '#view .pila [data-action=pay]', extra: '#view [data-action=extra]', yearly: '#view [data-action=yr-list]', hand: '#view [data-action=pf-hand]', ess: '#view [data-action=ess]', add: '#view [data-action=fund][data-k=add]', use: '#view [data-action=fund][data-k=use]' }[f.k];
      const pest = { pay: 'today', extra: 'today', yearly: 'savings', hand: 'savings', ess: 'savings', add: 'progress', use: 'progress' }[f.k];
      if (pest !== 'today') { await pg.click(`nav [data-action=tab][data-tab=${pest}]`); await quieto(pg); }
      await pg.evaluate(s => document.querySelector(s).click(), sel); await quieto(pg);
      const b = await pg.evaluate(EST); await pg.goBack().catch(() => {}); await quieto(pg); const bAtras = await pg.evaluate(EST); await ctx.close();
      const k = `${k0} fila ${f.k}`;
      if (a.anotar) fallas.push(`${k}: «¿Qué querés anotar?» quedó abierta`);
      if (a.tab !== b.tab || a.hoja !== b.hoja || a.huella !== b.huella) fallas.push(`${k}: no abre lo mismo que su botón (${JSON.stringify(a)} | ${JSON.stringify(b)})`);
      if (aAtras.tab !== bAtras.tab || aAtras.hoja !== bAtras.hoja || aAtras.anotar) fallas.push(`${k}: Atrás deja otra cosa (${JSON.stringify(aAtras)} | ${JSON.stringify(bAtras)})`);
      if (errA.length) fallas.push(`${k}: errores ${errA.join(' | ')}`);
    }
  }
  // sin deudas: no hay «Anotar»
  { const [ctx, pg] = await nueva(390, 'light', 'es', 'base'); const n = await pg.evaluate(() => { S.debts = []; S.payments = []; save(true); render(); return document.querySelectorAll('#view [data-an-acceso]').length; }); casos++; if (n) fallas.push('sin deudas sale «Anotar»'); await ctx.close(); }
  await br.close();
  console.log(`${casos - new Set(fallas.map(f => f.split(':')[0])).size} de ${casos} casos bien`); fallas.forEach(f => console.log('FALLA ' + f)); process.exit(fallas.length ? 1 : 0); })();
