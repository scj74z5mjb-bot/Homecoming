// 6v8.1 filas 24 y 25 · Ajustes agrupado, con grupos que se abren y se cierran.
// En cada ancho, de día y de noche: cuatro grupos en orden con sus rótulos del diccionario (ES y EN), al entrar solo «Tus números» abierto,
// lo de un grupo cerrado no se pinta, sin el dibujo de la llave, encabezados de 44 px o más, nada fuera de la pantalla (también con todo abierto).
// En 390 de día (ES y EN) y 320 de noche: lo abierto sigue abierto al volver de una hoja y al cambiar el idioma; salir y volver deja solo
// «Tus números»; «Datos de ejemplo» abre solo los ejemplos y «Atrás»; set_demo_hint_own dice «en Ajustes»; no se pierde ningún botón contra
// la 7.114 (Ajustes + «Más»); «Ver el recorrido otra vez» y «Borrar todo» hacen lo mismo; Tab no entra a un grupo cerrado; cerrar un grupo
// con la página deslizada no mueve nada.
// Uso (desde pruebas/): node v8/ajustes.cjs   (APP=ruta para otra versión; V7=index.html de la 7.114, por defecto /tmp/claude-0/w114/app/index.html;
// ANCHOS=390,320; sale con 1 si algo falla)
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const V7 = process.env.V7 || '/tmp/claude-0/w114/app/index.html';
const ALTO = { 320: 568, 360: 780, 375: 812, 390: 844, 393: 852, 402: 874, 414: 896, 430: 932, 440: 956 };
const ANCHOS = (process.env.ANCHOS || Object.keys(ALTO).join(',')).split(',').map(Number);
const GRUPOS = { num: ['set-f:sal', 'set-f:pay', 'set-f:hrs', 'set-f:ess', 'set-f:fund'], app: ['set-f:name', 'set-f:lang', 'set-f:theme', 'cur-sheet'],
  datos: ['backup', 'csv', 'restore', 'reset'], ayuda: ['tour', 'more'] };
(async () => { const br = await chromium.launch({ executablePath: process.env.CHROME || undefined }); const fallas = []; let casos = 0;
  const nueva = async (app, w, th, lang, demo = 'base') => { const ctx = await br.newContext({ viewport: { width: w, height: ALTO[w] || 844 }, serviceWorkers: 'block', reducedMotion: 'reduce', acceptDownloads: true }); if (process.env.AJ_VISTA !== '1') await ctx.addInitScript('window.__v8AjVista=false;'); /* 17 nov, spec 6v8.40: la fila 24 queda debajo de «Tus números a la vista» (v8/js/67); esta prueba la mide con esa capa apagada; AJ_VISTA=1 la deja prendida */ const pg = await ctx.newPage(); pg.setDefaultTimeout(8000); pg.__err = []; pg.on('pageerror', e => pg.__err.push(String(e.message).slice(0, 150)));
    await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
    await pg.goto('file://' + app); await pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function', null, { timeout: 20000 });
    await pg.evaluate(([th, lang, demo]) => { loadDemo('base'); if (!demo) S.demo = null; S.toured = true; S.tips = { today: true, debts: true, money: true, progress: true }; S.proTour = 0; S.theme = th; S.lang = lang; save(true); applyTheme(); tab = 'today'; render(); }, [th, lang, demo]);
    await pg.goto('about:blank'); await pg.goto('file://' + app); await pg.waitForFunction(() => typeof render === 'function', null, { timeout: 20000 }); await pg.waitForTimeout(700); return [ctx, pg]; };
  const entrar = async pg => { await pg.click('header [data-action=settings]'); await pg.waitForTimeout(900); };
  const forma = pg => pg.evaluate(() => [...document.querySelectorAll('#view .aj-cab')].map(b => b.getAttribute('aria-expanded') === 'true' ? 1 : 0).join(''));
  const cab = (pg, g) => pg.click(`#ajCab-${g}`).then(() => pg.waitForTimeout(250));
  const LEER = () => { const vis = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(e).visibility !== 'hidden'; };
    const id = b => b.dataset.action + (b.dataset.k ? ':' + b.dataset.k : '');
    const grupos = [...document.querySelectorAll('#view .aj-grupo')].map(g => { const c = g.querySelector('.aj-cuerpo'), b = g.querySelector('.aj-cab'), r = b.getBoundingClientRect();
      return { g: g.dataset.g, rot: b.textContent, abierto: b.getAttribute('aria-expanded') === 'true', controla: b.getAttribute('aria-controls') === c.id, enH2: b.parentElement.tagName === 'H2',
        alto: r.height, filas: [...c.querySelectorAll('[data-action]')].map(id), pintados: [...c.querySelectorAll('*')].filter(vis).length }; });
    const fuera = [...document.querySelectorAll('#view button, #view h1, #view h2, #view p')].filter(vis).map(e => [e, e.getBoundingClientRect()]).filter(([e, r]) => r.left < -0.5 || r.right > innerWidth + 0.5).map(([e, r]) => (e.innerText || '').trim().slice(0, 24) + ` ${Math.round(r.left)}→${Math.round(r.right)}`);
    const llave = document.querySelector('#view .set-scr .card-art'); const h1 = document.querySelector('#view .set-scr h1');
    return { grupos, esperado: { num: t('aj_num'), app: t('aj_app'), datos: t('set_data'), ayuda: t('aj_help') }, fuera, ancho: document.documentElement.scrollWidth - innerWidth,
      llave: !!llave && vis(llave), rows: !!document.querySelector('#view .set-rows'), serif: /serif/.test(getComputedStyle(h1).fontFamily.replace(/sans-serif/g, '')) }; };
  // la 7.114: los botones de Ajustes y de «Más» (sin la navegación de la hoja ni los ejemplos)
  let ref7 = null;
  if (fs.existsSync(V7)) { const [ctx, pg] = await nueva(V7, 390, 'light', 'es'); await entrar(pg);
    const a = await pg.evaluate(() => [...document.querySelectorAll('#view .set-scr [data-action]')].map(b => b.dataset.action + (b.dataset.k ? ':' + b.dataset.k : '')));
    await pg.click('#view [data-action=more]'); await pg.waitForTimeout(900);
    const b = await pg.evaluate(() => [...document.querySelectorAll('#sheet.open [data-action]')].map(b => b.dataset.action + (b.dataset.k ? ':' + b.dataset.k : '')).filter(x => !/^(demo-load|sheet-back|sheet-close|close|full-back)/.test(x)));
    ref7 = [...new Set(a.concat(b))].filter(x => x !== 'set-close').sort(); await ctx.close(); }
  else fallas.push(`no está la 7.114 en ${V7} (V7=ruta)`);
  for (const w of ANCHOS) for (const th of ['light', 'dark']) for (const lang of (w === 390 || w === 320 ? ['es', 'en'] : ['es'])) {
    const k0 = `${w} ${th} ${lang}`; casos++;
    try {
    let [ctx, pg] = await nueva(APP, w, th, lang); await entrar(pg);
    const L = await pg.evaluate(LEER);
    if (L.grupos.map(g => g.g).join() !== 'num,app,datos,ayuda') fallas.push(`${k0}: grupos ${L.grupos.map(g => g.g).join()}`);
    for (const g of L.grupos) { if (g.rot !== L.esperado[g.g]) fallas.push(`${k0}: rótulo de ${g.g} «${g.rot}», se esperaba «${L.esperado[g.g]}»`);
      if (!g.controla || !g.enH2) fallas.push(`${k0}: el encabezado de ${g.g} no es un botón en el h2 con aria-controls`);
      if (g.alto < 44) fallas.push(`${k0}: el encabezado de ${g.g} mide ${g.alto} px`);
      if (!g.abierto && g.pintados) fallas.push(`${k0}: ${g.g} está cerrado y pinta ${g.pintados} elementos`);
      const falta = (GRUPOS[g.g] || []).filter(x => !g.filas.includes(x)); if (falta.length) fallas.push(`${k0}: a ${g.g} le falta ${falta.join(', ')}`); }
    const f0 = await forma(pg); if (f0 !== '1000') fallas.push(`${k0}: al entrar la forma es ${f0}, se esperaba 1000`);
    if (lang === 'es' && (L.esperado.num !== 'Tus números' || L.esperado.app !== 'Preferencias' || L.esperado.ayuda !== 'Ayuda')) fallas.push(`${k0}: rótulos del diccionario ${JSON.stringify(L.esperado)}`);
    if (lang === 'en' && (L.esperado.num !== 'Your numbers' || L.esperado.app !== 'Preferences' || L.esperado.ayuda !== 'Help')) fallas.push(`${k0}: rótulos del diccionario ${JSON.stringify(L.esperado)}`);
    if (L.llave) fallas.push(`${k0}: se ve el dibujo de la llave`); if (L.rows) fallas.push(`${k0}: quedó la lista plana`); if (L.serif) fallas.push(`${k0}: el título lleva serif`);
    if (L.fuera.length || L.ancho > 0) fallas.push(`${k0}: fuera de la pantalla ${L.fuera.join(' | ')} ancho+${L.ancho}`);
    // todo abierto
    for (const g of ['app', 'datos', 'ayuda']) await cab(pg, g);
    const T = await pg.evaluate(LEER); const todo = [...new Set(T.grupos.flatMap(g => g.filas))].sort();
    if (await forma(pg) !== '1111') fallas.push(`${k0}: tocar los tres encabezados no los abrió`);
    if (T.fuera.length || T.ancho > 0) fallas.push(`${k0}: todo abierto, fuera de la pantalla ${T.fuera.join(' | ')}`);
    const filasCortas = await pg.evaluate(() => [...document.querySelectorAll('#view .aj-cuerpo [data-action]')].filter(b => b.getBoundingClientRect().height < 44).map(b => b.dataset.action + ' ' + b.getBoundingClientRect().height));
    if (filasCortas.length) fallas.push(`${k0}: toques de menos de 44 px ${filasCortas.join(', ')}`);
    // «Borrar todo» al final de «Tus datos»: fila como las demás (52 px, 17/500) en el rojo de la hoja oscura (revisión de entrega, punto 8: la regla no calzaba y medía 44 / 600)
    const B = await pg.evaluate(() => { const b = document.querySelector('#view .aj-cuerpo .aj-borrar'); if (!b) return null; const c = getComputedStyle(b); return { h: b.getBoundingClientRect().height, fs: c.fontSize, fw: c.fontWeight, col: c.color, ult: b === b.parentElement.lastElementChild }; });
    if (!B) fallas.push(`${k0}: no está «Borrar todo» en «Tus datos»`);
    else if (B.h < 52 || B.fs !== '17px' || B.fw !== '500' || B.col !== 'rgb(244, 124, 124)' || !B.ult) fallas.push(`${k0}: «Borrar todo» ${JSON.stringify(B)}`);
    // filas nuevas a propósito que la 7.114 no tiene (spec 6v8.10 punto 4: «Privacidad y términos», primera de «Tus datos»)
    const NUEVAS_AJ = ['lg-legal'];
    if (ref7 && w === 390) { const pierde = ref7.filter(x => !todo.includes(x)), sobra = todo.filter(x => !ref7.includes(x) && !NUEVAS_AJ.includes(x));
      if (pierde.length || sobra.length) fallas.push(`${k0}: contra la 7.114 falta ${pierde.join(', ') || 'nada'}; sobra ${sobra.join(', ') || 'nada'}`); }
    // cerrar con la página deslizada hasta abajo: nada se mueve
    // cerrar cada grupo con la página deslizada hasta abajo (todo abierto antes de cada uno): nada se mueve
    for (const g of ['num', 'app', 'datos', 'ayuda']) {
      await pg.evaluate(() => { document.querySelectorAll('#view .aj-cab[aria-expanded=false]').forEach(b => b.click()); }); await pg.waitForTimeout(150);
      const antes = await pg.evaluate(g => { scrollTo(0, document.documentElement.scrollHeight); const t0 = document.getElementById('ajCab-' + g).getBoundingClientRect().top; if (t0 < 8) scrollBy(0, t0 - 8); /* el encabezado a la vista: tocarlo no desliza */ return { y: scrollY, top: document.getElementById('ajCab-' + g).getBoundingClientRect().top }; }, g);
      await cab(pg, g);
      const despues = await pg.evaluate(g => ({ y: scrollY, top: document.getElementById('ajCab-' + g).getBoundingClientRect().top }), g);
      if (Math.abs(antes.y - despues.y) > 0.5 || Math.abs(antes.top - despues.top) > 0.5) fallas.push(`${k0}: cerrar ${g} abajo movió la página ${JSON.stringify(antes)} → ${JSON.stringify(despues)}`);
    }
    if (pg.__err.length) fallas.push(`${k0}: errores ${pg.__err.join(' | ')}`);
    await ctx.close();
    if (!((w === 390 && th === 'light') || (w === 320 && th === 'dark' && lang === 'es'))) continue;
    // dentro de la visita, lo abierto sigue abierto; entre visitas no
    casos++; [ctx, pg] = await nueva(APP, w, th, lang); await entrar(pg);
    await cab(pg, 'app'); await cab(pg, 'ayuda');
    await pg.click('#view [data-action=set-f][data-k=theme]'); await pg.waitForTimeout(800); const hojaTema = await pg.evaluate(() => !!document.querySelector('#sheet.open'));
    await pg.goBack(); await pg.waitForTimeout(800);
    const f1 = await forma(pg); if (!hojaTema || f1 !== '1101') fallas.push(`${k0}: al volver de Tema la forma es ${f1} (hoja ${hojaTema}), se esperaba 1101`);
    await pg.evaluate(l => { S.lang = l; save(); render(); }, lang === 'es' ? 'en' : 'es'); await pg.waitForTimeout(400);
    const f2 = await forma(pg), r2 = await pg.evaluate(() => [...document.querySelectorAll('#view .aj-cab')].map(b => b.textContent).join('|'));
    const r2e = lang === 'es' ? 'Your numbers|Preferences|Your data|Help' : 'Tus números|Preferencias|Tus datos|Ayuda';
    if (f2 !== '1101' || r2 !== r2e) fallas.push(`${k0}: al cambiar el idioma ${f2} «${r2}», se esperaba 1101 «${r2e}»`);
    await pg.evaluate(l => { S.lang = l; save(); render(); }, lang); await pg.waitForTimeout(400);
    await pg.click('#view [data-action=set-close]'); await pg.waitForTimeout(700); await entrar(pg);
    const f3 = await forma(pg); if (f3 !== '1000') fallas.push(`${k0}: al salir con ‹ Atrás y volver la forma es ${f3}`);
    await cab(pg, 'app'); await pg.goBack(); await pg.waitForTimeout(700); const fuera3 = await pg.evaluate(() => !document.body.classList.contains('set-mode'));
    await entrar(pg); const f4 = await forma(pg); if (!fuera3 || f4 !== '1000') fallas.push(`${k0}: el atrás del teléfono no sale de Ajustes (${fuera3}) o al volver la forma es ${f4}`);
    // Tab no entra a un grupo cerrado: después de las 5 filas de «Tus números» sigue el encabezado de «Preferencias»
    await pg.focus('#ajCab-num'); const tabs = []; for (let i = 0; i < 7; i++) { await pg.keyboard.press('Tab'); tabs.push(await pg.evaluate(() => { const a = document.activeElement; return a.id || (a.dataset.action + (a.dataset.k ? ':' + a.dataset.k : '')); })); }
    if (tabs.join() !== 'set-f:sal,set-f:pay,set-f:hrs,set-f:ess,set-f:fund,ajCab-app,ajCab-datos') fallas.push(`${k0}: orden con Tab ${tabs.join()}`);
    await pg.keyboard.press('Enter'); await pg.waitForTimeout(200); if (await forma(pg) !== '1010') fallas.push(`${k0}: Enter en «Tus datos» no lo abrió`);
    // «Datos de ejemplo»
    await cab(pg, 'ayuda'); await pg.click('#view [data-action=more]'); await pg.waitForTimeout(900);
    const E = await pg.evaluate(() => { const sh = document.querySelector('#sheet.open'); return { h: [...sh.querySelectorAll('#sheetBody h3')].map(x => x.textContent), demos: sh.querySelectorAll('[data-action=demo-load]').length,
      otros: [...sh.querySelectorAll('#sheetBody [data-action]')].map(b => b.dataset.action).filter(a => a !== 'demo-load'), hint: (sh.querySelector('#sheetBody p.hint') || {}).textContent, esperado: t('set_demo_hint'), h0: t('set_demo_h') }; });
    if (E.h.join() !== E.h0 || E.demos < 5 || E.otros.join() !== 'sheet-back' || E.hint !== E.esperado) fallas.push(`${k0}: «Datos de ejemplo» trae ${JSON.stringify(E)}`);
    await pg.click('#sheet.open [data-action=sheet-back]'); await pg.waitForTimeout(800);
    if (await forma(pg) !== '1011') fallas.push(`${k0}: al volver de «Datos de ejemplo» la forma es ${await forma(pg)}`);
    // «Ver el recorrido otra vez» sale de Ajustes y empieza el recorrido; «Borrar todo» pregunta
    await pg.click('#view [data-action=reset]'); await pg.waitForTimeout(600); const conf = await pg.evaluate(() => !!document.querySelector('#confirm.open, #confirm[open], .confirm.open') || getComputedStyle(document.getElementById('confirm')).display !== 'none');
    if (!conf) fallas.push(`${k0}: «Borrar todo» no preguntó`);
    await pg.keyboard.press('Escape'); await pg.waitForTimeout(500);
    await pg.click('#view [data-action=tour]').catch(() => {}); await pg.waitForTimeout(900);
    const tour = await pg.evaluate(() => ({ tourI, set: document.body.classList.contains('set-mode') }));
    if (tour.tourI < 0 || tour.set) fallas.push(`${k0}: «Ver el recorrido otra vez» ${JSON.stringify(tour)}`);
    if (pg.__err.length) fallas.push(`${k0}: errores ${pg.__err.join(' | ')}`);
    await ctx.close();
    // con datos propios, set_demo_hint_own dice «en Ajustes» / «in Settings»
    casos++; [ctx, pg] = await nueva(APP, w, th, lang, null); await entrar(pg); await cab(pg, 'ayuda'); await pg.click('#view [data-action=more]'); await pg.waitForTimeout(900);
    const own = await pg.evaluate(() => ({ hint: document.querySelector('#sheet.open #sheetBody p.hint').textContent, es: I18N.es.set_demo_hint_own, en: I18N.en.set_demo_hint_own, t: t('set_demo_hint_own') }));
    if (own.hint !== own.t || !own.es.includes('«Descargar respaldo», en Ajustes.') || !own.en.includes('“Download backup”, in Settings.') || /más abajo|below/.test(own.es + own.en)) fallas.push(`${k0}: set_demo_hint_own ${JSON.stringify(own)}`);
    await ctx.close();
    } catch (e) { fallas.push(`${k0}: no se pudo seguir: ${String(e.message).split('\n')[0]}`); }
  }
  await br.close();
  console.log(`${casos} casos · ${fallas.length} fallas`); fallas.forEach(f => console.log('FALLA ' + f));
  process.exit(fallas.length ? 1 : 0); })();
