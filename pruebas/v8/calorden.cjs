// spec 6v8.77 (frases, cuarta tanda de Diseño; Wil 24 nov 19:00:52Z, «Mismas frases, otro orden», decisión cmsg_0133ZathTTJuAGqCPyYETvPGTbV9HAVEnNXg2UXiEb9Sz7):
// cal_ask con las mismas cuatro frases y la de los montos al final. Por los toques, en un iPhone simulado (6ab.2: la hoja solo sale en iPhone y con servidor):
// Hoy › «Ver los N pagos del mes» › «Recordármelos en el calendario» › la hoja «Tus pagos en el calendario». Mide: el texto de la hoja letra por letra;
// con la capa apagada (window.__v8CalOrden = false) el de antes; las mismas cuatro frases en los dos (solo cambia el orden); el título y los botones
// iguales; nada sube al servidor por abrir la hoja; nada fuera de la pantalla. Datos: falta204/pro.json. 440/390/320, día y noche, ES y EN.
// Uso, desde pruebas/: CHROME=… NODE_PATH=$(npm root -g) node v8/calorden.cjs   (APP=otra/index.html). MUTANTE=1 la capa apagada: tiene que fallar.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const BASE = JSON.parse(fs.readFileSync(path.join(__dirname, 'falta204', 'pro.json'), 'utf8'));
const MUT = process.env.MUTANTE || '';
const UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1';
const TX = {
  es: { nuevo: 'Para que tu calendario se actualice solo, guardamos en nuestro servidor el nombre de cada deuda y el día que vence. Quien tenga el enlace puede verlos. «Borrar todo» los borra. Los montos no salen de tu teléfono.',
    antes: 'Para que tu calendario se actualice solo, guardamos en nuestro servidor el nombre de cada deuda y el día que vence. Los montos no salen de tu teléfono. Quien tenga el enlace puede verlos. «Borrar todo» los borra.' },
  en: { nuevo: 'So your calendar updates by itself, we keep the name of each debt and its due day on our server. Anyone with the link can see them. “Erase everything” removes them. Amounts never leave your phone.',
    antes: 'So your calendar updates by itself, we keep the name of each debt and its due day on our server. Amounts never leave your phone. Anyone with the link can see them. “Erase everything” removes them.' } };
const frases = s => s.split(/(?<=\.)\s+/).sort();   // solo en Node, no en la app (regla 5)
const fallas = []; let casos = 0; const ok = (c, m) => { casos++; if (!c) fallas.push(m); };

async function abrir(br, { W, tema, lang, off }) {
  const d = JSON.parse(JSON.stringify(BASE)); d.lang = lang; d.theme = tema;
  const ctx = await br.newContext({ viewport: { width: W, height: W === 320 ? 568 : W === 390 ? 844 : 956 }, colorScheme: tema, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica', userAgent: UA, hasTouch: true, isMobile: true });
  await ctx.addInitScript(({ v, off }) => { if (!sessionStorage.getItem('f')) { sessionStorage.setItem('f', '1'); localStorage.clear(); localStorage.setItem('homecoming.v7.proto', v); } window.HC_API = 'http://127.0.0.1:9'; if (off) window.__v8CalOrden = false; },
    { v: JSON.stringify(d), off });
  const pg = await ctx.newPage(); pg._err = []; pg._red = [];
  pg.on('pageerror', e => pg._err.push(String(e).slice(0, 200))); pg.on('console', m => { if (m.type() === 'error' && !/Failed to load resource/.test(m.text())) pg._err.push(m.text().slice(0, 200)); });
  await ctx.route(/127\.0\.0\.1:9/, r => { pg._red.push(r.request().method() + ' ' + r.request().url()); r.abort(); });
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
  await pg.goto('file://' + APP); await pg.waitForTimeout(1200); await pg.addStyleTag({ content: '#toast{display:none!important}' });
  for (let i = 0; i < 4; i++) { const sk = pg.locator('[data-action="tour-skip"]').filter({ visible: true }); if (!(await sk.count())) break; await sk.first().click(); await pg.waitForTimeout(700); }
  const m = pg.locator('#view [data-action=month]').filter({ visible: true }); pg._llego = false;
  if (await m.count()) { await m.first().scrollIntoViewIfNeeded(); await m.first().tap(); await pg.waitForTimeout(900);
    const r = pg.locator('#sheet [data-action=reminders]').filter({ visible: true });
    if (await r.count()) { await r.first().scrollIntoViewIfNeeded(); await r.first().tap(); await pg.waitForTimeout(900); pg._llego = true; } }
  return pg;
}
const LEER = () => { const sh = document.getElementById('sheet'), p = sh && sh.querySelector('p.hint'), h = sh && sh.querySelector('h3'), r = p && p.getBoundingClientRect();
  return { txt: p ? p.textContent : null, h: h ? h.textContent : null, bot: sh ? [...sh.querySelectorAll('button')].filter(b => b.checkVisibility()).map(b => b.textContent.trim()) : [],
    dentro: !!r && r.left >= -0.5 && r.right <= innerWidth + 0.5, sw: document.documentElement.scrollWidth, vw: innerWidth }; };

(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  for (const W of [440, 390, 320]) for (const tema of ['light', 'dark']) for (const lang of ['es', 'en']) {
    const k = `${W} ${tema} ${lang}`, T = TX[lang];
    const ref = await abrir(br, { W, tema, lang, off: true }), pg = await abrir(br, { W, tema, lang, off: MUT === '1' });
    ok(ref._llego && pg._llego, `${k}: no se llegó a la hoja por los toques (${ref._llego}/${pg._llego})`);
    const a = await ref.evaluate(LEER), b = await pg.evaluate(LEER);
    ok(b.txt === T.nuevo, `${k}: la hoja dice «${b.txt}»`);
    ok(a.txt === T.antes, `${k}: control, con la capa apagada dice «${a.txt}»`);
    ok(!!a.txt && !!b.txt && JSON.stringify(frases(a.txt)) === JSON.stringify(frases(b.txt)), `${k}: no son las mismas cuatro frases`);
    ok(!!b.h && b.h === a.h && JSON.stringify(b.bot) === JSON.stringify(a.bot) && b.bot.length >= 2, `${k}: el título o los botones cambiaron ${JSON.stringify([b.h, b.bot])}`);
    ok(b.dentro && b.sw <= b.vw, `${k}: la hoja se sale de la pantalla`);
    ok(pg._red.length === 0 && ref._red.length === 0, `${k}: abrir la hoja llamó al servidor ${pg._red.concat(ref._red).slice(0, 2).join(' / ')}`);
    ok(pg._err.length === 0 && ref._err.length === 0, `${k}: consola ${pg._err.concat(ref._err).slice(0, 2).join(' / ')}`);
    await ref.context().close(); await pg.context().close();
  }
  await br.close();
  console.log(`${casos - fallas.length} de ${casos} comprobaciones pasan` + (MUT ? ` (MUTANTE=${MUT})` : ''));
  fallas.slice(0, 25).forEach(f => console.log(' - ' + f)); process.exit(fallas.length ? 1 : 0);
})().catch(e => { console.log('ERR', String(e && e.stack || e).slice(0, 700)); process.exit(1); });
