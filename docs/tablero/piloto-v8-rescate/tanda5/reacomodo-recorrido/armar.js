// Capturas del recorrido, paso por paso (la pantalla del teléfono, no el alto completo: el recorrido es una capa sobre lo que se ve).
// Uso: node armar.js [grupo]   grupos: antes · hoy · al-dia · paradas · todo (por omisión). Nombres: <grupo>-<estado>-<recorrido>-<paso>-<ancho>-<tema>.png
// «Siguiente» es un clic real. El «?» y «Ver el recorrido otra vez» también; el del PRO y el que sale solo se abren como los abre la app (startTour).
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const H = require('./h'), R = require('./rec');
const OUT = path.join(__dirname, 'capturas'); fs.mkdirSync(OUT, { recursive: true });
const ALTO = { 320: 568, 390: 844, 440: 956 };
const G = process.argv[2] || 'todo', lista = [];
const reset = pg => pg.evaluate(() => { try { if (tourI >= 0) endTour(false); } catch (e) {} if (sheetOpen()) closeSheet(true); setScr = null; S.toured = true; S.tips = { today: 1, debts: 1, money: 1, savings: 1, progress: 1 }; S.proTour = 2; delete S.tourStep; delete S.proStep; Object.keys(tourHold).forEach(k => delete tourHold[k]); tourAfter = null; save(true); tab = 'today'; render(); scrollTo(0, 0); });
// cómo se abre cada recorrido
const ABRE = {
  ayuda: tb => async pg => { await pg.click(`#nav [data-action=tab][data-tab=${tb}]`); await pg.waitForTimeout(500); await pg.click('.door.how[data-action=tour][data-tt]'); },
  directo: tb => pg => pg.evaluate(tb => { tab = tb === 'pro' ? 'savings' : tb; render(); startTour(tb, 0); }, tb),       // 7.114 (no hay «?» arriba) y el del PRO
  solo: () => pg => pg.evaluate(() => { S.toured = false; delete S.tips; delete S.tourStep; save(true); startTour(); }), // como al salir de Armá tu plan
  otraVez: () => async pg => { await pg.evaluate(() => { const g = document.querySelector('[data-action=settings]'); g.click(); }); await pg.waitForTimeout(700); await pg.evaluate(() => document.querySelector('[data-action=tour]:not([data-tt])').click()); },
};
// si el navegador se cae a media serie (pasó una vez: «Target page, context or browser has been closed»), la serie se repite con un navegador nuevo, hasta 3 veces
let BR = null;
async function serie(_br, o) {
  for (let i = 0; i < 3; i++) {
    try { if (!BR || !BR.isConnected()) BR = await chromium.launch(); const n0 = lista.length; try { return await serie1(BR, o); } catch (e) { lista.length = n0; throw e; } }
    catch (e) { console.log('SERIE REPETIDA', o.grupo, o.st, o.w, o.th, String(e.message).slice(0, 90)); try { await BR.close(); } catch (e2) {} BR = null; }
  }
  console.log('SERIE PERDIDA', o.grupo, o.st, o.w, o.th);
}
async function serie1(br, { grupo, cual, prop, st, w, th, lang, quieto, recorridos, etiqueta }) {
  const [ctx, pg] = await H.nuevo(br, w, ALTO[w], { cual, quieto });
  await H.estado(pg, st, th, lang); await H.capa(pg, prop);
  for (const [nombre, abre] of recorridos) {
    await reset(pg); await pg.waitForTimeout(250);
    const pasos = await R.correr(pg, abre, async (p, n) => {
      const f = `${grupo}-${etiqueta || st}-${nombre}-${n}-${w}-${th === 'dark' ? 'noche' : 'dia'}.png`;
      await pg.screenshot({ path: path.join(OUT, f) });
      lista.push({ f, grupo, st: etiqueta || st, recorrido: nombre, paso: n, de: p.n, w, tema: th, titulo: p.titulo, texto: p.texto, ilumina: p.sel, tab: p.tab });
    });
    if (!pasos.length) lista.push({ f: null, grupo, st: etiqueta || st, recorrido: nombre, paso: 0, w, tema: th, nota: 'no sale' });
  }
  if (pg._err.length) console.log('ERRORES', grupo, st, w, th, pg._err.slice(0, 3));
  await ctx.close();
}
(async () => {
  await H.servir(); const br = null; const t0 = Date.now();
  const TABS = ['today', 'debts', 'savings', 'progress'];
  const W = [440, 390, 320], TH = ['light', 'dark'];
  if (G === 'todo' || G === 'antes') for (const w of W) for (const th of TH)
    await serie(br, { grupo: 'antes-7114', cual: 'a114', prop: '', st: 'base', w, th, recorridos: TABS.map(tb => [tb, ABRE.directo(tb)]) });
  if (G === 'todo' || G === 'hoy') {
    for (const w of W) for (const th of TH) await serie(br, { grupo: 'v8-hoy', prop: '', st: 'base', w, th, recorridos: TABS.map(tb => [tb, ABRE.ayuda(tb)]) });
    await serie(br, { grupo: 'v8-hoy', prop: '', st: 'pro', w: 440, th: 'light', recorridos: [['pro', ABRE.directo('pro')]] });
    // lo que le pasa al recorrido de hoy con las capas que ya tienen voto, sin la mía (el porqué de esta tanda)
    await serie(br, { grupo: 'v8-hoy-con-capas', prop: 'capas', st: 'base', w: 440, th: 'light', recorridos: [['debts', ABRE.ayuda('debts')], ['savings', ABRE.ayuda('savings')]] });
    await serie(br, { grupo: 'v8-hoy-con-capas', prop: 'capas', st: 'pro', w: 440, th: 'light', recorridos: [['pro', ABRE.directo('pro')]] });
  }
  if (G === 'todo' || G === 'al-dia') {
    const P = 'recorrido-al-dia';
    for (const w of W) for (const th of TH) await serie(br, { grupo: 'al-dia', prop: P, st: 'base', w, th, recorridos: TABS.map(tb => [tb, ABRE.ayuda(tb)]) });
    for (const w of W) await serie(br, { grupo: 'al-dia', prop: P, st: 'pro', w, th: 'light', recorridos: [['pro', ABRE.directo('pro')]] });
    await serie(br, { grupo: 'al-dia', prop: P, st: 'pro', w: 440, th: 'dark', recorridos: [['pro', ABRE.directo('pro')]] });
    await serie(br, { grupo: 'al-dia', prop: P, st: 'nueva', w: 440, th: 'light', recorridos: [['today-sale-solo', ABRE.solo()]] });
    await serie(br, { grupo: 'al-dia', prop: P, st: 'una', w: 440, th: 'light', recorridos: [['debts', ABRE.ayuda('debts')]] });
    await serie(br, { grupo: 'al-dia', prop: P, st: 'cero', w: 440, th: 'light', recorridos: [['debts', ABRE.ayuda('debts')]] });
    await serie(br, { grupo: 'al-dia', prop: P, st: 'sin-deudas', w: 440, th: 'light', recorridos: [['today', ABRE.ayuda('today')], ['debts', ABRE.ayuda('debts')]] });
    await serie(br, { grupo: 'al-dia', prop: P, st: 'cuotas', w: 440, th: 'light', recorridos: [['debts', ABRE.ayuda('debts')]] });
    await serie(br, { grupo: 'al-dia', prop: P, st: 'base', etiqueta: 'ingles', lang: 'en', w: 440, th: 'light', recorridos: TABS.map(tb => [tb, ABRE.ayuda(tb)]) });
    await serie(br, { grupo: 'al-dia', prop: P, st: 'base', etiqueta: 'quieto', quieto: true, w: 440, th: 'light', recorridos: [['debts', ABRE.ayuda('debts')]] });
  }
  if (G === 'todo' || G === 'paradas') {
    const P = 'recorrido-por-paradas';
    for (const w of W) for (const th of TH) await serie(br, { grupo: 'paradas', prop: P, st: 'base', w, th, recorridos: [['viaje', ABRE.otraVez()]] });
    for (const st of ['nueva', 'una', 'cero', 'sin-deudas', 'cuotas', 'pro'])
      await serie(br, { grupo: 'paradas', prop: P, st, w: 440, th: 'light', recorridos: [['viaje', st === 'nueva' ? ABRE.solo() : ABRE.otraVez()]] });
    await serie(br, { grupo: 'paradas', prop: P, st: 'base', etiqueta: 'ingles', lang: 'en', w: 440, th: 'light', recorridos: [['viaje', ABRE.otraVez()]] });
    await serie(br, { grupo: 'paradas', prop: P, st: 'base', etiqueta: 'ingles', lang: 'en', w: 320, th: 'light', recorridos: [['viaje', ABRE.otraVez()]] });
    await serie(br, { grupo: 'paradas', prop: P, st: 'base', etiqueta: 'quieto', quieto: true, w: 440, th: 'light', recorridos: [['viaje', ABRE.otraVez()]] });
    await serie(br, { grupo: 'paradas', prop: P, st: 'base', w: 440, th: 'light', recorridos: [['ayuda-hoy', ABRE.ayuda('today')], ['ayuda-deudas', ABRE.ayuda('debts')]] });
  }
  // «El recorrido en la barra» (tercera propuesta): solo con `node armar.js barra` (no entra en «todo»)
  if (G === 'barra') {
    const P = 'recorrido-en-la-barra';
    for (const w of W) for (const th of TH) await serie(br, { grupo: 'barra', prop: P, st: 'base', w, th, recorridos: [['viaje', ABRE.otraVez()]] });
    for (const st of ['nueva', 'una', 'cero', 'sin-deudas', 'cuotas', 'pro'])
      await serie(br, { grupo: 'barra', prop: P, st, w: 440, th: 'light', recorridos: [['viaje', st === 'nueva' ? ABRE.solo() : ABRE.otraVez()]] });
    await serie(br, { grupo: 'barra', prop: P, st: 'base', etiqueta: 'ingles', lang: 'en', w: 440, th: 'light', recorridos: [['viaje', ABRE.otraVez()]] });
    await serie(br, { grupo: 'barra', prop: P, st: 'base', etiqueta: 'ingles', lang: 'en', w: 320, th: 'light', recorridos: [['viaje', ABRE.otraVez()]] });
    await serie(br, { grupo: 'barra', prop: P, st: 'base', etiqueta: 'quieto', quieto: true, w: 440, th: 'light', recorridos: [['viaje', ABRE.otraVez()]] });
  }
  if (BR) await BR.close(); H.cerrar();
  const fj = path.join(__dirname, 'datos', 'capturas-' + G + '.json'); fs.writeFileSync(fj, JSON.stringify(lista, null, 1));
  console.log(G, 'capturas:', lista.filter(x => x.f).length, 'recorridos que no salen:', lista.filter(x => !x.f).map(x => x.grupo + ' ' + x.st + ' ' + x.recorrido).join(', ') || 'ninguno', '· segundos', Math.round((Date.now() - t0) / 1000));
})();
