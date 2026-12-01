// Vistazo rápido: node ver.js <prop|''> <estado> <recorrido> <ancho> <tema> [alto] [idioma] → capturas de cada paso en $HC_SCRATCH/reac-recorrido/ver/
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const H = require('./h'), R = require('./rec');
const [prop, st, tb, w, th, h, lang] = process.argv.slice(2);
const OUT = (process.env.HC_SCRATCH || '/tmp') + '/reac-recorrido/ver'; fs.mkdirSync(OUT, { recursive: true });
(async () => {
  await H.servir(); const br = await chromium.launch();
  const [ctx, pg] = await H.nuevo(br, +w || 440, +h || 900, { quieto: process.env.QUIETO === '1', dsf: 1 });
  await H.estado(pg, st || 'base', th || 'light', lang || 'es'); await H.capa(pg, prop === '-' ? '' : prop);
  const pasos = await R.correr(pg, pg => pg.evaluate(a => { if (a === 'auto') { S.toured = false; delete S.tips; delete S.tourStep; startTour(); } else startTour(a, 0); }, tb || 'today'),
    async (p, n) => { await pg.screenshot({ path: path.join(OUT, `${prop || 'hoy'}-${st}-${tb}-${w}-${th}-${n}.png`) }); });
  for (const p of pasos) console.log(p.i + 1 + '/' + p.n, p.tab, p.sel, '|', p.titulo, '|', p.texto, '| el', JSON.stringify(p.el), 'hueco', JSON.stringify(p.hueco), 'tarj', JSON.stringify(p.tarjeta), p.linea ? JSON.stringify(p.linea) : '');
  console.log('errores:', pg._err.slice(0, 5));
  await br.close(); H.cerrar();
})();
