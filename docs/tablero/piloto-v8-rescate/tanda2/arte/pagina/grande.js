// Opción «Dibujo grande, como hoy» en Vidrio: la maqueta final + hc-dibujo-arriba.css. Recorta la hoja sola, igual que tanda2/arte/lado.js.
const path = require('path'); const { chromium } = require('playwright'); const { execFileSync } = require('child_process');
const D = '/mnt/project-files/diseno/v8-piloto/'; const C = require(D + 'tanda2/arte/comun.js');
const SUF = process.env.SUF || 'grande'; const OUT = process.env.HC_SCRATCH + '/arte/pag/';
(async () => { const br = await chromium.launch();
  for (const h of (process.env.HOJAS || 'por-dia,pago-extra').split(',')) for (const th of ['light', 'dark']) {
    const H = C.HOJAS[h]; const [ctx, pg] = await C.L.nuevo(br, 440, 956); await C.L.estado(pg, H.datos, th);
    await C.maqueta(pg, C.CSS.map(f => D + f).concat((process.env.EXTRA || 'tanda1/hojas-con-campos/hc-dibujo-arriba.css').split(',').map(f => D + f))); await pg.waitForTimeout(1200);
    await H.abrir(pg); await pg.waitForTimeout(700);
    const g = await pg.evaluate(() => { const s = document.querySelector('#sheet.open'); if (!s) return null; const r = s.getBoundingClientRect(); const a = s.querySelector('#sheetBody>.card-art'); const ar = a && a.getBoundingClientRect(); const cj = s.querySelector('.cah-why'); const cs = cj && getComputedStyle(cj); return { top: r.top, bottom: r.bottom, caja: cs && [cs.backgroundColor, cs.color], art: ar && [ar.width, ar.height, getComputedStyle(a).display] }; });
    if (!g) throw new Error('no abrió ' + h);
    const f = OUT + `${h}-440-${C.tn(th)}-${SUF}-entera.png`, o = OUT + `${h}-440-${C.tn(th)}-${SUF}.png`;
    await pg.screenshot({ path: f }); const top = Math.max(0, g.top), bot = Math.min(956, g.bottom);
    execFileSync('python3', ['-c', 'import sys;from PIL import Image;im=Image.open(sys.argv[1]);t,b=float(sys.argv[3]),float(sys.argv[4]);im.crop((0,round(t*2),im.width,round(b*2))).save(sys.argv[2])', f, o, String(top), String(bot)]);
    console.log(h, th, JSON.stringify(g)); await ctx.close(); }
  await br.close(); })();
