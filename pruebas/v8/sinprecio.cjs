// spec 6v8.63 (Sin PRO, 6v8.45; Wil 19 nov 23:26:24Z «no voy a cobrar»): la hoja del PRO (shPro, capa 60; sin entrada desde 6v8.45) no pinta
// el precio ni el botón que prende y apaga el PRO. Mide: el archivo de la app no trae «US$4», «4.99», «4,99», «29.99» ni «29,99»; pp_off_price
// no está en I18N.es ni en I18N.en; la hoja abierta con shPro() no dice «US$» ni «beta», no tiene .pf-price ni [data-action="pf-toggle"], sí
// tiene «Ya está», el ejemplo con dos barritas y «Lo que viene» con cuatro viñetas (lo que se queda por el voto del 20 nov 00:06:50Z), y
// «Volver» de 44 px dentro de la hoja, que la cierra; ninguna fila de Tu plata ni de la hoja «Lo básico» lleva a shPro (pf-pro).
// 440 y 320, día y noche, ES y EN; consola sin errores. MUTANTE=1 (la app del commit 97ab9ffc, con el precio) y MUTANTE=2
// (window.__v8Pro40Apagada = true: la hoja de antes de la v8) tienen que fallar. Uso: CHROME=… NODE_PATH=$(npm root -g) node v8/sinprecio.cjs
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs'), { execSync } = require('child_process');
let APP = process.env.APP || path.resolve(__dirname, '../../app/index.html');
if (process.env.MUTANTE === '1') { const tmp = path.join(require('os').tmpdir(), 'sinprecio-97ab9ffc.html');
  // con <base> a la carpeta app/, para que los íconos y stickers carguen y la consola no se llene de errores (Revisión 24 nov, punto 3)
  const viejo = execSync('git show 97ab9ffc:app/index.html', { cwd: path.resolve(__dirname, '../..'), maxBuffer: 64 << 20 }).toString('utf8');
  fs.writeFileSync(tmp, viejo.replace('<head>', `<head><base href="file://${path.resolve(__dirname, '../../app')}/">`)); APP = tmp; }
const fallas = []; const cuenta = {}; let casos = 0;
const ok = (regla, c, m) => { casos++; cuenta[regla] = cuenta[regla] || [0, 0]; cuenta[regla][1]++; if (c) cuenta[regla][0]++; else fallas.push(regla + ' · ' + m); };
(async () => {
  const src = fs.readFileSync(APP, 'utf8');
  for (const x of ['US$4', '4.99', '4,99', '29.99', '29,99']) ok('archivo', !src.includes(x), `el archivo trae «${x}»`);
  const br = await chromium.launch({ executablePath: process.env.CHROME });
  for (const lang of ['es', 'en']) for (const W of [440, 320]) for (const tema of ['light', 'dark']) {
    const tag = `${lang}-${W}-${tema}`;
    const ctx = await br.newContext({ serviceWorkers: 'block', viewport: { width: W, height: 900 }, colorScheme: tema }); const pg = await ctx.newPage();
    const err = []; pg.on('pageerror', e => err.push(String(e.message).slice(0, 160))); pg.on('console', m => { if (m.type() === 'error') err.push(m.text().slice(0, 160)); });
    if (process.env.MUTANTE === '2') await pg.addInitScript(() => { window.__v8Pro40Apagada = true; });
    await pg.clock.setFixedTime(new Date('2026-11-19T10:00:00-06:00'));
    await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function' && typeof shPro === 'function');
    const dic = await pg.evaluate(() => ({ es: 'pp_off_price' in I18N.es, en: 'pp_off_price' in I18N.en, par: Object.keys(I18N.es).length === Object.keys(I18N.en).length }));
    ok('diccionario', !dic.es && !dic.en, `${tag} pp_off_price sigue (es ${dic.es}, en ${dic.en})`); ok('paridad', dic.par, tag + ' paridad ES/EN');
    await pg.evaluate(([l, th]) => { loadDemo('base'); S.onboarded = true; S.toured = true; S.lang = l; S.theme = th; S.swHint = true;
      S.tips = { today: 1, debts: 1, savings: 1, money: 1, progress: 1, pro: 1 }; S.proTour = 2; save(true); if (typeof applyTheme === 'function') applyTheme(); tab = 'savings'; render(); }, [lang, tema]);
    await pg.waitForTimeout(500);
    const entrada = await pg.evaluate(() => { const o = []; document.querySelectorAll('#view [data-action="pf-pro"]').forEach(() => o.push('view')); shEss(); document.querySelectorAll('#sheetBody [data-action="pf-pro"]').forEach(() => o.push('ess')); return o; });
    ok('sin-entrada', entrada.length === 0, `${tag} hay entrada a la hoja del PRO: ${entrada.join(',')}`);
    await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(400);
    await pg.evaluate(() => shPro()); await pg.waitForTimeout(800);
    const h = await pg.evaluate(() => { const b = document.getElementById('sheetBody'), sh = document.getElementById('sheet').getBoundingClientRect(), tx = b.innerText;
      const vol = b.querySelector('[data-action="sheet-back"]'), rv = vol && vol.getBoundingClientRect();
      return { k: SHCUR && SHCUR.k, us: /US\$|4[.,]99|29[.,]99/.test(tx), beta: /beta/i.test(tx), price: !!b.querySelector('.pf-price'), toggle: !!b.querySelector('[data-action="pf-toggle"]'),
        ya: !!b.querySelector('[data-k="pp_now_t"]') && b.querySelector('[data-k="pp_now_t"]').textContent === t('pp_now_t'), viene: !!b.querySelector('[data-k="pp_next_t"]') && b.querySelector('[data-k="pp_next_t"]').textContent === t('pp_next_t'), vinetas: b.querySelectorAll('.pm-va li').length, barras: b.querySelectorAll('.pm-riel .bg-b').length,
        vol: vol ? { t: vol.textContent.trim(), esp: t('pp_off_no'), h: rv.height, x0: rv.left, x1: rv.right } : null, shL: sh.left, shR: sh.right }; });
    ok('hoja', h.k === 'pro', `${tag} no abrió la hoja del PRO (${h.k})`);
    ok('sin-precio', !h.us && !h.price, `${tag} la hoja trae el precio`);
    ok('sin-beta', !h.beta, `${tag} la hoja dice «beta»`);
    ok('sin-apagar', !h.toggle, `${tag} la hoja tiene el botón que prende y apaga el PRO`);
    ok('se-queda', h.ya && h.viene && h.vinetas === 4 && h.barras === 2, `${tag} falta lo que se queda: ya ${h.ya}, viene ${h.viene}, viñetas ${h.vinetas}, barras ${h.barras}`);
    ok('volver', !!h.vol && h.vol.t === h.vol.esp && h.vol.h >= 44 && h.vol.x0 >= h.shL - 0.5 && h.vol.x1 <= h.shR + 0.5, `${tag} «Volver»: ${JSON.stringify(h.vol)}`);
    if (h.vol) { await pg.click('#sheetBody [data-action="sheet-back"]'); await pg.waitForTimeout(700);
      ok('volver-cierra', await pg.evaluate(() => !document.getElementById('sheet').classList.contains('open')), tag + ' «Volver» no cierra la hoja'); }
    ok('consola', err.length === 0, tag + ' consola: ' + err.slice(0, 2).join(' / '));
    await ctx.close();
  }
  await br.close();
  const res = Object.entries(cuenta).map(([k, v]) => `${k} ${v[0]} de ${v[1]}`).join(' · ');
  fallas.slice(0, 20).forEach(f => console.log('  ✗ ' + f)); if (fallas.length > 20) console.log(`  … y ${fallas.length - 20} más`);
  console.log('\nsinprecio: ' + res); console.log(`${casos - fallas.length} de ${casos}`); process.exit(fallas.length ? 1 : 0);
})().catch(e => { console.log('ERR', String(e && e.stack || e).slice(0, 800)); process.exit(1); });
