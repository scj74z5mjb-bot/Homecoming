// F · prueba 5: ida y vuelta del respaldo con los botones de verdad. Siembra un estado, lo guarda, recarga; Ajustes → Más →
// «Descargar respaldo» (se captura la descarga), «Borrar todo» (con su confirmación), y el archivo entra por el <input id=restoreFile> real,
// con su confirmación. Compara el S de antes y el de después campo por campo (deep-equal). También: cuántos toques hay desde la bienvenida
// hasta «Restaurar un respaldo» (quien perdió los datos abre la app en la bienvenida), y un respaldo de la v7.115 entrando en la v8.
// Uso: node ida.cjs [estados]   ARCH_V7=<respaldo bajado de la v7.115> para el último caso
const L = require('./f-lib.cjs'), fs = require('fs');
const SAL = process.env.SALIDA || __dirname + '/ida.json', DIRD = process.env.DESCARGAS || L.SCR + '/descargas';
fs.mkdirSync(DIRD, { recursive: true });
const ESTADOS = (process.argv[2] || 'base,cuotas,pro,todo,ingles').split(',');
const SIEMBRA = ([e]) => {
  loadDemo(e === 'cuotas' || e === 'todo' ? 'cuotas' : 'base'); delete S.demo; delete S.demoSig; S.toured = true; S.nameAsked = true;
  if (e === 'pro' || e === 'todo' || e === 'ingles') { S.pro = { on: true, q: { on: true, a: 250000 }, g: [], grp: [{ id: 'gr1', n: 'Casa', a: 300000, c: 0 }, { id: 'gr2', n: 'Comida', a: 150000, c: 1 }, { id: 'gr3', n: 'Pasajes', a: 40000, c: 2 }, { id: 'gr4', n: 'Familia', a: 50000, c: 3 }, { id: 'gr5', n: 'Gustos', a: 20000, c: 4 }] };
    PRO_K.forEach((k, i) => S.pro.g.push({ id: 'g' + i, d: '2026-11-0' + (1 + i), a: 1500 * (i + 1), k, g: proGrp(k), m: 'Gasto ' + k, src: PRO_SRC[i % PRO_SRC.length] })); S.pro.grp = bgGrpClean(S.pro.grp) || S.pro.grp; }
  if (e === 'todo' || e === 'ingles') { S.name = 'Ana Prueba'; S.theme = 'dark'; S.hours = 208; S.payday = 30; S.diaOk = true; S.aguinaldo = 310000; S.aguiYear = 2026; S.cur = '₡';
    S.yearly = (S.yearly || []).concat([{ id: 'y9', name: 'Marchamo', amount: 180000, month: 12 }]); S.bkAt = '2026-10-01'; S.nudge = { inst: '2026-11-01', bk: '2026-10-01', k36: '2026-11-01' };
    S.earned = (S.earned || []).slice(); S.dismissed = Object.assign({}, S.dismissed || {}, { tipx: true }); S.method = 'avalanche'; S.planDone = true;
    S.payments.push({ id: 'px1', debt: S.debts[0].id, date: '2026-11-03', total: 5000, interest: 0, ins: 0, extra: true }); }
  if (e === 'ingles') S.lang = 'en';
  save(true); };
const ESTADO = () => JSON.parse(localStorage.getItem(KEY));
async function tocar(pg, sel, ms) { await pg.waitForSelector(sel, { timeout: 15000 }); await pg.click(sel); await pg.waitForTimeout(ms || 500); }
// v8: Ajustes es una pantalla con grupos plegables; «Descargar respaldo», «Restaurar» y «Borrar todo» viven en el grupo «Tus datos»
async function abrirDatos(pg) { await pg.evaluate(() => { try { closeSheet(true); } catch (e) {} });
  await pg.evaluate(() => { try { if (tourI >= 0) endTour(); } catch (e) {} try { if (askOpen()) document.getElementById('confirmNo').click(); } catch (e) {} });
  if (!(await pg.$('#view .aj-grupo[data-g=datos]'))) await tocar(pg, '[data-action=settings]', 800);
  if (!(await pg.$('#view .aj-grupo[data-g=datos]'))) { const st = await pg.evaluate(() => ({ tab, set: !!setScr, hoja: !!document.querySelector('#sheet.open'), conf: askOpen(), tour: tourI, onb: onb(), wiz: !!wiz, view: document.querySelector('#view').innerText.slice(0, 200) })); throw new Error('sin Ajustes: ' + JSON.stringify(st)); }
  const abierto = await pg.$eval('#view .aj-grupo[data-g=datos] .aj-rot button', b => b.getAttribute('aria-expanded') === 'true');
  if (!abierto) await tocar(pg, '#view .aj-grupo[data-g=datos] .aj-rot button', 600); }
(async () => {
  const srv = await L.server(); const br = await L.chromium.launch(); const out = [];
  for (const e of ESTADOS.concat(process.env.ARCH_V7 ? ['v7115'] : [])) {
    const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, serviceWorkers: 'block', locale: 'es-CR', timezoneId: 'America/Costa_Rica', hasTouch: true, reducedMotion: 'reduce', acceptDownloads: true });
    const err = []; const pg = await L.pagina(ctx, srv.url, err); await pg.waitForTimeout(500);
    const r = { estado: e };
    let arch;
    if (e !== 'v7115') {
      await pg.evaluate(SIEMBRA, [e]); await pg.reload(); await L.listo(pg); await pg.waitForTimeout(800);
      await abrirDatos(pg);
      const [dl] = await Promise.all([pg.waitForEvent('download', { timeout: 15000 }), pg.click('#view [data-action=backup]')]);
      arch = DIRD + '/' + e + '-' + dl.suggestedFilename(); await dl.saveAs(arch); await pg.waitForTimeout(500);
      r.archivo = { nombre: dl.suggestedFilename(), bytes: fs.statSync(arch).size };
    } else { arch = process.env.ARCH_V7; await pg.evaluate(() => { loadDemo('small'); delete S.demo; S.toured = true; save(true); }); await pg.reload(); await L.listo(pg); await pg.waitForTimeout(600); }
    const antes = e === 'v7115' ? JSON.parse(fs.readFileSync(arch, 'utf8')) : await pg.evaluate(ESTADO);
    // Borrar todo
    await abrirDatos(pg); await tocar(pg, '#view [data-action=reset]', 500); await tocar(pg, '#confirmYes', 1200);
    r.trasBorrar = await pg.evaluate(() => ({ onb: typeof onb === 'function' ? onb() : null, claves: Object.keys(localStorage), deudas: S.debts.length }));
    // desde la bienvenida: ¿hay un camino a «Restaurar»?
    r.bienvenida = await pg.evaluate(() => ({ acciones: [...document.querySelectorAll('[data-action]')].filter(x => x.checkVisibility && x.checkVisibility()).map(x => x.dataset.action + ' «' + x.textContent.trim().slice(0, 25) + '»'),
      ajustes: !!([...document.querySelectorAll('[data-action=settings]')].find(x => x.checkVisibility && x.checkVisibility())), restaurar: !!([...document.querySelectorAll('[data-action=restore]')].find(x => x.checkVisibility && x.checkVisibility())) }));
    // el archivo entra por el input real (como lo hace la persona desde Ajustes → Más)
    // para llegar a Ajustes hay que salir de la bienvenida: lo más corto es «Ver con datos de ejemplo» (el botón de la bienvenida)
    r.caminoEjemplo = await pg.evaluate(() => { const b = [...document.querySelectorAll('[data-action]')].find(x => x.checkVisibility() && /ejemplo|sample/i.test(x.textContent)); if (b) { b.click(); return b.dataset.action; } loadDemo('base'); render(); return 'loadDemo (no hubo botón)'; });
    await pg.waitForTimeout(1500); await pg.evaluate(() => { try { if (typeof endTour === 'function' && tourI >= 0) endTour(); } catch (e) {} });
    await abrirDatos(pg); await pg.waitForSelector('#view [data-action=restore]');
    await pg.setInputFiles('#restoreFile', arch); await tocar(pg, '#confirmYes', 1500);
    const aviso = await pg.evaluate(() => document.getElementById('toast').textContent.trim());
    await pg.reload(); await L.listo(pg); await pg.waitForTimeout(600);
    const despues = await pg.evaluate(ESTADO);
    const d = L.dif(antes, despues);
    r.aviso = aviso; r.diferencias = d; r.err = err.slice(0, 5);
    r.vista = await pg.evaluate(() => ({ nombre: S.name, lang: S.lang, theme: S.theme, deudas: S.debts.length, pagos: S.payments.length, pro: S.pro ? S.pro.g.length : null }));
    out.push(r); console.log(e, '| archivo', JSON.stringify(r.archivo || arch), '| aviso «' + aviso + '» | diferencias', d.length, JSON.stringify(d).slice(0, 900), '| bienvenida: ajustes', r.bienvenida.ajustes, 'restaurar', r.bienvenida.restaurar, '| err', err.length);
    await ctx.close();
  }
  fs.writeFileSync(SAL, JSON.stringify(out, null, 1)); await br.close(); await srv.close();
})().catch(e => { console.error('FALLA', e); process.exit(1); });
