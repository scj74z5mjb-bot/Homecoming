// armar-vista.js · capturas de la variante data-reac="numeros-a-la-vista" data-reac-pref="vista" (hilo de diseño, 14 nov 09:38Z).
// Alto completo. A 440 de día y de noche, y a 390 y 320 de día: Ajustes en cada estado pedido y las pantallas «Tus datos» y «Ayuda» (ejemplo «base»).
// Uso: node armar-vista.js [estado…] (sin argumentos: base y largo)
// Nombres: vista-pref-<estado>-<ancho>-<dia|noche>.png · vista-pref-pantalla-<tus-datos|ayuda>-… · vista-pref-hoja-idioma-… → datos/capturas-vista.json
const { chromium } = require('playwright'); const h = require('./h'); const fs = require('fs'), path = require('path');
const OUT = path.join(__dirname, 'capturas'); const V = 'numeros-a-la-vista@vista';
const ALTO = w => w === 320 ? 568 : w === 390 ? 844 : 956; const dn = th => th === 'light' ? 'dia' : 'noche';
const ESTADOS = process.argv.slice(2).length ? process.argv.slice(2) : ['base', 'largo']; const NOMBRE = { datos: 'tus-datos', ayuda: 'ayuda' };
const log = [];
async function entera(pg, w, f) { const fin = await pg.evaluate(() => document.documentElement.scrollHeight); await pg.setViewportSize({ width: w, height: Math.max(ALTO(w), fin) }); await pg.waitForTimeout(200); await pg.screenshot({ path: path.join(OUT, f), animations: 'disabled' }); await pg.setViewportSize({ width: w, height: ALTO(w) }); log.push({ f, alto: fin, pantalla: ALTO(w) }); }
async function hoja(pg, w, f) { const fin = await pg.evaluate(() => { const s = document.getElementById('sheet'); return Math.max(s.scrollHeight, innerHeight); }); await pg.setViewportSize({ width: w, height: Math.max(ALTO(w), fin) }); await pg.waitForTimeout(250); await pg.screenshot({ path: path.join(OUT, f), animations: 'disabled' }); await pg.setViewportSize({ width: w, height: ALTO(w) }); log.push({ f, alto: fin, pantalla: ALTO(w) }); }
(async () => {
  await h.servir(); const br = await chromium.launch();
  for (const [w, temas] of [[440, ['light', 'dark']], [390, ['light']], [320, ['light']]]) {
    const [ctx, pg] = await h.nuevo(br, w, ALTO(w), 'v8', { reduce: true }); await h.estado(pg, 'base', 'light'); await h.capa(pg, V);
    for (const th of temas) for (const st of ESTADOS) {
      await h.estado(pg, st, th); await h.entrar(pg); await pg.evaluate(() => document.fonts.ready); const suf = `${st}-${w}-${dn(th)}.png`;
      await entera(pg, w, 'vista-pref-' + suf);
      if (st === 'base') {
        for (const g of ['datos', 'ayuda']) { await pg.click(`#view .aj-grupo[data-g="${g}"] .aj-cab`); await pg.waitForTimeout(450); await hoja(pg, w, `vista-pref-pantalla-${NOMBRE[g]}-` + suf); await pg.evaluate(() => closeSheet()); await pg.waitForTimeout(300); }
        if (th === 'light') { await pg.click('#view .aj-grupo[data-g="app"] [data-k="lang"]'); await pg.waitForTimeout(700); await pg.screenshot({ path: path.join(OUT, 'vista-pref-hoja-idioma-' + suf), animations: 'disabled' }); await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(350); } }
      if (pg._err.length) { log.push({ ERROR: suf + ' ' + pg._err.slice(0, 2).join(' | ') }); pg._err.length = 0; }
    }
    await ctx.close(); process.stderr.write(w + ' listo\n');
  }
  await br.close(); h.cerrar();
  fs.writeFileSync(path.join(__dirname, 'datos', 'capturas-vista.json'), JSON.stringify(log, null, 0));
  log.forEach(x => console.log(x.f ? `${x.f} alto ${x.alto} pantalla ${x.pantalla}` : 'ERROR ' + x.ERROR.slice(0, 300)));
  console.log('capturas: ' + log.filter(x => x.f).length + ' · errores de consola: ' + log.filter(x => x.ERROR).length);
})();
