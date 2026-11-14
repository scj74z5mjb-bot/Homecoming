// spec 6v8.22 (Wil, tarjeta F, 14 nov): en «Contanos» la línea técnica va siempre. No está «Quitar esta línea»; el aviso
// fb_auto y la línea se ven; el mensaje que sale (fbMsg) lleva la línea aunque alguien llame fbOffNow(); la política de
// privacidad ya no dice que se puede quitar. ES y EN, día y noche, 390 y 320. MUTANTE=1 apaga la capa: tiene que fallar.
// Uso (desde pruebas/): node v8/contanos.cjs
'use strict';
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs');
const APP = 'file://' + path.resolve(__dirname, '../../app/index.html');
(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  let bien = 0, total = 0; const fallas = [];
  const ver = (n, ok, dato) => { total++; if (ok) bien++; else fallas.push(n); if (!ok) console.log('✗ ' + n + ' · ' + JSON.stringify(dato)); };
  for (const w of [390, 320]) for (const th of ['light', 'dark']) for (const lang of ['es', 'en']) {
    const k = `${w} ${th} ${lang}`;
    const c = await b.newContext({ viewport: { width: w, height: 844 }, serviceWorkers: 'block', reducedMotion: 'reduce' });
    const p = await c.newPage(); const err = []; p.on('pageerror', e => err.push(e.message));
    if (process.env.MUTANTE === '1') await p.addInitScript(() => { Object.defineProperty(window, '__v8LineaFija', { get: () => false, set: () => {}, configurable: true }); });
    await p.clock.setFixedTime(new Date('2026-11-14T10:00:00-06:00'));
    await p.goto(APP); await p.waitForFunction(() => typeof loadDemo === 'function' && typeof shFb === 'function');
    await p.evaluate(([th, lang]) => { loadDemo('base'); S.toured = true; S.theme = th; S.lang = lang; save(true); applyTheme(); render(true); }, [th, lang]);
    await p.waitForTimeout(500); await p.evaluate(() => shFb()); await p.waitForTimeout(500);
    await p.fill('#fbTxt', 'Prueba de la línea');
    const r = await p.evaluate(() => {
      const vis = e => !!e && e.checkVisibility();
      const off = document.querySelector('#sheet [data-action="fb-off"]');
      const txt = document.getElementById('sheet').innerText;
      fbOffNow();
      const m = fbMsg();
      return { boton: vis(off), quitarTexto: txt.includes(t('fb_auto_off')), aviso: txt.includes(t('fb_auto')), linea: vis(document.getElementById('fbLine')), lineaTx: fbLine, msg: m, lineaEnMsg: m.endsWith('\n\n' + fbLine), sigueLinea: vis(document.getElementById('fbLine')) };
    });
    ver(`${k}: no está «Quitar esta línea»`, !r.boton && !r.quitarTexto, r);
    ver(`${k}: el aviso y la línea se ven`, r.aviso && r.linea, r);
    ver(`${k}: el mensaje lleva la línea aunque se llame fbOffNow()`, r.lineaEnMsg && r.sigueLinea, r);
    ver(`${k}: sin errores`, !err.length, err);
    await c.close();
  }
  const pol = fs.readFileSync(path.resolve(__dirname, '../../app/privacidad.html'), 'utf8');
  ver('la política no dice que se puede quitar la línea', !/quitar esa l[ií]nea/i.test(pol) && /si está de día o de noche\./.test(pol), null);
  await b.close();
  console.log(`\n${bien} de ${total}${process.env.MUTANTE ? ' (MUTANTE=1)' : ''} · «Contanos»: la línea técnica va siempre (spec 6v8.22)`);
  process.exit(fallas.length ? 1 : 0);
})();
