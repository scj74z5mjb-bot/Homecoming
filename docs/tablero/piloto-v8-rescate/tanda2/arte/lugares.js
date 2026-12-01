// Los lugares del inventario: cómo llegar a cada uno (toques reales) y qué zona contar. Lo usan inventario.js y armar.js.
const C = require('./comun'); const { L } = C;
const b = (pg, n) => pg.getByRole('button', { name: n, exact: true }).first().click({ timeout: 5000 });
const fin = async pg => { if (await pg.evaluate(() => typeof tourI === 'number' && tourI >= 0)) { await pg.evaluate(() => endTour()); await pg.waitForTimeout(500); } };
const bienv = async (pg, hasta) => { if (hasta === 0) return; await b(pg, 'Empezar'); await pg.waitForTimeout(800); await b(pg, 'Saltar'); await pg.waitForTimeout(800);
  await pg.fill('#onbIn', '500000'); await b(pg, 'Siguiente'); await pg.waitForTimeout(800); await pg.fill('#onbIn', '50000'); await b(pg, 'Siguiente'); await pg.waitForTimeout(800);
  await pg.fill('#onbIn', '1450000'); await pg.fill('#onbDay', '24'); await b(pg, 'Siguiente'); await pg.waitForTimeout(1000); if (hasta === 1) return;
  await pg.click('[data-action=onb-hw] >> nth=0'); await b(pg, 'Ver mis horas'); await pg.waitForTimeout(2800); };
// [clave del lugar, nombre que ve la persona, cómo se llega, datos ('nada' = sin ejemplo: bienvenida), paso, zona que se cuenta]
const LUG = [
  ['bienvenida', 'Bienvenida (la casa)', 'abrir la app por primera vez', 'nada', pg => bienv(pg, 0), '#view'],
  ['reloj', 'Pregunta «¿Cuántas horas trabajás?» (reloj de arena)', 'Empezar › Saltar › 3 preguntas › Siguiente', 'nada', pg => bienv(pg, 1), '#view'],
  ['puerta', 'Revelación de tus horas (puerta)', '… › elegir horas › «Ver mis horas»', 'nada', pg => bienv(pg, 2), '#view'],
  ['tab-hoy', 'Hoy (con plan)', 'pestaña Hoy', 'base', pg => C.tab(pg, 'today'), '#view'],
  ['tab-deudas', 'Deudas (con plan)', 'pestaña Deudas', 'base', pg => C.tab(pg, 'debts'), '#view'],
  ['tab-tu-plata', 'Tu plata', 'pestaña Tu plata', 'base', pg => C.tab(pg, 'savings'), '#view'],
  ['tab-progreso', 'Progreso (el tarrito ya no está, v7.111)', 'pestaña Progreso', 'base', pg => C.tab(pg, 'progress'), '#view'],
  ['hoy-vacio', 'Hoy sin deudas ni plan', 'estado vacío (bienvenida y «Quitar» la única deuda) › Hoy', 'vacio', pg => C.tab(pg, 'today'), '#view'],
  ['tarjeta-arma', 'Tarjeta «Armá tu plan» (sale sin plan)', 'estado vacío › Deudas', 'vacio', pg => C.tab(pg, 'debts'), '#view'],
  ['arma-paso0', 'Armá tu plan, primer paso', 'Deudas › «Revisar mi plan paso a paso»', 'base', async pg => { await C.tab(pg, 'debts'); await C.tq(pg, '#view [data-action=wiz-open]'); await pg.waitForTimeout(1500); }, '#view'],
  ['taza', 'Consejo después de pagar (taza)', 'Hoy › «Ya pagué» › «Anotar el pago» › volver a Hoy', 'base', async pg => { await C.tab(pg, 'today'); await C.tq(pg, '#view [data-action=pay]'); await pg.waitForTimeout(1600); await C.tq(pg, '#sheet.open [data-action=pay-confirm]'); await pg.waitForTimeout(3500); await pg.evaluate(() => { const e = document.getElementById('tipCard'); if (e) e.scrollIntoView({ block: 'center' }); }); await pg.waitForTimeout(600); }, '#view'],
  ['aviso-logro', 'Aviso «Logro nuevo» (tarrito chico)', 'sale solo al ganar un logro (acá: toast(t(\'ach_new\'), true), el mismo llamado de la app)', 'base', async pg => { await pg.addStyleTag({ content: '#toast{display:block!important}#toast.ach{display:flex!important}' }); await pg.evaluate(() => toast(t('ach_new', { name: t('ach_plan') }), true)); await pg.waitForTimeout(700); }, '#toast'],
  ['album', 'Tu álbum (stickers)', 'Progreso › «Tus logros ›»', 'base', async pg => { await C.tab(pg, 'progress'); await C.tq(pg, '#view [data-action=album]'); await pg.waitForTimeout(1800); }, '#sheet.open'],
  ['sticker', 'Un sticker de cerca', 'Progreso › «Tus logros ›» › tocar un sticker', 'base', async pg => { await C.tab(pg, 'progress'); await C.tq(pg, '#view [data-action=album]'); await pg.waitForTimeout(1800); await C.tq(pg, '#sheet.open .ach-slot.on'); await pg.waitForTimeout(1800); }, '#sheet.open'],
  ['recorrido', 'Recorrido (burbuja)', '«¿Cómo funciona esta pantalla?» (en la final, el «?»)', 'base', async pg => { await pg.evaluate(() => startTour('today')); await pg.waitForTimeout(3500); }, '#tour'],
  ['ajustes', 'Ajustes (llave)', 'el engranaje de arriba', 'base', async pg => { await C.tq(pg, '[data-action=settings]'); await pg.waitForTimeout(1600); }, 'body'],
  // pantallas completas que traen dibujo en el código y la 7.114 esconde (#sheet.full .card-art{display:none})
  ['full-pagos-mes', 'Pagos de este mes (calendar)', 'Hoy › «Ver los 3 pagos del mes ›»', 'base', async pg => { await C.tab(pg, 'today'); await C.tq(pg, '#view [data-action=month]'); await pg.waitForTimeout(1600); }, '#sheet.open'],
  ['full-total', 'Lo que debés, deuda por deuda (tendedero)', 'Deudas › «Ver deuda por deuda ›»', 'base', async pg => { await C.tab(pg, 'debts'); await C.tq(pg, '#view [data-action=total]'); await pg.waitForTimeout(1800); }, '#sheet.open'],
  ['full-entradas', 'Entradas y salidas (piggy)', 'Progreso › «Entradas y salidas ›»', 'base', async pg => { await C.tab(pg, 'progress'); await C.tq(pg, '#view [data-action=fund-log]'); await pg.waitForTimeout(1600); }, '#sheet.open'],
  ['full-deuda', 'Una deuda e historial (envelope)', 'Deudas › Tarjeta', 'base', async pg => { await C.tab(pg, 'debts'); await C.tq(pg, '#view [data-action=dhist][data-id=d1]'); await pg.waitForTimeout(1600); }, '#sheet.open'],
  ['full-ysi', '¿Y si…? (umbrella)', 'Deudas › «¿Y si…?»', 'base', async pg => { await C.tab(pg, 'debts'); await C.tq(pg, '#view [data-action=whatif]'); await pg.waitForTimeout(1600); }, '#sheet.open'],
  ['full-cuotas', 'Tus cuotas (cards)', 'ejemplo «cuotas» · Deudas › «Tus cuotas»', 'cuotas', async pg => { await C.tab(pg, 'debts'); await C.tq(pg, '#view [data-action=cuotas]'); await pg.waitForTimeout(1600); }, '#sheet.open'],
];
module.exports = { LUG, fin };
