// Captura «Revisar mi plan paso a paso» (Armá tu plan) de la v8 de hoy, paso por paso. Uso: W=440 TH=light ST=base node hoy.js   Salida: capturas/v8-hoy-paso<n>-<w>-<dia|noche>.png y datos-hoy.json (texto y bloques de cada paso)
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs');
const h = require(path.join(__dirname, 'h'));
(async () => { await h.servir(); const br = await chromium.launch(); const th = process.env.TH || 'light', w = +(process.env.W || 440), alto = w <= 320 ? 568 : w <= 390 ? 844 : 956;
  const [ctx, pg] = await h.nuevo(br, w, alto, 'v8'); await h.estado(pg, process.env.ST || 'base', th); await h.capa(pg, null);
  await pg.evaluate(() => { S.debts.forEach(d => { if (/Popular/.test(d.name)) d.name = 'Préstamo personal'; }); save(true); render(); }); // sin marcas en las capturas (el ejemplo de la app trae un nombre de banco)
  await pg.evaluate(() => { tab = 'debts'; render(); scrollTo(0, 0); }); await pg.waitForTimeout(500);
  await pg.evaluate(() => wizOpen()); await pg.waitForTimeout(900);
  const datos = [];
  for (let n = 1; n <= 6; n++) {
    const d = await pg.evaluate(() => { const v = document.querySelector('.wiz') || document.getElementById('view'); return { paso: typeof wiz !== 'undefined' && wiz ? wiz.step : null, alto: document.documentElement.scrollHeight, texto: v ? v.innerText.replace(/\n+/g, ' | ').slice(0, 1500) : '', botones: [...document.querySelectorAll('.wiz button, .wiz [data-action]')].map(b => (b.dataset.action || '') + ':' + (b.innerText || '').trim().slice(0, 40)).slice(0, 40) }; });
    if (d.paso == null) break; datos.push(d);
    await pg.setViewportSize({ width: w, height: Math.max(alto, d.alto) }); await pg.waitForTimeout(300);
    await pg.screenshot({ path: path.join(__dirname, 'capturas', `v8-hoy-paso${d.paso}-${w}-${th === 'light' ? 'dia' : 'noche'}.png`), animations: 'disabled' });
    await pg.setViewportSize({ width: w, height: alto });
    const antes = d.paso; await pg.evaluate(() => { const c = document.querySelector('.wiz [data-action=wiz-choose]'); if (wiz.step === 4 && c) c.click(); else wizNext(); }); await pg.waitForTimeout(1200);
    const ahora = await pg.evaluate(() => typeof wiz !== 'undefined' && wiz ? wiz.step : null); if (ahora === antes || ahora == null) break; }
  fs.writeFileSync(path.join(__dirname, 'datos-hoy.json'), JSON.stringify(datos, null, 1));
  console.log(datos.map(d => d.paso + ' alto ' + d.alto).join(' · '), 'errores', pg._err.length, JSON.stringify(pg._err.slice(0, 2))); await br.close(); process.exit(0); })();
