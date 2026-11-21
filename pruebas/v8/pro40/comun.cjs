// pruebas/v8/pro40/comun.cjs · spec 6v8.32 (fila 42; antes 6v8.30, fila 40). Copiado de la maqueta de Diseño (semana-16nov/pro/comun.js): abre la app de esta rama con el arnés
// de pruebas/v8/rec39/hm.cjs (reloj fijo, datos de la galería) y abre la pantalla del PRO por su fila de Tu plata. Sin capas inyectadas: mide la app.
const path = require('path');
const { abrir, pestana } = require(path.join(__dirname, '..', 'rec39', 'hm.cjs'));
const AQUI = __dirname;
const ANCHOS = [[440, 956], [390, 844], [320, 568]];
const PROPUESTAS = [['vinetas-corto-sin', 'Viñetas con ejemplo corto']];   // 6v8.32 (fila 42); antes 6v8.30
// o: {estado, tema, w, h, idioma, cssExtra, jsCambia (texto JS que corre en la página antes de abrir la hoja)}
async function abrirPro(br, o) {
  const [ctx, pg] = await abrir(br, { estado: o.estado || 'base', tema: o.tema, w: o.w, h: o.h, reduce: !!o.reduce, cambia: o.idioma === 'en' ? d => { d.lang = 'en'; } : null });
  if (process.env.MUTANTE === '1') await pg.evaluate(() => { window.__v8Pro40Apagada = true; });
  if (o.apagado) await pg.evaluate(() => { S.pro = Object.assign({}, S.pro || {}, { on: false }); S.proBeta = 1; save(true); render(); });
  if (o.cssExtra) await pg.addStyleTag({ content: o.cssExtra });
  if (o.jsCambia) await pg.evaluate(o.jsCambia);
  await pestana(pg, 'savings');
  await pg.evaluate(() => { const d = document.querySelector('#view [data-action=pf-pro]'); d.scrollIntoView({ block: 'center' }); d.click(); });
  await pg.waitForTimeout(900);
  return [ctx, pg];
}
module.exports = { abrirPro, ANCHOS, PROPUESTAS, AQUI };
