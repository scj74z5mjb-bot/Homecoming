// «Dónde vive Anotar» (tanda 3) · lo común de toques.js, medir.js y armar.js. Solo lee la app servida; no la modifica.
// Versiones (nombres exactos en imágenes y texto):
//   solo-hoy             = «Anotar solo en Hoy» (lo aprobado de tanda2/anotar, versión «anotar»; copia sin cambios en base-anotar.css/js)
//   barra                = «Anotar en la barra» (lugar.css + lugar.js, data-lugar=barra)
//   barra-sin-repetidos  = «Anotar en la barra, sin repetidos» (data-lugar=barra-sin)
// Base de las tres: la maqueta «final» (PASE-V8 §4) con vidrio-accesos.css, igual que tanda2/anotar/comun.js.
const fs = require('fs'), path = require('path');
const D = path.join(__dirname, '..', '..'); const A = __dirname;
const L = require(path.join(D, 'lib')); const T = require(path.join(D, 'textos-lib'));
const p = x => path.join(D, x);
const BASE_CSS = ['vidrio.css', 'vidrio-accesos.css', 'vidrio-espacios.css', 'vidrio-ayuda.css', 'vidrio-hojas.css', 'vidrio-hoja-fondo.css', 'vidrio-encabezado-390.css', 'vidrio-anillo.css', 'vidrio-anillo-centro.css', 'vidrio-fila-resaltada.css', 'vidrio-gasto-estados.css', 'vidrio-titulo-hojas.css', 'vidrio-hoja-cajas.css'].map(p);
const BASE_JS = ['hojas-detalle.js', 'ayuda.js', 'anillo-centro.js'].map(p);
const ANCHOS = [[320, 568], [360, 780], [375, 812], [390, 844], [393, 852], [402, 874], [414, 896], [430, 932], [440, 956]];
const VERSIONES = ['solo-hoy', 'barra', 'barra-sin-repetidos'];
const NOMBRE = { 'solo-hoy': 'Anotar solo en Hoy', 'barra': 'Anotar en la barra', 'barra-sin-repetidos': 'Anotar en la barra, sin repetidos' };
const ESTADOS = ['normal', 'largo', 'sin-gastos', 'vacio'];
const PESTANAS = ['today', 'debts', 'savings', 'progress'];
const PNOM = { today: 'hoy', debts: 'deudas', savings: 'tu-plata', progress: 'progreso' };
// opciones: { nombres: 'hoy'|'propuestos', hoy: 'circulo'|'fila', aro: bool, circulo: 'tinta'|'tinta-dia', falla: <archivo css> }
async function poner(pg, v, o) {
  o = o || {};
  await pg.evaluate(([v, o]) => { const r = document.documentElement.dataset; r.fondo = 'brillo-de-noche-tambien-de-dia'; r.anillo = 'colores-de-noche'; r.encabezado = 'titulo-grande-bajo-la-barra'; r.encabezadoEn = 'todas';
    if (v !== 'solo-hoy') { r.lugar = v === 'barra' ? 'barra' : 'barra-sin'; r.lugarNombres = o.nombres || 'hoy'; r.lugarHoy = o.hoy || 'circulo'; if (o.aro) r.lugarAro = 'si'; if (o.circulo) r.lugarCirculo = o.circulo; } }, [v, o]);
  const extra = BASE_CSS.concat([path.join(A, 'base-anotar.css')]).concat(v !== 'solo-hoy' ? [path.join(A, 'lugar.css')] : []).concat(o.falla ? [path.join(A, o.falla)] : []);
  await L.maqueta(pg, { css: p('corredor.css'), js: p('corredor.js'), extra });
  for (const j of BASE_JS) await pg.addScriptTag({ content: fs.readFileSync(j, 'utf8') });
  await pg.addScriptTag({ content: fs.readFileSync(path.join(A, v === 'solo-hoy' ? 'base-anotar.js' : 'lugar.js'), 'utf8') });
  if (o.fallaJs) await pg.addScriptTag({ content: o.fallaJs });
}
// estados: normal (ejemplo «base») · largo (la deuda del próximo pago y un gasto del año con nombre de 30 letras) · sin-gastos (sin gastos del año) · vacio (sin deudas, por la bienvenida real)
async function estado(pg, st, th) {
  if (st === 'vacio') await L.estado(pg, 'vacio', th); else await L.estado(pg, 'base', th);
  await pg.evaluate(() => { S.tips = { today: true, debts: true, money: true, progress: true }; S.proTour = 0; S.toured = true; save(true); });
  if (st === 'largo') await pg.evaluate(() => { const mp = monthPayments().filter(x => !x.paid); const d = mp[0] ? mp[0].d : S.debts[0]; d.name = 'Maximilianoalejandrovillalobos'; if (S.yearly[0]) S.yearly[0].name = 'Marchamoymantenimientodelcarro'; save(true); render(); });
  if (st === 'sin-gastos') await pg.evaluate(() => { S.yearly = []; save(true); render(); });
  await pg.waitForTimeout(400);
}
async function abrir(br, w, h, th, v, st, o) {
  const [ctx, pg] = await L.nuevo(br, w, h); await estado(pg, st || 'normal', th); await poner(pg, v, o); await pg.waitForTimeout(1200);
  return [ctx, pg];
}
// los números que ruedan (carretes, 0,9–1,8 s) se dejan terminar: si no, los dígitos del carrete cuentan distinto según el momento
async function pestana(pg, k) { await pg.evaluate(k => { const b = document.querySelector(`nav [data-action=tab][data-tab=${k}]`); if (b) b.click(); }, k); await pg.waitForTimeout(k === 'progress' || k === 'today' ? 1900 : 900); await pg.evaluate(() => { try { document.getAnimations().forEach(a => { try { a.finish(); } catch (e) {} }); } catch (e) {} scrollTo(0, 0); }); await pg.waitForTimeout(300); }
async function idioma(pg, l) { await pg.evaluate(l => { S.lang = l; save(true); render(); }, l); await pg.waitForTimeout(700); }
async function tema(pg, th) { await pg.evaluate(th => { S.theme = th; save(true); applyTheme(); render(); }, th); await pg.waitForTimeout(700); }
// el acceso «Anotar» de cada versión: solo-hoy = el redondo de Hoy; las otras = el botón de la barra
const ACCESO = v => v === 'solo-hoy' ? '#view [data-an-acceso]' : 'nav [data-lg-anotar]';
async function abrirHoja(pg, v) { await pg.click(ACCESO(v)); await pg.waitForTimeout(1200); }
module.exports = { D, A, L, T, p, ANCHOS, VERSIONES, NOMBRE, ESTADOS, PESTANAS, PNOM, poner, estado, abrir, pestana, idioma, tema, ACCESO, abrirHoja };
