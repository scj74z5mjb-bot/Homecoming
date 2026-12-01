// Ajustes plegable · lo común de plegable-medir.js, plegable-toques.js, plegable-toque2.js y plegable-armar.js. Solo lee la app servida; no la modifica.
// Versiones: app (7.114) · agrupado (sin plegar; con el rótulo del 2.º grupo cambiado a «Preferencias» para comparar) · plegable (agrupado + plegable.css + plegable.js).
// PLEG_JS / PLEG_CSS: otro plegable.js / .css (para ver fallar con la versión de antes). PLEG_FALLA=<archivo css> se carga al final (fallas a propósito).
const fs = require('fs'), path = require('path'); const C = require('./comun');
const A = __dirname;
const PJS = process.env.PLEG_JS || path.join(A, 'plegable.js'), PCSS = process.env.PLEG_CSS || path.join(A, 'plegable.css');
const ROT2 = { es: 'Preferencias', en: 'Preferences' };
async function poner(pg, v, abiertos) {
  await C.poner(pg, v === 'app' ? 'app' : 'agrupado');
  if (v === 'agrupado') await pg.evaluate(r => { const ren = () => { const h = document.querySelector('#view .aj-grupo[data-g=app] .aj-rot'); if (h && h.textContent !== r) h.textContent = r; }; ren(); new MutationObserver(ren).observe(document.querySelector('#view'), { childList: true, subtree: true }); }, ROT2.es);
  if (v === 'plegable') {
    await pg.addStyleTag({ content: fs.readFileSync(PCSS, 'utf8') });
    if (process.env.PLEG_FALLA) await pg.addStyleTag({ content: fs.readFileSync(process.env.PLEG_FALLA, 'utf8') });
    if (abiertos) await pg.evaluate(a => { window.AJ_ABIERTOS = a; }, abiertos);
    await pg.addScriptTag({ content: fs.readFileSync(PJS, 'utf8') });
  }
  await pg.waitForTimeout(300);
}
// abre la app en el estado, pone la versión ANTES de entrar a Ajustes (así la entrada es la de verdad) y entra con el engranaje
async function abrir(br, w, h, th, v, st, op = {}) {
  const [ctx, pg] = await C.L.nuevo(br, w, h); pg.setDefaultTimeout(6000); if (op.reduce) await pg.emulateMedia({ reducedMotion: 'reduce' });
  await C.estado(pg, st || 'normal', th); await poner(pg, v, op.abiertos); await pg.waitForTimeout(1000);
  if (op.entrar !== false) { await pg.click('button.icon[data-action=settings]'); await pg.waitForTimeout(1400); }
  return [ctx, pg];
}
// forma actual: '1000' = num abierto, app/datos/ayuda cerrados (orden de la pantalla)
const forma = pg => pg.evaluate(() => [...document.querySelectorAll('#view .aj-cab')].map(b => b.getAttribute('aria-expanded') === 'true' ? 1 : 0).join(''));
// deja abiertos exactamente los grupos de la lista, con clics en los encabezados
async function ponerForma(pg, lista) {
  await pg.evaluate(l => { document.querySelectorAll('#view .aj-grupo').forEach(g => { const b = g.querySelector('.aj-cab'); const a = b.getAttribute('aria-expanded') === 'true'; if (a !== l.includes(g.dataset.g)) b.click(); }); }, lista);
  await pg.waitForTimeout(250);
}
module.exports = { C, A, poner, abrir, forma, ponerForma, ROT2 };
