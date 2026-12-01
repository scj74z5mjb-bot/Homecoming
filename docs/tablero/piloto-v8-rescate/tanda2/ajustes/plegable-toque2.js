// Ajustes plegable · los 7 comportamientos del encargo (13 nov), con clics reales y teclado, a 390 (de día salvo donde se cambia el tema). Sale con 1 si algo falla.
//  1 entrada: desde las 4 pestañas, solo «Tus números» abierto; abrir otros, salir (‹ Atrás, logo, atrás del navegador) y volver a entrar: otra vez 1000.
//  2 dentro de Ajustes lo abierto se queda: volver de Tema, Tema → Oscuro, el botón de tema de arriba, Idioma → English y → Español, Moneda, Día de pago, «Datos de ejemplo».
//  3 tocar un encabezado abre o cierra solo ese grupo, en su lugar: nada de lo que está arriba se mueve y la página no se desliza.
//  4 accesibilidad: button dentro del h2, aria-expanded, aria-controls; lo cerrado no está en el árbol de accesibilidad ni recibe foco; Tab llega a cada encabezado;
//    Enter y Espacio abren y cierran; anillo de foco (estilo; el contraste lo mide plegable-medir.js). Guarda el árbol (ariaSnapshot de Chromium).
//  5 en inglés los rótulos salen en inglés.   6 Ajustes desde Armá tu plan (se informa qué pasa).   7 con «reducir movimiento» no hay animación ni transición.
// Fallas a propósito: PLEG_JS=<otro plegable.js>, PLEG_FALLA=<css>, ANIMA=1 (agrega una animación de 400 ms que no se apaga).
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const P = require('./plegable-comun'); const C = P.C;
const G = 'button.icon[data-action=settings]';
(async () => {
  const br = await chromium.launch(); const mal = [], log = [], datos = {};
  const ok = (p, n, cond, info) => { log.push(`${p} · ${n}: ${cond ? 'sí' : 'NO'}${info !== undefined ? ' · ' + (typeof info === 'string' ? info : JSON.stringify(info)) : ''}`); if (!cond) mal.push(`${p} · ${n}`); return cond; };
  const espera = ms => new Promise(r => setTimeout(r, ms));
  const entrar = async pg => { await pg.click(G); await pg.waitForTimeout(1300); };
  const anima = async pg => { if (process.env.ANIMA) await pg.addStyleTag({ content: '@keyframes ajx{from{opacity:0}to{opacity:1}} html[data-ajustes-plegable] body.set-mode #view .aj-cuerpo{animation:ajx 400ms both}' }); };
  // ---------- 1
  try {
  { const [ctx, pg] = await P.abrir(br, 390, 844, 'light', 'plegable', 'normal', { entrar: false });
    for (const tb of ['today', 'debts', 'savings', 'progress']) {
      await pg.evaluate(t => { const b = document.querySelector(`nav [data-action=tab][data-tab=${t}]`); b.click(); }, tb); await pg.waitForTimeout(1000);
      await entrar(pg); ok(1, `entrar desde ${tb}`, await P.forma(pg) === '1000', await P.forma(pg));
      await pg.click('#ajCab-app'); await pg.click('#ajCab-ayuda'); await pg.click('#ajCab-num'); await pg.waitForTimeout(200);
      const f = await P.forma(pg); ok(1, `abrir Preferencias y Ayuda, cerrar Tus números (${tb})`, f === '0101', f);
      const salida = { today: 'atras', debts: 'logo', savings: 'navegador', progress: 'atras' }[tb];
      if (salida === 'atras') await pg.click('#view [data-action=set-close]'); else if (salida === 'logo') await pg.click('header [data-action=home]'); else await pg.goBack();
      await pg.waitForTimeout(1200); const fuera = await pg.evaluate(() => !document.body.classList.contains('set-mode')); ok(1, `salir con ${salida}`, fuera);
      if (tb !== 'today') { await pg.evaluate(t => document.querySelector(`nav [data-action=tab][data-tab=${t}]`).click(), tb); await pg.waitForTimeout(900); }
      await entrar(pg); ok(1, `volver a entrar (${tb}, después de salir con ${salida})`, await P.forma(pg) === '1000', await P.forma(pg));
      await pg.click('#view [data-action=set-close]'); await pg.waitForTimeout(900); }
    ok(1, 'errores de consola', !pg._err.length, pg._err); await ctx.close(); }
  } catch (e) { ok(1, 'la sección no terminó', false, e.message.split('\n')[0]); }
  // ---------- 2 y 5
  try {
  { const [ctx, pg] = await P.abrir(br, 390, 844, 'light', 'plegable', 'normal');
    await pg.click('#ajCab-app'); await pg.click('#ajCab-ayuda'); await pg.waitForTimeout(200); ok(2, 'forma de partida 1101', await P.forma(pg) === '1101', await P.forma(pg));
    const vuelve = async (n, f) => { await f(); await pg.waitForTimeout(1300); const s = await pg.evaluate(() => ({ hoja: !!document.querySelector('#sheet.open'), ajustes: document.body.classList.contains('set-mode'), tema: document.documentElement.classList.contains('light') ? 'día' : 'noche', lang: S.lang }));
      ok(2, n, (await P.forma(pg)) === '1101' && !s.hoja && s.ajustes, { forma: await P.forma(pg), ...s }); };
    // el «Atrás» de la hoja que se vea (el de abajo, set-back o sheet-back; si no, el de la barra); se anota cuál se tocó
    const atrasHoja = async () => { const sel = await pg.evaluate(() => { const v = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden'; };
        for (const q of ['[data-action=set-back]', '[data-action=sheet-back]', '#fullBar [data-action=full-back]']) { const e = [...document.querySelectorAll('#sheet.open ' + q)].find(v); if (e) { e.setAttribute('data-prueba-atras', '1'); return q; } } return null; });
      datos.atras = (datos.atras || []).concat(sel); if (sel) await pg.click('#sheet.open [data-prueba-atras]'); else await pg.keyboard.press('Escape'); };
    await vuelve('Tema y volver sin cambiar', async () => { await pg.click('#view [data-action=set-f][data-k=theme]'); await pg.waitForTimeout(1100); await atrasHoja(); });
    await vuelve('Tema → Oscuro y volver', async () => { await pg.click('#view [data-action=set-f][data-k=theme]'); await pg.waitForTimeout(1100); await pg.click('#sheet.open [data-action=theme-set][data-t=dark]'); await pg.waitForTimeout(700); await atrasHoja(); });
    { const vis = await pg.evaluate(() => { const b = document.querySelector('header [data-action=theme]'); if (!b) return 'no existe'; const r = b.getBoundingClientRect(), s = getComputedStyle(b); return r.width > 0 && s.visibility !== 'hidden' && s.display !== 'none' ? 'se ve' : 'no se ve'; });
      log.push('2 · botón de tema de arriba dentro de Ajustes (informe): ' + vis); datos.temaArriba = vis;
      if (vis === 'se ve') await vuelve('botón de tema de arriba', async () => { await pg.click('header [data-action=theme]'); });
      else await vuelve('tema cambiado por la app (S.theme, applyTheme, render) sin salir de Ajustes', async () => { await pg.evaluate(() => { S.theme = isDark() ? 'light' : 'dark'; save(); applyTheme(); render(true); }); }); }
    await vuelve('Idioma → English y volver', async () => { await pg.click('#view [data-action=set-f][data-k=lang]'); await pg.waitForTimeout(1100); await pg.click('#sheet.open [data-action=lang][data-l=en]'); await pg.waitForTimeout(700); await atrasHoja(); });
    const en = await pg.evaluate(() => [...document.querySelectorAll('#view .aj-cab')].map(b => b.textContent)); datos.ingles = en;
    ok(5, 'rótulos en inglés', JSON.stringify(en) === JSON.stringify(['Your numbers', 'Preferences', 'Your data', 'Help']), en);
    const en2 = await C.T.visibles(pg, '#view'); const es_ = ['Tus números', 'Preferencias', 'La app', 'Ayuda'].filter(x => en2.includes('txt: ' + x)); ok(5, 'ningún rótulo en español con la app en inglés', !es_.length, es_);
    await vuelve('Idioma → Español y volver', async () => { await pg.click('#view [data-action=set-f][data-k=lang]'); await pg.waitForTimeout(1100); await pg.click('#sheet.open [data-action=lang][data-l=es]'); await pg.waitForTimeout(700); await atrasHoja(); });
    ok(5, 'rótulos otra vez en español', JSON.stringify(await pg.evaluate(() => [...document.querySelectorAll('#view .aj-cab')].map(b => b.textContent))) === JSON.stringify(['Tus números', 'Preferencias', 'Tus datos', 'Ayuda']));
    await vuelve('Moneda y volver', async () => { await pg.click('#view [data-action=cur-sheet]'); await pg.waitForTimeout(1100); await atrasHoja(); });
    await vuelve('Día de pago y volver', async () => { await pg.click('#view [data-action=set-f][data-k=pay]'); await pg.waitForTimeout(1100); await atrasHoja(); });
    await vuelve('«Datos de ejemplo» y ‹ Atrás', async () => { await pg.click('#view [data-action=more]'); await pg.waitForTimeout(1500); await pg.click('#sheet.open #fullBar [data-action=full-back]'); });
    await vuelve('«Datos de ejemplo» y el «Atrás» de abajo', async () => { await pg.click('#view [data-action=more]'); await pg.waitForTimeout(1500); await atrasHoja(); });
    ok(2, 'errores de consola', !pg._err.length, pg._err); await ctx.close(); }
  } catch (e) { ok(2, 'la sección no terminó', false, e.message.split('\n')[0]); }
  // ---------- 3
  try {
  { const [ctx, pg] = await P.abrir(br, 390, 844, 'light', 'plegable', 'normal');
    for (const [k, prev] of [['datos', 'abrir'], ['datos', 'cerrar'], ['app', 'abrir'], ['ayuda', 'abrir'], ['num', 'cerrar'], ['app', 'cerrar']]) {
      await pg.evaluate(k => { const b = document.querySelector('#ajCab-' + k); const r = b.getBoundingClientRect(); scrollBy(0, r.top - innerHeight / 2); }, k); await pg.waitForTimeout(300);
      const antes = await pg.evaluate(k => { const b = document.querySelector('#ajCab-' + k); const y0 = b.getBoundingClientRect().top; return { sy: scrollY, forma: [...document.querySelectorAll('#view .aj-cab')].map(x => x.getAttribute('aria-expanded')), arriba: [...document.querySelectorAll('#view .set-scr *, header *')].filter(e => { const r = e.getBoundingClientRect(); return r.height > 0 && r.bottom <= y0 + 0.5; }).map(e => Math.round(e.getBoundingClientRect().top * 10) / 10), cab: Math.round(y0 * 10) / 10 }; }, k);
      await pg.click('#ajCab-' + k); await pg.waitForTimeout(400);
      const desp = await pg.evaluate(([k, n]) => { const b = document.querySelector('#ajCab-' + k); const y0 = b.getBoundingClientRect().top; const els = [...document.querySelectorAll('#view .set-scr *, header *')].filter(e => { const r = e.getBoundingClientRect(); return r.height > 0; }); return { sy: scrollY, forma: [...document.querySelectorAll('#view .aj-cab')].map(x => x.getAttribute('aria-expanded')), cab: Math.round(y0 * 10) / 10 }; }, [k]);
      const arriba2 = await pg.evaluate(c => [...document.querySelectorAll('#view .set-scr *, header *')].filter(e => { const r = e.getBoundingClientRect(); return r.height > 0 && r.bottom <= c + 0.5; }).map(e => Math.round(e.getBoundingClientRect().top * 10) / 10), antes.cab);
      const idx = ['num', 'app', 'datos', 'ayuda'].indexOf(k); const otros = antes.forma.every((v, i) => i === idx || v === desp.forma[i]); const cambio = antes.forma[idx] !== desp.forma[idx];
      ok(3, `tocar «${k}» (${prev})`, cambio && otros && desp.sy === antes.sy && desp.cab === antes.cab && JSON.stringify(arriba2) === JSON.stringify(antes.arriba), { forma: antes.forma.join('') + '→' + desp.forma.join(''), scrollY: antes.sy + '→' + desp.sy, encabezado: antes.cab + '→' + desp.cab, arriba: antes.arriba.length + ' elementos ' + (JSON.stringify(arriba2) === JSON.stringify(antes.arriba) ? 'quietos' : 'SE MOVIERON') }); }
    ok(3, 'errores de consola', !pg._err.length, pg._err); await ctx.close(); }
  } catch (e) { ok(3, 'la sección no terminó', false, e.message.split('\n')[0]); }
  // ---------- 4
  try {
  { const [ctx, pg] = await P.abrir(br, 390, 844, 'light', 'plegable', 'normal');
    const est = await pg.evaluate(() => [...document.querySelectorAll('#view .aj-cab')].map(b => ({ id: b.id, tag: b.tagName, padre: b.parentElement.tagName, exp: b.getAttribute('aria-expanded'), controla: b.getAttribute('aria-controls'), existe: !!document.getElementById(b.getAttribute('aria-controls') || '-'), dentro: !!(document.getElementById(b.getAttribute('aria-controls') || '-') || {}).contains })));
    ok(4, 'button dentro de h2 con aria-expanded y aria-controls que existe', est.length === 4 && est.every(e => e.tag === 'BUTTON' && e.padre === 'H2' && /^(true|false)$/.test(e.exp) && e.existe), est);
    const arbol = await pg.locator('#view .set-scr').ariaSnapshot(); datos.arbol = arbol; fs.writeFileSync(path.join(__dirname, 'datos', 'plegable-arbol-accesibilidad.txt'), arbol);
    ok(4, 'árbol: «Moneda» (cerrado) no está; «Ahorro al mes» (abierto) sí', !/Moneda/.test(arbol) && /Ahorro al mes/.test(arbol), arbol.split('\n').filter(l => /heading|button "(Tus|Prefer|Ayuda)/.test(l)).join(' | '));
    { const L = n => (arbol.split('\n').find(l => l.includes(`button "${n}"`)) || '').trim(); const ls = ['Tus números', 'Preferencias', 'Tus datos', 'Ayuda'].map(L);
      ok(4, 'árbol: cada encabezado es heading nivel 2 con su botón; solo «Tus números» expandido', ['Tus números', 'Preferencias', 'Tus datos', 'Ayuda'].every(n => arbol.includes(`heading "${n}" [level=2]`)) && ls.every(Boolean) && /\[expanded\]/.test(ls[0]) && ls.slice(1).every(l => !/\[expanded\]/.test(l)), ls); }
    // orden de Tab desde «‹ Atrás»
    await pg.focus('#view [data-action=set-close]'); const orden = [];
    for (let i = 0; i < 20; i++) { await pg.keyboard.press('Tab'); const a = await pg.evaluate(() => { const e = document.activeElement; return { id: e.id, t: (e.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 28), enView: !!e.closest('#view'), oculto: !!e.closest('[hidden]') }; }); if (!a.enView) break; orden.push(a); }
    datos.tab = orden; ok(4, 'Tab llega a los 4 encabezados', ['ajCab-num', 'ajCab-app', 'ajCab-datos', 'ajCab-ayuda'].every(id => orden.some(o => o.id === id)), orden.map(o => o.id || o.t).join(' → '));
    ok(4, 'Tab no entra en un grupo cerrado', !orden.some(o => o.oculto) && !orden.some(o => /Moneda|Contanos|Descargar/.test(o.t)));
    // Enter y Espacio en «Preferencias»
    await pg.focus('#ajCab-app'); const sy0 = await pg.evaluate(() => scrollY);
    await pg.keyboard.press('Enter'); await pg.waitForTimeout(200); const f1 = await P.forma(pg);
    await pg.keyboard.press(' '); await pg.waitForTimeout(200); const f2 = await P.forma(pg);
    await pg.keyboard.press('Space'); await pg.waitForTimeout(200); const f3 = await P.forma(pg); const sy1 = await pg.evaluate(() => scrollY);
    ok(4, 'Enter abre, Espacio cierra, Espacio abre; la página no se desliza con Espacio', f1 === '1100' && f2 === '1000' && f3 === '1100' && sy0 === sy1, { f1, f2, f3, scrollY: sy0 + '→' + sy1 });
    await pg.focus('#view [data-action=set-close]'); await pg.keyboard.press('Tab');
    const anillo = await pg.evaluate(() => { const e = document.activeElement, s = getComputedStyle(e); return { id: e.id, visible: e.matches(':focus-visible'), estilo: s.outlineStyle, ancho: s.outlineWidth, color: s.outlineColor }; });
    ok(4, 'anillo de foco con teclado (estilo)', anillo.visible && anillo.estilo !== 'none' && parseFloat(anillo.ancho) >= 2, anillo);
    await pg.mouse.click(5, 5); await pg.click('#ajCab-datos'); const raton = await pg.evaluate(() => { const e = document.activeElement; return { id: e.id, visible: e.matches(':focus-visible'), estilo: getComputedStyle(e).outlineStyle }; }); datos.anilloRaton = raton;
    log.push('4 · con el dedo o el ratón (informe, no cuenta): ' + JSON.stringify(raton));
    ok(4, 'errores de consola', !pg._err.length, pg._err); await ctx.close(); }
  } catch (e) { ok(4, 'la sección no terminó', false, e.message.split('\n')[0]); }
  // ---------- 6: con el botón real «Revisar mi plan paso a paso» de Deudas. Si en la 7.114 el engranaje no se ve dentro de Armá tu plan, Ajustes como hoja no se alcanza
  try {
  //   y lo que se pide es que la maqueta haga lo mismo (no se alcanza tampoco); si se alcanza, que la hoja traiga los encabezados.
  { const r6 = {};
    for (const v of ['app', 'plegable']) { const [ctx, pg] = await P.abrir(br, 390, 844, 'light', v, 'normal', { entrar: false });
      await pg.evaluate(() => document.querySelector('nav [data-action=tab][data-tab=debts]').click()); await pg.waitForTimeout(900);
      const b = await pg.$('[data-action=wiz-open] >> visible=true'); const x = { boton: b ? (await b.innerText()).trim() : null };
      if (b) { await b.click(); await pg.waitForTimeout(1300); }
      x.wiz = await pg.evaluate(() => !!wiz);
      x.engranajes = await pg.evaluate(() => [...document.querySelectorAll('[data-action=settings]')].filter(e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none'; }).map(e => (e.className || e.tagName) + (e.dataset.f ? ' data-f=' + e.dataset.f : '')));
      const g = x.engranajes.length ? await pg.$('[data-action=settings]:not([data-f]) >> visible=true') : null;
      if (g) { await g.click(); await pg.waitForTimeout(1500); x.despues = await pg.evaluate(() => ({ hoja: !!document.querySelector('#sheet.open'), filas: document.querySelectorAll('#sheet.open .door').length, encabezados: document.querySelectorAll('#sheet.open .aj-cab').length })); }
      r6[v] = x; await ctx.close(); }
    datos.armaTuPlan = r6; log.push('6 · Ajustes desde Armá tu plan (informe): ' + JSON.stringify(r6));
    const alcanza = v => !!(r6[v].despues && r6[v].despues.hoja);
    ok(6, 'desde Armá tu plan: la maqueta se alcanza igual que la 7.114 y, si se alcanza, trae los grupos', r6.app.wiz && r6.plegable.wiz && alcanza('app') === alcanza('plegable') && (!alcanza('plegable') || r6.plegable.despues.encabezados === 4),
      `7.114: ${alcanza('app') ? 'se abre la hoja' : 'el engranaje no se ve dentro de Armá tu plan'} · plegable: ${alcanza('plegable') ? 'hoja con ' + r6.plegable.despues.encabezados + ' encabezados' : 'el engranaje no se ve'}`); }
  } catch (e) { ok(6, 'la sección no terminó', false, e.message.split('\n')[0]); }
  // ---------- 7
  try {
  for (const reduce of [true, false]) { const [ctx, pg] = await P.abrir(br, 390, 844, 'light', 'plegable', 'normal', { reduce }); await anima(pg);
    await pg.click('#ajCab-app'); await pg.waitForTimeout(60);
    const m = await pg.evaluate(() => { const els = [...document.querySelectorAll('#view .aj-grupo, #view .aj-grupo *')]; const an = document.getAnimations().filter(a => a.effect && a.effect.target && a.effect.target.closest && a.effect.target.closest('#view .aj-grupo')).map(a => (a.animationName || a.transitionProperty || 'anim') + ' ' + (a.effect.getTiming().duration));
      const tr = els.flatMap(e => [getComputedStyle(e), getComputedStyle(e, '::after')]).filter(s => s.transitionDuration.split(',').some(d => parseFloat(d) > 0) || s.animationName !== 'none').length; return { animaciones: an, conTransicion: tr, cuales: els.flatMap(e => [[e, getComputedStyle(e)], [e, getComputedStyle(e, '::after')]]).filter(([e, s]) => s.transitionDuration.split(',').some(d => parseFloat(d) > 0)).map(([e, s]) => (e.className || e.tagName) + ': ' + s.transitionProperty + ' ' + s.transitionDuration).slice(0, 6) }; });
    if (reduce) ok(7, 'con «reducir movimiento»: 0 animaciones y 0 transiciones al abrir', !m.animaciones.length && !m.conTransicion, m);
    else ok(7, 'sin «reducir movimiento»: ninguna animación ni transición de más de 200 ms', m.animaciones.every(a => parseFloat(a.split(' ').pop()) <= 200) && m.cuales.every(c => c.split(' ').pop().split(',').every(d => parseFloat(d) * (/ms/.test(d) ? 1 : 1000) <= 200)), m);
    await ctx.close(); }
  } catch (e) { ok(7, 'la sección no terminó', false, e.message.split('\n')[0]); }
  await br.close(); fs.writeFileSync(path.join(__dirname, 'datos', process.env.PLEG_JS || process.env.PLEG_FALLA || process.env.ANIMA ? 'plegable-toque2-falla.json' : 'plegable-toque2.json'), JSON.stringify({ mal, log, datos }, null, 1));
  console.log(log.join('\n')); const total = log.filter(l => / · .*: (sí|NO)/.test(l)).length; console.log(`\n${total - mal.length} de ${total} comprobaciones`);
  if (mal.length) { console.log('FALLA: ' + mal.join(' | ')); process.exit(1); } console.log('PASA');
})();
