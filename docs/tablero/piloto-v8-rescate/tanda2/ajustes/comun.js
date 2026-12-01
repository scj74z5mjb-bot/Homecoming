// Ajustes agrupado · lo común de armar.js, medir.js y lado.js. Solo lee la app servida; no la modifica.
// Versiones: app (7.114 sin nada) · estilo («Vidrio, solo estilo») · agrupado (la propuesta).
// estilo y agrupado van sobre la maqueta «final» (la misma de $HC_SCRATCH/ajustes/ver.js: corredor + vidrio + JS de la ronda 10/11).
const fs = require('fs'), path = require('path');
const D = path.join(__dirname, '..', '..'); const A = __dirname;
const L = require(path.join(D, 'lib')); const T = require(path.join(D, 'textos-lib'));
const p = x => path.join(D, x);
const BASE_CSS = ['vidrio.css', 'vidrio-espacios.css', 'vidrio-ayuda.css', 'vidrio-hojas.css', 'vidrio-hoja-fondo.css', 'vidrio-encabezado-390.css', 'vidrio-anillo.css', 'vidrio-anillo-centro.css', 'vidrio-fila-resaltada.css', 'vidrio-gasto-estados.css', 'vidrio-titulo-hojas.css'].map(p);
const BASE_JS = ['hojas-detalle.js', 'ayuda.js', 'anillo-centro.js'].map(p);
const ANCHOS = [[320, 568], [360, 780], [375, 812], [390, 844], [393, 852], [402, 874], [414, 896], [430, 932], [440, 956]];
const VERSIONES = ['app', 'estilo', 'agrupado'];
// FALLA=1 suma falla.css (para ver fallar medir.js)
async function poner(pg, v) {
  if (v === 'app') { await L.maqueta(pg, null); return; }
  await pg.evaluate(() => { const r = document.documentElement.dataset; r.fondo = 'brillo-de-noche-tambien-de-dia'; r.anillo = 'colores-de-noche'; r.encabezado = 'titulo-grande-bajo-la-barra'; r.encabezadoEn = 'todas'; });
  const extra = BASE_CSS.concat([path.join(A, 'ajustes-estilo.css')]).concat(v === 'agrupado' ? [path.join(A, 'ajustes-agrupado.css')] : []).concat(process.env.FALLA ? [path.join(A, 'falla.css')] : []);
  await L.maqueta(pg, { css: p('corredor.css'), js: p('corredor.js'), extra });
  for (const j of BASE_JS) await pg.addScriptTag({ content: fs.readFileSync(j, 'utf8') });
  if (v === 'agrupado') await pg.addScriptTag({ content: fs.readFileSync(path.join(A, 'ajustes-agrupado.js'), 'utf8') });
}
// estados: normal (ejemplo «base») · largos (nombre de 30 letras sin espacio y ₡1,116,220,000 en «Lo que te llega al mes») · propios (sin datos de ejemplo cargados: S.demo vacío)
async function estado(pg, st, th) {
  await L.estado(pg, 'base', th);
  if (st === 'largos') await pg.evaluate(() => { S.name = 'Maximilianoalejandrovillalobos'.slice(0, 30); S.salary = 1116220000; save(true); render(); });
  if (st === 'propios') await pg.evaluate(() => { S.demo = null; save(true); render(); });
  await pg.waitForTimeout(400);
}
async function abrir(br, w, h, th, v, st) {
  const [ctx, pg] = await L.nuevo(br, w, h); await estado(pg, st || 'normal', th); await poner(pg, v); await pg.waitForTimeout(1200);
  await pg.click('button.icon[data-action=settings]'); await pg.waitForTimeout(1600);
  return [ctx, pg];
}
// la segunda pantalla: «Más» en app y estilo; «Datos de ejemplo» en agrupado (la fila con data-action=more)
async function segunda(pg) { await pg.click('#view [data-action=more]'); await pg.waitForTimeout(1800); }
// alto completo de lo que se ve: #view (Ajustes) o la hoja abierta
async function altoCompleto(pg, cual) {
  return pg.evaluate(c => c === 'sheet' ? document.querySelector('#sheet.open').scrollHeight : Math.ceil(document.documentElement.scrollHeight), cual);
}
module.exports = { D, A, L, T, p, ANCHOS, VERSIONES, poner, estado, abrir, segunda, altoCompleto };
