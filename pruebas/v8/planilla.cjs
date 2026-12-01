// spec 6v8.111 (K229; Wil 30 nov 21:10:58Z, «Agregar la frase antes de la beta»): en la hoja «Lo que te llega al mes», debajo de
// «Si te pagan por quincena, sumá las dos.», la línea «Si te rebajan un préstamo de la planilla, sumalo aquí y anotalo como deuda.».
// Por los toques: engranaje › fila del salario. Mide: la línea justo después de ing_quin, con su misma letra y color, dentro de la
// pantalla, sin cortar y sin pisar lo de abajo; no está al editar; abrir la hoja no cambia lo guardado. Con la quincena anotada
// («Del 1 al 15», sin ing_quin) sale igual, debajo de las filas (punto 1, Wil 21:37:18Z «Sí, que salga siempre»). En la bienvenida
// sale debajo de ob_h3note y cabe (punto 4, Wil 21:37:06Z «Sí, prenderla en la bienvenida»). 440/320, día y noche, ES y EN.
// En el paso de las horas con «Otro número» (ob_h_note, misma clase) no sale y «Ver mis horas» queda a la vista a 390×844 y 440×956
// (revisión 30 nov 23:24Z); llega por los toques de una persona nueva. Caso 4: recargar en el paso del monto deja la línea una vez
// (Revisión 3, 30 nov 23:55Z).
// Uso, desde pruebas/: CHROME=… NODE_PATH=$(npm root -g) node v8/planilla.cjs   (APP=otra/index.html; FOTOS=carpeta guarda capturas;
// SOLO=horas corre solo el caso 3; SOLO=recargar, solo el 4)
// MUTANTE=1 la capa apagada (window.__v8Planilla = false), MUTANTE=2 la bienvenida apagada (__v8PlanillaBienvenida = false) y
// MUTANTE=3 sin la línea con la quincena anotada (__v8PlanillaSiempre = false): cada una tiene que fallar. Sale con 1 si algo falla.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const BASE = JSON.parse(fs.readFileSync(path.join(__dirname, 'falta204', 'pro.json'), 'utf8'));
const MUT = process.env.MUTANTE || '', FOTOS = process.env.FOTOS || '', KEY = 'homecoming.v7.proto';
const TX = { es: { quin: 'Si te pagan por quincena, sumá las dos.', plan: 'Si te rebajan un préstamo de la planilla, sumalo aquí y anotalo como deuda.', nota: 'Quincena: sumá las dos. Si cambia, poné un mes flojo.' },
             en: { quin: 'If you are paid twice a month, add both.', plan: 'If a loan is taken out of your paycheck, add it here and log it as a debt.', nota: 'Paid twice a month: add both. If it changes, use a slow month.' } };
const t2 = { es: { hnota: 'Un número aproximado sirve. Si trabajás por día, sumá todos tus días: 6 días de 9 horas son 54.', ver: 'Ver mis horas' },
             en: { hnota: 'A rough number works. If you work by the day, add up all your days: 6 days of 9 hours make 54.', ver: 'See my hours' } };
const fallas = []; let casos = 0; const ok = (c, m) => { casos++; if (!c) fallas.push(m); };
async function abrir(br, { W, H, tema, lang, datos }) {
  const ctx = await br.newContext({ viewport: { width: W, height: H || (W === 320 ? 568 : 956) }, colorScheme: tema, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica' });
  // Revisión 3, 1 dic 01:43Z: el contexto nuevo ya empieza con localStorage vacío; los datos se ponen una sola vez después de abrir (abajo),
  // no en un script de inicio, que dependía de una marca en sessionStorage y a veces borraba lo guardado al recargar (caso 4, 1 de 4 corridas).
  await ctx.addInitScript(({ mut }) => {
    if (mut === '1') window.__v8Planilla = false; if (mut === '2') window.__v8PlanillaBienvenida = false; if (mut === '3') window.__v8PlanillaSiempre = false; }, { mut: MUT });
  const pg = await ctx.newPage(); pg._err = []; pg.on('pageerror', e => pg._err.push(String(e).slice(0, 200)));
  pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text().slice(0, 200)); });
  await pg.goto('file://' + APP);
  if (datos) { await pg.evaluate(v => { localStorage.clear(); localStorage.setItem('homecoming.v7.proto', v); }, JSON.stringify(datos)); await pg.reload(); }
  await pg.waitForTimeout(1300); return pg;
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
  const SOLO = process.env.SOLO || '';
  if (!SOLO) for (const W of [440, 320]) for (const tema of ['light', 'dark']) for (const lang of ['es', 'en']) {
    const k = `${W} ${tema} ${lang}`, d = JSON.parse(JSON.stringify(BASE)); d.lang = lang; d.theme = tema;
    d.pro.q.on = false;   // sin «Del 1 al 15»: la hoja tiene ing_quin; el caso con la quincena anotada es el 1 b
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
    const estilo = await pg.evaluate(() => { const q = document.querySelector('#sheet.open .ing-q:not(.ing-plan)'); if (!q) return null; const c = getComputedStyle(q); return ['fontSize', 'fontWeight', 'fontFamily', 'color', 'lineHeight'].map(x => c[x]).join('|'); });
    if (FOTOS) await pg.screenshot({ path: path.join(FOTOS, `hoja-${W}-${tema}-${lang}.png`) });
    if (m) console.log(`${k} hoja: ${m.renglones} renglones`);
    ok(await pg.evaluate(k => localStorage.getItem(k), KEY) === g0, `${k}: abrir la hoja no cambió lo guardado`);
    await pg.locator('#sheet.open [data-action=ing-edit]').click(); await pg.waitForTimeout(700);
    ok(await pg.evaluate(() => document.querySelectorAll('#sheet.open .ing-plan,#sheet.open .ing-q').length) === 0, `${k}: al editar no está (como ing_quin)`);
    await pg.locator('#sheet.open [data-action=ing-back]').click(); await pg.waitForTimeout(700);
    ok(await pg.evaluate(() => document.querySelectorAll('#sheet.open .ing-plan').length) === (MUT === '1' ? 0 : 1), `${k}: al volver de editar está una vez`);
    ok(pg._err.length === 0, `${k}: consola ${pg._err.slice(0, 2).join(' / ')}`);
    await pg.context().close();
    // 1 b. con la quincena anotada (los datos tal cual, S.pro.q.on): ing_quin no sale (control, como hoy) y la línea sí, debajo de las filas
    pg = await abrir(br, { W, tema, lang, datos: Object.assign(JSON.parse(JSON.stringify(BASE)), { lang, theme: tema }) });
    const g1 = await pg.evaluate(k => localStorage.getItem(k), KEY);
    await pg.locator('[data-action="settings"]').filter({ visible: true }).first().click(); await pg.waitForTimeout(900);
    await pg.locator('#view [data-k=sal]').filter({ visible: true }).first().click(); await pg.waitForTimeout(900);
    ok(await pg.evaluate(() => document.querySelectorAll('#sheet.open .ing-q:not(.ing-plan)').length) === 0 && await pg.evaluate(() => !!document.querySelector('#sheet.open #ingRows')),
      `${k}: control, con la quincena anotada la hoja no tiene ing_quin`);
    const q = await medir(pg, '#sheet.open .ing-plan', '#sheet.open #ingRows');
    ok(!!q && q.txt === TX[lang].plan, `${k} con quincena: la línea dice «${q && q.txt}»`);
    ok(!!q && q.antes, `${k} con quincena: va justo debajo de las filas`);
    const estilo2 = await pg.evaluate(() => { const p = document.querySelector('#sheet.open .ing-plan'); if (!p) return null; const c = getComputedStyle(p); return ['fontSize', 'fontWeight', 'fontFamily', 'color', 'lineHeight'].map(x => c[x]).join('|'); });
    ok(!!estilo && estilo2 === estilo, `${k} con quincena: misma letra y color que ing_quin en la otra hoja (${estilo2} / ${estilo})`);
    ok(!!q && q.dentro && !q.corte && !q.pisa, `${k} con quincena: dentro, sin cortar, sin pisar (${JSON.stringify(q)})`);
    ok(await pg.evaluate(() => document.querySelectorAll('#sheet.open .ing-plan').length) === 1, `${k} con quincena: una sola vez`);
    if (q) console.log(`${k} hoja con quincena: ${q.renglones} renglones`);
    if (FOTOS) await pg.screenshot({ path: path.join(FOTOS, `hoja-quincena-${W}-${tema}-${lang}.png`) });
    ok(await pg.evaluate(k => localStorage.getItem(k), KEY) === g1, `${k} con quincena: abrir la hoja no cambió lo guardado`);
    ok(pg._err.length === 0, `${k} con quincena: consola ${pg._err.slice(0, 2).join(' / ')}`);
    await pg.context().close();
    // 2. bienvenida, paso «¿Cuánto te llega al mes?»: sale debajo de ob_h3note y cabe (punto 4)
    {
      pg = await abrir(br, { W, tema, lang });
      await pg.evaluate(({ lang, tema }) => { S.lang = lang; S.theme = tema; onbStep = 4; render(); }, { lang, tema }); await pg.waitForTimeout(900);
      const nota = await pg.evaluate(() => { const n = document.querySelector('#view .onb-note3:not(.onb-plan)'); return n ? n.textContent : null; });
      ok(nota === TX[lang].nota, `${k} bienvenida: control, ob_h3note «${nota}»`);
      const b = await medir(pg, '#view .onb-plan', '#view .onb-note3:not(.onb-plan)');
      {
        ok(!!b && b.txt === TX[lang].plan && b.antes && b.igual, `${k} bienvenida: ${JSON.stringify(b)}`);
        ok(!!b && b.dentro && !b.corte && !b.pisa, `${k} bienvenida: dentro, sin cortar, sin pisar`);
        const tapa = await pg.evaluate(() => { const p = document.querySelector('#view .onb-plan'), bt = document.querySelector('#view .onb [data-action=onb-next]'); if (!p || !bt) return null; const a = p.getBoundingClientRect(), c = bt.getBoundingClientRect(); return { bajo: c.bottom <= innerHeight + 0.5, cruza: a.bottom > c.top + 0.5 }; });
        ok(!!tapa && !tapa.cruza, `${k} bienvenida: no tapa «Siguiente» (${JSON.stringify(tapa)})`);
        if (b) console.log(`${k} bienvenida: ${b.renglones} renglones; «Siguiente» a la vista sin bajar: ${tapa && tapa.bajo}`);
        if (FOTOS) await pg.screenshot({ path: path.join(FOTOS, `bienvenida-${W}-${tema}-${lang}.png`) });
      }
      ok(pg._err.length === 0, `${k} bienvenida: consola ${pg._err.slice(0, 2).join(' / ')}`);
      await pg.context().close();
    }
  }
  // 3. bienvenida, paso de las horas («Paso 4 de 4») con «Otro número»: ahí la nota es ob_h_note, con la misma clase .onb-note3, y la
  // línea NO va (revisión 30 nov 23:24Z: a 390×844 empujaba «Ver mis horas» fuera de la pantalla). Por los toques de una persona nueva:
  // «Empezar», «Saltar» el nombre, deuda, pago, salario y día, «Siguiente» en cada paso, y «Otro número».
  if (!SOLO || SOLO === 'horas') for (const [W, H, tema, lang] of [[390, 844, 'light', 'es'], [390, 844, 'dark', 'en'], [390, 844, 'light', 'en'], [440, 956, 'dark', 'es'], [320, 568, 'light', 'es']]) {
    const k = `${W}×${H} ${tema} ${lang} horas`, pg = await abrir(br, { W, H, tema, lang });
    try {
      const toca = async (a) => { await pg.locator(`#view [data-action="${a}"]`).filter({ visible: true }).first().click(); await pg.waitForTimeout(700); };
      if (lang === 'en') { await pg.locator('#langPill').click(); await pg.waitForTimeout(700); }
      // espera el paso que dejó el toque; si no llega, lo anota con el paso y el texto de la pantalla y sigue (no se cae la prueba entera)
      const paso = async n => { try { await pg.waitForFunction(n => onbStep === n && !!document.querySelector(n >= 2 && n <= 4 ? '#view #onbIn' : '#view .onb'), n, { timeout: 15000 }); return true; }
        catch (e) { const st = await pg.evaluate(() => [typeof onbStep === 'number' ? onbStep : null, ((document.getElementById('view') || {}).innerText || '').slice(0, 120), localStorage.getItem('homecoming.v7.proto.onb')]).catch(() => null); throw new Error(`no llegó al paso ${n}: ${JSON.stringify(st)}`); } };
      await toca('onb-next'); await paso(1); await toca('onb-skip'); await paso(2);
      for (const [m, dia, n] of [['1500000', 0, 3], ['60000', 0, 4], ['450000', '15', 5]]) { await pg.fill('#onbIn', m); if (dia) await pg.selectOption('#onbDay', dia); await toca('onb-next'); await paso(n); }
      const enHoras = await pg.evaluate(() => ({ hrs: !!document.querySelector('#view .onb-hrs'), plan: document.querySelectorAll('#view .onb-plan').length }));
      ok(enHoras.hrs && enHoras.plan === 0, `${k}: control, llegó al paso de las horas sin la línea (${JSON.stringify(enHoras)})`);
      await toca('onb-hw-other');
      const r = await pg.evaluate(() => { const n = document.querySelector('#view .onb-hrs .onb-note3:not(.onb-plan)'), bt = document.querySelector('#view .onb-hrs [data-action=onb-next]'), c = bt && bt.getBoundingClientRect();
        return { nota: n ? n.textContent : null, campo: !!document.querySelector('#view .onb-hrs #onbIn'), plan: document.querySelectorAll('#view .onb-plan').length, ver: bt ? bt.textContent : null, abajo: c ? Math.round(c.bottom) : null, alto: innerHeight }; });
      ok(r.campo && r.nota === t2[lang].hnota && r.ver === t2[lang].ver, `${k}: control, «Otro número» abrió el campo con ob_h_note y «${r.ver}» (${JSON.stringify(r)})`);
      ok(r.plan === 0, `${k}: la línea de planilla no sale en el paso de las horas (${r.plan})`);
      if (H >= 844) ok(r.abajo !== null && r.abajo <= r.alto, `${k}: «${r.ver}» a la vista sin bajar (abajo ${r.abajo}, alto ${r.alto})`);
      if (FOTOS) await pg.screenshot({ path: path.join(FOTOS, `horas-${W}-${tema}-${lang}.png`) });
      ok(pg._err.length === 0, `${k}: consola ${pg._err.slice(0, 2).join(' / ')}`);
    } catch (e) { ok(false, `${k}: ${String(e.message || e).split('\n')[0]}`); }
    await pg.context().close();
  }
  // 4. bienvenida, recargar en el paso del monto (Revisión 3, 30 nov 23:55Z): la línea sigue después de recargar y de escribir el monto.
  // Por los toques de una persona nueva hasta «¿Cuánto te llega al mes?», recargar, escribir.
  if (!SOLO || SOLO === 'recargar') for (const [W, H, tema, lang] of [[390, 844, 'light', 'es'], [390, 844, 'dark', 'en'], [320, 568, 'light', 'es']]) {
    const k = `${W}×${H} ${tema} ${lang} recargar`, pg = await abrir(br, { W, H, tema, lang });
    try {
      const toca = async (a) => { await pg.locator(`#view [data-action="${a}"]`).filter({ visible: true }).first().click(); await pg.waitForTimeout(700); };
      if (lang === 'en') { await pg.locator('#langPill').click(); await pg.waitForTimeout(700); }
      const paso = async n => { try { await pg.waitForFunction(n => onbStep === n && !!document.querySelector(n >= 2 && n <= 4 ? '#view #onbIn' : '#view .onb'), n, { timeout: 15000 }); return true; }
        catch (e) { const st = await pg.evaluate(() => [typeof onbStep === 'number' ? onbStep : null, ((document.getElementById('view') || {}).innerText || '').slice(0, 120), localStorage.getItem('homecoming.v7.proto.onb')]).catch(() => null); throw new Error(`no llegó al paso ${n}: ${JSON.stringify(st)}`); } };
      await toca('onb-next'); await paso(1); await toca('onb-skip'); await paso(2);
      for (const [m, n] of [['1500000', 3], ['60000', 4]]) { await pg.fill('#onbIn', m); await toca('onb-next'); await paso(n); }
      const lee = () => pg.evaluate(() => ({ nota: (document.querySelector('#view .onb-note3:not(.onb-plan)') || {}).textContent || null, plan: [...document.querySelectorAll('#view .onb-plan')].map(p => p.textContent), dia: !!document.querySelector('#view #onbDay') }));
      const a = await lee();
      ok(a.nota === TX[lang].nota && a.dia && a.plan.length === 1 && a.plan[0] === TX[lang].plan, `${k}: control, antes de recargar la línea está una vez (${JSON.stringify(a)})`);
      await pg.reload(); await pg.waitForTimeout(1500); await paso(4);
      const b = await lee();
      ok(b.nota === TX[lang].nota && b.dia, `${k}: control, recargar deja el paso del monto (${JSON.stringify(b)})`);
      ok(b.plan.length === 1 && b.plan[0] === TX[lang].plan, `${k}: después de recargar la línea está una vez (${b.plan.length})`);
      await pg.fill('#onbIn', '450000'); await pg.waitForTimeout(500);
      const c = await lee();
      ok(c.plan.length === 1 && c.plan[0] === TX[lang].plan, `${k}: después de escribir el monto la línea sigue una vez (${c.plan.length})`);
      ok(pg._err.length === 0, `${k}: consola ${pg._err.slice(0, 2).join(' / ')}`);
    } catch (e) { ok(false, `${k}: ${String(e.message || e).split('\n')[0]}`); }
    await pg.context().close();
  }
  await br.close();
  console.log(`${casos - fallas.length} de ${casos} comprobaciones pasan` + (MUT ? ` (MUTANTE=${MUT})` : ''));
  fallas.forEach(f => console.log(' - ' + f)); process.exit(fallas.length ? 1 : 0);  // todas: con 20 no se veía el caso 4 de los mutantes (Revisión 3, K247)
})();
