// 6v8.1 fila 26 · «Anotar» en la barra de abajo, sin círculo y con los nombres propuestos (cambia la fila 23). Sale con 1 si algo falla.
//  A. La barra, en las 4 pestañas, 9 anchos, día y noche, español (e inglés a 320, 390 y 440): cinco lugares en orden (Hoy, Deudas, Anotar,
//     Tu plata, Progreso); «Anotar» dice an_door, nunca queda elegido (sin .on ni aria-current) y no tiene data-action; la barra mide 69 px;
//     cada lugar 44 × 44 o más, dentro de la barra, rótulo en un renglón y sin cortar, todos los rótulos en la misma línea de base;
//     la píldora de la pestaña elegida: el rótulo a 8 px o más de su borde a cada lado, la píldora a 4 px o más del borde de la barra y a 8 px
//     o más de la tinta del vecino (dibujo o rótulo); la página no se hace más ancha que la pantalla.
//  B. Lo que sale de la vista: el acceso «Anotar un pago extra» de Hoy (ni el texto) y «Anotar a mano» de Tu plata; siguen en la página.
//     En Hoy no queda ningún acceso redondo a la vista: desde la fila 38 (16 nov, «Hoy ordenado») «Ver los N pagos del mes» es la primera
//     fila del bloque de las horas (antes: un solo acceso redondo, centrado). «Agregué» y «Usé» de Progreso se ven.
//  C. La hoja «¿Qué querés anotar?» desde cada pestaña: las mismas filas desde las cuatro (se calculan con los datos), en orden, con los
//     nombres de la fila 26 (an_yearly, an_hand, sh_fund_add, sh_fund_use; diccionario ES y EN exacto), línea chica solo bajo «Ya pagué»
//     (el nombre de la deuda que sigue, la misma de la tarjeta de Hoy); filas de 44 px o más, dentro de la pantalla.
//  D. Cada fila, tocada con la hoja abierta desde Deudas, abre lo MISMO que su botón de la 7.114 (misma pestaña, título y texto entero),
//     no deja la hoja debajo, y Atrás deja lo mismo (390 de día ES y EN; 320 de noche ES).
//  E. Sin deudas ni gastos del año: «Anotar» sigue en la barra y la hoja trae «Anotar un gasto» (si hay tarjeta: 6ad.2, salario y lo básico),
//     lo básico, «Agregué a mi ahorro» y «Usé mi ahorro».
// Uso (desde pruebas/): node v8/anotar.cjs   (APP=ruta; ANCHOS=390,320; FALLA=1 pone la píldora sin aire y la barra elegible para verla fallar)
const { chromium } = require('playwright'); const path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const ALTO = { 320: 568, 360: 780, 375: 812, 390: 844, 393: 852, 402: 874, 414: 896, 430: 932, 440: 956 };
const ANCHOS = (process.env.ANCHOS || '320,360,375,390,393,402,414,430,440').split(',').map(Number);
const FALLA = process.env.FALLA ? "html[data-lugar] nav.tabs .tab{padding-left:2px!important;padding-right:2px!important}" : '';
const PEST = ['today', 'debts', 'savings', 'progress'];
const EST = () => { const sh = document.querySelector('#sheet.open'); const tit = sh ? ((sh.querySelector('#sheetT') || sh.querySelector('#sheetBody h3') || {}).textContent || '').trim() : '';
  const body = sh ? (sh.querySelector('#sheetBody') || sh).innerText.replace(/\s+/g, ' ').trim() : ''; let n = 0; for (const c of body) n = (n * 31 + c.charCodeAt(0)) | 0;
  return { tab, hoja: tit, huella: body.length + ':' + n, anotar: !!document.querySelector('#sheet .an-filas') }; };
const BARRA = () => {
  const n = document.querySelector('nav.tabs'), N = n.getBoundingClientRect(), items = [...n.querySelectorAll('#nav>*')];
  const texto = el => { const tw = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); for (let x; (x = tw.nextNode());) if (x.textContent.trim() && !x.parentElement.closest('svg')) return x; return null; };
  const caja = x => { const r = document.createRange(); r.selectNodeContents(x); const rs = [...r.getClientRects()].filter(q => q.width > 0.5); return { rs, b: r.getBoundingClientRect() }; };
  const out = { alto: N.height, orden: items.map(e => e.dataset.tab || (e.hasAttribute('data-lg-anotar') ? 'anotar' : '?')), malas: [] };
  const A = n.querySelector('[data-lg-anotar]');
  if (!A) { out.malas.push('no hay «Anotar» en la barra'); return out; }
  if (A.classList.contains('on') || A.hasAttribute('aria-current') || A.hasAttribute('data-action')) out.malas.push('«Anotar» queda elegido o es una pestaña');
  if (A.innerText.trim() !== t('an_door')) out.malas.push(`«Anotar» dice «${A.innerText.trim()}»`);
  const bases = [];
  for (const el of items) { const r = el.getBoundingClientRect(), tx = texto(el), nm = el.innerText.trim();
    if (r.width < 44 - 0.01 || r.height < 44 - 0.01) out.malas.push(`«${nm}» mide ${r.width.toFixed(1)} × ${r.height.toFixed(1)}`);
    if (r.left < N.left - 0.5 || r.right > N.right + 0.5) out.malas.push(`«${nm}» se sale de la barra`);
    if (!tx) { out.malas.push(`«${nm}» sin rótulo`); continue; }
    const c = caja(tx); if (new Set(c.rs.map(q => Math.round(q.top))).size > 1) out.malas.push(`«${nm}» en dos renglones`);
    if (c.b.left < r.left - 0.5 || c.b.right > r.right + 0.5) out.malas.push(`«${nm}» cortado`);
    bases.push(c.b.bottom); }
  if (Math.max(...bases) - Math.min(...bases) > 0.6) out.malas.push(`rótulos en distintas líneas de base (${bases.map(b => b.toFixed(1)).join(', ')})`);
  const on = n.querySelector('.tab.on'); if (!on) { out.malas.push('ninguna pestaña elegida'); return out; }
  const P = on.getBoundingClientRect(), tb = caja(texto(on)).b, cs = getComputedStyle(n);
  const izq = tb.left - P.left, der = P.right - tb.right; if (Math.min(izq, der) < 8 - 0.05) out.malas.push(`el rótulo de la píldora a ${Math.min(izq, der).toFixed(1)} px de su borde`);
  const bord = Math.min(P.left - (N.left + parseFloat(cs.borderLeftWidth || 0)), (N.right - parseFloat(cs.borderRightWidth || 0)) - P.right); if (bord < 4 - 0.05) out.malas.push(`la píldora a ${bord.toFixed(1)} px del borde de la barra`);
  const i = items.indexOf(on);
  for (const v of [items[i - 1], items[i + 1]]) { if (!v) continue; const tinta = [v.querySelector('svg'), texto(v)].filter(Boolean).map(x => x.nodeType === 3 ? caja(x).b : x.getBoundingClientRect());
    for (const r of tinta) { const d = r.left >= P.right ? r.left - P.right : P.left - r.right; if (d < 8 - 0.05) out.malas.push(`la píldora a ${d.toFixed(1)} px de «${v.innerText.trim()}»`); } }
  out.out = document.documentElement.scrollWidth > innerWidth;
  return out; };
const VISTA = () => { const vis = e => !!e && e.getClientRects().length > 0 && getComputedStyle(e).visibility !== 'hidden';
  const ex = document.querySelector('#view [data-action=extra]'), ph = document.querySelector('#view [data-action=pf-hand]'), A = document.querySelector('#view .cr-accesos');
  const doors = A ? [...A.querySelectorAll('.door')].filter(vis) : []; const V = document.getElementById('view').getBoundingClientRect();
  const d0 = doors[0] && doors[0].getBoundingClientRect();
  return { tab, extraEnPagina: !!ex, extraVisible: vis(ex), extraTexto: document.getElementById('view').innerText.includes(t('extra_door')),
    handEnPagina: !!ph, handVisible: vis(ph), accesos: doors.length, mesFila: vis(document.querySelector('#view #hoyCajitas > [data-action=month]')), centro: d0 ? Math.abs((d0.left + d0.right) / 2 - (V.left + V.right) / 2) : null,
    fund: [...document.querySelectorAll('#view [data-action=fund]')].filter(vis).length,
    rayaHuerfana: (() => { const n = ph && ph.nextElementSibling; return !!(ph && !ph.previousElementSibling && n && vis(n) && parseFloat(getComputedStyle(n).borderTopWidth) > 0); })() }; };
const HOJA = () => { const sh = document.querySelector('#sheet.open');
  const filas = [...document.querySelectorAll('#sheet .an-fila')].map(b => { const r = b.getBoundingClientRect(), s = b.querySelector('.an-s'); return { k: b.dataset.an, t: b.querySelector('.an-t').textContent, s: s ? s.textContent : '', alto: r.height, der: r.right, izq: r.left }; });
  let next = null; try { next = monthPayments().filter(x => !x.paid)[0] || null; } catch (e) {}
  const esperado = { pay: t('paid_btn'), extra: t('extra_door'), yearly: t('an_yearly'), hand: t('an_hand'), ess: S.essentials > 0 ? t('st_ess_t') : t('until_add_ess'), add: t('sh_fund_add'), use: t('sh_fund_use') };
  return { abierta: !!sh, titulo: sh ? (sh.querySelector('#sheetBody h3') || {}).textContent : null, tituloEsperado: t('an_h'), filas, esperado, sub: next ? next.d.name : '', W: innerWidth, ancho: document.documentElement.scrollWidth <= innerWidth,
    dic: [I18N.es.an_door, I18N.en.an_door, I18N.es.an_h, I18N.en.an_h, I18N.es.an_yearly, I18N.en.an_yearly, I18N.es.an_hand, I18N.en.an_hand] }; };
const DIC = ['Anotar', 'Log', '¿Qué querés anotar?', 'What do you want to log?', 'Pagué un gasto del año', 'I paid a yearly expense', 'Anotar un gasto', 'Log an expense'];
const ORDEN = ['pay', 'extra', 'yearly', 'hand', 'ess', 'add', 'use'];
(async () => { const br = await chromium.launch({ executablePath: process.env.CHROME || undefined }); const fallas = []; let casos = 0;
  const nueva = async (w, th, lang, est) => { const ctx = await br.newContext({ viewport: { width: w, height: ALTO[w] || 844 }, serviceWorkers: 'block', reducedMotion: 'reduce' }); const pg = await ctx.newPage(); pg.__err = []; pg.on('pageerror', e => pg.__err.push(String(e.message).slice(0, 150)));
    await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function', null, { timeout: 20000 });
    await pg.evaluate(([th, lang, est]) => { loadDemo(est); S.toured = true; S.tips = { today: true, debts: true, money: true, progress: true }; S.proTour = 0; S.theme = th; S.lang = lang; save(true); }, [th, lang, est]);
    await pg.goto('about:blank'); await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function', null, { timeout: 20000 }); await pg.waitForTimeout(700);
    if (FALLA) await pg.addStyleTag({ content: FALLA }); return [ctx, pg]; };
  const quieto = pg => pg.waitForTimeout(1300);
  const pestana = async (pg, k) => { await pg.click(`nav [data-action=tab][data-tab=${k}]`); await pg.waitForTimeout(700); };
  const cerrar = pg => pg.evaluate(() => { let i = 0; while (sheetOpen() && i++ < 4) closeSheet(true); });
  for (const w of ANCHOS) for (const th of ['light', 'dark']) for (const lang of ['es', 'en']) {
    if (lang === 'en' && ![320, 390, 440].includes(w)) continue;
    const k0 = `${w} ${th} ${lang}`; let [ctx, pg] = await nueva(w, th, lang, 'base'); let filas0 = null;
    for (const p of PEST) { await pestana(pg, p); const k = `${k0} ${p}`;
      // A
      casos++; const B = await pg.evaluate(BARRA);
      if (JSON.stringify(B.orden) !== JSON.stringify(['today', 'debts', 'anotar', 'savings', 'progress'])) B.malas.push(`orden ${B.orden.join(',')}`);
      if (Math.round(B.alto) !== 69) B.malas.push(`la barra mide ${B.alto.toFixed(1)} px`);
      if (B.out) B.malas.push('la página es más ancha que la pantalla');
      B.malas.forEach(m => fallas.push(`${k} barra: ${m}`));
      // B
      casos++; const V = await pg.evaluate(VISTA);
      if (V.extraVisible || V.extraTexto) fallas.push(`${k}: «Anotar un pago extra» se ve`);
      if (V.handVisible) fallas.push(`${k}: «Anotar a mano» se ve`);
      if (p === 'today') { if (!V.extraEnPagina) fallas.push(`${k}: el acceso «Anotar un pago extra» ya no está en la página`); if (V.accesos !== 0) fallas.push(`${k}: ${V.accesos} accesos redondos (fila 38: ninguno)`); if (!V.mesFila) fallas.push(`${k}: «Ver los N pagos del mes» no es la primera fila del bloque de las horas (fila 38)`); }
      if (p === 'savings' && !V.handEnPagina) fallas.push(`${k}: «Anotar a mano» ya no está en la página`);
      if (p === 'savings' && V.rayaHuerfana) fallas.push(`${k}: la primera fila visible después de «Anotar a mano» lleva raya arriba (6v8.8 diferencia 10)`);
      if (p === 'progress' && V.fund < 2) fallas.push(`${k}: «Agregué» y «Usé» no se ven`);
      // C
      casos++; await pg.click('nav [data-lg-anotar]'); await quieto(pg); const H = await pg.evaluate(HOJA);
      if (!H.abierta || H.titulo !== H.tituloEsperado) fallas.push(`${k}: la hoja no abrió con su título (${H.titulo})`);
      if (JSON.stringify(H.dic) !== JSON.stringify(DIC)) fallas.push(`${k}: textos del diccionario ${JSON.stringify(H.dic)}`);
      const ks = H.filas.map(f => f.k); if (JSON.stringify(ks) !== JSON.stringify(ORDEN)) fallas.push(`${k}: filas ${ks.join(',')} (el ejemplo base las trae todas)`);
      if (filas0 && JSON.stringify(H.filas.map(f => [f.k, f.t, f.s])) !== filas0) fallas.push(`${k}: otras filas que desde Hoy`); filas0 = filas0 || JSON.stringify(H.filas.map(f => [f.k, f.t, f.s]));
      for (const f of H.filas) { if (f.t !== H.esperado[f.k]) fallas.push(`${k}: la fila ${f.k} dice «${f.t}», se esperaba «${H.esperado[f.k]}»`);
        if (f.s !== (f.k === 'pay' ? H.sub : '')) fallas.push(`${k}: la fila ${f.k} lleva debajo «${f.s}»`);
        if (f.alto < 44) fallas.push(`${k}: la fila ${f.k} mide ${f.alto} px`); if (f.der > H.W + 0.5 || f.izq < -0.5) fallas.push(`${k}: la fila ${f.k} se sale`); }
      if (!H.ancho) fallas.push(`${k}: con la hoja, la página es más ancha que la pantalla`);
      await cerrar(pg); await pg.waitForTimeout(400); }
    if (pg.__err.length) fallas.push(`${k0}: errores ${pg.__err.join(' | ')}`); await ctx.close();
    // D
    if (!((w === 390 && th === 'light') || (w === 320 && th === 'dark' && lang === 'es'))) continue;
    const sel = { pay: '#view .pila [data-action=pay]', extra: '#view [data-action=extra]', yearly: '#view [data-action=yr-list]', hand: '#view [data-action=pf-hand]', ess: '#view [data-action=ess]', add: '#view [data-action=fund][data-k=add]', use: '#view [data-action=fund][data-k=use]' };
    const pest = { pay: 'today', extra: 'today', yearly: 'savings', hand: 'savings', ess: 'savings', add: 'progress', use: 'progress' };
    for (const f of ORDEN) { casos++;
      [ctx, pg] = await nueva(w, th, lang, 'base'); await pestana(pg, 'debts');
      await pg.click('nav [data-lg-anotar]'); await quieto(pg); await pg.click(`#sheet .an-fila[data-an=${f}]`); await quieto(pg);
      const a = await pg.evaluate(EST); await pg.goBack().catch(() => {}); await quieto(pg); const aAtras = await pg.evaluate(EST); const errA = pg.__err.slice(); await ctx.close();
      [ctx, pg] = await nueva(w, th, lang, 'base');
      if (pest[f] !== 'today') await pestana(pg, pest[f]);
      await pg.evaluate(s => document.querySelector(s).click(), sel[f]); await quieto(pg);
      const b = await pg.evaluate(EST); await pg.goBack().catch(() => {}); await quieto(pg); const bAtras = await pg.evaluate(EST); await ctx.close();
      const k = `${k0} fila ${f}`;
      if (a.anotar) fallas.push(`${k}: «¿Qué querés anotar?» quedó abierta`);
      if (a.tab !== b.tab || a.hoja !== b.hoja || a.huella !== b.huella) fallas.push(`${k}: no abre lo mismo que su botón (${JSON.stringify(a)} | ${JSON.stringify(b)})`);
      if (aAtras.tab !== bAtras.tab || aAtras.hoja !== bAtras.hoja || aAtras.anotar) fallas.push(`${k}: Atrás deja otra cosa (${JSON.stringify(aAtras)} | ${JSON.stringify(bAtras)})`);
      if (errA.length) fallas.push(`${k}: errores ${errA.join(' | ')}`); }
  }
  // E
  for (const lang of ['es', 'en']) { casos++; const [ctx, pg] = await nueva(390, 'light', lang, 'base');
    const card = await pg.evaluate(() => { S.debts = []; S.payments = []; S.yearly = []; save(true); render(); const m = monthParts(); return m.inc > 0 && m.ess > 0; }); await pg.waitForTimeout(500);   // 6ad.2: hay tarjeta con inc > 0 y ess > 0
    const hay = await pg.evaluate(() => !!document.querySelector('nav [data-lg-anotar]') && getComputedStyle(document.querySelector('nav.tabs')).display !== 'none');
    if (!hay) fallas.push(`sin deudas ${lang}: no está «Anotar» en la barra`);
    else { await pg.click('nav [data-lg-anotar]'); await quieto(pg); const H = await pg.evaluate(HOJA); const ks = H.filas.map(f => f.k);
      if (JSON.stringify(ks) !== JSON.stringify((card ? ['hand'] : []).concat(['ess', 'add', 'use']))) fallas.push(`sin deudas ${lang}: filas ${ks.join(',')}`); }
    if (pg.__err.length) fallas.push(`sin deudas ${lang}: errores ${pg.__err.join(' | ')}`); await ctx.close(); }
  await br.close();
  console.log(`${casos - new Set(fallas.map(f => f.split(':')[0])).size} de ${casos} casos bien`); fallas.forEach(f => console.log('FALLA ' + f)); process.exit(fallas.length ? 1 : 0); })();
