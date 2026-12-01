// «Anotar» (W8) · lo común de armar.js, medir.js y toques.js. Solo lee la app servida; no la modifica.
// Versiones: aprobado (Hoy en «Vidrio» como está aprobado, con los dos accesos redondos) · anotar (el segundo acceso dice «Anotar» y abre «¿Qué querés anotar?»).
// Base de las dos: la maqueta «final» (orden de PASE-V8 §4 + vidrio-gasto-estados, vidrio-titulo-hojas y vidrio-hoja-cajas, como tanda2/hojas-sobre-hojas/motor.js) con vidrio-accesos.css.
const fs = require('fs'), path = require('path');
const D = path.join(__dirname, '..', '..'); const A = __dirname;
const L = require(path.join(D, 'lib')); const T = require(path.join(D, 'textos-lib'));
const p = x => path.join(D, x);
const BASE_CSS = ['vidrio.css', 'vidrio-accesos.css', 'vidrio-espacios.css', 'vidrio-ayuda.css', 'vidrio-hojas.css', 'vidrio-hoja-fondo.css', 'vidrio-encabezado-390.css', 'vidrio-anillo.css', 'vidrio-anillo-centro.css', 'vidrio-fila-resaltada.css', 'vidrio-gasto-estados.css', 'vidrio-titulo-hojas.css', 'vidrio-hoja-cajas.css'].map(p);
const BASE_JS = ['hojas-detalle.js', 'ayuda.js', 'anillo-centro.js'].map(p);
const ANCHOS = [[320, 568], [360, 780], [375, 812], [390, 844], [393, 852], [402, 874], [414, 896], [430, 932], [440, 956]];
const VERSIONES = ['aprobado', 'anotar'];
const ESTADOS = ['normal', 'largo', 'sin-gastos'];
// FALLA=1 suma falla.css a «anotar» (para ver fallar medir.js)
async function poner(pg, v) {
  await pg.evaluate(() => { const r = document.documentElement.dataset; r.fondo = 'brillo-de-noche-tambien-de-dia'; r.anillo = 'colores-de-noche'; r.encabezado = 'titulo-grande-bajo-la-barra'; r.encabezadoEn = 'todas'; });
  const extra = BASE_CSS.concat(v === 'anotar' ? [path.join(A, 'anotar.css')] : []).concat(process.env.FALLA && v === 'anotar' ? [path.join(A, 'falla.css')] : []);
  await L.maqueta(pg, { css: p('corredor.css'), js: p('corredor.js'), extra });
  for (const j of BASE_JS) await pg.addScriptTag({ content: fs.readFileSync(j, 'utf8') });
  if (v === 'anotar') await pg.addScriptTag({ content: fs.readFileSync(path.join(A, 'anotar.js'), 'utf8') });
  // FALLA=1 también: el rótulo de la primera fila se cambia por uno inventado («Pagué»), para ver fallar «textos de la hoja ya existentes»
  if (process.env.FALLA && v === 'anotar') await pg.addScriptTag({ content: "new MutationObserver(()=>{const e=document.querySelector('#sheet .an-fila[data-an=pay] .an-t');if(e&&e.textContent!=='Pagué')e.textContent='Pagué';}).observe(document.body,{childList:true,subtree:true});" });
  // ROMPER=1 (solo para ver fallar toques.js): la fila «Agregué» abre lo de «Usé»
  if (process.env.ROMPER && v === 'anotar') await pg.addScriptTag({ content: "document.addEventListener('click',e=>{const f=e.target.closest&&e.target.closest('#sheet .an-fila[data-an=add]');if(f)f.dataset.an='use';},true);" });
}
// estados: normal (ejemplo «base») · largo (la deuda del próximo pago con nombre de 30 letras sin espacio) · sin-gastos (sin gastos del año: la fila «Ya lo pagué» no aplica)
async function estado(pg, st, th) {
  await L.estado(pg, 'base', th);
  await pg.evaluate(() => { S.tips = { today: true, debts: true, money: true, progress: true }; S.proTour = 0; save(true); }); // los consejos de cada pestaña no salen solos (igual en las dos versiones)
  if (st === 'largo') await pg.evaluate(() => { S.debts[0].name = 'Maximilianoalejandrovillalobos'.slice(0, 30); save(true); render(); });
  if (st === 'sin-gastos') await pg.evaluate(() => { S.yearly = []; save(true); render(); });
  await pg.waitForTimeout(400);
}
async function abrir(br, w, h, th, v, st) {
  const [ctx, pg] = await L.nuevo(br, w, h); await estado(pg, st || 'normal', th); await poner(pg, v); await pg.waitForTimeout(1200);
  return [ctx, pg];
}
// abrir la hoja de «anotar» (o, en aprobado, nada: Hoy queda igual) con un toque real
async function abrirHoja(pg) { await pg.click('#view [data-an-acceso]'); await pg.waitForTimeout(1200); }
module.exports = { D, A, L, T, p, ANCHOS, VERSIONES, ESTADOS, poner, estado, abrir, abrirHoja };
