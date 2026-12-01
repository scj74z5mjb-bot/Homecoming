// armar.js · capturas de Hoy, alto completo, a 440, 390 y 320, de día y de noche: «antes-7114», «v8-hoy» y cada propuesta, en cada estado.
// Uso (desde /home/user): node armar.js   ·   CUALES=v8-hoy,mes-en-el-camino ESTADOS=base ANCHOS=440 node armar.js
// Salida: capturas/<cual>-<estado>-<ancho>-<dia|noche>.png y datos/armar.json (alto de página y bloques de cada una).
// Los ejemplos de la app traen tres nombres con marca; en las capturas van renombrados (h.js): «Préstamo personal», «Tarjeta», «Celular».
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs'); const h = require('./h');
const ANCHOS = process.env.ANCHOS ? process.env.ANCHOS.split(',').map(Number) : [440, 390, 320], TEMAS = ['light', 'dark'];
const ESTADOS = process.env.ESTADOS ? process.env.ESTADOS.split(',') : h.ESTADOS;
const CUALES = [{ k: 'antes-7114', srv: 'a114' }, { k: 'v8-hoy', srv: 'v8' }, { k: 'hoy-ordenado', srv: 'v8', prop: 'hoy-ordenado' }, { k: 'mes-en-el-camino', srv: 'v8', prop: 'mes-en-el-camino' }, { k: 'mes-en-el-camino-todas', srv: 'v8', prop: 'mes-en-el-camino', todas: true }, { k: 'mes-en-el-camino-todas-plegado', srv: 'v8', prop: 'mes-en-el-camino', todas: true, plegar: true, solo: ['siete'] }, { k: 'camino-desde-arriba', srv: 'v8', prop: 'camino-desde-arriba' }]
  .filter(c => !process.env.CUALES || process.env.CUALES.split(',').includes(c.k));
const OUT = path.join(__dirname, 'capturas'); fs.mkdirSync(OUT, { recursive: true }); fs.mkdirSync(path.join(__dirname, 'datos'), { recursive: true });
(async () => {
  await h.servir(); const br = await chromium.launch(); const reg = []; let errores = 0;
  for (const c of CUALES) for (const w of ANCHOS) {
    const alto = w <= 320 ? 568 : w <= 390 ? 844 : 956;
    const [ctx, pg] = await h.nuevo(br, w, alto, c.srv); await h.estado(pg, 'base', 'light', { memo: c.srv === 'v8' }); await h.capa(pg, c.prop || null, { plegar: c.plegar, todas: c.todas });
    for (const th of TEMAS) for (const st of ESTADOS.filter(s => !c.solo || c.solo.includes(s))) {
      await pg.setViewportSize({ width: w, height: alto }); await h.estado(pg, st, th, { memo: c.srv === 'v8' }); await pg.waitForTimeout(250);
      const m = await pg.evaluate(() => ({ alto: document.documentElement.scrollHeight, bloques: [...document.querySelectorAll('#view .cr-franja, #view .cr-hoja > *')].filter(e => e.checkVisibility() && e.getBoundingClientRect().height > 0).map(e => (e.id || e.className.split(' ')[0]) + ':' + Math.round(e.getBoundingClientRect().height)) }));
      await pg.setViewportSize({ width: w, height: Math.max(alto, m.alto) }); await pg.waitForTimeout(200);
      const f = `${c.k}-${st}-${w}-${th === 'light' ? 'dia' : 'noche'}.png`; await pg.screenshot({ path: path.join(OUT, f), animations: 'disabled' });
      reg.push({ f, cual: c.k, st, w, th, alto: m.alto, bloques: m.bloques, errores: pg._err.slice() }); errores += pg._err.length; pg._err.length = 0;
    }
    await ctx.close(); process.stderr.write(`${c.k} ${w} listo\n`);
  }
  await br.close(); h.cerrar();
  const viejo = fs.existsSync(path.join(__dirname, 'datos', 'armar.json')) && (process.env.CUALES || process.env.ESTADOS || process.env.ANCHOS) ? JSON.parse(fs.readFileSync(path.join(__dirname, 'datos', 'armar.json'), 'utf8')).filter(x => !reg.some(r => r.f === x.f)) : [];
  fs.writeFileSync(path.join(__dirname, 'datos', 'armar.json'), JSON.stringify(viejo.concat(reg), null, 1));
  console.log(`capturas: ${reg.length} · errores de consola: ${errores}`); reg.filter(r => r.errores.length).slice(0, 5).forEach(r => console.log(r.f, r.errores.slice(0, 2)));
  process.exit(errores ? 1 : 0);
})();
