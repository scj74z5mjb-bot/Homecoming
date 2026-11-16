// Punto 2: localStorage tocado a mano antes de abrir. ¿Abre la app? ¿Qué pantalla? ¿Borra lo guardado sin avisar (al abrir o al primer toque)?
const L = require('./lib.cjs'); const fs = require('fs'); const W = __dirname; const K = L.KEY;
const base = fs.readFileSync(W + '/f/v8_base.json', 'utf8'); const B = () => JSON.parse(base);
const v716 = fs.readFileSync(W + '/f/old_ccc7fa15__init.json', 'utf8'); const v787 = fs.readFileSync(W + '/f/old_1d030a22_cuotas.json', 'utf8');
const j = o => JSON.stringify(o);
const casos = {
  json_roto: { [K]: base.slice(0, 900) },
  clave_vacia: { [K]: '' },
  texto_null: { [K]: 'null' }, arreglo: { [K]: '[]' }, numero: { [K]: '0' }, verdadero: { [K]: 'true' }, comillas: { [K]: '"hola"' },
  parcial_solo_deudas: { [K]: j({ onboarded: true, debts: B().debts }) },
  parcial_sin_fondo: { [K]: (() => { const o = B(); delete o.fund; return j(o); })() },
  parcial_sin_pagos: { [K]: (() => { const o = B(); delete o.payments; return j(o); })() },
  parcial_sin_salario: { [K]: (() => { const o = B(); delete o.salary; return j(o); })() },
  parcial_sin_yearly: { [K]: (() => { const o = B(); delete o.yearly; return j(o); })() },
  debts_objeto: { [K]: (() => { const o = B(); o.debts = { a: o.debts[0] }; return j(o); })() },
  payments_null: { [K]: (() => { const o = B(); o.payments = null; return j(o); })() },
  salario_texto: { [K]: (() => { const o = B(); o.salary = '500000'; return j(o); })() },
  balance_texto: { [K]: (() => { const o = B(); o.debts[0].balance = '620000'; return j(o); })() },
  apr_ausente: { [K]: (() => { const o = B(); delete o.debts[0].apr; return j(o); })() },
  deuda_null: { [K]: (() => { const o = B(); o.debts.push(null); return j(o); })() },
  pago_null: { [K]: (() => { const o = B(); o.payments.push(null); return j(o); })() },
  fecha_rota: { [K]: (() => { const o = B(); o.payments[0].date = '2026-13-45'; return j(o); })() },
  lang_xx: { [K]: (() => { const o = B(); o.lang = 'xx'; return j(o); })() },
  theme_neon: { [K]: (() => { const o = B(); o.theme = 'neon'; return j(o); })() },
  fund_texto: { [K]: (() => { const o = B(); o.fund = 'x'; return j(o); })() },
  v716_guardado: { [K]: v716 },
  v787_guardado: { [K]: v787 },
  wiz_roto_obj: { [K]: base, [K + '.wiz']: '{}' },
  wiz_texto: { [K]: base, [K + '.wiz']: '"x"' },
  wiz_paso99: { [K]: base, [K + '.wiz']: j({ step: 99, debts: [] }) },
  wiz_sin_debts: { [K]: base, [K + '.wiz']: j({ step: 1 }) },
  wiz_json_roto: { [K]: base, [K + '.wiz']: '{"step":' },
  onb_roto: { [K]: '', [K + '.onb']: j({ s: 99, d: 'x', l: 'xx' }) },
  onb_paso_raro: { [K]: '', [K + '.onb']: j({ s: -5, d: { debt: 'NaN', sal: -1 }, l: 'es' }) },
  cal_roto: { [K]: base, [K + '.cal']: '{"id":' },
  sync_roto: { [K]: base, [K + '.sync']: '{"k":' },
  fb_enorme: { [K]: base, [K + '.fb']: 'x'.repeat(100000) },
};
const filtro = process.argv[2] ? new RegExp(process.argv[2]) : null;
(async () => { const br = await L.chromium.launch(); const out = {};
  const { ctx, pg, errs } = await L.nuevo(br); await L.abrir(pg);
  for (const [k, ls] of Object.entries(casos)) { if (filtro && !filtro.test(k)) continue;
    await pg.evaluate(ls => { localStorage.clear(); for (const [a, b] of Object.entries(ls)) localStorage.setItem(a, b); }, ls);
    errs.length = 0; let abre = true;
    try { await L.recargar(pg); } catch (e) { abre = false; errs.push('no abre: ' + e.message.slice(0, 120)); }
    const pantalla = await pg.evaluate(() => { try { return { onb: typeof onb === 'function' ? onb() : null, wiz: !!wiz, tab, vistaVacia: !(document.getElementById('view') || {}).innerHTML, cuerpo: document.body.innerText.replace(/\s+/g, ' ').trim().slice(0, 90) }; } catch (e) { return { error: e.message }; } });
    const raw0 = await L.guardado(pg); const cambiadoAlAbrir = raw0 !== ls[K] && !(ls[K] === undefined && raw0 === null);
    const raro0 = await L.rarezas(pg);
    const errAbrir = errs.slice(0, 4);
    // un toque normal: el tema (botón real)
    let toque = 'ok'; try { await L.cambiarTema(pg); await pg.waitForTimeout(500); } catch (e) { toque = 'no se pudo: ' + e.message.slice(0, 60); }
    const raw1 = await L.guardado(pg); const s1 = await L.resumen(pg);
    const tabs = pantalla.onb || pantalla.wiz ? 'no aplica (' + (pantalla.onb ? 'bienvenida' : 'arma') + ')' : await L.pestanas(pg).catch(e => 'error ' + e.message.slice(0, 80));
    await L.recargar(pg).catch(() => {}); const errs2 = errs.slice(errAbrir.length, errAbrir.length + 3);
    const p2 = await pg.evaluate(() => { try { return { onb: onb(), wiz: !!wiz, tab }; } catch (e) { return { error: e.message }; } });
    out[k] = { abre, pantalla, cambiadoAlAbrir, guardadoAlAbrir: raw0 === null ? null : raw0.length, rarezas: raro0.join(','), errAlAbrir: errAbrir, toque, guardadoTrasToque: raw1 === null ? null : raw1.length, tocoPisoLoDeAntes: raw1 !== ls[K] && ls[K] !== undefined && ls[K] !== '', aviso: s1.toast, pestanas: tabs, alRecargar: p2, errAlRecargar: errs2 };
    console.log(k, JSON.stringify(out[k]));
  }
  fs.writeFileSync(W + '/almacen.json', JSON.stringify(out, null, 1)); await ctx.close(); await br.close(); })();
