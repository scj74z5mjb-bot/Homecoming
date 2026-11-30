// spec 6v8.111 (K229; Wil 30 nov 21:10:58Z, «Agregar la frase antes de la beta»): en la hoja «Lo que te llega al mes», debajo de
// «Si te pagan por quincena, sumá las dos.», la línea «Si te rebajan un préstamo de la planilla, sumalo aquí y anotalo como deuda.».
// Por los toques: engranaje › fila del salario. Mide: la línea justo después de ing_quin, con su misma letra y color, dentro de la
// pantalla, sin cortar y sin pisar lo de abajo; no está al editar; abrir la hoja no cambia lo guardado; en la bienvenida no sale (punto 4)
// y con window.__v8PlanillaBienvenida = true sale debajo de ob_h3note y cabe. 440/320, día y noche, ES y EN.
// Uso, desde pruebas/: CHROME=… NODE_PATH=$(npm root -g) node v8/planilla.cjs   (APP=otra/index.html; FOTOS=carpeta guarda capturas)
// MUTANTE=1 la capa apagada (window.__v8Planilla = false): tiene que fallar. Sale con 1 si algo falla.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const BASE = JSON.parse(fs.readFileSync(path.join(__dirname, 'falta204', 'pro.json'), 'utf8'));
const MUT = process.env.MUTANTE || '', FOTOS = process.env.FOTOS || '', KEY = 'homecoming.v7.proto';
const TX = { es: { quin: 'Si te pagan por quincena, sumá las dos.', plan: 'Si te rebajan un préstamo de la planilla, sumalo aquí y anotalo como deuda.', nota: 'Quincena: sumá las dos. Si cambia, poné un mes flojo.' },
             en: { quin: 'If you are paid twice a month, add both.', plan: 'If a loan is taken out of your paycheck, add it here and log it as a debt.', nota: 'Paid twice a month: add both. If it changes, use a slow month.' } };
const fallas = []; let casos = 0; const ok = (c, m) => { casos++; if (!c) fallas.push(m); };
async function abrir(br, { W, tema, lang, datos, bienv }) {
  const ctx = await br.newContext({ viewport: { width: W, height: W === 320 ? 568 : 956 }, colorScheme: tema, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica' });
  await ctx.addInitScript(({ v, mut, bienv }) => { if (!sessionStorage.getItem('f')) { sessionStorage.setItem('f', '1'); localStorage.clear(); if (v) localStorage.setItem('homecoming.v7.proto', v); }
    if (mut === '1') window.__v8Planilla = false; if (bienv) window.__v8PlanillaBienvenida = true; }, { v: datos ? JSON.stringify(datos) : '', mut: MUT, bienv: !!bienv });
  const pg = await ctx.newPage(); pg._err = []; pg.on('pageerror', e => pg._err.push(String(e).slice(0, 200)));
  pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text().slice(0, 200)); });
  await pg.goto('file://' + APP); await pg.waitForTimeout(1300); return pg;
}
// la línea p.sel: texto, letra y color contra la de referencia (ref), dentro de la pantalla, sin cortar y sin pisar lo de abajo
const medir = (pg, sel, ref) => pg.evaluate(({ sel, ref }) => {
  const p = document.querySelector(sel); if (!p) return null; const r = document.querySelector(ref), a = p.getBoundingClientRect(), cs = getComputedStyle(p), cr = r && getComputedStyle(r);
  const n = p.nextElementSibling, nb = n ? n.getBoundingClientRect() : null;
  return { txt: p.textContent, antes: p.previousElementSibling === r, igual: !!cr && ['fontSize', 'fontWeight', 'fontFamily', 'color', 'lineHeight'].every(k => cs[k] === cr[k]),
    dentro: a.left >= 0 && a.right <= innerWidth + 0.5 && a.width > 0, corte: p.scrollWidth > p.clientWidth + 1, pisa: !!nb && nb.height > 0 && a.bottom > nb.top + 0.5, renglones: Math.round(a.height / parseFloat(cs.lineHeight)) };
}, { sel, ref });
(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  for (const W of [440, 320]) for (const tema of ['light', 'dark']) for (const lang of ['es', 'en']) {
    const k = `${W} ${tema} ${lang}`, d = JSON.parse(JSON.stringify(BASE)); d.lang = lang; d.theme = tema;
    d.pro.q.on = false;   // sin «Del 1 al 15»: con la quincena anotada la hoja no tiene ing_quin (proQA), y entonces tampoco esta línea (punto 1)
    // 1. la hoja por los toques
    let pg = await abrir(br, { W, tema, lang, datos: d });
    const g0 = await pg.evaluate(k => localStorage.getItem(k), KEY);
    await pg.locator('[data-action="settings"]').filter({ visible: true }).first().click(); await pg.waitForTimeout(900);
    await pg.locator('#view [data-k=sal]').filter({ visible: true }).first().click(); await pg.waitForTimeout(900);
    const quin = await pg.evaluate(() => { const q = document.querySelector('#sheet.open .ing-q:not(.ing-plan)'); return q ? q.textContent : null; });
    ok(quin === TX[lang].quin, `${k}: la hoja tiene «${quin}» (control: la frase de la quincena)`);
    const m = await medir(pg, '#sheet.open .ing-plan', '#sheet.open .ing-q:not(.ing-plan)');
    ok(!!m && m.txt === TX[lang].plan, `${k}: la línea dice «${m && m.txt}»`);
    ok(!!m && m.antes, `${k}: va justo debajo de la de la quincena`);
    ok(!!m && m.igual, `${k}: misma letra y color que la de la quincena`);
    ok(!!m && m.dentro && !m.corte && !m.pisa, `${k}: dentro, sin cortar, sin pisar (${JSON.stringify(m)})`);
    ok(await pg.evaluate(() => document.querySelectorAll('#sheet.open .ing-plan').length) === (m ? 1 : 0), `${k}: una sola vez`);
    if (FOTOS) await pg.screenshot({ path: path.join(FOTOS, `hoja-${W}-${tema}-${lang}.png`) });
    if (m) console.log(`${k} hoja: ${m.renglones} renglones`);
    ok(await pg.evaluate(k => localStorage.getItem(k), KEY) === g0, `${k}: abrir la hoja no cambió lo guardado`);
    await pg.locator('#sheet.open [data-action=ing-edit]').click(); await pg.waitForTimeout(700);
    ok(await pg.evaluate(() => document.querySelectorAll('#sheet.open .ing-plan,#sheet.open .ing-q').length) === 0, `${k}: al editar no está (como ing_quin)`);
    await pg.locator('#sheet.open [data-action=ing-back]').click(); await pg.waitForTimeout(700);
    ok(await pg.evaluate(() => document.querySelectorAll('#sheet.open .ing-plan').length) === (MUT === '1' ? 0 : 1), `${k}: al volver de editar está una vez`);
    ok(pg._err.length === 0, `${k}: consola ${pg._err.slice(0, 2).join(' / ')}`);
    await pg.context().close();
    // 1 b. control: con la quincena anotada (los datos tal cual, S.pro.q.on) no sale ing_quin ni esta línea
    pg = await abrir(br, { W, tema, lang, datos: Object.assign(JSON.parse(JSON.stringify(BASE)), { lang, theme: tema }) });
    await pg.locator('[data-action="settings"]').filter({ visible: true }).first().click(); await pg.waitForTimeout(900);
    await pg.locator('#view [data-k=sal]').filter({ visible: true }).first().click(); await pg.waitForTimeout(900);
    ok(await pg.evaluate(() => document.querySelectorAll('#sheet.open .ing-q').length) === 0 && await pg.evaluate(() => !!document.querySelector('#sheet.open #ingRows')),
      `${k}: control, con la quincena anotada la hoja no tiene ninguna de las dos`);
    await pg.context().close();
    // 2. bienvenida, paso «¿Cuánto te llega al mes?»: apagada por omisión (punto 4); con el interruptor sale y cabe
    for (const bienv of [false, true]) {
      pg = await abrir(br, { W, tema, lang, bienv });
      await pg.evaluate(({ lang, tema }) => { S.lang = lang; S.theme = tema; onbStep = 4; render(); }, { lang, tema }); await pg.waitForTimeout(900);
      const nota = await pg.evaluate(() => { const n = document.querySelector('#view .onb-note3:not(.onb-plan)'); return n ? n.textContent : null; });
      ok(nota === TX[lang].nota, `${k} bienvenida: control, ob_h3note «${nota}»`);
      const b = await medir(pg, '#view .onb-plan', '#view .onb-note3:not(.onb-plan)');
      if (!bienv) ok(b === null, `${k} bienvenida: sin voto de lugar no sale`);
      else {
        ok(!!b && b.txt === TX[lang].plan && b.antes && b.igual, `${k} bienvenida con el interruptor: ${JSON.stringify(b)}`);
        ok(!!b && b.dentro && !b.corte && !b.pisa, `${k} bienvenida con el interruptor: dentro, sin cortar, sin pisar`);
        const tapa = await pg.evaluate(() => { const p = document.querySelector('#view .onb-plan'), bt = document.querySelector('#view .onb [data-action=onb-next]'); if (!p || !bt) return null; const a = p.getBoundingClientRect(), c = bt.getBoundingClientRect(); return { bajo: c.bottom <= innerHeight + 0.5, cruza: a.bottom > c.top + 0.5 }; });
        ok(!!tapa && !tapa.cruza, `${k} bienvenida con el interruptor: no tapa «Siguiente» (${JSON.stringify(tapa)})`);
        if (b) console.log(`${k} bienvenida: ${b.renglones} renglones; «Siguiente» a la vista sin bajar: ${tapa && tapa.bajo}`);
        if (FOTOS) await pg.screenshot({ path: path.join(FOTOS, `bienvenida-${W}-${tema}-${lang}.png`) });
      }
      ok(pg._err.length === 0, `${k} bienvenida: consola ${pg._err.slice(0, 2).join(' / ')}`);
      await pg.context().close();
    }
  }
  await br.close();
  console.log(`${casos - fallas.length} de ${casos} comprobaciones pasan` + (MUT ? ` (MUTANTE=${MUT})` : ''));
  fallas.slice(0, 20).forEach(f => console.log(' - ' + f)); process.exit(fallas.length ? 1 : 0);
})();
