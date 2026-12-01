// armar.js · capturas de alto completo: antes (7.114), la v8 de hoy y las dos propuestas, a 440, 390 y 320, día y noche, en cada estado.
// Uso: node armar.js [estado…]   (sin argumentos, todos) · ANCHOS=440 TEMAS=light
// Nombres: antes-7114-<estado>-<ancho>-<dia|noche>.png · v8-hoy[-abiertos]-… · una-vez[-abiertos]-… · a-la-vista-… · a-la-vista-pantalla-<preferencias|tus-datos|ayuda>-…
// «Préstamo Popular» del ejemplo se renombra a «Préstamo personal» (h.estado); en Ajustes no sale ninguna deuda, así que ninguna captura enseña una marca.
const { chromium } = require('playwright'); const h = require('./h'); const fs = require('fs'), path = require('path');
const OUT = path.join(__dirname, 'capturas'); fs.mkdirSync(OUT, { recursive: true });
const ANCHOS = (process.env.ANCHOS || '440,390,320').split(',').map(Number), TEMAS = (process.env.TEMAS || 'light,dark').split(',');
const ALTO = w => w === 320 ? 568 : w === 390 ? 844 : 956; const dn = th => th === 'light' ? 'dia' : 'noche';
const ESTADOS = process.argv.slice(2).length ? process.argv.slice(2) : h.ESTADOS; const NOMBRE = { app: 'preferencias', datos: 'tus-datos', ayuda: 'ayuda' };
const log = [];
async function entera(pg, w, f) { const fin = await pg.evaluate(() => document.documentElement.scrollHeight); await pg.setViewportSize({ width: w, height: Math.max(ALTO(w), fin) }); await pg.waitForTimeout(200); await pg.screenshot({ path: path.join(OUT, f), animations: 'disabled' }); await pg.setViewportSize({ width: w, height: ALTO(w) }); log.push({ f, alto: fin, pantalla: ALTO(w) }); }
async function hoja(pg, w, f) { const fin = await pg.evaluate(() => { const s = document.getElementById('sheet'); return Math.max(s.scrollHeight, innerHeight); }); await pg.setViewportSize({ width: w, height: Math.max(ALTO(w), fin) }); await pg.waitForTimeout(250); await pg.screenshot({ path: path.join(OUT, f), animations: 'disabled' }); await pg.setViewportSize({ width: w, height: ALTO(w) }); log.push({ f, alto: fin, pantalla: ALTO(w) }); }
const abrirTodos = pg => pg.evaluate(() => { document.querySelectorAll('#view .aj-cab').forEach(b => { if (b.getAttribute('aria-expanded') === 'false') b.click(); }); });
(async () => {
  await h.servir(); const br = await chromium.launch();
  for (const w of ANCHOS) for (const resp of [false, true]) {
    const estados = ESTADOS.filter(s => (s === 'respaldo') === resp); if (!estados.length) continue;
    for (const v of (process.env.VERSIONES || 'a114,v8,ajustes-una-vez,numeros-a-la-vista').split(',')) {
      const [ctx, pg] = await h.nuevo(br, w, ALTO(w), v === 'a114' ? 'a114' : 'v8', { respaldo: resp, reduce: true }); await h.estado(pg, resp ? 'respaldo' : 'base', 'light'); if (resp) await h.activar(pg);
      await h.capa(pg, v === 'a114' || v === 'v8' ? null : v);
      for (const th of TEMAS) for (const st of estados) {
        await h.estado(pg, st, th); await h.entrar(pg); await pg.evaluate(() => document.fonts.ready); const suf = `${st}-${w}-${dn(th)}.png`;
        if (v === 'a114') { await entera(pg, w, 'antes-7114-' + suf); if (st === 'base') { await pg.click('#view [data-action=more]'); await pg.waitForTimeout(700); await hoja(pg, w, 'antes-7114-mas-' + suf); await pg.evaluate(() => closeSheet()); await pg.waitForTimeout(300); } }
        else if (v === 'v8') { await entera(pg, w, 'v8-hoy-' + suf); await abrirTodos(pg); await pg.waitForTimeout(150); await entera(pg, w, 'v8-hoy-abiertos-' + suf); }
        else if (v === 'ajustes-una-vez') { await entera(pg, w, 'una-vez-' + suf); await abrirTodos(pg); await pg.waitForTimeout(150); await entera(pg, w, 'una-vez-abiertos-' + suf);
          if (st === 'base' && th === 'light') { await pg.evaluate(() => document.documentElement.setAttribute('data-reac-estricta', '1')); await entera(pg, w, 'una-vez-variante-estricta-abiertos-' + suf); await pg.evaluate(() => document.documentElement.removeAttribute('data-reac-estricta')); } }
        else { await entera(pg, w, 'a-la-vista-' + suf);
          for (const g of ['app', 'datos', 'ayuda']) { await pg.click(`#view .aj-grupo[data-g="${g}"] .aj-cab`); await pg.waitForTimeout(450); await hoja(pg, w, `a-la-vista-pantalla-${NOMBRE[g]}-` + suf); await pg.evaluate(() => closeSheet()); await pg.waitForTimeout(300); }
          if (st === 'base') { // un dato abierto desde el bloque y una hoja abierta desde una pantalla de grupo (se ve qué queda detrás)
            await pg.click('#view .reac-dato[data-k="pay"]'); await pg.waitForTimeout(700); await pg.screenshot({ path: path.join(OUT, 'a-la-vista-dato-dia-de-pago-' + suf), animations: 'disabled' }); await pg.evaluate(() => closeSheet()); await pg.waitForTimeout(350);
            await pg.click('#view .aj-grupo[data-g="app"] .aj-cab'); await pg.waitForTimeout(450); await pg.click('#sheet .reac-pant [data-k="theme"]'); await pg.waitForTimeout(700); await pg.screenshot({ path: path.join(OUT, 'a-la-vista-pantalla-preferencias-tema-' + suf), animations: 'disabled' }); await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(350); } }
        if (pg._err.length) { log.push({ ERROR: v + ' ' + suf + ' ' + pg._err.slice(0, 2).join(' | ') }); pg._err.length = 0; }
      }
      await ctx.close();
    }
    process.stderr.write(`${w}${resp ? ' respaldo' : ''} listo\n`);
  }
  await br.close(); h.cerrar();
  const f = path.join(__dirname, 'datos', 'capturas.json'); let antes = []; try { antes = JSON.parse(fs.readFileSync(f, 'utf8')); } catch (e) {}
  const m = new Map(antes.filter(x => x.f).map(x => [x.f, x])); log.filter(x => x.f).forEach(x => m.set(x.f, x)); fs.writeFileSync(f, JSON.stringify([...m.values()].concat(log.filter(x => x.ERROR)), null, 0));
  console.log('capturas: ' + log.filter(x => x.f).length + ' · errores de consola: ' + log.filter(x => x.ERROR).length); log.filter(x => x.ERROR).slice(0, 5).forEach(x => console.log(x.ERROR.slice(0, 300)));
})();
