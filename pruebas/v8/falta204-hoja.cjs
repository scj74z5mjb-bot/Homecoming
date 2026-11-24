// pruebas/v8/falta204-hoja.cjs: copia de la sonda sonda204b.cjs de Revisión (24 nov, /mnt/project-files/revision/2026-11-24-p204/), spec 6v8.68 punto 9.
// Segunda sonda de Revisión (24 nov) para P204: color2 (volver de «Color y emoji» con la frase pegada), hoja (con el teclado, la hoja termina encima y el campo a la vista, como pedía v799/aw-c), cerrar.
// Sonda de Revisión (24 nov) para P204 «Te falta repartir» (494e86fa, spec 6v8.68). Mide lo que falta204.cjs no mide:
//  foco   con la frase pegada y el teclado abierto, ir hacia arriba campo por campo (Mayús+Tab, como las flechas del teclado del iPhone):
//         ¿el campo con el foco queda debajo de la frase? Se mide también con la capa apagada (referencia: debajo de la barra).
//  color  volver de «Color y emoji» con montos escritos y la lista bajada: una frase, la cuenta con lo escrito, pegada = geometría.
//  recarga recargar con la hoja abierta y montos escritos: la frase cuadra con lo que dicen los campos.
//  cent   lo básico con céntimos (₡800,000.50) y en dólares ($1,234.56): qué dice la frase con montos enteros.
//  renglon a 320, con el teclado en «Gustitos», escribir dígito por dígito: renglones de la frase y el campo a la vista.
// Uso: APP=…/index.html SOLO=foco,color,… ANCHOS=440,320 TEMAS=dark node sonda204.cjs   (sale 1 si alguna regla falla)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html'); const T = path.dirname(path.dirname(APP));
const BASE = JSON.parse(fs.readFileSync(path.join(T, 'pruebas', 'v8', 'falta204', 'pro.json'), 'utf8'));
const TECLADO = fs.readFileSync(path.join(T, 'pruebas', 'v8', 'falta204', 'teclado.js'), 'utf8');
const KEY = 'homecoming.v7.proto', RELOJ = '2026-11-11T10:00:00-06:00';
const ALTO = { 440: 956, 390: 844, 320: 568 }, KB = { 440: 378, 390: 336, 320: 260 };
const ANCHOS = (process.env.ANCHOS || '440,320').split(',').map(Number), TEMAS = (process.env.TEMAS || 'dark,light').split(',');
const SOLO = (process.env.SOLO || 'color2,hoja,cerrar').split(',');
let n = 0, mal = 0; const ok = (r, c, m) => { n++; if (!c) mal++; console.log((c ? 'ok  ' : 'MAL ') + r + ' · ' + m); };
const log = (...a) => console.log('    ', ...a);

async function abrir(br, { W, tema, off, datos, lang = 'es' }) {
  const d = JSON.parse(JSON.stringify(BASE)); if (datos) datos(d); d.lang = lang; d.theme = tema;
  const ctx = await br.newContext({ viewport: { width: W, height: ALTO[W] }, deviceScaleFactor: 1, colorScheme: tema, locale: 'es-CR', timezoneId: 'America/Costa_Rica', serviceWorkers: 'block' });
  await ctx.addInitScript(({ key, val, off }) => {
    if (!sessionStorage.getItem('__s204')) { sessionStorage.setItem('__s204', '1'); try { localStorage.clear(); localStorage.setItem(key, val); } catch (e) {} }
    if (off) window.__v8FaltaRepartir = false;
  }, { key: KEY, val: JSON.stringify(d), off: !!off });
  await ctx.addInitScript(TECLADO);
  const pg = await ctx.newPage(); pg._err = [];
  pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text().slice(0, 200)); }); pg.on('pageerror', e => pg._err.push(String(e).slice(0, 200)));
  pg.on('dialog', x => x.dismiss().catch(() => {}));
  await pg.clock.setFixedTime(new Date(RELOJ));
  await pg.goto('file://' + APP); await pg.waitForTimeout(1200);
  await pg.addStyleTag({ content: '#toast{display:none!important}' });
  await pg.evaluate(() => document.fonts.ready);
  await pg.locator('nav [data-action=tab][data-tab=savings]').first().click(); await pg.waitForTimeout(600);
  await pg.locator('#view [data-action="ess"]').filter({ visible: true }).first().click(); await pg.waitForTimeout(800);
  const ed = pg.locator('#sheet button.tp-edit').filter({ visible: true });
  if (await ed.count()) await ed.first().click(); else await pg.locator('#sheet button.door').filter({ visible: true }).first().click();
  await pg.waitForTimeout(900);
  pg._llego = await pg.evaluate(() => document.querySelectorAll('#sheet.open #sheetBody input[id^=bgA_]').length === 5);
  return pg;
}
const FR = () => { const p = document.querySelector('#sheetBody p.bg-now'), bar = document.querySelector('#sheet .full-bar'), sh = document.getElementById('sheet');
  const r = e => e ? e.getBoundingClientRect() : null, pr = r(p), br = r(bar), lh = p ? parseFloat(getComputedStyle(p).lineHeight) : 0;
  const s = [...document.querySelectorAll('#sheetBody input[id^=bgA_]')].reduce((a, i) => a + (Math.round(Number(String(i.value).replace(/,/g, ''))) || 0), 0);
  return { n: document.querySelectorAll('#sheetBody p.bg-now').length, texto: p ? p.textContent : null, pt: pr && pr.top, pb: pr && pr.bottom, ph: pr && pr.height, bb: br && br.bottom,
    pegada: !!p && p.classList.contains('n204-pegada'), st: sh.scrollTop, vh: visualViewport.height, kb: sh.classList.contains('kb'), suma: s, abierta: !!document.querySelector('#sheet.open #sheetBody input[id^=bgA_]'),
    textoAlto: p ? Math.round((pr.height - 22) / (lh || 1)) : 0, M: (() => { try { return bgState().M; } catch (e) { return null; } })(), valores: [...document.querySelectorAll('#sheetBody input[id^=bgA_]')].map(i => i.value) }; };
async function bajar(pg) { const b = await pg.evaluate(() => { const q = document.getElementById('sheet').getBoundingClientRect(); return [q.left + q.width / 2, q.top + q.height / 2]; });
  await pg.mouse.move(b[0], b[1]); for (let i = 0; i < 8; i++) { await pg.mouse.wheel(0, 400); await pg.waitForTimeout(60); } await pg.waitForTimeout(500); }
const fmt = n => '₡' + String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ',');

(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  for (const W of ANCHOS) for (const tema of TEMAS) {
    const k = `${W} ${tema}`;
    if (SOLO.includes('color2') && W === 320) {   // a 440 la lista sin teclado no baja (cabe entera)
      const pg = await abrir(br, { W, tema, datos: d => { delete d.pro.grp; } }); if (!pg._llego) { ok('color2 llega', false, k); await pg.context().close(); }
      else {
        await pg.fill('#bgA_casa', '250000'); await pg.fill('#bgA_comida', '200000'); await pg.waitForTimeout(200);
        await pg.evaluate(() => { const sh = document.getElementById('sheet'); sh.scrollTop = 260; }); await pg.waitForTimeout(500);
        const a = await pg.evaluate(FR);
        await pg.locator('#sheet .bg-cbtn[data-g=familia]').click(); await pg.waitForTimeout(900);
        await pg.locator('#sheet [data-action="bg-c"]').filter({ visible: true }).nth(2).click().catch(() => {}); await pg.waitForTimeout(200);
        await pg.locator('#sheet [data-action="bg-c-ok"]').filter({ visible: true }).first().click(); await pg.waitForTimeout(1200);
        const b = await pg.evaluate(FR); const esp = `Te falta repartir ${fmt(350000)} de ${fmt(800000)}.`;
        log('antes', JSON.stringify(a)); log('después', JSON.stringify(b));
        ok('color2: antes de ir a «Color y emoji» la frase está pegada', a.pegada && Math.abs(a.pt - a.bb) <= 1, `${k}: pegada ${a.pegada}, frase ${a.pt}, barra ${a.bb}, scroll ${a.st}`);
        ok('color2: vuelve con una frase y la cuenta con lo escrito', b.abierta && b.n === 1 && b.texto === esp, `${k}: «${b.texto}»`);
        const geo = b.st > 0 && b.pt <= b.bb + 0.5;
        ok('color2: al volver, «pegada» cuadra con dónde está la frase', b.pegada === geo && (!b.pegada || Math.abs(b.pt - b.bb) <= 1), `${k}: pegada ${b.pegada}, frase ${b.pt && b.pt.toFixed(1)}, barra ${b.bb}, scroll ${b.st} (antes ${a.st})`);
        ok('color2: consola', pg._err.length === 0, `${k}: ${pg._err.slice(0, 2).join(' / ')}`);
        await pg.context().close();
      }
    }
    if (SOLO.includes('hoja')) for (const off of [true, false]) for (const campo of ['casa', 'gustos']) {
      const pg = await abrir(br, { W, tema, off }); if (!pg._llego) { ok('hoja llega', false, k); await pg.context().close(); continue; }
      if (campo === 'gustos') await bajar(pg);
      await pg.locator('#bgA_' + campo).click(); await pg.evaluate(px => window.__teclado(px), KB[W]); await pg.waitForTimeout(900);
      const m = await pg.evaluate(() => { const sh = document.getElementById('sheet').getBoundingClientRect(), a = document.activeElement.getBoundingClientRect(), p = document.querySelector('#sheetBody p.bg-now'), pr = p ? p.getBoundingClientRect() : null, bar = document.querySelector('#sheet .full-bar').getBoundingClientRect();
        return { shb: Math.round(sh.bottom), sht: Math.round(sh.top), vh: Math.round(visualViewport.height), t: Math.round(a.top), b: Math.round(a.bottom), techo: Math.round(window.__v8FaltaRepartir === false || !pr ? bar.bottom : Math.max(bar.bottom, pr.bottom)), id: document.activeElement.id }; });
      ok(`hoja ${off ? 'apagada' : 'prendida'} ${campo}: con el teclado la hoja termina encima del teclado`, Math.abs(m.shb - m.vh) <= 1 && m.sht >= 0, `${k}: hoja ${m.sht}–${m.shb}, visible hasta ${m.vh}`);
      ok(`hoja ${off ? 'apagada' : 'prendida'} ${campo}: el campo con el foco entero, entre el techo y el teclado`, m.id === 'bgA_' + campo && m.t >= m.techo - 14 && m.b <= m.vh, `${k}: campo ${m.t}–${m.b}, techo ${m.techo}, visible hasta ${m.vh}`);
      await pg.evaluate(() => window.__teclado(0)); await pg.waitForTimeout(700);
      const [z, ih] = await pg.evaluate(() => [Math.round(document.getElementById('sheet').getBoundingClientRect().bottom), innerHeight]);
      ok(`hoja ${off ? 'apagada' : 'prendida'} ${campo}: sin teclado la hoja vuelve abajo`, Math.abs(z - ih) <= 1, `${k}: abajo ${z} de ${ih}`);
      ok(`hoja ${off ? 'apagada' : 'prendida'} ${campo}: consola`, pg._err.length === 0, `${k}: ${pg._err.slice(0, 2).join(' / ')}`);
      await pg.context().close();
    }
    if (SOLO.includes('cerrar') && tema === TEMAS[0]) {
      const pg = await abrir(br, { W, tema });
      if (pg._llego) { await bajar(pg);
        await pg.locator('#sheet .full-bar button, #sheet .full-bar [data-action]').filter({ visible: true }).first().click(); await pg.waitForTimeout(900);
        const c = await pg.evaluate(() => ({ abierta: !!document.querySelector('#sheet.open'), queda: !!document.querySelector('#sheetBody p.bg-now.n204'), h3: (document.querySelector('#sheet.open #sheetBody h3') || {}).textContent || null, n204top: document.getElementById('sheet').style.getPropertyValue('--n204-top') }));
        log('cerrar', JSON.stringify(c));
        ok('cerrar: después de «Atrás» la frase no queda en la página escondida', !c.queda || c.abierta, `${k}: ${JSON.stringify(c)}`); }
      await pg.context().close();
    }
  }
  await br.close(); console.log(`\n${n - mal} de ${n} comprobaciones pasan`); process.exit(mal ? 1 : 0);
})().catch(e => { console.log('ERR', String(e && e.stack || e).slice(0, 800)); process.exit(1); });
