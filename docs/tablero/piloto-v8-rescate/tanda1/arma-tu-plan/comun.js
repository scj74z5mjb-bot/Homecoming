// Tanda 1 · «Armá tu plan» · arnés propio: carga la base de la v8 (el orden de armar10.js + accesos de Hoy) y mi capa,
// y lleva la app a cada estado del armado del plan por el camino de la app (botones y campos reales donde se puede;
// donde no, fija `wiz` con los mismos datos que dejaría el formulario y llama a render(), que es lo que la app hace).
// No escribe frases ni cifras en la página: los textos de las deudas de ejemplo los escribe la persona en los campos.
const fs = require('fs'), path = require('path');
const L = require('../../lib');
const D = path.join(__dirname, '..', '..'), YO = __dirname;
const p = x => path.join(D, x);
const BASE_CSS = ['vidrio.css', 'vidrio-accesos.css', 'vidrio-espacios.css', 'vidrio-ayuda.css', 'vidrio-hojas.css', 'vidrio-hoja-fondo.css', 'vidrio-encabezado-390.css', 'vidrio-titulo-hojas.css', 'vidrio-anillo.css', 'vidrio-anillo-centro.css', 'vidrio-fila-resaltada.css'].map(p);
const BASE_JS = ['hojas-detalle.js', 'ayuda.js', 'anillo-centro.js'].map(p);
const MIO_CSS = [path.join(YO, 'arma-tu-plan.css')];
const MIO_JS = [path.join(YO, 'arma-tu-plan.js')];
const ANCHOS = [[320, 568], [360, 780], [375, 812], [390, 844], [393, 852], [402, 874], [414, 896], [430, 932], [440, 956]];
// version: 'antes' (7.114 sola), 'base' (v8 aprobada sin mi capa), 'v8' (base + mi capa), o {extra:[css…]} para fallas
async function poner(pg, version, extraCss) {
  if (version === 'antes') { await L.maqueta(pg, null); return; }
  await pg.evaluate(() => { const r = document.documentElement.dataset; r.fondo = 'brillo-de-noche-tambien-de-dia'; r.encabezado = 'titulo-grande-bajo-la-barra'; r.encabezadoEn = 'todas'; r.anillo = 'colores-de-noche'; });
  const css = BASE_CSS.concat(version === 'base' ? [] : MIO_CSS).concat(extraCss || []);
  await L.maqueta(pg, { css: p('corredor.css'), js: p('corredor.js'), extra: css });
  for (const j of BASE_JS.concat(version === 'base' ? [] : MIO_JS.filter(f => fs.existsSync(f)))) await pg.addScriptTag({ content: fs.readFileSync(j, 'utf8') });
  await pg.waitForTimeout(400);
}
// --- deudas que escribe la persona en el formulario (mismas en antes y después) ---
const LARGO = 'Préstamo de la cooperativa ABC'; // 30 letras
const DEUDAS = [
  { ty: 'card', name: 'Tarjeta oro', bal: '850000', apr: '38', min: '60000', due: '8' },
  { ty: 'loan', name: 'Préstamo del carro', bal: '2400000', apr: '19', min: '85000', due: '15', ins: '6000' },
  { ty: 'card', name: 'Tarjeta de tienda', bal: '260000', unk: true, min: '20000', due: '22' },
  { ty: 'loan', name: 'Crédito de la moto', bal: '1300000', apr: '24', min: '52000', due: '3' },
  { ty: 'card', name: 'Tarjeta de compras', bal: '420000', apr: '45', min: '30000', due: '12' },
  { ty: 'loan', name: 'Préstamo personal', bal: '900000', apr: '28', min: '40000', due: '28' },
];
const espera = ms => new Promise(r => setTimeout(r, ms));
async function tipo(pg, ty) { await pg.click(`#wType [data-v=${ty}]`); await pg.waitForTimeout(80); }
async function llenar(pg, d) {
  await tipo(pg, d.ty || 'card');
  await pg.fill('#wName', d.name || '');
  if (d.bal != null) await pg.fill('#wBal', d.bal);
  if (d.unk) await pg.check('#wUnk'); else if (d.apr != null) await pg.fill('#wApr', d.apr);
  if (d.min != null) await pg.fill('#wMin', d.min);
  if (d.due != null) await pg.fill('#wDue', d.due);
  if (d.ins != null && (d.ty === 'loan')) await pg.fill('#wIns', d.ins);
}
async function agregar(pg, d) { await llenar(pg, d); await pg.click('.wiz [data-action=wiz-add]'); await pg.waitForTimeout(150); }
// Arranque: ejemplo «base» guardado (con plan), Armá tu plan desde la puerta real de Deudas («Revisar mi plan»), o el primer plan.
async function abrirWiz(pg, th) {
  await L.estado(pg, 'base', th);
  await pg.evaluate(() => { S.tips = { debts: true, money: true, progress: true }; save(true); });
}
// Una página por (versión, ancho, tema): la bienvenida se hace UNA vez (L.estado «vacio»: sin deudas, sin plan) y cada estado
// arranca desde Hoy con reiniciar(): sale de Armá tu plan sin guardar (wiz=null, lo mismo que «Ahora no»), cierra la hoja y vuelve a Hoy.
// S.debts sigue vacío porque Armá tu plan solo guarda al tocar «Listo» (wizFinish), que ningún estado toca salvo el último.
async function preparar(pg, th) { await L.estado(pg, 'vacio', th); await pg.evaluate(() => { S.tips = { debts: true, money: true, progress: true }; save(true); }); }
async function reiniciar(pg) {
  await pg.evaluate(() => { if (typeof tourI === 'number' && tourI >= 0) endTour(); if (sheetOpen()) closeSheet(true); wiz = null; try { localStorage.removeItem(KEY + '.wiz'); localStorage.removeItem(KEY + '.wizPausa'); } catch (e) {} setScr = null; tab = 'today'; render(); scrollTo(0, 0); if (document.activeElement) document.activeElement.blur(); });
  await pg.waitForTimeout(350);
}
const fuera = async pg => { await pg.evaluate(() => { document.activeElement && document.activeElement.blur(); scrollTo(0, 0); }); await pg.waitForTimeout(250); };
const sig = async pg => { await pg.click('.wiz [data-action=wiz-next]'); await pg.waitForTimeout(450); };
// Cada estado arranca en Hoy (después de reiniciar) y deja la pantalla lista. Devuelve el selector de la zona a comparar (textos-lib).
const E = {};
E['entrada-hoy-sin-plan'] = async pg => '.app'; // .app: la ayuda («¿Cómo funciona esta pantalla?») vive en la barra de arriba en la v8 (aprobado, fila 6)
E['p0-inicio'] = async pg => { await pg.click('#view [data-action=wiz-open]'); await pg.waitForTimeout(600); return '#view'; };
E['p1-sin-deudas'] = async pg => { await E['p0-inicio'](pg); await sig(pg); return '#view'; };
E['p1-error-ninguna'] = async pg => { await E['p1-sin-deudas'](pg); await sig(pg); await pg.evaluate(() => scrollTo(0, 0)); return '#view'; };
E['p1-error-tasa'] = async pg => { await E['p1-sin-deudas'](pg); await llenar(pg, { ty: 'card', name: 'Tarjeta oro', bal: '850000', min: '60000', due: '8' }); await pg.click('.wiz [data-action=wiz-add]'); await pg.waitForTimeout(400); return '#view'; };
E['p1-foco'] = async pg => { await E['p1-sin-deudas'](pg); await pg.focus('#wName'); await pg.evaluate(() => scrollTo(0, 0)); await pg.waitForTimeout(200); return '#view'; };
E['p1-tarjeta-larga'] = async pg => { await E['p1-sin-deudas'](pg); await llenar(pg, { ty: 'card', name: LARGO, bal: '1116220000', apr: '38', min: '1116220000', due: '8' }); await fuera(pg); return '#view'; };
E['p1-prestamo-poliza'] = async pg => { await E['p1-sin-deudas'](pg); await llenar(pg, DEUDAS[1]); await fuera(pg); return '#view'; };
// ronda de cobertura (12 nov, 23:58Z): «Compra a cuotas», «No la sé», «¿Dónde la encuentro?» abierto, y el otro camino del paso 4. Todo por toques reales.
const CUOTAS = { ty: 'cuotas', name: 'Refrigeradora a cuotas', min: '45000', left: '10', due: '5' };
E['p1-cuotas-vacio'] = async pg => { await E['p1-sin-deudas'](pg); await tipo(pg, 'cuotas'); await fuera(pg); return '#view'; };
E['p1-cuotas-lleno'] = async pg => { await E['p1-sin-deudas'](pg); await tipo(pg, 'cuotas'); await pg.fill('#wName', CUOTAS.name); await pg.fill('#wMin', CUOTAS.min); await pg.fill('#wLeft', CUOTAS.left); await pg.fill('#wDue', CUOTAS.due); await fuera(pg); return '#view'; };
E['p1-no-la-se'] = async pg => { await E['p1-sin-deudas'](pg); await pg.fill('#wName', 'Tarjeta de tienda'); await pg.fill('#wBal', '260000'); await pg.click('#wUnk'); await pg.waitForTimeout(200); await fuera(pg); return '#view'; };
E['p1-donde-abierto'] = async pg => { await E['p1-sin-deudas'](pg); await pg.click('.wiz .wz-help summary'); await pg.waitForTimeout(300); await fuera(pg); return '#view'; };
// el otro camino: en el paso 4 se toca el segundo botón (el que no es el sugerido) → «Tu plan» con ese camino; y «‹ Atrás» vuelve al paso 4
E['p5-otro-camino'] = async pg => { await E['p4-camino'](pg); await pg.click('.wiz [data-action=wiz-choose] >> nth=1'); await pg.waitForTimeout(600); await fuera(pg); return '#view'; };
E['p4-otro-camino-atras'] = async pg => { await E['p5-otro-camino'](pg); await pg.click('.wiz [data-action=wiz-back]'); await pg.waitForTimeout(600); await fuera(pg); return '#view'; };
E['p1-una-deuda'] = async pg => { await E['p1-sin-deudas'](pg); await agregar(pg, DEUDAS[0]); await fuera(pg); return '#view'; };
E['p1-seis-deudas'] = async pg => { await E['p1-sin-deudas'](pg); for (const d of DEUDAS) await agregar(pg, d); await fuera(pg); return '#view'; };
E['p1-nombre-largo-lista'] = async pg => { await E['p1-sin-deudas'](pg); await agregar(pg, { ty: 'card', name: LARGO, bal: '1116220000', apr: '38', min: '60000', due: '8' }); await fuera(pg); return '#view'; };
E['p1-editar'] = async pg => { await E['p1-sin-deudas'](pg); await agregar(pg, DEUDAS[0]); await agregar(pg, DEUDAS[1]); await pg.click('.wiz .wz-item >> nth=1 >> [data-action=wiz-edit]'); await pg.waitForTimeout(400); await fuera(pg); return '#view'; };
E['p2-pago'] = async pg => { await E['p1-sin-deudas'](pg); for (const d of DEUDAS.slice(0, 3)) await agregar(pg, d); await sig(pg); await pg.fill('#wBudget', '95000'); await pg.dispatchEvent('#wBudget', 'input'); await fuera(pg); return '#view'; };
E['p2-foco'] = async pg => { await E['p2-pago'](pg); await pg.focus('#wBudget'); await pg.evaluate(() => scrollTo(0, 0)); await pg.waitForTimeout(200); return '#view'; };
E['p2-no-termina'] = async pg => { await E['p1-sin-deudas'](pg); await agregar(pg, { ty: 'card', name: 'Tarjeta oro', bal: '850000', apr: '45', min: '25000', due: '8' }); await sig(pg); await pg.fill('#wBudget', '0'); await pg.dispatchEvent('#wBudget', 'input'); await sig(pg); await fuera(pg); return '#view'; };
E['p2-monto-largo'] = async pg => { await E['p1-sin-deudas'](pg); await agregar(pg, { ty: 'card', name: LARGO, bal: '1116220000', apr: '38', min: '50000000', due: '8' }); await sig(pg); await pg.fill('#wBudget', '1116220000'); await pg.dispatchEvent('#wBudget', 'input'); await fuera(pg); return '#view'; };
E['p3-ahorro'] = async pg => { await E['p2-pago'](pg); await sig(pg); await pg.fill('#wFund', '20000'); await pg.dispatchEvent('#wFund', 'input'); await fuera(pg); return '#view'; };
E['p4-camino'] = async pg => { await E['p3-ahorro'](pg); await sig(pg); await pg.waitForTimeout(200); return '#view'; };
E['p4-cual-me-conviene'] = async pg => { await E['p4-camino'](pg); await pg.click('.wiz [data-action=method-info]'); await pg.waitForTimeout(1300); return '#sheet.open'; };
E['p5-tu-plan'] = async pg => { await E['p4-camino'](pg); await pg.click('.wiz [data-action=wiz-choose] >> nth=0'); await pg.waitForTimeout(600); return '#view'; };
E['p5-cambiar-lo-de-mas'] = async pg => { await E['p5-tu-plan'](pg); await pg.click('.wiz [data-action=wiz-more5]'); await pg.waitForTimeout(400); return '#view'; };
E['p5-montos-largos'] = async pg => { await E['p2-monto-largo'](pg); await sig(pg); await pg.fill('#wFund', '1116220000'); await sig(pg); await pg.waitForTimeout(200); if (await pg.$('.wiz [data-action=wiz-choose]')) { await pg.click('.wiz [data-action=wiz-choose] >> nth=0'); await pg.waitForTimeout(600); } return '#view'; };
// el aviso del paso 5 (el plan guardado no termina): la app lo dibuja con wizNeedHtml(…, true). Se fija «Lo de más» en 0 (lo mismo que escribir 0 en «Cambiar» del paso 5)
E['p5-no-termina'] = async pg => { await E['p1-sin-deudas'](pg); await agregar(pg, { ty: 'card', name: 'Tarjeta oro', bal: '850000', apr: '45', min: '25000', due: '8' }); await sig(pg);
  await pg.evaluate(() => { wiz.more = 0; wiz.budget = wizMins(); wiz.fund = 0; wiz.step = 5; render(); }); await pg.waitForTimeout(400); return '#view'; };
E['p5-editar-una-deuda'] = async pg => { await E['p5-tu-plan'](pg); await pg.click('.wiz [data-action=wiz-edit5] >> nth=1'); await pg.waitForTimeout(500); await fuera(pg); return '#view'; };
// el último: «Listo» guarda el plan; después, la entrada a la edición del plan ya armado («Revisar mi plan» en Deudas)
E['entrada-deudas-con-plan'] = async pg => { await E['p5-tu-plan'](pg); await pg.click('.wiz [data-action=wiz-finish]'); await pg.waitForTimeout(1500);
  await pg.evaluate(() => { if (typeof tourI === 'number' && tourI >= 0) endTour(); if (sheetOpen()) closeSheet(true); }); await pg.waitForTimeout(400);
  await pg.click('nav [data-action=tab][data-tab=debts]'); await pg.waitForTimeout(1200); await pg.evaluate(() => { if (typeof tourI === 'number' && tourI >= 0) endTour(); }); await pg.waitForTimeout(300);
  await pg.evaluate(() => { const b = document.querySelector('#view [data-action=wiz-open]'); scrollTo(0, b.getBoundingClientRect().top + scrollY - innerHeight / 2); }); await pg.waitForTimeout(300); return '.app'; };
const ESTADOS = E;
module.exports = { preparar, reiniciar, L, D, YO, p, poner, ESTADOS, ANCHOS, DEUDAS, LARGO, espera, BASE_CSS, MIO_CSS };
// Nombres sin marca desde el 13 nov 02:33Z (Wil, P130: quitar nombres de marca). Antes: «Tarjeta BCR», «Préstamo Coopenae», «Tarjeta Davivienda»; las corridas de MEDIDAS-arma-tu-plan.md y las fotos de la página se hicieron con esos.
