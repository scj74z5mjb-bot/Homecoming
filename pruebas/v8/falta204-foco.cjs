// pruebas/v8/falta204-foco.cjs: copia de la sonda sonda204c.cjs de Revisión (24 nov, /mnt/project-files/revision/2026-11-24-p204/), spec 6v8.68 punto 9.
// MUTANTE=1 (window.__v8FaltaFoco = false: el margen de 72 px de la app, sin contar la frase) tiene que fallar a 320.
// Tercera sonda de Revisión (24 nov) para P204 (foco2): con el teclado, subir campo por campo (Mayús+Tab, como las flechas del teclado del iPhone) con la frase de uno y de dos renglones; foto del primer campo tapado.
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
const ANCHOS = (process.env.ANCHOS || '440,390,320').split(',').map(Number), TEMAS = (process.env.TEMAS || 'dark,light').split(',');
const SOLO = (process.env.SOLO || 'foco,color,recarga,cent,renglon').split(',');
let n = 0, mal = 0; const ok = (r, c, m) => { n++; if (!c) mal++; console.log((c ? 'ok  ' : 'MAL ') + r + ' · ' + m); };
const log = (...a) => console.log('    ', ...a);

async function abrir(br, { W, tema, off, datos, lang = 'es' }) {
  const d = JSON.parse(JSON.stringify(BASE)); if (datos) datos(d); d.lang = lang; d.theme = tema;
  const ctx = await br.newContext({ viewport: { width: W, height: ALTO[W] }, deviceScaleFactor: 1, colorScheme: tema, locale: 'es-CR', timezoneId: 'America/Costa_Rica', serviceWorkers: 'block' });
  await ctx.addInitScript(({ key, val, off, mut }) => {
    if (!sessionStorage.getItem('__s204')) { sessionStorage.setItem('__s204', '1'); try { localStorage.clear(); localStorage.setItem(key, val); } catch (e) {} }
    if (off) window.__v8FaltaRepartir = false; if (mut) window.__v8FaltaFoco = false;
  }, { key: KEY, val: JSON.stringify(d), off: !!off, mut: process.env.MUTANTE === '1' });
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
    for (const [nom, datos, montos] of [['dos-renglones', d => { delete d.pro.grp; }, [['casa', 250000], ['comida', 200000], ['pasajes', 50000]]], ['guardado', null, []]]) for (const off of [true, false]) {
      const pg = await abrir(br, { W, tema, off, datos }); if (!pg._llego) { ok('foco2 llega', false, k); await pg.context().close(); continue; }
      for (const [g, v] of montos) await pg.fill('#bgA_' + g, String(v)); await pg.waitForTimeout(200);
      await bajar(pg); await pg.locator('#bgA_gustos').click(); await pg.evaluate(px => window.__teclado(px), KB[W]); await pg.waitForTimeout(900);
      const tap = []; let foto = false, nf = 0;
      for (let i = 0; i < 16; i++) {
        await pg.keyboard.press('Shift+Tab'); await pg.waitForTimeout(400);
        const m = await pg.evaluate(() => { const a = document.activeElement, q = a.getBoundingClientRect(), p = document.querySelector('#sheetBody p.bg-now'), bar = document.querySelector('#sheet .full-bar').getBoundingClientRect();
          const pr = p ? p.getBoundingClientRect() : null, peg = !!p && p.classList.contains('n204-pegada');
          const techo = window.__v8FaltaRepartir === false || !pr || !peg ? bar.bottom : pr.bottom;   // sin pegar la frase es transparente: el techo es la barra
          return { id: a.id || a.className.split(' ')[0], dentro: document.getElementById('sheetBody').contains(a), t: Math.round(q.top), b: Math.round(q.bottom), techo: Math.round(techo), st: Math.round(document.getElementById('sheet').scrollTop), peg, ph: pr ? Math.round(pr.height) : 0, texto: p ? p.textContent : '' }; });
        if (!m.dentro) break; if (!/^bg[AN]_/.test(m.id)) continue; nf++;
        if (m.t < m.techo - 1) { tap.push(`${m.id} campo ${m.t}–${m.b}, techo ${m.techo} (frase de ${m.ph} px), scroll ${m.st}`);
          if (!foto && !off) { foto = true; await pg.screenshot({ path: path.join(process.env.FOTOS || '.', `foco-${nom}-${W}-${tema}-${m.id}.png`), animations: 'disabled' }); } }
      }
      ok(`foco2 ${nom} ${off ? 'capa apagada (referencia)' : 'capa prendida'}: al subir campo por campo con el teclado, ninguno queda debajo de la ${off ? 'barra' : 'frase pegada'}`, tap.length === 0, `${k}: ${nf} campos; tapados ${tap.length}: ${tap.join(' · ')}`);
      ok(`foco2 ${nom} ${off ? 'apagada' : 'prendida'}: consola`, pg._err.length === 0, `${k}: ${pg._err.slice(0, 2).join(' / ')}`);
      await pg.context().close();
    }
  }
  await br.close(); console.log(`\n${n - mal} de ${n} comprobaciones pasan`); process.exit(mal ? 1 : 0);
})().catch(e => { console.log('ERR', String(e && e.stack || e).slice(0, 800)); process.exit(1); });
