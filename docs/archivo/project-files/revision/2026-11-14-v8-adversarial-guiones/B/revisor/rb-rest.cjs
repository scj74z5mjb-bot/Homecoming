// Revisor B · B2: ¿algún archivo que RESTAURAR acepta deja lo guardado en una forma que tumba la app al recargar?
// Si sí, B2 tiene camino «normal» (un archivo, aunque sea raro) y no solo localStorage editado a mano.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const KEY = 'homecoming.v7.proto'; const URL = process.env.URL; const DIR = __dirname + '/files/'; fs.mkdirSync(DIR, { recursive: true });
const base = JSON.parse(fs.readFileSync('/mnt/project-files/revision/2026-11-14-v8-adversarial-guiones/B/f/v8_base.json', 'utf8'));
const C = x => JSON.parse(JSON.stringify(x));
const V = {
  control: d => d,
  yearly_null: d => { d.yearly = null; }, fund_null: d => { d.fund = null; }, fund_arr: d => { d.fund = []; }, fund_vacio: d => { d.fund = {}; },
  fund_log_null: d => { d.fund.log = null; }, fund_log_item_null: d => { d.fund.log = [null]; }, fund_log_obj: d => { d.fund.log = {}; },
  earned_null: d => { d.earned = null; }, earned_obj: d => { d.earned = {}; }, earned_item_null: d => { d.earned = [null]; },
  dismissed_null: d => { d.dismissed = null; }, dismissed_arr: d => { d.dismissed = []; }, nudge_null: d => { d.nudge = null; }, start_null: d => { d.start = null; },
  yearly_item_null: d => { d.yearly.push(null); }, yearly_item_vacio: d => { d.yearly.push({ id: 'yz' }); },
  deuda_sin_saldo: d => { delete d.debts[0].balance; }, deuda_sin_nombre: d => { delete d.debts[0].name; }, deuda_sin_id: d => { delete d.debts[0].id; }, deuda_vacia: d => { d.debts.push({ id: 'dz' }); },
  pago_sin_fecha: d => { delete d.payments[0].date; }, pago_deuda_rara: d => { d.payments[0].debt = 'nada'; }, pago_vacio: d => { d.payments.push({ id: 'pz' }); },
  deudas_vacias_plan: d => { d.debts = []; d.planDone = true; }, method_raro: d => { d.method = 'xxx'; }, cur_null: d => { d.cur = null; }, cur_num: d => { d.cur = 5; },
  hours_0: d => { d.hours = 0; }, salary_0: d => { d.salary = 0; }, hours_null: d => { d.hours = null; }, aguinaldo_null: d => { d.aguinaldo = null; },
  planDone_txt: d => { d.planDone = 'x'; }, toured_txt: d => { d.toured = 'x'; }, payday_txt: d => { d.payday = 'x'; }, budget_neg: d => { d.budget = -5; },
  pro_null: d => { d.pro = null; }, pro_arr: d => { d.pro = []; }, pro_raro: d => { d.pro = { on: true, gastos: 'x', grupos: null }; },
  wizPausa_basura: d => { d.wizPausa = { w: null }; }, proto_en_nudge: d => { d.nudge = JSON.parse('{"__proto__":{"polluted":1}}'); }, proto_en_pro: d => { d.pro = JSON.parse('{"__proto__":{"polluted":1}}'); },
};
(async () => {
  const br = await chromium.launch(); const res = {};
  for (const [k, f] of Object.entries(V)) {
    const d = C(base); f(d); const file = DIR + k + '.json'; fs.writeFileSync(file, JSON.stringify(d));
    const ctx = await br.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica' });
    const pg = await ctx.newPage(); const errs = []; pg.on('pageerror', e => errs.push(e.message.slice(0, 120)));
    await pg.clock.setFixedTime(new Date('2026-11-14T10:00:00-06:00'));
    await pg.goto(URL); await pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function');
    await pg.evaluate(() => { loadDemo('cuotas'); S.toured = true; save(true); }); await pg.reload(); await pg.waitForFunction(() => typeof render === 'function'); await pg.waitForTimeout(500);
    const antes = await pg.evaluate(k => localStorage.getItem(k), KEY);
    await pg.setInputFiles('#restoreFile', file);
    await pg.waitForFunction(() => document.querySelector('#confirm.open') || document.querySelector('#toast.on'), null, { timeout: 15000 }).catch(() => {});
    if (await pg.evaluate(() => !!document.querySelector('#confirm.open'))) { await pg.click('#confirmYes'); }
    await pg.waitForTimeout(900);
    const aviso = await pg.evaluate(() => { const t = document.getElementById('toast'); return t ? t.textContent : ''; });
    const despues = await pg.evaluate(k => localStorage.getItem(k), KEY);
    const entro = despues !== antes; const e1 = errs.length;
    await pg.reload(); await pg.waitForTimeout(1500);
    const vista = {}; for (const tb of ['today', 'debts', 'savings', 'progress']) { await pg.evaluate(tb => { const n = document.querySelector('nav [data-action=tab][data-tab=' + tb + ']'); n && n.click(); }, tb); await pg.waitForTimeout(350); vista[tb] = (await pg.evaluate(() => { const m = document.body.innerText.match(/NaN|undefined|Infinity|\[object Object\]/g); return (document.body.innerText.length < 80 ? 'VACIA ' : '') + (m ? [...new Set(m)].join(',') : ''); })) || 'ok'; }
    const pol = await pg.evaluate(() => ({}).polluted);
    res[k] = { entro, aviso: aviso.slice(0, 50), erroresAlRestaurar: errs.slice(0, e1), erroresAlRecargar: errs.slice(e1, e1 + 2), vista, polluted: pol };
    console.log(k, JSON.stringify(res[k]));
    await ctx.close();
  }
  fs.writeFileSync(__dirname + '/rb-rest.json', JSON.stringify(res, null, 1)); await br.close();
})().catch(e => { console.error('FALLO', e); process.exit(1); });
