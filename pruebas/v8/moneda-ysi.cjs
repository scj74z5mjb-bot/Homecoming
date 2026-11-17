// spec 6v8.38 (fila 47) junto con la fila 33 («¿Y si…?», «Deslizar y ver»): el símbolo de la moneda no cambia dónde va el campo.
// Hallazgo de Revisión (17 nov 15:30Z) en 9d8c385a: la capa de ¿Y si…? (50-y-si.js) tomaba el padre del campo, que con la capa 66 es la envoltura
// del símbolo; a 440 el campo y el deslizador quedaban arriba de la respuesta (Wil votó que fueran abajo).
// Casos: en cada pregunta de ¿Y si…? (cada .chip), a 440, 390 y 320, día y noche, ES y EN:
//   A  el contenedor del campo (.ys-campo) es el que tiene el rótulo, y el deslizador (.ys-rango) va en él, hermano del campo (fila 33)
//   B  con la hoja en «ys-arriba» (la respuesta arriba), el campo empieza debajo de la respuesta
//   C  la respuesta, el campo y el deslizador están a la misma altura (±1 px) que con la capa de la moneda apagada
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/moneda-ysi.cjs · APP= otra index.html (con 9d8c385a tiene que fallar)
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const ALTO = { 440: 956, 390: 844, 320: 568 };
const fallas = []; let casos = 0;
const ok = (c, m) => { casos++; if (!c) fallas.push(m); };

async function medir(br, W, tema, lang, apagada) {
  const ctx = await br.newContext({ serviceWorkers: 'block', timezoneId: 'America/Costa_Rica', viewport: { width: W, height: ALTO[W] }, colorScheme: tema === 'dark' ? 'dark' : 'light' });
  const pg = await ctx.newPage(); const err = [];
  pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
  if (apagada) await pg.addInitScript(() => { window.__v8Moneda = false; });
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function');
  await pg.evaluate(([l, tm]) => { loadDemo('base'); S.demo = false; S.onboarded = true; S.toured = true; S.tourStep = null; S.lang = l; S.theme = tm;
    S.tips = { today: 1, debts: 1, savings: 1, progress: 1 }; S.tasaUnaVez = { d: '2026-11-10', ok: 1 }; S.nudge = { k36: '2026-11-11' };
    save(true); if (typeof applyTheme === 'function') applyTheme(); tab = 'debts'; render(); shWhatIf('extra'); }, [lang, tema]);
  await pg.waitForTimeout(1600);
  const ks = await pg.evaluate(() => [...document.querySelectorAll('#sheetBody .chips .chip')].map(c => c.dataset.k));
  const out = {};
  for (const k of ks) {
    await pg.click(`#sheetBody .chips .chip[data-k="${k}"]`); await pg.waitForTimeout(1600);
    out[k] = await pg.evaluate(() => {
      const r = e => { if (!e) return null; const q = e.getBoundingClientRect(); return { top: Math.round(q.top * 10) / 10, bottom: Math.round(q.bottom * 10) / 10 }; };
      const inp = document.getElementById('wAmt'), campo = document.querySelector('#sheetBody .ys-campo'), rango = document.querySelector('#sheetBody .ys-rango'),
        res = document.getElementById('wRes'), sh = document.getElementById('sheet');
      return { hay: !!inp, arriba: sh.classList.contains('ys-arriba'), campo: r(campo), rango: r(rango), res: r(res), inp: r(inp),
        conRotulo: !!(campo && campo.querySelector('label[for=wAmt]')), rangoEnCampo: !!(rango && campo && campo.contains(rango)),
        rangoHermano: !!(rango && inp && rango.parentNode === inp.parentNode), campoEsSimbolo: !!(campo && campo.classList.contains('mn-amt')), nCampos: document.querySelectorAll('#sheetBody .ys-campo').length };
    });
  }
  await ctx.close();
  return { out, err };
}

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME });
  for (const W of [440, 390, 320]) for (const tema of ['light', 'dark']) for (const lang of ['es', 'en']) {
    if (lang === 'en' && tema === 'light') continue;
    const et = `${lang}_${W}_${tema}`;
    const con = await medir(br, W, tema, lang, false), sin = await medir(br, W, tema, lang, true);
    ok(Object.keys(con.out).length >= 2, `${et}: no se encontraron las preguntas de ¿Y si…? (${Object.keys(con.out)})`);
    for (const k of Object.keys(con.out)) {
      const a = con.out[k], b = sin.out[k], ek = `${et} ${k}`;
      if (!a.hay) continue;
      ok(a.nCampos === 1 && a.conRotulo && !a.campoEsSimbolo, `${ek}: el contenedor del campo no es el del rótulo (${JSON.stringify(a)})`);
      ok(!a.rango || (a.rangoEnCampo && a.rangoHermano), `${ek}: el deslizador no va en el contenedor del campo o no es hermano del campo`);
      if (a.arriba) ok(a.campo && a.res && a.campo.top >= a.res.bottom - 1, `${ek}: con la respuesta arriba, el campo no va debajo de ella (campo ${JSON.stringify(a.campo)}, respuesta ${JSON.stringify(a.res)})`);
      ok(b && a.arriba === b.arriba, `${ek}: la hoja cambia de forma con el símbolo (ys-arriba ${a.arriba} vs ${b && b.arriba})`);
      for (const q of ['campo', 'rango', 'res', 'inp']) if (b && b[q] && a[q])
        ok(Math.abs(a[q].top - b[q].top) <= 1 && Math.abs(a[q].bottom - b[q].bottom) <= 1, `${ek}: ${q} está a otra altura que sin el símbolo (${JSON.stringify(a[q])} vs ${JSON.stringify(b[q])})`);
    }
    ok(con.err.length === 0, `${et}: errores ${JSON.stringify(con.err)}`);
  }
  await br.close();
  console.log(fallas.slice(0, 30).join('\n'));
  console.log(`\nmoneda-ysi: ${casos - fallas.length} de ${casos}`);
  process.exit(fallas.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
