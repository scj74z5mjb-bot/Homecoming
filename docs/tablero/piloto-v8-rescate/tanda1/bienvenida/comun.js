// Bienvenida v8 · piezas comunes de armar.js, medir.js y lado.js. Usa el arnés (lib.js) sin cambiarlo.
// nuevo(): igual que L.nuevo, pero con window.HC_RESPALDO=true antes de que cargue la app (si no, «Ya uso Homecoming en otro teléfono» no sale en local)
// y con el tema puesto ANTES de la primera pintura (localStorage), para que la bienvenida entre una sola vez con su tema.
const fs = require('fs'), path = require('path'); const L = require('../../lib'); const D = path.join(__dirname, '..', '..'); const B = __dirname;
const ANCHOS = [[320, 568], [360, 780], [375, 667], [390, 844], [393, 852], [402, 874], [414, 896], [430, 932], [440, 956]];
// la maqueta aprobada de las pestañas (mismo orden que armar10.js) + lo de esta carpeta
const BASE = { css: path.join(D, 'corredor.css'), js: path.join(D, 'corredor.js'), extra: ['vidrio.css', 'vidrio-espacios.css', 'vidrio-ayuda.css', 'vidrio-hojas.css', 'vidrio-hoja-fondo.css', 'vidrio-encabezado-390.css', 'vidrio-anillo.css', 'vidrio-anillo-centro.css', 'vidrio-fila-resaltada.css'].map(x => path.join(D, x)) };
const JS2 = ['hojas-detalle.js', 'ayuda.js', 'anillo-centro.js'].map(x => path.join(D, x));
const MIA = [process.env.BV_CSS || path.join(B, 'bienvenida.css')]; // BV_CSS: otro bienvenida.css (p. ej. el de antes de un arreglo, para ver fallar una prueba)
async function nuevo(br, w, h, th, conEnlace = true) {
  const ctx = await br.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 2, locale: 'es-CR', timezoneId: 'America/Costa_Rica', serviceWorkers: 'block' });
  await ctx.addInitScript(([th, en]) => { if (en) window.HC_RESPALDO = true; try { if (!localStorage.getItem('__mq')) { localStorage.setItem('__mq', '1'); } } catch (e) {} window.__mqTema = th; }, [th, conEnlace]);
  const pg = await ctx.newPage();
  pg._err = []; pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text()); }); pg.on('pageerror', e => pg._err.push(String(e)));
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
  await pg.goto(L.URL); await pg.waitForTimeout(1200);
  await pg.evaluate(th => { S.theme = th; applyTheme(); render(); }, th); await pg.waitForTimeout(400);
  return [ctx, pg];
}
// v: 'antes' (7.114 sin v8) | 'despues' (v8 de las pestañas + bienvenida.css [+ extra]) | 'pestanas' (solo lo aprobado de las pestañas)
async function maqueta(pg, v, extra = [], camino = process.env.BV_CAMINO || '') {
  if (v === 'antes') { await L.maqueta(pg, null); return; }
  await pg.evaluate(() => { const r = document.documentElement.dataset; r.fondo = 'brillo-de-noche-tambien-de-dia'; r.encabezado = 'titulo-grande-bajo-la-barra'; r.encabezadoEn = 'todas'; r.anillo = 'colores-de-noche'; });
  if (camino) await pg.evaluate(c => { document.documentElement.dataset.bienvenida = c; }, camino);
  await L.maqueta(pg, { css: BASE.css, js: BASE.js, extra: BASE.extra.concat(v === 'despues' ? MIA : []).concat(extra) });
  for (const j of JS2) await pg.addScriptTag({ content: fs.readFileSync(j, 'utf8') });
  if (v === 'despues' && fs.existsSync(path.join(B, 'bienvenida.js'))) await pg.addScriptTag({ content: fs.readFileSync(path.join(B, 'bienvenida.js'), 'utf8') });
  await pg.waitForTimeout(500);
}
const boton = (pg, n) => pg.getByRole('button', { name: n, exact: true }).first().click({ timeout: 4000 });
// llegar a un paso por el camino real (los nombres de los botones y los ids de lib.js, función vacio)
// paso: 0 bienvenida · 1 nombre · 2 debés · 3 pagás · 4 te llega · 5 semana · 6 horas
async function ir(pg, paso) {
  if (paso >= 1) { await boton(pg, 'Empezar'); await pg.waitForTimeout(700); }
  if (paso >= 2) { await boton(pg, 'Saltar'); await pg.waitForTimeout(700); }
  if (paso >= 3) { await pg.fill('#onbIn', '500000'); await boton(pg, 'Siguiente'); await pg.waitForTimeout(700); }
  if (paso >= 4) { await pg.fill('#onbIn', '50000'); await boton(pg, 'Siguiente'); await pg.waitForTimeout(700); }
  if (paso >= 5) { await pg.fill('#onbIn', '1450000'); await pg.fill('#onbDay', '24'); await boton(pg, 'Siguiente'); await pg.waitForTimeout(700); }
  if (paso >= 6) { await pg.click('[data-action=onb-hw] >> nth=0'); await boton(pg, 'Ver mis horas'); await pg.waitForTimeout(2600); }
}
// El recorrido: un teléfono por (versión, ancho, tema) pasa por todos los estados en orden, por el camino real (teclear y
// tocar con los nombres de los botones; nunca escribiendo en el DOM). cb(paso, estado) se llama en cada estado.
const NOMBRE_LARGO = 'MariaFernandaSolisQuesadaRojas'; // 30 letras sin espacio: el peor caso para que algo se salga
const blur = pg => pg.evaluate(() => { const a = document.activeElement; if (a && a.blur) a.blur(); });
async function recorrer(pg, cb, opc = {}) {
  const sig = async n => { await boton(pg, n); await pg.waitForTimeout(300); };
  const fin = async () => { await blur(pg); await pg.waitForTimeout(350); };
  await pg.waitForTimeout(1600); await cb(0, 'normal');
  if (opc.soloBienvenida) return;
  await boton(pg, 'Empezar'); await pg.waitForTimeout(800);
  await fin(); await cb(1, 'normal');
  await pg.focus('#onbName'); await pg.waitForTimeout(250); await cb(1, 'enfocado');
  await pg.fill('#onbName', NOMBRE_LARGO); await fin(); await cb(1, 'nombre-largo');
  await sig('Siguiente'); await pg.waitForTimeout(500);
  await fin(); await cb(2, 'normal');
  await pg.focus('#onbIn'); await pg.waitForTimeout(250); await cb(2, 'enfocado');
  await sig('Siguiente'); await fin(); await cb(2, 'vacio-tocado');
  await pg.fill('#onbIn', '1116220000'); await fin(); await cb(2, 'monto-largo');
  await sig('Siguiente'); await pg.waitForTimeout(500);
  await fin(); await cb(3, 'normal');
  await sig('Siguiente'); await fin(); await cb(3, 'vacio-tocado');
  await pg.fill('#onbIn', '1116220000'); await fin(); await cb(3, 'monto-largo');
  await pg.fill('#onbIn', '50000'); await sig('Siguiente'); await pg.waitForTimeout(500);
  await fin(); await cb(4, 'normal');
  await pg.focus('#onbIn'); await pg.waitForTimeout(250); await cb(4, 'enfocado');
  await sig('Siguiente'); await fin(); await cb(4, 'vacio-tocado');
  await pg.fill('#onbIn', '1450000'); await pg.fill('#onbDay', '32'); await sig('Siguiente'); await fin(); await cb(4, 'dia-mal');
  await pg.fill('#onbIn', '40000'); await pg.fill('#onbDay', '24'); await sig('Siguiente'); await fin(); await cb(4, 'aviso-pago');
  await pg.fill('#onbIn', '1116220000'); await pg.fill('#onbDay', '24'); await fin(); await cb(4, 'monto-largo');
  await pg.fill('#onbIn', '1450000'); await sig('Siguiente'); await pg.waitForTimeout(500);
  await fin(); await cb(5, 'normal');
  await sig('Ver mis horas'); await fin(); await cb(5, 'sin-elegir-tocado');
  await pg.click('[data-action=onb-hw-other]'); await pg.waitForTimeout(400); await pg.fill('#onbIn', '200'); await sig('Ver mis horas'); await fin(); await cb(5, 'otro-numero-mal');
  await pg.click('[data-action=onb-hw][data-h="40"]'); await pg.waitForTimeout(400); await fin(); await cb(5, 'elegida');
  await sig('Ver mis horas'); await pg.waitForTimeout(2600); await cb(6, 'nombre-y-monto-largos');
}
// el camino corto (el de lib.js, función vacio: «Saltar» y montos de siempre) hasta «Tus horas»
async function corto(pg, cb) {
  await pg.waitForTimeout(1600); await cb(0, 'sin-enlace');
  await ir(pg, 6); await cb(6, 'normal');
}
const NOMBRE = { 0: 'bienvenida', 1: 'nombre', 2: 'debes', 3: 'pagas', 4: 'te-llega', 5: 'semana', 6: 'horas' };
// varios teléfonos a la vez (cada uno su contexto)
async function enParalelo(tareas, n = 3) { const r = []; let i = 0; await Promise.all(Array.from({ length: n }, async () => { while (i < tareas.length) { const k = i++; r[k] = await tareas[k](); } })); return r; }
module.exports = { nuevo, maqueta, ir, recorrer, corto, NOMBRE, ANCHOS, boton, enParalelo, D, B, NOMBRE_LARGO };
