// spec 6v8.73 (frases, tanda 2 de Diseño; Wil 24 nov 17:12:30Z, «Cambiar cuatro»): cuatro consejos de los recorridos cambian, letra por letra:
// Hoy paso 3 (ct_today3_b) y paso 5 (ct_today4_b); Tu plata paso 1 sin lo que te llega (ct_mn1_b, salario 0) y sin lo básico (ct_mn1n_b).
// Controles: con la capa 97 apagada (window.__v8Frases2 = false) salen los textos de antes; los demás pasos de los dos recorridos, letra por
// letra iguales; con salario y lo básico, Tu plata paso 1 sigue con pp_ct_mn1_b (6v8.69); ct_prog1_b, ct_debts1_b y ct_today2_b no cambian.
// Por los toques: la pestaña › «?» de la barra de arriba › «Siguiente». Datos: falta204/pro.json. 440/390/320, día y noche, ES y EN.
// Uso, desde pruebas/: CHROME=… NODE_PATH=$(npm root -g) node v8/frases2.cjs   (APP=otra/index.html). MUTANTE=1 la capa apagada: tiene que fallar.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const BASE = JSON.parse(fs.readFileSync(path.join(__dirname, 'falta204', 'pro.json'), 'utf8'));
const MUT = process.env.MUTANTE || '';
const NUEVO = {
  es: { ct_today3_b: 'Es un cálculo: lo que te llega, menos lo que sale.', ct_today4_b: 'En «Deudas» ves a cuál le toca primero y cuándo terminás.',
    ct_mn1_b: 'Es lo que te llega, menos lo que sale. Tu ahorro de emergencia está en Progreso.', ct_mn1n_b: 'Anotá lo básico y te decimos cuánto te queda. Tu ahorro de emergencia está en Progreso.' },
  en: { ct_today3_b: 'It is an estimate: what comes in, minus what goes out.', ct_today4_b: 'In “Debts” you see which debt goes first and when you finish.',
    ct_mn1_b: 'It is what comes in, minus what goes out. Your emergency savings are in Progress.', ct_mn1n_b: 'Add your essentials and we will tell you what is left. Your emergency savings are in Progress.' } };
const QUIETAS = ['ct_prog1_b', 'ct_debts1_b', 'ct_today2_b', 'pp_ct_mn1_b', 'ct_today3n_b'];
const fallas = []; let casos = 0; const ok = (c, m) => { casos++; if (!c) fallas.push(m); };

async function recorrido(br, { W, tema, lang, off, tab, datos, t4off }) {
  const d = JSON.parse(JSON.stringify(BASE)); d.lang = lang; d.theme = tema; Object.assign(d, datos || {}); if (datos && datos.essentials === 0 && d.pro) delete d.pro.grp;
  const ctx = await br.newContext({ viewport: { width: W, height: W === 320 ? 568 : 956 }, colorScheme: tema, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica' });
  await ctx.addInitScript(({ v, off, t4off }) => { if (!sessionStorage.getItem('f')) { sessionStorage.setItem('f', '1'); localStorage.clear(); localStorage.setItem('homecoming.v7.proto', v); } if (off) window.__v8Frases2 = false; if (t4off) window.__v8T4Falta = false; },
    { v: JSON.stringify(d), off, t4off: !!t4off });
  const pg = await ctx.newPage(); const err = []; pg.on('pageerror', e => err.push(String(e).slice(0, 200))); pg.on('console', m => { if (m.type() === 'error') err.push(m.text().slice(0, 200)); });
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
  await pg.goto('file://' + APP); await pg.waitForTimeout(1200); await pg.addStyleTag({ content: '#toast{display:none!important}' });
  await pg.locator(`nav [data-action=tab][data-tab=${tab}]`).first().click(); await pg.waitForTimeout(700);
  await pg.locator(`[data-action="tour"][data-tt="${tab}"]`).filter({ visible: true }).first().click(); await pg.waitForTimeout(1200);
  const pasos = [];
  for (let i = 0; i < 8; i++) {
    const r = await pg.evaluate(() => { const b = document.getElementById('tourB'), q = b && b.getBoundingClientRect(); if (!b || !q.width) return null;
      return { b: b.textContent.trim(), dentro: q.left >= 0 && q.right <= innerWidth && q.bottom <= innerHeight + 0.5, sw: document.documentElement.scrollWidth, vw: innerWidth }; });
    if (!r) break; pasos.push(r);
    const sig = pg.locator('[data-action="tour-next"]').filter({ visible: true }); if (!(await sig.count())) break;
    const antes = r.b; await sig.first().click(); await pg.waitForTimeout(900);
    const ahora = await pg.evaluate(() => { const b = document.getElementById('tourB'); return b && b.getBoundingClientRect().width ? b.textContent.trim() : null; });
    if (ahora === antes) break;
  }
  const dic = await pg.evaluate(k => Object.fromEntries(k.map(x => [x, [I18N.es[x], I18N.en[x]]])), QUIETAS.concat(Object.keys(NUEVO.es)));
  await ctx.close(); return { pasos, dic, err };
}

(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  const CASOS = [
    { n: 'Hoy', tab: 'today', datos: null, claves: ['ct_today3_b', 'ct_today4_b'] },
    // con salario 0 no alcanza, y desde 6v8.89 (Wil 25 nov «Texto propio»; inglés 29 nov 03:08:43Z «Más llano») el paso 1 es ct_mn1f_*, que mide v8/t4falta.cjs;
    // aquí se mide ct_mn1_b de 6v8.73 con esa capa apagada en las dos páginas (window.__v8T4Falta = false; Revisión 2, 29 nov, 2.6)
    { n: 'Tu plata sin lo que te llega', tab: 'savings', datos: { salary: 0 }, t4off: 1, claves: ['ct_mn1_b'] },
    { n: 'Tu plata sin lo básico', tab: 'savings', datos: { essentials: 0 }, claves: ['ct_mn1n_b'] },
    { n: 'Tu plata con todo (control)', tab: 'savings', datos: null, claves: [] } ];
  for (const W of [440, 390, 320]) for (const tema of ['light', 'dark']) for (const lang of ['es', 'en']) for (const c of CASOS) {
    const k = `${W} ${tema} ${lang} ${c.n}`;
    const a = await recorrido(br, { W, tema, lang, off: true, tab: c.tab, datos: c.datos, t4off: c.t4off }), b = await recorrido(br, { W, tema, lang, off: MUT === '1', tab: c.tab, datos: c.datos, t4off: c.t4off });
    ok(b.pasos.length >= 2 && b.pasos.length === a.pasos.length, `${k}: ${b.pasos.length} pasos contra ${a.pasos.length}`);
    const nuevos = c.claves.map(x => NUEVO[lang][x]), viejos = c.claves.map(x => a.dic[x][lang === 'es' ? 0 : 1]);
    for (let j = 0; j < c.claves.length; j++) {
      ok(b.pasos.some(p => p.b === nuevos[j]), `${k}: no sale «${nuevos[j]}» (${c.claves[j]})`);
      ok(viejos[j] !== nuevos[j] && a.pasos.some(p => p.b === viejos[j]), `${k}: control, con la capa apagada no sale el texto de antes de ${c.claves[j]} («${viejos[j]}»)`);
    }
    // los demás pasos, iguales; y los cambiados, en el mismo lugar
    for (let i = 0; i < Math.min(a.pasos.length, b.pasos.length); i++) {
      const vi = viejos.indexOf(a.pasos[i].b);
      if (vi >= 0) ok(b.pasos[i].b === nuevos[vi], `${k}: paso ${i + 1} dice «${b.pasos[i].b}»`);
      else ok(b.pasos[i].b === a.pasos[i].b, `${k}: paso ${i + 1} cambió: «${b.pasos[i].b}» contra «${a.pasos[i].b}»`);
      ok(b.pasos[i].dentro && b.pasos[i].sw <= b.pasos[i].vw, `${k}: paso ${i + 1} no cabe en la pantalla`);
    }
    for (const q of QUIETAS) ok(JSON.stringify(a.dic[q]) === JSON.stringify(b.dic[q]), `${k}: ${q} cambió`);
    ok(a.err.length === 0 && b.err.length === 0, `${k}: consola ${a.err.concat(b.err).slice(0, 2).join(' / ')}`);
  }
  await br.close();
  console.log(`${casos - fallas.length} de ${casos} comprobaciones pasan` + (MUT ? ` (MUTANTE=${MUT})` : ''));
  fallas.slice(0, 20).forEach(f => console.log(' - ' + f)); process.exit(fallas.length ? 1 : 0);
})().catch(e => { console.log('ERR', String(e && e.stack || e).slice(0, 600)); process.exit(1); });
