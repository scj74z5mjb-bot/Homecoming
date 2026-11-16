// Fotos para las tarjetas de decisión del inglés de la v8. Cada caso: estado, idioma, cambios, cómo llegar, texto a encuadrar.
const { chromium } = require('playwright'); const fs = require('fs');
const OUT = process.argv[2]; fs.mkdirSync(OUT, { recursive: true });
const EN_X = { 'Tarjeta': 'Card', 'Tarjeta principal': 'Main card', 'Tarjeta 1': 'Card 1', 'Tarjeta 2': 'Card 2', 'Tarjeta de la tienda': 'Store card', 'Préstamo personal': 'Personal loan', 'Préstamo del celular': 'Phone loan', 'Carro': 'Car', 'Zapatos': 'Shoes', 'Seguro de la casa': 'Home insurance', 'Refri': 'Fridge', 'Préstamo familiar': 'Family loan', 'Préstamo de mi hermana': 'Loan from my sister', 'Préstamo de la cooperativa': 'Co-op loan', 'Préstamo con póliza': 'Loan with insurance', 'Préstamo del banco': 'Bank loan', 'Mueblería': 'Furniture store', 'Microcrédito': 'Microloan', 'Lentes': 'Glasses', 'Hipoteca': 'Mortgage', 'Crédito en la tienda': 'Store credit', 'Celular': 'Phone', 'Útiles escolares': 'School supplies', 'Regalos de diciembre': 'December gifts' };
const MARCAS_U = { 'Préstamo Popular': 'Préstamo del banco', 'Tarjeta Credix': 'Tarjeta de la tienda', 'Celular en Gollo': 'Celular' };
const MARCAS_V = { 'Préstamo Popular': 'Préstamo personal', 'Tarjeta Credix': 'Tarjeta 2', 'Celular en Gollo': 'Celular nuevo' };
const CASOS = [
  // tarjeta 1: textos más cortos (EN)
  ['t1-camino', 'base', 'en', { due_on: 'due the {day}', due_day: 'due the {day}' }, null, "tab='debts';render()", '.rc-ruta'],
  ['t1-focus', 'cards', 'en', { focus_list: 'This month’s {n} payments' }, null, "tab='today';render()", 'txt:payments'],
  ['t1-salary', 'base', 'en', { f_salary: 'Money in each month' }, null, "tab='savings';render();document.querySelector('#view [data-action=settings]').click()", 'txt:each month|Money in'],
  ['t1-min', 'base', 'en', { f_min_card: 'Monthly minimum' }, null, "tab='debts';render();document.querySelector('#view [data-action=dhist][data-id=d1]').click();setTimeout(()=>document.querySelector('#sheet.open [data-action=edit]').click(),300)", 'txt:Minimum payment a month|Monthly minimum'],
  ['t1-wz3', 'cards', 'en', { wz3_h: 'How much do you set aside monthly for emergencies?' }, null, "wizOpen()", 'wz3'],
  ['t1-paq', 'pro', 'en', { pa_q: 'Is that all for {name} this month?' }, null, "shPayAll(S.debts[0], { plan: S.debts[0].min, paid: 0 })", 'txt:this month?'],
  ['t1-yv', 'base', 'en', { yv_which_prev: 'The last one' }, null, "shYearlyWhich(S.yearly[0].id)", 'txt:The next one'],
  // tarjeta 2: nombres sin marca (ES)
  ['t2-base', 'base', 'es', {}, 'MARCAS', "tab='debts';render()", '.rc-ruta'],
  ['t2-cuotas', 'cuotas', 'es', {}, 'MARCAS', "tab='debts';render()", 'txt:Tus cuotas'],
  ['t2-hoja', 'cuotas', 'es', {}, 'MARCAS', "tab='debts';render();document.querySelector('#view [data-action=cuotas]').click()", 'txt:Celular'],
  // tarjeta 3: nombres de los ejemplos en inglés
  ['t3-deudas', 'cards', 'en', {}, 'EN_X', "tab='debts';render()", '.rc-ruta'],
  ['t3-anuales', 'base', 'en', {}, 'EN_X', "tab='savings';render();document.querySelector('#view [data-action=yr-list]').click()", 'sheet'],
  // tarjeta 4: aguinaldo
  ['t4-agui', 'base', 'en', { st_agui_t: 'Your aguinaldo (year-end bonus)' }, null, "tab='today';render()", 'txt:aguinaldo|year-end'],
];
async function foto(br, [id, est, lang, over, nombres, prep, sel], variante, mapa, fijo) {
  const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, deviceScaleFactor: 2, serviceWorkers: 'block', reducedMotion: 'reduce', timezoneId: 'America/Costa_Rica' });
  const pg = await ctx.newPage(); await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
  await pg.goto('file:///home/user/Homecoming/app/index.html'); await pg.waitForTimeout(1500);
  await pg.addStyleTag({ content: '#toast{display:none!important}' });
  await pg.evaluate(e => { loadDemo(e === 'pro' ? 'base' : e); if (e === 'pro') S.pro = { on: true, g: [], q: { on: false, a: 0 } }; }, est); await pg.waitForTimeout(300);
  await pg.evaluate(() => { const y = document.querySelector('#confirm.open [data-action=confirm-yes]'); if (y) y.click(); });
  await pg.evaluate(([lang, over, mapa]) => {
    S.toured = true; S.lang = lang;
    if (over) Object.assign(I18N[lang], over);
    if (mapa) { const f = o => { if (o && typeof o.name === 'string' && mapa[o.name]) o.name = mapa[o.name]; }; (S.debts || []).forEach(f); (S.yearly || []).forEach(f); }
    save(true); render();
  }, [lang, variante ? over : null, mapa]); await pg.waitForTimeout(400);
  await pg.evaluate(prep); await pg.waitForTimeout(900);
  if (sel === 'wz3') { for (let i = 0; i < 5; i++) { const h = await pg.evaluate(() => [...document.querySelectorAll('h1,h2,h3')].some(e => e.checkVisibility() && /emergenc/i.test(e.innerText))); if (h) break; await pg.evaluate(() => { const b = [...document.querySelectorAll('#view [data-action=wiz-pre],#view [data-action=wiz-next]')].find(e => e.checkVisibility() && !e.disabled); b && b.click(); }); await pg.waitForTimeout(900); } }
  let clip = await pg.evaluate(([sel, fijo]) => {
    let el;
    if (sel === 'sheet') el = document.querySelector('#sheet.open .sheet, #sheet.open > *') || document.querySelector('#sheet.open');
    else if (sel === 'wz3') el = [...document.querySelectorAll('h1,h2,h3')].find(e => e.checkVisibility() && /emergenc/i.test(e.innerText));
    else if (sel.startsWith('txt:')) { const ns = sel.slice(4).split('|'); const c = [...document.querySelectorAll('body *')].filter(e => e.checkVisibility() && e.children.length < 4 && ns.some(n => (e.innerText || '').includes(n)) && e.innerText.length < 200); el = c.sort((a, b) => a.innerText.length - b.innerText.length)[0]; }
    else el = document.querySelector('#view ' + sel);
    if (!el) return null;
    el.scrollIntoView({ block: 'center' });
    const t0 = el.getBoundingClientRect().top;
    if (fijo) { const y = Math.max(0, t0 - fijo.pre); return { x: 0, y, width: 440, height: Math.min(fijo.height, innerHeight - y) }; }
    let a = el; while (a.parentElement && a.getBoundingClientRect().height < 110 && a.parentElement !== document.body) a = a.parentElement;
    const r = a.getBoundingClientRect(); const top = Math.max(0, r.top - 12), h = Math.min(innerHeight - top, r.height + 24, 460);
    return { x: 0, y: top, width: 440, height: Math.max(60, h), pre: t0 - top };
  }, [sel, fijo]);
  await pg.waitForTimeout(400);
  const f = OUT + '/' + id + '-' + (variante || 'hoy') + '.png';
  if (clip) await pg.screenshot({ path: f, clip: { x: clip.x, y: clip.y, width: clip.width, height: clip.height } }); else console.log('SIN ENCUADRE', id, variante);
  await ctx.close(); return clip;
}
(async () => {
  const br = await chromium.launch();
  for (const c of CASOS.filter(c => !process.env.SOLO || c[0] === process.env.SOLO)) {
    const n = c[4];
    if (n === 'MARCAS') { const k = await foto(br, c, null, null); await foto(br, c, 'u', MARCAS_U, k); await foto(br, c, 'v', MARCAS_V, k); }
    else if (n === 'EN_X') { const k = await foto(br, c, null, MARCAS_U); await foto(br, c, 'x', Object.fromEntries(Object.entries(MARCAS_U).map(([k, v]) => [k, EN_X[v] || v]).concat(Object.entries(EN_X))), k); }
    else { const k = await foto(br, c, null, null); await foto(br, c, 'nuevo', null, k); }
    console.log('ok', c[0]);
  }
  await br.close();
})();
