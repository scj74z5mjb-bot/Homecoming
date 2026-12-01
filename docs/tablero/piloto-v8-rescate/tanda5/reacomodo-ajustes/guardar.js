// guardar.js · cambiar un dato y volver: la pantalla dice lo nuevo, en las dos propuestas (y en la v8 de hoy, de referencia), a 440 y 320, con clics reales.
// Casos: día de pago (15), nombre (Ana), moneda ($), tema (oscuro), idioma (inglés), y el atrás del navegador desde una pantalla de grupo.
// Sale con 1 si algo falla. FALLA=1: sabotaje (el dato del día de pago se esconde en las dos propuestas) → tiene que fallar.
const { chromium } = require('playwright'); const h = require('./h'); const fs = require('fs'), path = require('path');
const FALLA = process.env.FALLA || ''; const fallas = []; let n = 0; const ok = (b, q) => { n++; if (!b) fallas.push(q); };
const G = 'header [data-action=settings]', cab = g => `#view .aj-grupo[data-g="${g}"] .aj-cab`;
(async () => {
  await h.servir(); const br = await chromium.launch();
  for (const [w, al] of [[440, 956], [320, 568]]) for (const v of (process.env.VERS || 'v8,ajustes-una-vez,numeros-a-la-vista').split(',')) { // VERS=numeros-a-la-vista@vista SUF=-vista: la variante → datos/guardar-vista.json
    const [ctx, pg] = await h.nuevo(br, w, al, 'v8'); await h.estado(pg, 'base', 'light'); await h.capa(pg, v === 'v8' ? null : v); const id = v + '·' + w + ' ';
    if (FALLA && v !== 'v8') await pg.addStyleTag({ content: '#view [data-k="pay"] .val{display:none!important}' }); // sabotaje: el día de pago deja de verse en Ajustes
    // (el primer sabotaje, vaciar __v8runs, no hizo fallar nada: las capas también corren con su MutationObserver; salió 60 de 60)
    const nv = v.startsWith('numeros-a-la-vista'), pv = v.includes('@'), enHoja = nv && !pv; // pv: variante con las preferencias en Ajustes (no en una pantalla)
    const fila = (k, g) => nv ? ((g === 'num' || k === 'name') ? [`#view .reac-dato[data-k="${k}"]`] : (pv && g === 'app') ? [`#view .aj-grupo[data-g="app"] ${k === 'cur' ? '[data-action=cur-sheet]' : `[data-k="${k}"]`}`] : [cab(g), `#sheet .reac-pant ${k === 'cur' ? '[data-action=cur-sheet]' : `[data-k="${k}"]`}`]) : (g === 'num' ? [] : [cab(g)]).concat([`#view .aj-grupo[data-g="${g}"] ${k === 'cur' ? '[data-action=cur-sheet]' : `[data-k="${k}"]`}`]);
    const ir = async pasos => { for (const s of pasos) { await pg.locator(s).first().click({ timeout: 4000 }); await pg.waitForTimeout(550); } };
    const dato = sel => pg.evaluate(s => { const e = document.querySelector(s); return e && e.checkVisibility() ? e.textContent.trim() : null; }, sel);
    const enAjustes = async () => { await pg.evaluate(() => { if (sheetOpen()) closeSheet(true); if (setScr) setClose(); tab = 'today'; render(); }); await pg.waitForTimeout(250); await pg.click(G); await pg.waitForTimeout(600); };
    try {
      // 1 · día de pago: 24 → 15
      await enAjustes(); await ir(fila('pay', 'num')); await pg.fill('#sPay', '15'); await pg.click('#sheet [data-action=set-save]'); await pg.waitForTimeout(700);
      ok(await pg.evaluate(() => S.payday) === 15 && await dato('#view [data-k="pay"] .val') === '15' && !(await pg.evaluate(() => sheetOpen())), id + 'día de pago: después de Guardar, Ajustes dice «' + await dato('#view [data-k="pay"] .val') + '»');
      if (nv) ok(await pg.evaluate(() => [...document.querySelectorAll('#view .reac-dato')].filter(e => e.checkVisibility()).map(e => e.dataset.k).join(',')) === 'sal,ess,fund,hrs,pay,name', id + 'después de guardar, el bloque ya no trae los seis datos en orden');
      // 2 · nombre: Wil → Ana
      await ir(fila('name', 'app')); await pg.fill('#sName', 'Ana'); await pg.click('#sheet [data-action=set-save]'); await pg.waitForTimeout(700);
      if (!nv) { const ab = await pg.evaluate(() => document.querySelector('#view .aj-grupo[data-g="app"] .aj-cab').getAttribute('aria-expanded')); ok(ab === 'true', id + 'nombre: al volver, «Preferencias» ya no está abierto (' + ab + ')'); }
      ok(await pg.evaluate(() => S.name) === 'Ana' && await dato('#view [data-k="name"] .val') === 'Ana', id + 'nombre: Ajustes dice «' + await dato('#view [data-k="name"] .val') + '»');
      // 3 · moneda: ₡ → $ (se aplica al tocarla; «Atrás» vuelve un nivel)
      await enAjustes(); await ir(fila('cur', 'app')); await pg.click('#sheet [data-action=currency][data-c="$"]'); await pg.waitForTimeout(400); await pg.click('#sheet [data-action=sheet-back]'); await pg.waitForTimeout(600);
      const dondeCur = enHoja ? '#sheet .reac-pant [data-action=cur-sheet] .val' : '#view [data-action=cur-sheet] .val';
      ok(await dato(dondeCur) === '$', id + 'moneda: al volver, la fila dice «' + await dato(dondeCur) + '»');
      if (enHoja) { await pg.click('#fullBar button'); await pg.waitForTimeout(500); }
      ok(await dato('#view [data-k="sal"] .val') === '$1,450,000', id + 'moneda: lo que te llega dice «' + await dato('#view [data-k="sal"] .val') + '»');
      // 4 · tema: claro → oscuro (la hoja se queda; «Atrás» vuelve)
      await enAjustes(); await ir(fila('theme', 'app')); await pg.click('#sheet [data-action=theme-set][data-t=dark]'); await pg.waitForTimeout(400); await pg.click('#sheet [data-action=set-back]'); await pg.waitForTimeout(600);
      const dondeT = enHoja ? '#sheet .reac-pant [data-k="theme"] .val' : '#view [data-k="theme"] .val';
      ok(await pg.evaluate(() => S.theme) === 'dark' && await dato(dondeT) === 'Oscuro', id + 'tema: al volver, la fila dice «' + await dato(dondeT) + '»');
      // 5 · idioma: español → inglés
      await enAjustes(); await ir(fila('lang', 'app')); await pg.click('#sheet [data-action=lang][data-l=en]'); await pg.waitForTimeout(400); await pg.click('#sheet [data-action=set-back]'); await pg.waitForTimeout(600);
      const dondeL = enHoja ? '#sheet .reac-pant [data-k="lang"] .val' : '#view [data-k="lang"] .val';
      ok(await dato(dondeL) === 'English', id + 'idioma: al volver, la fila dice «' + await dato(dondeL) + '»');
      if (pv) ok(await dato('#view .aj-grupo[data-g="num"] .reac-rot') === 'Your numbers' && await dato('#view .aj-grupo[data-g="app"] [data-k="lang"] .dl') === 'Language' && await dato('#view .aj-grupo[data-g="datos"] .aj-cab') === 'Your data', id + 'idioma: la raíz dice «' + await dato('#view .aj-grupo[data-g="num"] .reac-rot') + '», «' + await dato('#view .aj-grupo[data-g="app"] [data-k="lang"] .dl') + '» y «' + await dato('#view .aj-grupo[data-g="datos"] .aj-cab') + '»');
      else if (nv) { const ti = await pg.evaluate(() => [document.getElementById('fullT').textContent.trim(), (document.querySelector('#sheetBody h3') || {}).textContent]); ok(ti.includes('Preferences'), id + 'idioma: el título de la pantalla dice ' + JSON.stringify(ti)); await pg.click('#fullBar button'); await pg.waitForTimeout(500);
        ok(await dato('#view .aj-grupo[data-g="num"] .reac-rot') === 'Your numbers' && await dato('#view .aj-grupo[data-g="app"] .aj-cab') === 'Preferences', id + 'idioma: la raíz dice «' + await dato('#view .aj-grupo[data-g="num"] .reac-rot') + '» y «' + await dato('#view .aj-grupo[data-g="app"] .aj-cab') + '»'); }
      else ok(await dato('#view .aj-grupo[data-g="app"] .aj-cab') === 'Preferences', id + 'idioma: el grupo dice «' + await dato('#view .aj-grupo[data-g="app"] .aj-cab') + '»');
      // 6 · atrás del navegador: desde una pantalla de grupo vuelve a Ajustes; otra vez, sale de Ajustes
      if (nv) { await enAjustes(); await pg.click(cab('datos')); await pg.waitForTimeout(600); await pg.goBack(); await pg.waitForTimeout(700);
        const a = await pg.evaluate(() => ({ hoja: sheetOpen(), aj: !!setScr })); ok(!a.hoja && a.aj, id + 'atrás del navegador desde «Tus datos»: ' + JSON.stringify(a));
        await pg.goBack(); await pg.waitForTimeout(700); const b = await pg.evaluate(() => ({ hoja: sheetOpen(), aj: !!setScr, tab })); ok(!b.hoja && !b.aj, id + 'segundo atrás: ' + JSON.stringify(b)); }
    } catch (e) { ok(false, id + 'no se pudo seguir: ' + String(e).slice(0, 160)); }
    ok(!pg._err.length, id + 'consola: ' + pg._err.slice(0, 2).join(' | ')); await ctx.close();
  }
  await br.close(); h.cerrar();
  console.log(`cambiar y volver: ${n - fallas.length} de ${n}` + (FALLA ? ' (sabotaje)' : '')); fallas.slice(0, 12).forEach(f => console.log('FALLA ' + f.slice(0, 260)));
  fs.writeFileSync(path.join(__dirname, 'datos', 'guardar' + (process.env.SUF || '') + (FALLA ? '-falla' : '') + '.json'), JSON.stringify({ si: n - fallas.length, total: n, fallas }, null, 1)); process.exit(fallas.length ? 1 : 0);
})();
