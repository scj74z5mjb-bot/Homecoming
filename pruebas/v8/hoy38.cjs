// spec 6v8.1 fila 38 (PASE fila 38; tarjetas de Wil del 16 nov): Hoy.
//  (1) «Hoy ordenado» (21:33:40Z): «Ver los N pagos del mes» es la primera fila del bloque de las horas (#hoyCajitas), de borde a borde como
//      «Tu deuda, en horas de trabajo», con raya entre filas, «›», sin ícono redondo, la línea de lo pagado a la derecha; el bloque va antes de
//      los avisos (#cuoCard en el ejemplo «cuotas»); abre «Pagos de este mes». Control: sin ese acceso (faltan-de-anotar) el bloque queda igual.
//  (2) «Tocaba pagar» (21:33:54Z): el 11 nov con la Tarjeta del 5 sin anotar, «Tocaba pagar el 5 de noviembre.» / «It was due on November 5th.»;
//      el 4 y el 5 nov, la frase de siempre. En los ejemplos de la galería, la regla: día del primer pago sin anotar < hoy.
//  (3) «Arriba del todo» (21:35:36Z): tocar «Hasta tu día de pago» lleva a Tu plata con la página arriba y el número de la franja entero.
//      Control: sin lo básico la cajita abre la hoja «Lo básico».
//  440, 390 y 320 px; día y noche; español e inglés. Escrita antes de la capa 54: con la app de antes falla.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/hoy38.cjs · APP= otra index.html · MUTANTE=1 apaga la capa (window.__v8Hoy38=false; tiene que fallar)
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const GAL = path.join(__dirname, '..', 'galeria-v8', 'datos');
const fallas = []; let casos = 0;
const ok = (c, m) => { casos++; if (!c) fallas.push(m); };
const TX = { es: { late: 'Tocaba pagar el 5 de noviembre.', normal: 'Toca pagar el 5 de noviembre.', mes: 'Pagos de este mes' },
  en: { late: 'It was due on November 5th.', normal: 'Due on November 5th.', mes: "This month's payments" } };

async function abrir(br, { lang, W, tema, dia = 11, estado = null, cambia = null }) {
  const ctx = await br.newContext({ serviceWorkers: 'block', viewport: { width: W, height: 900 }, colorScheme: tema === 'dark' ? 'dark' : 'light' }); const pg = await ctx.newPage();
  const err = []; pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
  if (process.env.MUTANTE === '1') await pg.addInitScript(() => { window.__v8Hoy38 = false; });
  await pg.clock.setFixedTime(new Date(`2026-11-${String(dia).padStart(2, '0')}T10:00:00-06:00`));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function');
  const J = estado ? JSON.parse(fs.readFileSync(path.join(GAL, estado + '.json'), 'utf8')).S : null;
  await pg.evaluate(([l, tm, J, c]) => { loadDemo('base'); if (J) Object.assign(S, J); S.onboarded = true; S.toured = true; S.lang = l; S.theme = tm;
    S.tips = { today: 1, debts: 1, savings: 1, progress: 1 }; if (c) (new Function('S', c))(S); save(true); if (typeof applyTheme === 'function') applyTheme(); tab = 'today'; render(); scrollTo(0, 0); }, [lang, tema, J, cambia]);
  await pg.waitForTimeout(700);
  return { ctx, pg, err };
}
const vis = 'const vis = e => !!e && e.getClientRects().length > 0 && getComputedStyle(e).visibility !== "hidden" && e.checkVisibility();';

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME }); const R = {};
  for (const lang of ['es', 'en']) for (const W of [440, 390, 320]) for (const tema of ['light', 'dark']) {
    const et0 = `${lang}_${W}_${tema}`, T = TX[lang];
    // ---- (1) el orden, en tres ejemplos con el acceso del mes
    for (const estado of [null, 'no-alcanza', 'cuotas']) {
      const et = `${et0}_orden_${estado || 'ejemplo'}`; const { ctx, pg, err } = await abrir(br, { lang, W, tema, estado });
      const L = await pg.evaluate(new Function(vis + `
        const caj = document.querySelector('#view #hoyCajitas'), hoja = document.querySelector('#view .cr-hoja'); if (!caj || !hoja) return { falta: true };
        const row = caj.firstElementChild, hc = document.getElementById('hoursCard'), n = monthPayments().length;
        const r = row.getBoundingClientRect(), h = hc.getBoundingClientRect(), chev = row.querySelector('.chev'), hchev = hc.querySelector('.chev'), sm = row.querySelector('small');
        const txt = [...row.querySelectorAll('.dl, .dl > *:not(small)')].length ? row.textContent : '';
        const primeraVisible = [...hoja.children].find(vis);
        const aviso = document.getElementById('cuoCard');
        const tinta = sm && vis(sm) ? (() => { const rg = document.createRange(); const tn = [...row.querySelectorAll('*')].concat([row]).flatMap(e => [...e.childNodes]).filter(x => x.nodeType === 3 && x.nodeValue.trim() && !(sm.contains(x)) && !(chev && chev.contains(x))); let der = -1; tn.forEach(x => { rg.selectNodeContents(x); const b = rg.getBoundingClientRect(); der = Math.max(der, b.right); }); return der; })() : null;
        return { accion: row.dataset.action, texto: row.textContent.replace(/\\s+/g, ' ').trim(), quiero: t('focus_list', { n }), n,
          l: r.left, r: r.right, h: r.height, hl: h.left, hr: h.right, raya: parseFloat(getComputedStyle(hc).borderTopWidth),
          ico: [...row.querySelectorAll('.cr-ico')].filter(vis).length, chev: chev && vis(chev) ? chev.getBoundingClientRect().right : null, hchev: hchev && vis(hchev) ? hchev.getBoundingClientRect().right : null,
          redondos: [...document.querySelectorAll('#view .cr-accesos .door')].filter(vis).length, primera: primeraVisible && (primeraVisible.id || primeraVisible.className),
          pagado: sm && vis(sm) ? { t: sm.textContent.trim(), l: sm.getBoundingClientRect().left, r: sm.getBoundingClientRect().right, tinta } : null,
          aviso: aviso && vis(aviso) ? { top: aviso.getBoundingClientRect().top, cajBottom: caj.getBoundingClientRect().bottom } : null,
          ancho: document.documentElement.scrollWidth, vw: innerWidth }; `));
      R[et] = L;
      if (L.falta) { ok(false, `${et}: no hay bloque de las horas`); await ctx.close(); continue; }
      ok(L.accion === 'month', `${et}: la primera fila del bloque no es «Ver los N pagos del mes» (data-action ${L.accion})`);
      ok(L.texto.startsWith(L.quiero), `${et}: la fila dice «${L.texto}», quiero que empiece con «${L.quiero}»`);
      ok(L.redondos === 0, `${et}: quedan ${L.redondos} accesos redondos a la vista en Hoy`);
      ok(L.primera === 'hoyCajitas', `${et}: lo primero de la hoja de Hoy es «${L.primera}», no el bloque de las horas`);
      ok(Math.abs(L.l - L.hl) <= 0.5 && Math.abs(L.r - L.hr) <= 0.5, `${et}: la fila no va de borde a borde como las horas (${L.l.toFixed(1)}–${L.r.toFixed(1)} y ${L.hl.toFixed(1)}–${L.hr.toFixed(1)})`);
      ok(L.h >= 52, `${et}: la fila mide ${L.h.toFixed(1)} px de alto`);
      ok(L.raya > 0, `${et}: sin raya entre la fila del mes y las horas`);
      ok(L.ico === 0, `${et}: la fila trae el ícono redondo`);
      ok(L.chev != null && (L.hchev == null || Math.abs(L.chev - L.hchev) <= 1), `${et}: la «›» de la fila (${L.chev}) no está donde la de las horas (${L.hchev})`);
      if (estado === 'no-alcanza') ok(L.pagado && L.pagado.l >= L.pagado.tinta + 8 && L.pagado.r <= L.chev, `${et}: la línea de lo pagado no va a la derecha del texto: ${JSON.stringify(L.pagado)}`);
      if (estado === 'cuotas') ok(L.aviso && L.aviso.cajBottom <= L.aviso.top + 0.5, `${et}: el aviso «Tus cuotas» no va debajo del bloque: ${JSON.stringify(L.aviso)}`);
      ok(L.ancho <= L.vw, `${et}: la página se sale de lado (${L.ancho} > ${L.vw})`);
      // el toque abre «Pagos de este mes»
      await pg.locator('#view #hoyCajitas > [data-action="month"]').first().scrollIntoViewIfNeeded().catch(() => {});
      await pg.locator('#view #hoyCajitas > [data-action="month"]').first().click({ timeout: 3000 }).catch(() => {}); await pg.waitForTimeout(700);
      const h3 = await pg.evaluate(() => { const s = document.querySelector('#sheet.open'); return s ? (s.querySelector('h3') || {}).textContent : null; });
      ok(h3 === T.mes, `${et}: la fila abre «${h3}», quiero «${T.mes}»`);
      ok(err.length === 0, `${et}: errores de consola ${JSON.stringify(err)}`); await ctx.close();
    }
    // ---- (1) control: sin el acceso del mes el bloque queda con sus dos filas
    { const et = `${et0}_orden_sin_acceso`; const { ctx, pg, err } = await abrir(br, { lang, W, tema, estado: 'faltan-de-anotar' });
      const L = await pg.evaluate(() => { const c = document.querySelector('#view #hoyCajitas'); return { primera: c && c.firstElementChild && c.firstElementChild.id, mes: c ? c.querySelectorAll('[data-action="month"]').length : -1 }; });
      ok(L.primera === 'hoursCard' && L.mes === 0, `${et}: control: el bloque cambió sin el acceso del mes ${JSON.stringify(L)}`);
      ok(err.length === 0, `${et}: errores de consola ${JSON.stringify(err)}`); await ctx.close(); }
    // ---- (2) «Tocaba pagar»
    for (const [dia, k] of [[11, 'late'], [4, 'normal'], [5, 'normal']]) {
      const et = `${et0}_frase_dia${dia}`; const { ctx, pg, err } = await abrir(br, { lang, W, tema, dia });
      const s = await pg.evaluate(() => { const p = document.querySelector('#view .focus-card .linea'); const br = p && p.querySelector('br'); return br && br.nextSibling ? br.nextSibling.textContent : (p ? p.textContent : null); });
      R[et] = s; ok(s === T[k], `${et}: la franja dice «${s}», quiero «${T[k]}»`);
      ok(err.length === 0, `${et}: errores de consola ${JSON.stringify(err)}`); await ctx.close();
    }
    for (const estado of ['no-alcanza', 'cuotas']) {
      const et = `${et0}_frase_${estado}`; const { ctx, pg, err } = await abrir(br, { lang, W, tema, estado });
      const L = await pg.evaluate(() => { const next = monthPayments().filter(x => !x.paid)[0]; if (!next) return { sin: true };
        const d = dueThisMonth(next.d), date = t('date_dm', { day: ordDay(d), month: monthName(today().getMonth()) });
        const p = document.querySelector('#view .focus-card .linea'), br = p && p.querySelector('br');
        return { dia: d, hoy: today().getDate(), dice: br && br.nextSibling ? br.nextSibling.textContent : null, late: (S.lang === 'en' ? 'It was due on {date}.' : 'Tocaba pagar el {date}.').replace('{date}', date), normal: t('focus_body', { date }) }; });
      R[et] = L;
      if (!L.sin) ok(L.dice === (L.dia < L.hoy ? L.late : L.normal), `${et}: la franja dice «${L.dice}» (día ${L.dia}, hoy ${L.hoy})`);
      ok(err.length === 0, `${et}: errores de consola ${JSON.stringify(err)}`); await ctx.close();
    }
    // ---- (3) el toque de «Hasta tu día de pago»
    { const et = `${et0}_toque`; const { ctx, pg, err } = await abrir(br, { lang, W, tema });
      await pg.locator('#untilCard').scrollIntoViewIfNeeded(); await pg.click('#untilCard'); await pg.waitForTimeout(1300);
      const L = await pg.evaluate(() => { const b = document.querySelector('#view #moneyCard .big') || document.querySelector('#view #moneyCard'); const r = b ? b.getBoundingClientRect() : null;
        return { tab, y: scrollY, hoja: !!document.querySelector('#sheet.open'), num: r ? { top: r.top, bottom: r.bottom } : null, ih: innerHeight }; });
      R[et] = L;
      ok(L.tab === 'savings' && !L.hoja, `${et}: el toque no lleva a Tu plata (${L.tab}, hoja ${L.hoja})`);
      ok(L.y <= 1, `${et}: Tu plata no se abre arriba (bajó ${L.y} px)`);
      ok(L.num && L.num.top >= 0 && L.num.bottom <= L.ih, `${et}: el número de la franja no se ve entero ${JSON.stringify(L.num)}`);
      ok(err.length === 0, `${et}: errores de consola ${JSON.stringify(err)}`); await ctx.close(); }
    { const et = `${et0}_toque_sin_basico`; const { ctx, pg, err } = await abrir(br, { lang, W, tema, cambia: 'S.essentials = 0;' });
      await pg.locator('#untilCard').scrollIntoViewIfNeeded(); await pg.click('#untilCard'); await pg.waitForTimeout(900);
      const L = await pg.evaluate(() => ({ tab, hoja: !!document.querySelector('#sheet.open') }));
      ok(L.tab === 'today' && L.hoja, `${et}: control: sin lo básico la cajita no abre la hoja ${JSON.stringify(L)}`);
      ok(err.length === 0, `${et}: errores de consola ${JSON.stringify(err)}`); await ctx.close(); }
  }
  await br.close();
  if (process.env.VER) console.log(JSON.stringify(R, null, 1));
  console.log(`hoy38: ${casos - fallas.length} de ${casos}`); fallas.forEach(f => console.log('FALLA ' + f));
  process.exit(fallas.length ? 1 : 0);
})();
