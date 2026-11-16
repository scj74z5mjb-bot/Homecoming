// F · prueba 4: de la v7.115 a la v8 y de vuelta, mismo origen (http://127.0.0.1:<puerto>/, mismo perfil de Chromium).
// 1) v7.115: datos ricos (ejemplo cuotas sin marca de ejemplo, nombre, tema, PRO con gastos y grupos, ahorro, gasto del año, aguinaldo)
//    + «Ya pagué» y «Agregué» con toques reales (dan logros). Se baja un respaldo con el botón (sirve para ida.cjs).
// 2) v8 abre ese localStorage: ¿cambia algo de lo guardado al abrir? ¿las cifras de la app son las mismas? Un «Ya pagué» en la v8.
// 3) v7.115 otra vez (alguien con la versión vieja en caché): ¿abre? ¿pierde algo de lo que anotó la v8? Un «Ya pagué» en la v7.115.
const L = require('./f-lib.cjs'), fs = require('fs');
const SAL = process.env.SALIDA || __dirname + '/migra.json', DIRD = L.SCR + '/descargas'; fs.mkdirSync(DIRD, { recursive: true });
const CIFRAS = () => { const r = {}; const f = (k, fn) => { try { r[k] = JSON.parse(JSON.stringify(fn())); } catch (e) { r[k] = 'ERR ' + String(e.message).slice(0, 60); } };
  f('hoursFloor', () => hoursFloor()); f('monthPayments', () => monthPayments().map(x => [x.d && x.d.id, x.amt ?? x.amount ?? x.a, !!x.paid]));
  f('mins', () => mins()); f('payHours', () => payHours()); f('bgState', () => { const b = bgState(); return { ok: b.ok, card: !!b.card, free: b.free }; });
  f('jar', () => jarState()); f('earned', () => Object.keys(S.earned || {}).sort()); return r; };
const TEXTO = async pg => { const r = {}; for (const tb of ['today', 'debts', 'savings', 'progress']) { await pg.click(`nav [data-action=tab][data-tab=${tb}]`); await pg.waitForTimeout(700);
    r[tb] = await pg.evaluate(() => (document.querySelector('#view').innerText.match(/[₡$]\s?[\d,]+(\.\d+)?|\b\d[\d,]*\s?(horas|hours|h)\b/g) || []).sort()); } return r; };
const PAGAR = async pg => { await pg.click('nav [data-action=tab][data-tab=today]'); await pg.waitForTimeout(500); await pg.click('#view [data-action=pay]'); await pg.waitForSelector('#sheet.open [data-action=pay-confirm]'); await pg.waitForTimeout(400); await pg.click('#sheet.open [data-action=pay-confirm]'); await pg.waitForTimeout(1500); };
const LS = pg => pg.evaluate(() => Object.fromEntries(Object.entries(localStorage)));
(async () => {
  const srv = await L.server(); const dir = L.SCR + '/perfil-migra'; L.limpiaDir(dir); const out = {};
  // 1) v7.115
  srv.use(L.V7); let { ctx } = await L.abrir(dir); let err = []; let pg = await L.pagina(ctx, srv.url, err); await pg.waitForTimeout(600);
  out.v7 = { version: await pg.evaluate(() => APP_V) };
  await pg.evaluate(() => { loadDemo('cuotas'); delete S.demo; delete S.demoSig; S.toured = true; S.name = 'Ana Prueba'; S.nameAsked = true; S.theme = 'dark'; S.aguinaldo = 310000; S.aguiYear = 2026;
    S.pro = { on: true, q: { on: true, a: 250000 }, g: PRO_K.map((k, i) => ({ id: 'g' + i, d: '2026-11-0' + (1 + i), a: 1500 * (i + 1), k, g: proGrp(k), m: 'Gasto ' + k, src: PRO_SRC[0] })) };
    S.yearly = (S.yearly || []).concat([{ id: 'y9', name: 'Marchamo', amount: 180000, month: 12 }]); save(true); });
  await pg.reload(); await L.listo(pg); await pg.waitForTimeout(800);
  await PAGAR(pg);
  await pg.click('nav [data-action=tab][data-tab=progress]'); await pg.waitForTimeout(500); await pg.click('#view [data-action=fund][data-k=add]'); await pg.waitForSelector('#sheet.open #fAmt'); await pg.waitForTimeout(300); await pg.fill('#fAmt', '25000'); await pg.click('#sheet.open [data-action=fund-save]'); await pg.waitForTimeout(3500);
  await pg.reload(); await L.listo(pg); await pg.waitForTimeout(800);
  const LS7 = await LS(pg); out.v7.claves = Object.keys(LS7); out.v7.cifras = await pg.evaluate(CIFRAS); out.v7.texto = await TEXTO(pg);
  await pg.evaluate(() => { try { closeSheet(true); } catch (e) {} shMore(); }); await pg.waitForTimeout(600);
  const [dl] = await Promise.all([pg.waitForEvent('download'), pg.click('#sheet.open [data-action=backup]')]); const arch = DIRD + '/v7115-' + dl.suggestedFilename(); await dl.saveAs(arch); out.v7.respaldo = arch;
  await pg.waitForTimeout(500); const LS7b = await LS(pg); out.v7.err = err; await ctx.close();
  // 2) v8 con el mismo localStorage
  srv.use(L.V8); ({ ctx } = await L.abrir(dir)); err = []; pg = await L.pagina(ctx, srv.url, err); await pg.waitForTimeout(1500);
  const LS8 = await LS(pg); out.v8 = { version: await pg.evaluate(() => APP_V) };
  out.v8.clavesNuevas = Object.keys(LS8).filter(k => !(k in LS7b)); out.v8.clavesQueFaltan = Object.keys(LS7b).filter(k => !(k in LS8));
  out.v8.alAbrirCambiaLoGuardado = L.dif(JSON.parse(LS7b[ 'homecoming.v7.proto']), JSON.parse(LS8['homecoming.v7.proto']));
  out.v8.memoriaVsGuardado = L.dif(JSON.parse(LS7b['homecoming.v7.proto']), await pg.evaluate(() => JSON.parse(JSON.stringify(S, restOut))));
  out.v8.cifras = await pg.evaluate(CIFRAS); out.v8.difCifras = L.dif(out.v7.cifras, out.v8.cifras);
  out.v8.texto = await TEXTO(pg); out.v8.difTexto = {}; for (const k in out.v7.texto) { const a = out.v7.texto[k], b = out.v8.texto[k]; out.v8.difTexto[k] = { soloV7: a.filter(x => !b.includes(x)), soloV8: b.filter(x => !a.includes(x)) }; }
  out.v8.onboarded = await pg.evaluate(() => S.onboarded);
  await PAGAR(pg); const LS8b = await LS(pg); out.v8.err = err; await ctx.close();
  // 3) de vuelta a la v7.115
  srv.use(L.V7); ({ ctx } = await L.abrir(dir)); err = []; pg = await L.pagina(ctx, srv.url, err); await pg.waitForTimeout(1500);
  const LS7c = await LS(pg); out.vuelta = { version: await pg.evaluate(() => APP_V), onboarded: await pg.evaluate(() => S.onboarded) };
  out.vuelta.alAbrirCambiaLoGuardado = L.dif(JSON.parse(LS8b['homecoming.v7.proto']), JSON.parse(LS7c['homecoming.v7.proto']));
  out.vuelta.pagos = await pg.evaluate(() => S.payments.length); out.vuelta.pagosV8 = JSON.parse(LS8b['homecoming.v7.proto']).payments.length;
  await PAGAR(pg); out.vuelta.pagosTrasPagar = await pg.evaluate(() => JSON.parse(localStorage.getItem(KEY)).payments.length); out.vuelta.err = err;
  await ctx.close(); await srv.close();
  fs.writeFileSync(SAL, JSON.stringify(out, null, 1));
  const c = o => JSON.stringify(o).slice(0, 700);
  console.log('v7', out.v7.version, 'claves', c(out.v7.claves), 'err', out.v7.err.length, '| respaldo', arch);
  console.log('v8', out.v8.version, 'onboarded', out.v8.onboarded, '| claves nuevas', c(out.v8.clavesNuevas), 'faltan', c(out.v8.clavesQueFaltan));
  console.log('v8 al abrir cambia lo guardado:', c(out.v8.alAbrirCambiaLoGuardado), '| memoria vs guardado:', c(out.v8.memoriaVsGuardado));
  console.log('v8 cifras distintas:', c(out.v8.difCifras)); console.log('v8 texto distinto:', c(out.v8.difTexto)); console.log('v8 err', c(out.v8.err));
  console.log('vuelta', out.vuelta.version, 'onboarded', out.vuelta.onboarded, '| al abrir cambia:', c(out.vuelta.alAbrirCambiaLoGuardado), '| pagos', out.vuelta.pagos, 'de', out.vuelta.pagosV8, '→ tras pagar', out.vuelta.pagosTrasPagar, '| err', c(out.vuelta.err));
})().catch(e => { console.error('FALLA', e); process.exit(1); });
