// pruebas/v8/falta204-toque.cjs: copia de la sonda204d de Revisión (24 nov, /mnt/project-files/revision/2026-11-24-p204-arreglo/), spec 6v8.68 punto 9.
// Cambios de quien construye: APP por defecto; «sinkb» con la capa prendida ya no solo informa, falla si un campo queda debajo de la frase (N1);
// MUTANTE=1 (window.__v8FaltaFoco = false) tiene que fallar.
// Sonda de Revisión (24 nov) para el arreglo 0eb8a11f de P204 (spec 6v8.68 punto 9, --n204-foco). Mide lo que falta204-foco.cjs no mide:
//  toque   con el teclado, tocar la parte de abajo de un campo que la frase pegada tapa a medias (mouse crudo, sin el scroll de Playwright):
//          ¿el campo queda debajo de la frase y encima del teclado?
//  bajar   con el teclado, bajar campo por campo (Tab): ¿cada campo queda entre la frase y el teclado?
//  escribe con el teclado y el foco en el campo de arriba, escribir dígito por dígito hasta que la frase cambia de renglones: ¿el campo sigue debajo de la frase?
//  sinkb   sin teclado (teclado físico o computadora: la hoja no tiene .kb), subir campo por campo: ¿qué tapa la frase? Referencia: la capa apagada (la barra).
// Uso: APP=…/index.html SOLO=toque,bajar,escribe,sinkb ANCHOS=440,390,320 TEMAS=dark node sonda204d.cjs   (sale 1 si una regla falla; sinkb solo informa)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html'); const T = path.dirname(path.dirname(APP));
const BASE = JSON.parse(fs.readFileSync(path.join(T, 'pruebas', 'v8', 'falta204', 'pro.json'), 'utf8'));
const TECLADO = fs.readFileSync(path.join(T, 'pruebas', 'v8', 'falta204', 'teclado.js'), 'utf8');
const KEY = 'homecoming.v7.proto', RELOJ = '2026-11-11T10:00:00-06:00';
const ALTO = { 440: 956, 390: 844, 320: 568 }, KB = { 440: 378, 390: 336, 320: 260 };
const ANCHOS = (process.env.ANCHOS || '440,390,320').split(',').map(Number), TEMAS = (process.env.TEMAS || 'dark').split(',');
const SOLO = (process.env.SOLO || 'toque,bajar,escribe,sinkb').split(',');
let n = 0, mal = 0; const ok = (r, c, m) => { n++; if (!c) mal++; console.log((c ? 'ok  ' : 'MAL ') + r + ' · ' + m); };
const info = (r, m) => console.log('INFO ' + r + ' · ' + m);
async function abrir(br, { W, tema, off, datos }) {
  const d = JSON.parse(JSON.stringify(BASE)); if (datos) datos(d); d.lang = 'es'; d.theme = tema;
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
// el techo: sin pegar la frase es transparente (68-Q2), así que el techo es la barra; con la capa apagada, la barra
const MIDE = (id) => { const a = id ? document.getElementById(id) : document.activeElement, q = a.getBoundingClientRect(), p = document.querySelector('#sheetBody p.bg-now'),
  bar = document.querySelector('#sheet .full-bar').getBoundingClientRect(), sh = document.getElementById('sheet'), vv = visualViewport;
  const pr = p ? p.getBoundingClientRect() : null, peg = !!p && p.classList.contains('n204-pegada');
  const techo = window.__v8FaltaRepartir === false || !pr || !peg ? bar.bottom : pr.bottom;
  return { id: a.id || a.className.split(' ')[0], dentro: document.getElementById('sheetBody').contains(a), foco: document.activeElement === a, t: Math.round(q.top), b: Math.round(q.bottom), techo: Math.round(techo),
    piso: Math.round(vv.offsetTop + vv.height), st: Math.round(sh.scrollTop), peg, ph: pr ? Math.round(pr.height) : 0, kb: sh.classList.contains('kb'),
    var: getComputedStyle(sh).getPropertyValue('--n204-foco').trim(), sm: Math.round(parseFloat(getComputedStyle(a).scrollMarginTop)) }; };
async function bajarHoja(pg) { const b = await pg.evaluate(() => { const q = document.getElementById('sheet').getBoundingClientRect(); return [q.left + q.width / 2, q.top + q.height / 2]; });
  await pg.mouse.move(b[0], b[1]); for (let i = 0; i < 8; i++) { await pg.mouse.wheel(0, 400); await pg.waitForTimeout(60); } await pg.waitForTimeout(500); }
const DATOS = [['dos-renglones', d => { delete d.pro.grp; }, [['casa', 250000], ['comida', 200000], ['pasajes', 50000]]], ['guardado', null, []]];
const CAMPOS = ['bgA_casa', 'bgA_comida', 'bgA_pasajes', 'bgA_familia', 'bgA_gustos'];

(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  for (const W of ANCHOS) for (const tema of TEMAS) for (const [nom, datos, montos] of DATOS) {
    const k = `${W} ${tema} ${nom}`;
    if (SOLO.includes('toque')) for (const off of [false, true]) {
      const malos = [], vistos = [];
      for (const id of CAMPOS.slice(0, 4)) {
        const pg = await abrir(br, { W, tema, off, datos }); if (!pg._llego) { ok('toque llega', false, k); await pg.context().close(); continue; }
        for (const [g, v] of montos) await pg.fill('#bgA_' + g, String(v)); await pg.waitForTimeout(200);
        await bajarHoja(pg); await pg.locator('#bgA_gustos').click(); await pg.evaluate(px => window.__teclado(px), KB[W]); await pg.waitForTimeout(900);
        // correr la hoja para que el techo tape los 20 px de arriba del campo
        for (let i = 0; i < 3; i++) { const m = await pg.evaluate(MIDE, id); await pg.evaluate(dy => { document.getElementById('sheet').scrollTop += dy; }, m.t - (m.techo - 20)); await pg.waitForTimeout(250); }
        const m0 = await pg.evaluate(MIDE, id);
        if (!(m0.t < m0.techo - 1 && m0.b > m0.techo + 8 && m0.b < m0.piso - 4)) { vistos.push(`${id}: no se pudo dejar a medias (campo ${m0.t}–${m0.b}, techo ${m0.techo}, piso ${m0.piso})`); await pg.context().close(); continue; }
        const x = await pg.evaluate(i => { const q = document.getElementById(i).getBoundingClientRect(); return q.left + Math.min(40, q.width / 2); }, id);
        await pg.mouse.click(x, m0.b - 6); await pg.waitForTimeout(800);
        const m = await pg.evaluate(MIDE, id);
        const bien = m.foco && m.t >= m.techo - 1 && m.b <= m.piso + 1;
        (bien ? vistos : malos).push(`${id}: antes ${m0.t}–${m0.b} techo ${m0.techo}; después ${m.t}–${m.b}, techo ${m.techo}, piso ${m.piso}, foco ${m.foco}, scroll-margin-top ${m.sm}`);
        if (pg._err.length) malos.push(`${id}: consola ${pg._err[0]}`);
        await pg.context().close();
      }
      if (off) info(`toque capa apagada (referencia)`, `${k}: ${malos.length} de ${malos.length + vistos.length} quedan debajo de la barra o del teclado: ${malos.concat(vistos).join(' · ')}`);
      else ok(`toque: con el teclado, tocar un campo tapado a medias por la frase pegada lo deja debajo de la frase y encima del teclado`, malos.length === 0, `${k}: ${malos.length} mal · ${malos.concat(vistos).join(' · ')}`);
    }
    if (SOLO.includes('bajar') || SOLO.includes('escribe')) {
      const pg = await abrir(br, { W, tema, off: false, datos }); if (!pg._llego) { ok('llega', false, k); await pg.context().close(); continue; }
      for (const [g, v] of montos) await pg.fill('#bgA_' + g, String(v)); await pg.waitForTimeout(200);
      if (SOLO.includes('bajar')) {
        await bajarHoja(pg); await pg.locator('#bgA_gustos').click(); await pg.evaluate(px => window.__teclado(px), KB[W]); await pg.waitForTimeout(900);
        for (let i = 0; i < 16; i++) { await pg.keyboard.press('Shift+Tab'); await pg.waitForTimeout(300); const m = await pg.evaluate(MIDE, null); if (!m.dentro) break; if (m.id === 'bgN_casa') break; }
        const tap = []; let nf = 0;
        for (let i = 0; i < 16; i++) {
          await pg.keyboard.press('Tab'); await pg.waitForTimeout(400);
          const m = await pg.evaluate(MIDE, null); if (!m.dentro) break; if (!/^bg[AN]_/.test(m.id)) continue; nf++;
          if (m.t < m.techo - 1 || m.b > m.piso + 1) tap.push(`${m.id} ${m.t}–${m.b} techo ${m.techo} piso ${m.piso}`);
        }
        ok(`bajar: con el teclado, bajar campo por campo deja cada campo entre la frase y el teclado`, tap.length === 0 && nf >= 8, `${k}: ${nf} campos; mal ${tap.length}: ${tap.join(' · ')}`);
      }
      if (SOLO.includes('escribe')) {
        // el campo de arriba con el foco y la frase pegada; escribir hasta pasar de «Te falta…» a «Son … más…» y de vuelta
        await pg.evaluate(px => window.__teclado(0), 0); await pg.locator('#bgA_casa').click(); await pg.evaluate(px => window.__teclado(px), KB[W]); await pg.waitForTimeout(700);
        await pg.evaluate(() => { const s = document.getElementById('sheet'), a = document.getElementById('bgA_casa'), p = document.querySelector('#sheetBody p.bg-now');
          s.scrollTop += a.getBoundingClientRect().top - p.getBoundingClientRect().bottom - 2; }); await pg.waitForTimeout(400);
        await pg.locator('#bgA_casa').press('Control+a');
        const alturas = new Set(), tap = []; let pasos = 0;
        for (const ch of '99999999') { await pg.keyboard.type(ch); await pg.waitForTimeout(250); pasos++;
          const m = await pg.evaluate(MIDE, 'bgA_casa'); alturas.add(m.ph); if (m.peg && (m.t < m.techo - 1 || m.b > m.piso + 1)) tap.push(`«${ch}» paso ${pasos}: campo ${m.t}–${m.b}, techo ${m.techo} (frase ${m.ph} px), --n204-foco ${m.var}`); }
        for (let i = 0; i < 8; i++) { await pg.keyboard.press('Backspace'); await pg.waitForTimeout(250); pasos++;
          const m = await pg.evaluate(MIDE, 'bgA_casa'); alturas.add(m.ph); if (m.peg && (m.t < m.techo - 1 || m.b > m.piso + 1)) tap.push(`borrar paso ${pasos}: campo ${m.t}–${m.b}, techo ${m.techo} (frase ${m.ph} px), --n204-foco ${m.var}`); }
        ok(`escribe: con la frase que cambia de alto al escribir, el campo de arriba sigue debajo de la frase`, tap.length === 0, `${k}: ${pasos} pasos, altos de la frase ${[...alturas].join('/')} px; mal ${tap.length}: ${tap.join(' · ')}`);
      }
      ok(`consola`, pg._err.length === 0, `${k}: ${pg._err.slice(0, 2).join(' / ')}`);
      await pg.context().close();
    }
    if (SOLO.includes('sinkb')) for (const off of [false, true]) {
      const pg = await abrir(br, { W, tema, off, datos }); if (!pg._llego) { await pg.context().close(); continue; }
      for (const [g, v] of montos) await pg.fill('#bgA_' + g, String(v)); await pg.waitForTimeout(200);
      await bajarHoja(pg); await pg.locator('#bgA_gustos').focus(); await pg.waitForTimeout(500);
      const tap = []; let nf = 0, kb = false;
      for (let i = 0; i < 16; i++) { await pg.keyboard.press('Shift+Tab'); await pg.waitForTimeout(350);
        const m = await pg.evaluate(MIDE, null); if (!m.dentro) break; if (!/^bg[AN]_/.test(m.id)) continue; nf++; kb = kb || m.kb;
        if (m.t < m.techo - 1) tap.push(`${m.id} ${m.t}–${m.b} techo ${m.techo}`); }
      if (off) info(`sinkb capa apagada (la barra)`, `${k}: .kb ${kb}; ${nf} campos; tapados ${tap.length}: ${tap.join(' · ')}`);
      else ok(`sinkb capa prendida: sin teclado en pantalla, al subir campo por campo ninguno queda debajo de la frase pegada`, nf > 0 && tap.length === 0, `${k}: .kb ${kb}; ${nf} campos; tapados ${tap.length}: ${tap.join(' · ')}`);
      await pg.context().close();
    }
  }
  await br.close(); console.log(`\n${n - mal} de ${n} comprobaciones pasan`); process.exit(mal ? 1 : 0);
})().catch(e => { console.log('ERR', String(e && e.stack || e).slice(0, 800)); process.exit(1); });
