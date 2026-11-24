// spec 6v8.69 (frases, tanda 1 de Diseño; Wil 24 nov 07:55:34Z, «Lo que te llega, menos lo que sale»): el primer paso del recorrido de Tu plata,
// con salario y lo básico (pp_ct_mn1_b), dice «Es lo que te llega, menos lo que sale. Tu ahorro de emergencia está en Progreso.» y en inglés
// «It is what comes in, minus what goes out. Your emergency savings are in Progress.». Las claves no votadas (ct_mn1_b, ct_mn1n_b) y sh_extra_sub
// («Como está», 07:55:45Z) quedan letra por letra como con la capa 95 apagada (window.__v8FraseMn1 = false).
// Por los toques: Tu plata › «¿Cómo funciona esta pantalla?»; sin lo básico (Ajustes con 0) sale ct_mn1n_b, igual que con la capa apagada.
// Datos: falta204/pro.json. Uso, desde pruebas/: CHROME=… NODE_PATH=$(npm root -g) node v8/frasemn1.cjs   (APP=otra/index.html)
// MUTANTE=1 la capa apagada (tiene que fallar). Sale con 1 si algo falla.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const BASE = JSON.parse(fs.readFileSync(path.join(__dirname, 'falta204', 'pro.json'), 'utf8'));
const MUT = process.env.MUTANTE || '';
const ESP = { es: 'Es lo que te llega, menos lo que sale. Tu ahorro de emergencia está en Progreso.', en: 'It is what comes in, minus what goes out. Your emergency savings are in Progress.' };
const QUIETAS = ['ct_mn1_b', 'ct_mn1n_b', 'sh_extra_sub', 'ct_mn1_t', 'ct_mn2_b', 'ct_mn2p_b'];
const fallas = []; let casos = 0;
const ok = (c, m) => { casos++; if (!c) fallas.push(m); };

async function abrir(br, { W, tema, lang, off, sinBasico }) {
  const d = JSON.parse(JSON.stringify(BASE)); d.lang = lang; d.theme = tema; if (sinBasico) { d.essentials = 0; delete d.pro.grp; }
  const ctx = await br.newContext({ viewport: { width: W, height: W === 320 ? 568 : 956 }, colorScheme: tema, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica' });
  await ctx.addInitScript(({ v, off }) => { if (!sessionStorage.getItem('f')) { sessionStorage.setItem('f', '1'); localStorage.clear(); localStorage.setItem('homecoming.v7.proto', v); } if (off) window.__v8FraseMn1 = false; },
    { v: JSON.stringify(d), off: off || MUT === '1' });
  const pg = await ctx.newPage(); pg._err = []; pg.on('pageerror', e => pg._err.push(String(e).slice(0, 200))); pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text().slice(0, 200)); });
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
  await pg.goto('file://' + APP); await pg.waitForTimeout(1200); await pg.addStyleTag({ content: '#toast{display:none!important}' });
  await pg.locator('nav [data-action=tab][data-tab=savings]').first().click(); await pg.waitForTimeout(600);
  await pg.locator('[data-action="tour"][data-tt="savings"]').filter({ visible: true }).first().click(); await pg.waitForTimeout(1200);
  return pg;
}
const LEER = keys => { const b = document.getElementById('tourB'), q = b && b.getBoundingClientRect();
  return { b: b ? b.textContent.trim() : null, dentro: !!q && q.width > 0 && q.left >= 0 && q.right <= innerWidth && q.bottom <= innerHeight, sw: document.documentElement.scrollWidth, vw: innerWidth,
    dic: Object.fromEntries(keys.map(k => [k, [I18N.es[k], I18N.en[k]]])) }; };

(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  for (const W of [440, 390, 320]) for (const tema of ['light', 'dark']) for (const lang of ['es', 'en']) for (const sinBasico of [false, true]) {
    const k = `${W} ${tema} ${lang}${sinBasico ? ' sin lo básico' : ''}`;
    const ref = await abrir(br, { W, tema, lang, off: true, sinBasico }), pg = await abrir(br, { W, tema, lang, sinBasico });
    const a = await ref.evaluate(LEER, QUIETAS), b = await pg.evaluate(LEER, QUIETAS);
    if (!sinBasico) {
      ok(b.b === ESP[lang], `${k}: el paso 1 dice «${b.b}»`);
      ok(a.b !== ESP[lang] && !!a.b, `${k}: control, con la capa apagada dice «${a.b}»`);
    } else ok(!!a.b && b.b === a.b, `${k}: sin lo básico el paso 1 cambió: «${b.b}» contra «${a.b}»`);
    ok(b.dentro, `${k}: el consejo no cabe en la pantalla`);
    ok(b.sw <= b.vw, `${k}: se sale a lo ancho (${b.sw})`);
    for (const q of QUIETAS) ok(JSON.stringify(a.dic[q]) === JSON.stringify(b.dic[q]), `${k}: ${q} cambió`);
    ok(pg._err.length === 0 && ref._err.length === 0, `${k}: consola ${pg._err.concat(ref._err).slice(0, 2).join(' / ')}`);
    await ref.context().close(); await pg.context().close();
  }
  await br.close();
  console.log(`${casos - fallas.length} de ${casos} comprobaciones pasan` + (MUT ? ` (MUTANTE=${MUT})` : ''));
  fallas.slice(0, 20).forEach(f => console.log(' - ' + f)); process.exit(fallas.length ? 1 : 0);
})().catch(e => { console.log('ERR', String(e && e.stack || e).slice(0, 600)); process.exit(1); });
