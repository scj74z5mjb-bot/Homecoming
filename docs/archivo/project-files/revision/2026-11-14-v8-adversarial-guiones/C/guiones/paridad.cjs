// Atacante C · el mismo estado en español y en inglés: ¿cada pestaña y cada hoja de primer nivel muestra las mismas cifras de plata, horas y %?
// Uso: NODE_PATH=$(npm root -g) node paridad.cjs  (N=40 SEED0=1001)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const APP = process.env.APP || '/home/user/Homecoming/app/index.html', GEN = fs.readFileSync(path.join(__dirname, 'gen.js'), 'utf8');
const N = +(process.env.N || 40), SEED0 = +(process.env.SEED0 || 1001);
const cif = s => (s.match(/[₡$][\d,]+(?:\.\d+)?|\d[\d,]*\s?h\b|\d+(?:\.\d+)?%/g) || []).map(x => x.replace(/\s/g, ''));
const HOJAS = { today: ['[data-action=month]', '#hoursCard'], debts: ['#totalCard [data-action=total]', '[data-action=cuotas]', '[data-action=dhist]'], savings: ['[data-action=perday]'], progress: ['[data-action=way]', '[data-action=intereses]', '[data-action=sav-next]', '[data-action=pays]'] };
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, deviceScaleFactor: 1, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica' });
  const pg = await ctx.newPage(); const errs = []; pg.on('pageerror', e => errs.push(e.message)); pg.on('dialog', d => d.dismiss().catch(() => {}));
  await pg.clock.setFixedTime(new Date('2026-11-14T10:00:00-06:00'));
  const listo = () => pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function', null, { timeout: 30000 });
  const out = { casos: 0, pantallas: 0, dif: [] };
  for (let s = SEED0; s < SEED0 + N; s++) {
    const lee = {};
    for (const lang of ['es', 'en']) {
      await pg.goto('file://' + APP); await listo(); await pg.evaluate(GEN); await pg.evaluate(([sd, l]) => window.__gen(sd, { lang: l }), [s, lang]);
      await pg.goto('about:blank'); await pg.goto('file://' + APP); await listo(); await pg.waitForTimeout(400);
      for (const tb of Object.keys(HOJAS)) {
        await pg.evaluate(() => { try { closeSheet(true); } catch (e) {} }); await pg.click(`nav [data-action=tab][data-tab=${tb}]`); await pg.waitForTimeout(400);
        lee[lang + tb] = cif(await pg.evaluate(() => document.querySelector('#view').innerText));
        for (const h of HOJAS[tb]) { await pg.evaluate(() => { try { closeSheet(true); } catch (e) {} }); await pg.waitForTimeout(120);
          const ok = await pg.evaluate(q => { const e = document.querySelector('#view ' + q); if (!e) return false; e.click(); return true; }, h); if (!ok) continue; await pg.waitForTimeout(450);
          lee[lang + tb + h] = cif(await pg.evaluate(() => { const s = document.querySelector('#sheet.open'); return s ? s.innerText : ''; })); }
      }
    }
    out.casos++;
    for (const k of Object.keys(lee).filter(k => k.startsWith('es'))) { const e = lee[k], n = lee['en' + k.slice(2)]; out.pantallas++; if (!n) { out.dif.push({ s, k, falta: 'en' }); continue; }
      if (e.join(' ') !== n.join(' ')) out.dif.push({ s, k, es: e.join(' '), en: n.join(' ') }); }
  }
  out.errores = errs; fs.writeFileSync(path.join(__dirname, 'paridad.json'), JSON.stringify(out, null, 1));
  console.log('casos', out.casos, 'pantallas ES/EN', out.pantallas, 'distintas', out.dif.length, 'errores', errs.length); out.dif.slice(0, 10).forEach(d => console.log(JSON.stringify(d).slice(0, 600)));
  await br.close();
})();
