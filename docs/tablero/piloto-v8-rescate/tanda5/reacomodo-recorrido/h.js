// Arnés de la maqueta «El recorrido» (tanda 5). Copia de ../reacomodo-tu-plata/h.js con dos puertos propios:
// 8181 = v8 de hoy (wv8/app), 8182 = 7.114 (w114/app). Reloj fijo 2026-11-11T10:00:00-06:00, service workers bloqueados.
const fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const S0 = process.env.HC_SCRATCH || '/tmp/claude-0/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/scratchpad';
const PUERTOS = { v8: 8181, a114: 8182 };
const CARPETA = { v8: S0 + '/wv8/app', a114: S0 + '/w114/app' };
const CAPTURA_CSS = '#toast{display:none!important}';
const AQUI = __dirname, T5 = path.dirname(AQUI);
let srv = [];
async function servir() {
  const http = require('http');
  const vivo = k => new Promise(r => http.get('http://127.0.0.1:' + PUERTOS[k] + '/index.html', s => { s.resume(); r(s.statusCode === 200); }).on('error', () => r(false)));
  for (const k of Object.keys(PUERTOS)) {
    if (await vivo(k)) continue;
    srv.push(spawn('/usr/local/bin/python3', ['-m', 'http.server', String(PUERTOS[k]), '--bind', '127.0.0.1'], { cwd: CARPETA[k], stdio: 'ignore' }));
  }
  for (const k of Object.keys(PUERTOS)) for (let i = 0; i < 60; i++) { if (await vivo(k)) break; await new Promise(r => setTimeout(r, 200)); }
}
function cerrar() { for (const p of srv) try { p.kill(); } catch (e) {} srv = []; }
process.on('exit', cerrar);
// o: { cual:'v8'|'a114', quieto:true (reducir movimiento), dsf }
async function nuevo(br, w, h, o) {
  o = o || {};
  const ctx = await br.newContext({ viewport: { width: w, height: h || 900 }, deviceScaleFactor: o.dsf || 2, locale: 'es-CR', timezoneId: 'America/Costa_Rica', serviceWorkers: 'block', reducedMotion: o.quieto ? 'reduce' : 'no-preference' });
  const pg = await ctx.newPage();
  pg._err = []; pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text()); }); pg.on('pageerror', e => pg._err.push(String(e)));
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
  await pg.goto('http://127.0.0.1:' + PUERTOS[o.cual || 'v8'] + '/index.html'); await pg.waitForTimeout(2200);
  return [ctx, pg];
}
// Casos del encargo. «en», «noche», «320», «quieto» no son estados de datos: van como idioma, tema, ancho y contexto.
//   nueva      datos del ejemplo «base» con el ejemplo apagado (S.demo), sin recorrido visto ni consejos vistos: lo que deja Armá tu plan al terminar
//              (no pasa por las pantallas de Armá tu plan: «no comprobado en» el camino real)
//   base       loadDemo('base')
//   una        una sola deuda (se quitan las demás con debtRemove, el camino real)
//   cero       ₡0 de más: S.budget = mins()
//   sin-deudas todas quitadas con debtRemove
//   cuotas     loadDemo('cuotas')
//   pro        PRO encendido con los 5 grupos de fábrica y lo básico repartido (como ../reacomodo-tu-plata/h.js)
const ESTADOS = ['nueva', 'base', 'una', 'cero', 'sin-deudas', 'cuotas', 'pro'];
// Sin marcas en las capturas: el ejemplo «base» trae «Préstamo Popular»; se renombra a «Préstamo personal» solo en la página de la prueba.
const SIN_MARCA = () => { (S.debts || []).forEach(d => { if (/Popular/i.test(d.name)) d.name = d.name.replace(/Pr[eé]stamo Popular/i, S.lang === 'en' ? 'Personal loan' : 'Préstamo personal'); }); };
async function estado(pg, st, th, lang) {
  await pg.evaluate(cfg => {
    const { st, th, lang } = cfg;
    try { if (typeof tourI === 'number' && tourI >= 0) endTour(false); } catch (e) {}
    try { if (sheetOpen()) closeSheet(true); } catch (e) {}
    setScr = null; wiz = null;
    S.lang = lang || 'es';
    loadDemo(st === 'cuotas' ? 'cuotas' : 'base'); S.theme = th; S.lang = lang || 'es';
    S.toured = true; S.tips = { today: 1, debts: 1, money: 1, savings: 1, progress: 1 }; S.proTour = 2; delete S.tourStep; delete S.proStep;
    if (st !== 'pro') S.pro = { on: false, g: [], q: { on: false, a: 0 } };
    if (st === 'pro') {
      const e = S.essentials, ids = ['casa', 'comida', 'pasajes', 'familia', 'gustos'], par = [0.4, 0.25, 0.15, 0.1, 0.1];
      const a = ids.map((id, i) => Math.round(e * par[i])); a[0] += e - a.reduce((u, x) => u + x, 0);
      S.pro = { on: true, g: [], q: { on: false, a: 0 }, grp: ids.map((id, i) => ({ id, n: '', a: a[i], c: ['dorado', 'verde', 'celeste', 'rosado', 'violeta'][i] })) };
    }
    if (st === 'cero') S.budget = mins();
    if (st === 'nueva') { S.demo = false; delete S.demoSig; S.toured = false; delete S.tips; }
    // sin marcas en las capturas (solo en la página de la prueba; los datos de ejemplo de la app no se cambian)
    const M = S.lang === 'en' ? { 'Préstamo Popular': 'Personal loan', 'Tarjeta Credix': 'Store card', 'Celular en Gollo': 'Phone', 'Riteve': 'Vehicle inspection' } : { 'Préstamo Popular': 'Préstamo personal', 'Tarjeta Credix': 'Tarjeta de la tienda', 'Celular en Gollo': 'Celular', 'Riteve': 'Revisión técnica' };
    (S.debts || []).concat(S.yearly || []).forEach(d => { if (M[d.name]) d.name = M[d.name]; });
    (S.payments || []).forEach(p => { if (p.name && M[p.name]) p.name = M[p.name]; });
    if (typeof tourHold === 'object') Object.keys(tourHold).forEach(k => delete tourHold[k]);
    tourAfter = null;
    save(true); applyTheme(); tab = 'today'; render(); scrollTo(0, 0);
  }, { st, th, lang });
  if (st === 'sin-deudas' || st === 'una') {
    const deja = st === 'una' ? 1 : 0;
    for (let i = 0; i < 8; i++) {
      const id = await pg.evaluate(deja => { const L = S.debts.filter(d => d.balance > 0.005); return L.length > deja ? L[L.length - 1].id : null; }, deja); if (!id) break;
      await pg.evaluate(id => { debtRemove(id); }, id); await pg.waitForTimeout(450);
      await pg.evaluate(() => { const c = document.querySelector('#confirm.open .btn.danger') || [...document.querySelectorAll('#confirm button')].find(x => /^(Quitar|Remove)$/.test(x.innerText.trim())); if (c) c.click(); });
      await pg.waitForTimeout(600);
    }
    await pg.evaluate(() => { if (sheetOpen()) closeSheet(true); if (typeof tourI === 'number' && tourI >= 0) endTour(false); S.toured = true; S.tips = { today: 1, debts: 1, money: 1, savings: 1, progress: 1 }; delete S.tourStep; tourAfter = null; Object.keys(tourHold).forEach(k => delete tourHold[k]); save(true); tab = 'today'; render(); scrollTo(0, 0); });
  }
  await pg.waitForTimeout(400);
}
// Capas: las tres con voto (Deudas «camino», Tu plata «barritas» con porcentaje, «¿Y si…?» «respuesta-arriba») y la mía.
// prop: '' (v8 de hoy, sin capas) · 'capas' (las tres con voto, sin la mía: para ver qué pierde el recorrido de hoy) ·
//       'recorrido-al-dia' · 'recorrido-por-paradas' (las tres con voto + la mía)
const LEE = f => fs.readFileSync(f, 'utf8');
async function capa(pg, prop, extra) {
  await pg.addStyleTag({ content: CAPTURA_CSS });
  if (!prop) return;
  const mia = prop !== 'capas';
  await pg.evaluate(p => document.documentElement.setAttribute('data-reac', p), mia ? prop : 'camino');
  // la mía va PRIMERO: su «run» pone el data-reac de la pestaña antes de que corran las otras capas en el mismo render
  if (mia) { await pg.addStyleTag({ content: LEE(path.join(AQUI, 'reac.css')) }); await pg.addScriptTag({ content: LEE(path.join(AQUI, 'reac.js')) }); }
  else await pg.addScriptTag({ content: LEE(path.join(AQUI, 'capas-solas.js')) });
  for (const c of ['reacomodo-deudas', 'reacomodo-tu-plata', 'reacomodo-y-si']) {
    await pg.addStyleTag({ content: LEE(path.join(T5, c, 'reac.css')) });
    await pg.addScriptTag({ content: LEE(path.join(T5, c, 'reac.js')) });
  }
  if (extra) await pg.addStyleTag({ content: extra });
  await pg.evaluate(() => { render(); });
  await pg.evaluate(() => document.fonts.ready);
  await pg.waitForTimeout(700);
}
module.exports = { ESTADOS, servir, cerrar, nuevo, estado, capa, PUERTOS, CAPTURA_CSS, AQUI, T5, SIN_MARCA };
