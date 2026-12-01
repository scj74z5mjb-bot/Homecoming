// ver.js · una captura suelta de Hoy para mirar. Uso: PROP=mes-en-el-camino W=440 TH=light ST=base [DOM=1] [TODAS=1] [PLEGAR=1] [OUT=ruta.png] node ver.js
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs'); const h = require('./h');
(async () => {
  await h.servir(); const br = await chromium.launch();
  const th = process.env.TH || 'light', w = +(process.env.W || 440), prop = process.env.PROP || '', st = process.env.ST || 'base', alto = w <= 320 ? 568 : w <= 390 ? 844 : 956;
  const [ctx, pg] = await h.nuevo(br, w, alto, process.env.CUAL || 'v8'); await h.estado(pg, st, th); await h.capa(pg, prop || null, { plegar: !!process.env.PLEGAR, todas: !!process.env.TODAS });
  if (process.env.DOM) console.log(await pg.evaluate(() => { const v = document.getElementById('view').cloneNode(true); v.querySelectorAll('img').forEach(i => i.removeAttribute('src')); v.querySelectorAll('svg').forEach(s => s.innerHTML = ''); return v.innerHTML.replace(/data:image[^"']*/g, '…'); }));
  const H = await pg.evaluate(() => document.documentElement.scrollHeight); await pg.setViewportSize({ width: w, height: Math.max(alto, H) }); await pg.waitForTimeout(400);
  const out = process.env.OUT || path.join(S(), `${prop || 'v8'}-${st}-${w}-${th === 'light' ? 'dia' : 'noche'}.png`);
  await pg.screenshot({ path: out, animations: 'disabled' });
  console.log(out, 'alto', H, '|', (await pg.evaluate(() => document.getElementById('view').innerText.replace(/\n+/g, ' | ').slice(0, 700))));
  console.log('errores', pg._err.length, JSON.stringify(pg._err.slice(0, 3))); await br.close(); h.cerrar(); process.exit(0);
  function S() { const d = (process.env.HC_SCRATCH || '/tmp') + '/reac-hoy/ver'; fs.mkdirSync(d, { recursive: true }); return d; }
})();
