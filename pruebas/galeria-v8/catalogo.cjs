// Galería de estados de la v8 · qué estados y qué vistas se fotografían.
// ESTADOS: datos fijos en datos/<id>.json (los hace hacer-datos.cjs; después se quedan quietos en git).
// VISTAS: cada hoja, pantalla, pestaña, paso y confirmación, con cómo abrirla y cuándo aplica.
// comprobar.cjs saca del código de la app la lista de hojas (function sh…), de pantallas (PANT), de pestañas y de campos de Ajustes (SET_F)
// y falla si alguna no está aquí (en una vista o en FUERA con su razón).

// ── Estados ────────────────────────────────────────────────────────────────────────────────────────────────
// vistas: 'datos' = todas las vistas de datos; o una lista de ids de vistas propias del estado.
// pedido: el estado que pidió la directora el 14 nov 07:50Z («no alcanza, con grupos y sin grupos guardados, sin datos, error, primer uso,
// con cuotas, con ahorro en 0, y fila mayor que el ingreso»); los demás salen del código (los 7 ejemplos de demoData, el idioma, la moneda).
const ESTADOS = [
  { id: 'primer-uso', nombre: 'Primer uso', que: 'Teléfono sin nada guardado: la bienvenida, sus cuatro preguntas, «Tus horas» y el recorrido al entrar.', pedido: 'primer uso', vistas: 'bienvenida' },
  { id: 'faltan-de-anotar', nombre: 'Recién llegado', que: 'Lo que queda al terminar la bienvenida: una sola deuda «Todas mis deudas» (Faltan de anotar), sin plan, sin lo básico.', vistas: 'datos' },
  { id: 'sin-datos', nombre: 'Sin datos', que: 'Terminó la bienvenida y quitó la única deuda: sin deudas, sin gastos del año, ahorro en 0.', pedido: 'sin datos', vistas: 'datos' },
  { id: 'base', nombre: 'Ejemplo de siempre, sin grupos guardados', que: 'Los datos de ejemplo de la app (3 deudas, gastos del año y ahorro), sin grupos guardados; las funciones de presupuesto están disponibles para todos.', pedido: 'sin grupos guardados', vistas: 'datos' },
  { id: 'pro', nombre: 'Con grupos', que: 'El ejemplo de siempre con cinco grupos con monto, 11 gastos anotados en noviembre y el salario por quincena.', pedido: 'con grupos', vistas: 'datos' },
  { id: 'mas-tarde', nombre: 'Aumento que atrasa', que: 'Con el aumento el plan termina después: datos de mas_tarde_colones de la referencia H9.', vistas: 'datos' },
  { id: 'no-alcanza', nombre: 'No alcanza', que: 'Ejemplo «tight» de la app: lo que te llega al mes no cubre lo básico más las deudas («No alcanza por …» en Hoy y Tu plata); sin ahorro ni gastos del año.', pedido: 'no alcanza', vistas: 'datos' },
  { id: 'cuotas', nombre: 'Con compras a cuotas', que: 'Ejemplo «cuotas»: una tarjeta y cuatro compras a cuotas; una hace su última cuota este mes.', pedido: 'con cuotas', vistas: 'datos' },
  { id: 'ahorro-0', nombre: 'Ahorro en 0', que: 'El ejemplo de siempre con el ahorro de emergencia en 0, sin ahorro al mes y sin movimientos.', pedido: 'con ahorro en 0', vistas: 'datos' },
  { id: 'fila-mayor', nombre: 'Fila mayor que el ingreso', que: 'El ejemplo de siempre con lo básico (₡1,600,000) más alto que lo que le llega al mes (₡1,450,000).', pedido: 'fila mayor que el ingreso', vistas: 'datos' },
  { id: 'terminadas', nombre: 'Deudas terminadas', que: 'El ejemplo de siempre con las tres deudas en 0: de vuelta en casa.', vistas: 'datos' },
  { id: 'ingles', nombre: 'En inglés', que: 'El ejemplo de siempre con la app en inglés.', vistas: 'datos' },
  { id: 'dolares', nombre: 'En dólares', que: 'El ejemplo de siempre en dólares (montos ÷ 500, con céntimos).', vistas: 'datos' },
  { id: 'hipoteca', nombre: 'Montos grandes (casa)', que: 'Ejemplo «house»: hipoteca de ₡38,5 millones, cinco deudas, un microcrédito al 51,5 %.', vistas: 'datos' },
  { id: 'muchas-deudas', nombre: 'Montos pequeños, cinco deudas', que: 'Ejemplo «small»: cinco deudas pequeñas, una al 0 %.', vistas: 'datos' },
  { id: 'cuatro-deudas', nombre: 'Cuatro deudas, una al 0 %', que: 'Ejemplo «cards»: una tarjeta grande al 36 % y un préstamo familiar al 0 %.', vistas: 'datos' },
  { id: 'dos-caminos', nombre: 'Dos caminos distintos', que: 'Ejemplo «split»: con la más pequeña cae primero una deuda; con la más cara, otra.', vistas: 'datos' },
  { id: 'error-no-guarda', nombre: 'Error: el teléfono no guarda', que: 'El ejemplo de siempre con el guardado roto (localStorage lleno): lo que dice la app al guardar.', pedido: 'error', vistas: ['err-guardar-ahorro', 'err-guardar-pago'], avisos: true },
  { id: 'error-datos-rotos', nombre: 'Error: datos rotos', que: 'Lo guardado en el teléfono no se puede leer (JSON cortado): lo que la app muestra al abrir.', pedido: 'error', vistas: ['al-abrir'] },
];

// ── Vistas ────────────────────────────────────────────────────────────────────────────────────────────────
// js: lo que se corre en la página para abrirla (después de reiniciar en la pestaña «en»).
// pasos(pg, h): para lo que necesita toques. Devuelve true si llegó, { no: 'razón' } si con estos datos no existe (no es falla), o un texto con lo que falló.
// aplica: condición sobre los datos (en la página). Si aplica y no se abre, es FALLA; si no aplica, «no aplica» con su razón.
// espera: qué tiene que quedar abierto ('hoja', 'ajustes', 'arma-tu-plan', 'confirmacion', 'pestaña', 'recorrido', 'bienvenida').
// cubre: qué funciones o pantallas del código fotografía (para comprobar.cjs).
const D0 = 'S.debts.find(d=>d.balance>.005)';
const V = [];
const pest = (id, nombre) => V.push({ id: 'pest-' + id, grupo: 'Pestañas', nombre, en: id, js: '', espera: 'pestaña', idEs: 'pestaña:' + id, cubre: ['tab:' + id] });
pest('today', 'Hoy'); pest('debts', 'Deudas'); pest('savings', 'Tu plata'); pest('progress', 'Progreso');

const hoja = (id, nombre, js, o = {}) => V.push(Object.assign({ id, grupo: o.grupo || 'Hojas y pantallas', nombre, en: o.en || 'today', js, espera: o.espera || 'hoja', cubre: o.cubre || [] }, o));
// «Anotar» de la barra (6v8.1 fila 26)
hoja('anotar', '«¿Qué querés anotar?» (Anotar, en la barra)', "document.querySelector('nav [data-lg-anotar]').click()", { cubre: ['anotar'] });
// Hoy
hoja('month', 'Pagos de este mes', 'shMonth()', { aplica: 'monthPayments().length>0', cubre: ['shMonth', 'pant:month'] });
hoja('total', 'Lo que debés, deuda por deuda', 'shTotal()', { aplica: D0, cubre: ['shTotal', 'pant:total'] });
hoja('perday', 'Por día', 'shPerDay()', { aplica: 'S.essentials>0&&dayAmount()>0', cubre: ['shPerDay'] });
hoja('move', 'Qué podés mover', 'shMove()', { cubre: ['shMove'] });
hoja('ess', 'Lo básico', 'shEss()', { cubre: ['shEss'] });
hoja('way', 'Cuánto llevás del camino', 'shWay()', { cubre: ['shWay'] });
// «Ya pagué» como lo abre la app: todo botón data-action="pay" lleva data-amount (y a veces data-mes); sin monto la foto salía con el campo vacío,
// que la app no muestra (Diseño, 23 nov). PAGO(id) toma el botón de esa deuda en la pantalla; si no hay, abre sin monto como antes.
const PAGO = id => `(id=>{const b=document.querySelector('#view [data-action="pay"][data-id="'+id+'"]');shPay(id,b?b.dataset.amount:undefined,b?b.dataset.mes:undefined)})(${id})`;
hoja('pay', 'Ya pagué (la deuda que sigue)', "(b=>shPay(b.dataset.id,b.dataset.amount,b.dataset.mes))(document.querySelector('#view [data-action=\"pay\"]'))", { aplica: D0, cubre: ['shPay'] });
hoja('pay-tarjeta', 'Ya pagué una tarjeta', PAGO("S.debts.find(d=>d.balance>.005&&d.type==='card').id"), { en: 'debts', aplica: "S.debts.some(d=>d.balance>.005&&d.type==='card')" });
hoja('pay-cuotas', 'Ya pagué una compra a cuotas', PAGO("S.debts.find(d=>d.balance>.005&&d.type==='cuotas').id"), { en: 'debts', aplica: "S.debts.some(d=>d.balance>.005&&d.type==='cuotas')" });
hoja('payall', '«¿Pagaste todo lo de … este mes?» (Ya pagué con menos del pago del mes)', '', { cubre: ['shPayAll'],
  // payAsk (app): pregunta si lo anotado está entre el mínimo y el pago del plan de este mes; se anota el plan menos ₡1 en la deuda que recibe lo de más
  aplica: "monthPayments().some(r=>!r.paid&&!r.d.gone&&r.d.type!=='cuotas'&&r.plan-r.d.min>=2)",
  pasos: async (pg) => {
    const v = await pg.evaluate(() => { const r = monthPayments().find(r => !r.paid && !r.d.gone && r.d.type !== 'cuotas' && r.plan - r.d.min >= 2); shPay(r.d.id); return Math.round(r.plan) - 1; });
    await pg.waitForTimeout(300); const f = await pg.$('#pTotal'); if (!f) return 'sin campo pTotal'; await f.fill(String(v)); await pg.waitForTimeout(150);
    const b = await pg.$('#sheet.open [data-action=pay-confirm]'); if (!b) return 'sin botón pay-confirm'; await b.click(); await pg.waitForTimeout(500);
    return await pg.evaluate(() => !!document.querySelector('#paCajitas') || 'no salió la pregunta (pa_q)');
  } });
hoja('yp', '«¿Ya pagaste?» (las filas del mes)', 'shYp()', { aplica: 'typeof ypRows==="function"&&ypRows().rows.length>0', cubre: ['shYp'] });
hoja('extra', 'Anotar un pago extra', 'shExtra()', { aplica: D0, cubre: ['shExtra'] });
hoja('whatif', '¿Y si…?', 'shWhatIf()', { cubre: ['shWhatIf', 'pant:whatif'] });
hoja('wi-late', '¿Y si…? › Me entra más: Terminás después', 'shWhatIf("raise")', {
  aplica: "S.salary>0&&simulate(S.debts,S.budget+Math.floor(S.salary*0.02/2),S.method).months>simulate(S.debts,S.budget,S.method).months",
  pasos: async pg => {
    const f = await pg.$('#wAmt'); if (!f) return 'sin campo de porcentaje'; await f.fill('2'); await pg.waitForTimeout(400);
    return await pg.evaluate(() => { const g = document.querySelector('#wRes .ys-g'); return g && g.querySelector('.eyebrow')?.textContent === t('wi_later') || 'no sale «Terminás después» con 2 %'; });
  } });
hoja('cal', 'Recordármelo en el calendario', 'shCal()', { cubre: ['shCal'] });
hoja('inst', 'Instalar la app', 'shInst()', { cubre: ['shInst'] });
// Deudas
hoja('debt-1', 'Una deuda (la primera)', 'shDebt(S.debts[0].id)', { en: 'debts', aplica: 'S.debts.length>0', cubre: ['shDebt', 'pant:debt'] });
hoja('debt-new', 'Nueva deuda (+ Agregar una deuda)', 'shDebt()', { en: 'debts' });
hoja('debt-tarjeta', 'Una deuda: tarjeta', "shDebt(S.debts.find(d=>d.type==='card').id)", { en: 'debts', aplica: "S.debts.some(d=>d.type==='card')" });
hoja('debt-poliza', 'Una deuda: préstamo con póliza', "shDebt(S.debts.find(d=>d.type==='loan'&&d.ins>0).id)", { en: 'debts', aplica: "S.debts.some(d=>d.type==='loan'&&d.ins>0)" });
hoja('debt-cuotas', 'Una deuda: compra a cuotas', "shDebt(S.debts.find(d=>d.type==='cuotas').id)", { en: 'debts', aplica: "S.debts.some(d=>d.type==='cuotas')" });
hoja('hist', 'Historial de pagos de una deuda', 'shHist(S.payments.length?S.payments[S.payments.length-1].debt:S.debts[0].id)', { en: 'debts', aplica: 'S.debts.length>0', cubre: ['shHist', 'pant:hist'] });
hoja('dcol', 'Color de una deuda', 'shDCol(S.debts[0].id)', { en: 'debts', aplica: 'S.debts.length>0', cubre: ['shDCol'] });
hoja('cuotas', 'Tus cuotas', 'shCuotas()', { en: 'debts', aplica: "S.debts.some(d=>d.type==='cuotas')", cubre: ['shCuotas', 'pant:cuotas'] });
hoja('budget', 'Cuánto pago al mes', 'shBudget()', { en: 'debts', cubre: ['shBudget'] });
hoja('pays', 'Tus pagos (los anotados)', 'shPays()', { en: 'debts', aplica: 'paysSorted().length>0', cubre: ['shPays', 'pant:pays'] });
hoja('why', '¿Cuál me conviene? (bola de nieve o avalancha)', 'shWhy()', { en: 'debts', cubre: ['shWhy'] });
// Tu plata
hoja('ing', 'Lo que te llega al mes', 'shIng(false)', { en: 'savings', cubre: ['shIng', 'pant:ing', 'set:sal'] });
hoja('tpbg', 'Lo básico hasta tu día de pago', 'document.querySelector("#view [data-action=ess]").click()', { en: 'savings', aplica: 'pfReady()', idEs: 'hoja:tpbg' });
hoja('yrlist', 'Gastos del año', 'shYrList()', { en: 'savings', cubre: ['shYrList', 'pant:yrlist'] });
hoja('yearly-view', 'Un gasto del año', 'shYearlyView(S.yearly[0].id)', { en: 'savings', aplica: 'S.yearly.length>0', cubre: ['shYearlyView', 'pant:yv'] });
// «¿De cuál … es este pago?» sale solo en la gracia de un cobro (yrInGraceToday, 6t.2 b): la app la abre al tocar «Ya lo pagué» en los 2 meses
// después del mes del cobro. Con el reloj de la galería (11 nov) ningún gasto de los datos está en su gracia, y abrirla con código mostraba
// «El que pasó · Dic. 2025» fuera de ella (Revisión, 25 nov, G2). Se pone el cobro del primer gasto en octubre (sin guardar la galería otra vez:
// solo en esta vista) y se toca «Ya lo pagué» como la persona.
hoja('yearly-which', '¿De cuál año es este pago? (gasto del año)', '', { en: 'savings', aplica: 'S.yearly.some(y=>!y.once)', cubre: ['shYearlyWhich'], pasos: async (pg) => {
  const id = await pg.evaluate(() => { const y = S.yearly.find(y => !y.once); y.month = 10; delete y.paid; delete y.next; save(true); render(true); shYearlyView(y.id); return yrInGraceToday(y) ? y.id : null; });
  if (!id) return 'el gasto no quedó en su gracia';
  await pg.waitForTimeout(400);
  const b = await pg.$(`#sheet.open [data-action=yearly-paid][data-id="${id}"]`); if (!b) return 'sin «Ya lo pagué» en la hoja del gasto';
  await b.click(); await pg.waitForTimeout(500);
  return await pg.evaluate(() => !!document.querySelector('#sheet.open [data-action=yearly-which-pick]') || 'no salió «¿De cuál … es este pago?»');
} });
// «¿Es otro pago?» sale solo con un pago del cobro anterior ya anotado y fuera de la gracia (case 'yearly-paid', 6t.6 C); sin él la foto decía
// «dic. null» (Revisión, 25 nov). Se anota ese pago (y.paid el día 1 del mes del cobro anterior), y se toca «Ya lo pagué» como la persona.
const YR_OTRO = 'S.yearly.find(y=>!y.once&&!yrInGraceToday(y))';
hoja('yearly-again', 'Volver a pagar un gasto del año', '', { en: 'savings', aplica: YR_OTRO, cubre: ['shYearlyAgain'], pasos: async (pg) => {
  const id = await pg.evaluate(q => { const y = eval(q); y.paid = (yrNextYear(y) - 1) + '-' + String(y.month).padStart(2, '0') + '-01'; delete y.next; save(true); render(true); shYearlyView(y.id); return y.id; }, YR_OTRO);
  await pg.waitForTimeout(400);
  const b = await pg.$(`#sheet.open [data-action=yearly-paid][data-id="${id}"]`); if (!b) return 'sin «Ya lo pagué» en la hoja del gasto';
  await b.click(); await pg.waitForTimeout(500);
  return await pg.evaluate(() => { const q = document.querySelector('#sheet.open .yv-aq'); return !q ? 'no salió «¿Es otro pago?»' : /null|undefined|NaN/.test(q.textContent) ? 'la pregunta dice: ' + q.textContent : true; });
} });
hoja('yearly-edit', 'Cambiar un gasto del año', 'shYearly(S.yearly[0].id)', { en: 'savings', aplica: 'S.yearly.length>0', cubre: ['shYearly'] });
hoja('yearly-new', 'Agregar un gasto del año', "shYearly('')", { en: 'savings' });
// Grupos y presupuesto para todos (shPro, la hoja vieja del PRO, va en FUERA).
hoja('bgsplit', 'Cuánto va a cada grupo', 'shBgSplit()', { en: 'savings', aplica: 'pfReady()', cubre: ['shBgSplit', 'pant:bgsplit'] });
hoja('bgcolor', 'Color y emoji de un grupo', 'shBgSplit();shBgColor(bgDraft[0].id)', { en: 'savings', aplica: 'pfReady()', cubre: ['shBgColor'] });
hoja('bggroup', 'Un grupo (Casa)', "shBgGroup('casa')", { en: 'savings', aplica: 'bgState().ok', cubre: ['shBgGroup', 'pant:bg'] });
hoja('bglist', 'Gastos anotados', "shBgList('all')", { en: 'savings', aplica: 'S.pro&&S.pro.g&&S.pro.g.length>0', cubre: ['shBgList', 'pant:bgl'] });
hoja('bglist-grupo', 'Gastos anotados de un grupo («Otros»)', "shBgList('otros')", { en: 'savings', aplica: "S.pro&&S.pro.g&&S.pro.g.some(x=>x.k==='otros')" }); // Tu plata › un grupo
hoja('gasto', 'Un gasto anotado', 'shGasto(S.pro.g[0].id)', { en: 'savings', aplica: 'S.pro&&S.pro.g&&S.pro.g.length>0', cubre: ['shGasto'] });
hoja('hand', 'Anotar un gasto a mano', 'shHand()', { en: 'savings', aplica: 'proOn()', cubre: ['shHand'] });
hoja('quin', 'La quincena', 'shQuin()', { en: 'savings', aplica: '!!proQuin()', cubre: ['shQuin'] });
// Progreso
hoja('fundlog', 'Entradas y salidas del ahorro', 'shFundLog()', { en: 'progress', cubre: ['shFundLog', 'pant:fundlog'] });
hoja('fund-add', 'Agregué a mi ahorro', "shFund('add')", { en: 'progress', cubre: ['shFund'] });
hoja('fund-use', 'Usé mi ahorro', "shFund('use')", { en: 'progress' });
hoja('ahorrar', '¿Querés ahorrar? Acá te ayudo', 'shAhorrar()', { en: 'progress', cubre: ['shAhorrar', 'pant:ahorrar'] });
hoja('savnext', 'Siguiente paso del ahorro', 'shSavNext()', { en: 'progress', aplica: 'S.essentials>0', cubre: ['shSavNext'] }); // la fila «Siguiente paso» solo sale con lo básico > 0 (fundProgHTML; Revisión, 25 nov, G4)
hoja('int', 'Intereses', 'shInt()', { en: 'progress', cubre: ['shInt', 'pant:intereses'] });
// el álbum y el sticker de cerca salieron de la beta (spec 6v8.85, Wil 25 nov 14:50:17Z): van en FUERA
// Ajustes (pantalla) y sus hojas
hoja('settings', 'Ajustes', 'shSettings()', { grupo: 'Ajustes', espera: 'ajustes', cubre: ['shSettings', 'pant:settings'] });
// 6v8.40 (fila 45): Ajustes ya no tiene grupos que se abren; «Tus números a la vista» arriba y tres pantallas propias. settings-todo salió
for (const [k, n] of [['app', 'Preferencias'], ['datos', 'Tus datos'], ['ayuda', 'Ayuda']])
  hoja('settings-' + k, 'Ajustes › ' + n, '', { grupo: 'Ajustes', cubre: ['settings:' + k], pasos: async (pg) => {
    await pg.evaluate(() => shSettings()); await pg.waitForTimeout(400);
    const b = await pg.$(`#view [data-g="${k}"] .reac-ir`); if (!b) return 'no está la fila de ' + n + ' en Ajustes';
    await b.click(); await pg.waitForTimeout(500); return true; } });
hoja('viene48', 'Ajustes › Lo que viene abierto', 'shSettings();document.querySelector(".viene48-b").click()', { grupo: 'Ajustes', espera: 'ajustes', pasos: async pg => {
  return await pg.evaluate(() => document.querySelector('.viene48-b')?.getAttribute('aria-expanded') === 'true' || 'Lo que viene no quedó abierto');
} });
for (const [k, n] of [['name', 'Tu nombre'], ['hrs', 'Horas de trabajo'], ['ess', 'Lo básico (Ajustes)'], ['pay', 'Día de pago'], ['fund', 'Ahorro al mes'], ['lang', 'Idioma'], ['theme', 'Tema']])
  hoja('set-' + k, 'Ajustes › ' + n, `shSettings();shSetField('${k}')`, { grupo: 'Ajustes', cubre: ['set:' + k].concat(k === 'name' ? ['shSetField'] : []) });
hoja('currency', 'Ajustes › Moneda', 'shSettings();shCurrency()', { grupo: 'Ajustes', cubre: ['shCurrency'] });
hoja('more', 'Ajustes › Más', 'shSettings();shMore()', { grupo: 'Ajustes', cubre: ['shMore', 'pant:more'] });
hoja('fb', 'Ajustes › Contanos (beta)', 'shSettings();shFb()', { grupo: 'Ajustes', aplica: 'typeof BETA!=="undefined"&&!!BETA', cubre: ['shFb'] });
// Confirmaciones
hoja('conf-quitar', 'Confirmación: quitar una deuda', 'debtRemove(S.debts[0].id)', { grupo: 'Confirmaciones', en: 'debts', espera: 'confirmacion', aplica: 'S.debts.length>0' });
hoja('conf-borrar', 'Confirmación: borrar todo', "ask(t('reset_confirm'),t('erase'))", { grupo: 'Confirmaciones', espera: 'confirmacion' });
hoja('conf-salir', 'Confirmación: ¿salir sin guardar? (Ajustes)', '', { grupo: 'Confirmaciones', espera: 'confirmacion', pasos: async (pg) => {
  await pg.evaluate(() => { shSettings(); shSetField('ess'); }); await pg.waitForTimeout(400);
  const f = await pg.$('#sheet.open input'); if (!f) return 'la hoja de lo básico no tiene campo'; await f.fill('987654'); await pg.waitForTimeout(150);
  const b = await pg.$('#sheet.open [data-action=set-back]'); if (!b) return 'sin «Atrás» (set-back)'; await b.click(); await pg.waitForTimeout(500);
  return await pg.evaluate(() => !!document.querySelector('#confirm.open') || 'no salió la confirmación');
} });
// Campos con error
const escribir = async (pg, sel, val) => { const f = await pg.$(sel); if (!f) return false; await f.fill(String(val)); await pg.waitForTimeout(150); return true; };
hoja('err-fund-de-mas', 'Error: «Usé mi ahorro» con más de lo que hay', '', { grupo: 'Errores de campo', en: 'progress', aplica: 'S.fund.balance>0', pasos: async (pg) => {
  await pg.evaluate(() => shFund('use')); await pg.waitForTimeout(300);
  const v = await pg.evaluate(() => Math.ceil(S.fund.balance + 1000)); if (!await escribir(pg, '#fAmt', v)) return 'sin campo fAmt';
  await pg.waitForTimeout(300); /* la app puede avisar al escribir y apagar «Guardar»; si no, se toca */
  if (!await pg.evaluate(() => !!(document.querySelector('#fErr') || {}).textContent)) { const b = await pg.$('#sheet.open [data-action=fund-save]'); if (!b) return 'sin botón fund-save'; await b.click({ timeout: 3000 }).catch(() => {}); await pg.waitForTimeout(400); }
  return await pg.evaluate(() => !!(document.querySelector('#fErr') || {}).textContent || 'no salió el error (fErr)');
} });
hoja('err-cuotas-de-mas', 'Error: «Ya pagué» de una compra a cuotas con más de su saldo', '', { grupo: 'Errores de campo', aplica: "S.debts.some(d=>d.balance>.005&&d.type==='cuotas')", pasos: async (pg) => {
  const v = await pg.evaluate(() => { const d = S.debts.find(d => d.balance > .005 && d.type === 'cuotas'); shPay(d.id); return Math.ceil(d.balance + 50000); }); await pg.waitForTimeout(300);
  if (!await escribir(pg, '#pTotal', v)) return 'sin campo pTotal';
  const b = await pg.$('#sheet.open [data-action=pay-confirm]'); if (!b) return 'sin botón pay-confirm'; await b.click(); await pg.waitForTimeout(400);
  return await pg.evaluate(() => !!(document.querySelector('#pWarn') || {}).textContent || 'no salió el aviso (pWarn)');
} });
hoja('err-extra-de-mas', 'Error: «Anotar un pago extra» con más del saldo', '', { grupo: 'Errores de campo', aplica: D0, pasos: async (pg) => {
  await pg.evaluate(() => shExtra()); await pg.waitForTimeout(300);
  const f = await pg.$('#sheet.open input[data-amt]'); if (!f) return 'sin campo de monto'; await f.fill(String(await pg.evaluate(() => Math.ceil(S.debts.reduce((a, d) => a + d.balance, 0) + 100000))));
  await pg.waitForTimeout(400); /* con más de lo que se debe en total, la app avisa y apaga el botón (extraConfirm, 6aa.2) */
  /* desde 6v8.78 «Aviso hasta contestar» (Wil 25 nov 04:44:44Z) el aviso sale al contestar «¿De dónde salió esta plata?»; «De otro lado» es lo de antes (Revisión, K141) */
  const o = await pg.$('#sheet.open #xFromSeg [data-v=otro]'); if (o && await o.isVisible()) { await o.click(); await pg.waitForTimeout(300); }
  return await pg.evaluate(() => !!document.querySelector('#sheet.open .warn') || 'no salió el aviso (.warn)');
} });

// Q54 (6v8.54): una deuda nueva que ya venció, hasta «Empezar mi plan» por el camino de la persona.
hoja('q54', '¿Ya pagaste? al terminar Armá tu plan', '', { grupo: 'Armá tu plan', aplica: 'S.debts.length>0', idEs: 'hoja:q54', cubre: ['wizOpen'], pasos: async (pg) => {
  await pg.evaluate(() => wizOpen()); await pg.waitForTimeout(400);
  await pg.click('#view [data-action=wiz-next]'); await pg.waitForTimeout(300);
  await pg.fill('#wName', 'Deuda que venció'); await pg.fill('#wBal', '100000'); await pg.fill('#wApr', '24'); await pg.fill('#wMin', '10000'); await pg.selectOption('#wDue', '5');
  await pg.click('[data-action=wiz-add]'); await pg.waitForTimeout(300);
  for (let k = 0; k < 8 && await pg.evaluate(() => wiz && wiz.step !== 5); k++) {
    const r = await pg.evaluate(() => { const b = [...document.querySelectorAll('#view [data-action=wiz-next], #view [data-action=wiz-choose]')].find(x => x.checkVisibility()); if (!b) return false; b.click(); return true; });
    if (!r) return 'no se pudo avanzar Armá tu plan'; await pg.waitForTimeout(450);
  }
  await pg.click('[data-action=wiz-finish]'); await pg.waitForTimeout(500);
  return await pg.evaluate(() => !!document.querySelector('#sheet.open [data-q54]') || 'no salió Q54 al terminar');
} });

// Armá tu plan: cada paso, tocando «Siguiente» con los datos que ya hay
for (let i = 0; i <= 6; i++) V.push({ id: 'wiz-' + i, centinela: i === 6, /* 0 a 5: el más largo visto (14 nov) llega al paso 5 («Así arrancás»); 6 es centinela */ grupo: 'Armá tu plan', nombre: 'Armá tu plan, paso ' + i, en: 'today', espera: 'arma-tu-plan', idEs: 'arma-tu-plan:' + i, cubre: i ? [] : ['wizOpen'],
  pasos: async (pg) => {
    await pg.evaluate(() => wizOpen()); await pg.waitForTimeout(500);
    // se toca «Siguiente» hasta llegar al paso i; con algunos datos la app se salta un paso (con cuotas o deudas terminadas, del 3 al 5)
    for (let k = 0; k < 9; k++) {
      const ya = await pg.evaluate(i => !wiz ? 'Armá tu plan se cerró' : wiz.step === i ? true : wiz.step > i ? { no: 'con estos datos Armá tu plan se salta este paso (llega al ' + wiz.step + ')' } : false, i);
      if (ya !== false) return ya;
      const r = await pg.evaluate(() => { if (!wiz) return 'Armá tu plan se cerró'; const vis = q => [...document.querySelectorAll('#view [data-action=' + q + ']')].find(x => x.checkVisibility()); const b = vis('wiz-next') || vis('wiz-choose') || vis('wiz-finish'); if (!b) return { no: 'Armá tu plan se queda en este paso sin botón para seguir (con deudas en cero: «no hay plan que armar»)' }; if (b.dataset.action === 'wiz-finish') return { no: 'Armá tu plan tiene menos pasos con estos datos' }; window.__antes = wiz.step; b.click(); return true; });
      if (r !== true) return r; await pg.waitForTimeout(600);
      // se mira después de esperar: «Siguiente» con un error deja el mismo paso (con «Anotá al menos una deuda.» a la vista)
      const sigue = await pg.evaluate(() => { if (!wiz) return 'Armá tu plan se cerró'; const er = document.querySelector('#wErr'); const msj = er ? er.textContent.trim() : '';
        return wiz.step === window.__antes ? { no: 'Armá tu plan no pasa del paso ' + wiz.step + ' con estos datos' + (msj ? ' («' + msj + '»)' : '') } : true; });
      if (sigue !== true) return sigue;
    }
    return 'Armá tu plan no llegó al paso ' + i + ' en 9 toques';
  } });
V.push({ id: 'wiz-err', grupo: 'Armá tu plan', nombre: 'Armá tu plan, error: «Guardar y agregar otra» sin datos', en: 'today', espera: 'arma-tu-plan', idEs: 'arma-tu-plan:1:error', mirar: '#wErr', pasos: async (pg) => {
  await pg.evaluate(() => wizOpen()); await pg.waitForTimeout(500);
  const n = await pg.$('#view [data-action=wiz-next]'); if (!n) return 'sin «Empezar»'; await n.click(); await pg.waitForTimeout(600);
  const b = await pg.$('#view [data-action=wiz-add]'); if (!b) return 'sin «Guardar y agregar otra»'; await b.click(); await pg.waitForTimeout(400);
  return await pg.evaluate(() => !!(document.querySelector('#wErr') || {}).textContent || 'no salió el error (wErr)');
} });

// Recorridos por pestaña y el de los grupos: cada paso
// n = los pasos que mide hoy; el último es centinela y pide cerrar. Tu plata puede continuar con el paso de los grupos.
for (const [tb, nm, n] of [['today', 'Hoy', 5], ['debts', 'Deudas', 3], ['savings', 'Tu plata', 3], ['progress', 'Progreso', 4] /* 6v8.85: sin el paso «Tu álbum» */, ['pro', 'los grupos', 1]])
  for (let i = 1; i <= n + (tb === 'savings' ? 2 : 1); i++) V.push({ id: `tour-${tb}-${i}`, centinela: tb === 'savings' ? i === n + 2 : i === n + 1, grupo: 'Recorridos', nombre: `Recorrido de ${nm}, paso ${i}`, en: 'today', espera: 'recorrido',
    // Tu plata puede continuar con el paso de los grupos (pro:0); es una función de todos, no una versión paga.
    idEs: tb === 'savings' && i === 3 ? /^recorrido:(savings:2|pro:0)$/ : tb === 'savings' && i === 4 ? /^recorrido:(savings:3|pro:0)$/ : new RegExp(`^recorrido:${tb}:${i - 1}$`), cubre: i === 1 ? ['tour:' + tb] : [],
    pasos: async (pg) => {
      await pg.evaluate(tb => startTour(tb), tb); await pg.waitForTimeout(900);
      for (let k = 1; k < i; k++) {
        const r = await pg.evaluate(() => { if (!(typeof tourI === 'number' && tourI >= 0)) return { no: 'el recorrido tiene menos pasos con estos datos' }; const b = [...document.querySelectorAll('[data-action=tour-next]')].find(x => x.checkVisibility()); if (!b) return 'sin «Siguiente»'; b.click(); return true; });
        if (r !== true) return r; await pg.waitForTimeout(1000);
      }
      if (tb === 'savings' && i === 4) {
        // sin grupos listos el recorrido de Tu plata termina en su paso 3 (Constructor, al unir: antes salía como falla)
        if (await pg.evaluate(() => !(typeof tourI === 'number' && tourI >= 0))) return { no: 'el recorrido de Tu plata termina en 3 pasos con estos datos' };
        return await pg.evaluate(() => { const txt = document.body.innerText; return txt.includes(t('pro_t1_t')) && txt.includes(t('rec_pro_b')) || 'el paso de Tu plata no muestra el recorrido de los grupos'; });
      }
      if (tb === 'savings' && i === 5) {
        return await pg.evaluate(() => !(typeof tourI === 'number' && tourI >= 0)) ? { no: 'el recorrido de los grupos se cierra al terminar' } : 'el recorrido no se cierra después del paso de los grupos';
      }
      return await pg.evaluate(() => (typeof tourI === 'number' && tourI >= 0) || { no: 'el recorrido tiene menos pasos con estos datos (o ninguno)' });
    } });

// Bienvenida (solo en «Primer uso»): cada pantalla, en orden, con los toques reales
const BIENVENIDA = [
  ['bv-inicio', 'Bienvenida: inicio', []],
  ['bv-nombre', 'Bienvenida: tu nombre', ['b:Empezar']],
  ['bv-deuda', 'Bienvenida: ¿cuánto debés?', ['b:Empezar', 'b:Saltar']],
  ['bv-deuda-err', 'Bienvenida: ¿cuánto debés?, error sin monto', ['b:Empezar', 'b:Saltar', 'b:Siguiente']],
  ['bv-pago', 'Bienvenida: ¿cuánto pagás al mes?', ['b:Empezar', 'b:Saltar', 'f:#onbIn=500000', 'b:Siguiente']],
  ['bv-ingreso', 'Bienvenida: ¿cuánto te llega?', ['b:Empezar', 'b:Saltar', 'f:#onbIn=500000', 'b:Siguiente', 'f:#onbIn=50000', 'b:Siguiente']],
  ['bv-semana', 'Bienvenida: tu semana de trabajo', ['b:Empezar', 'b:Saltar', 'f:#onbIn=500000', 'b:Siguiente', 'f:#onbIn=50000', 'b:Siguiente', 'f:#onbIn=1450000', 'f:#onbDay=24', 'b:Siguiente']],
  ['bv-horas-1', 'Bienvenida: Tus horas, página 1', ['b:Empezar', 'b:Saltar', 'f:#onbIn=500000', 'b:Siguiente', 'f:#onbIn=50000', 'b:Siguiente', 'f:#onbIn=1450000', 'f:#onbDay=24', 'b:Siguiente', 'c:[data-action=onb-hw]', 'b:Ver mis horas', 'w:2500']],
  ['bv-horas-2', 'Bienvenida: Tus horas, página 2', ['b:Empezar', 'b:Saltar', 'f:#onbIn=500000', 'b:Siguiente', 'f:#onbIn=50000', 'b:Siguiente', 'f:#onbIn=1450000', 'f:#onbDay=24', 'b:Siguiente', 'c:[data-action=onb-hw]', 'b:Ver mis horas', 'w:2500', 'c:[data-action=th-sig]', 'w:2500']],
  ['bv-entrar', 'Bienvenida: al entrar (recorrido, paso 1)', ['b:Empezar', 'b:Saltar', 'f:#onbIn=500000', 'b:Siguiente', 'f:#onbIn=50000', 'b:Siguiente', 'f:#onbIn=1450000', 'f:#onbDay=24', 'b:Siguiente', 'c:[data-action=onb-hw]', 'b:Ver mis horas', 'w:2500', 'c:[data-action=th-sig]', 'w:2500', 'c:[data-action=onb-finish]', 'w:2500']],
];
const correrToques = async (pg, lista) => {
  for (const p of lista) {
    const [k, v] = [p.slice(0, 1), p.slice(2)];
    try {
      if (k === 'b') await pg.getByRole('button', { name: v, exact: true }).first().click({ timeout: 4000 });
      else if (k === 'c') await pg.locator(v).first().click({ timeout: 4000 });
      else if (k === 'f') { const [sel, val] = v.split('='); // #onbDay es una lista nativa desde 6v8.23: se elige, no se escribe
        if (await pg.$eval(sel, e => e.tagName === 'SELECT').catch(() => false)) await pg.selectOption(sel, val, { timeout: 4000 }); else await pg.fill(sel, val, { timeout: 4000 }); }
      else if (k === 'w') { await pg.waitForTimeout(+v); continue; }
    } catch (e) { return `no pude «${p}»: ${String(e.message || e).split('\n')[0].slice(0, 120)}`; }
    await pg.waitForTimeout(550);
  }
  return true;
};
for (const [id, nombre, toques] of BIENVENIDA) V.push({ id, grupo: 'Bienvenida', nombre, en: '', espera: id === 'bv-entrar' ? 'recorrido' : 'bienvenida', recargar: true, pasos: pg => correrToques(pg, toques), cubre: id === 'bv-inicio' ? ['bienvenida'] : [] });

// Vistas de los estados de error
V.push({ id: 'al-abrir', grupo: 'Error', nombre: 'Lo que se ve al abrir', en: '', espera: '', js: '' });
// el aviso tiene que ser el de la app para «no se pudo guardar» (save_fail), y lo anotado tiene que haber entrado (si no, la foto mostraría otra cosa)
const avisoNoGuarda = async (pg, antes) => pg.evaluate(antes => {
  const a = (document.querySelector('#toast') || {}).textContent || ''; if (!a.includes(t('save_fail'))) return 'el aviso no es «' + t('save_fail') + '» sino «' + a.trim() + '»';
  return JSON.stringify([S.payments.length, S.fund.balance]) !== antes || 'no se anotó nada (la hoja no guardó)'; }, antes);
const limpiarAviso = pg => pg.evaluate(() => { const x = document.querySelector('#toast'); if (x) x.textContent = ''; return JSON.stringify([S.payments.length, S.fund.balance]); });
V.push({ id: 'err-guardar-ahorro', grupo: 'Error', nombre: '«Agregué a mi ahorro» con el teléfono sin guardar', en: 'progress', espera: '', pasos: async (pg) => {
  const antes = await limpiarAviso(pg);
  await pg.evaluate(() => shFund('add')); await pg.waitForTimeout(300);
  const f = await pg.$('#sheet.open input'); if (!f) return 'sin campo'; await f.fill('12000');
  const b = await pg.$('#sheet.open [data-action=fund-save]'); if (!b) return 'sin botón fund-save'; await b.click(); await pg.waitForTimeout(500);
  return await avisoNoGuarda(pg, antes);
} });
V.push({ id: 'err-guardar-pago', grupo: 'Error', nombre: '«Ya pagué» con el teléfono sin guardar', en: 'today', espera: '', pasos: async (pg) => {
  const antes = await limpiarAviso(pg);
  await pg.evaluate(() => { const d = S.debts.find(d => d.balance > .005); shPay(d.id); }); await pg.waitForTimeout(300);
  const f = await pg.$('#pTotal'); if (!f) return 'sin campo pTotal'; await f.fill('10000'); await pg.waitForTimeout(150);
  const b = await pg.$('#sheet.open [data-action=pay-confirm]'); if (!b) return 'sin botón pay-confirm'; await b.click(); await pg.waitForTimeout(600);
  return await avisoNoGuarda(pg, antes);
} });

const VISTAS_DE_DATOS = V.filter(v => !['Bienvenida', 'Error'].includes(v.grupo)).map(v => v.id);
const VISTAS_BIENVENIDA = V.filter(v => v.grupo === 'Bienvenida').map(v => v.id);

// Lo que el código tiene y la galería NO fotografía, con la razón (comprobar.cjs exige razón para cada uno)
const FUERA = {
  shDirty: 'ayudante: dice si una hoja tiene cambios (no abre nada)', shKb: 'ayudante: acomoda la hoja al teclado', shName: 'ayudante: nombre de una hoja',
  shOpener: 'ayudante: qué botón abrió la hoja', shRetype: 'ayudante: vuelve a escribir campos', shTyped: 'ayudante: lee lo escrito en una hoja',
  shPaste: '«Pegar lo del banco» apagado en la beta (SW_PEGAR = window.HC_PEGAR === true, spec 6az.8): comprobar.cjs falla si se prende sin vista',
  shSync: 'respaldo cifrado apagado en la beta (spec 6bl.5; se prende con window.HC_RESPALDO)', shSyncKey: 'respaldo cifrado apagado en la beta (spec 6bl.5)',
  shSyncConf: 'respaldo cifrado apagado en la beta (spec 6bl.5)', shSyncJoin: 'respaldo cifrado apagado en la beta (spec 6bl.5)',
  // la parte B de Kimi borraba shPro; no se unió: su código se queda hasta después de la beta (Wil 25 nov 04:44:40Z, «Después de la beta,
  // siempre y cuando no aparezca en el app»). Ningún toque llega: la única puerta es [data-action=pf-pro], que la capa 69 quita; lo mide v8/pro-galeria.cjs
  shPro: 'hoja vieja del PRO: el código se queda hasta después de la beta y nada la abre (v8/pro-galeria.cjs)',
  'pant:pro': 'la pantalla de shPro, que nada abre (v8/pro-galeria.cjs)',
  // los logros fuera de la beta (spec 6v8.85, Wil 25 nov 14:50:17Z, «Quitarlos de la beta»): la capa 99f quita la puerta del álbum y deja shAlbum y shStk sin abrir nada
  shAlbum: 'el álbum, fuera de la beta (6v8.85): nada lo abre; lo mide v8/votos25.cjs', 'pant:album': 'la pantalla del álbum, fuera de la beta (6v8.85)',
  shStk: 'el sticker de cerca, fuera de la beta (6v8.85): nada lo abre; lo mide v8/votos25.cjs',
};

// Vistas que pueden salir con la misma foto en un estado (comprobar.cjs falla con dos fotos iguales de vistas distintas, salvo aquí)
const IGUALES = [
  ['debt-1', 'debt-tarjeta', 'debt-poliza', 'debt-cuotas'], // la primera deuda es la tarjeta (o el préstamo con póliza) en varios ejemplos
  ['pay', 'pay-tarjeta', 'pay-cuotas'],                      // la deuda que sigue es la tarjeta
  ['tour-savings-3', 'tour-savings-4', 'tour-pro-1'],        // Tu plata puede continuar con el paso de los grupos
  ['settings-todo', 'viene48'],                              // abrir todos los grupos incluye «Lo que viene»
];

module.exports = { ESTADOS, VISTAS: V, VISTAS_DE_DATOS, VISTAS_BIENVENIDA, FUERA, IGUALES };
