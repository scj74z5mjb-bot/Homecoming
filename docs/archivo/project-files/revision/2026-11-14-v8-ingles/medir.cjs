const { chromium } = require('playwright');
const W = +(process.env.W || 440), H = { 440: 956, 390: 844, 320: 568 }[W];
// [estado, preparación, clave, variantes, texto a buscar (de la variante), lang]
const C = [
  ['base', "tab='debts';render()", null, null, 'rc'],
  ['base', "tab='today';render()", 'focus_list', ['See the {n} payments this month', 'See {n} payments this month', 'This month’s {n} payments', 'See this month’s {n} payments'], 'focus'],
  ['cards', "tab='today';render()", 'focus_list', ['See the {n} payments this month', 'See {n} payments this month', 'This month’s {n} payments', 'See this month’s {n} payments'], 'focus'],
  ['base', "tab='savings';render();document.querySelector('#view [data-action=settings]').click()", 'f_salary', ['What comes in each month', 'What you get each month', 'Money in each month', 'Your monthly income'], 'txt'],
  ['base', "tab='debts';render();document.querySelector('#view [data-action=dhist][data-id=d1]').click();setTimeout(()=>document.querySelector('#sheet.open [data-action=edit]').click(),300)", 'f_min_card', ['Minimum payment a month', 'Monthly minimum payment', 'Minimum each month', 'Monthly minimum'], 'txt'],
  ['cards', "wizOpen();", 'wz3_h', ['How much do you set aside each month for your emergency savings?', 'How much do you save each month for emergencies?', 'How much do you set aside monthly for emergencies?'], 'wz3'],
  ['pro', "shPayAll(S.debts[0], { plan: S.debts[0].min, paid: 0 })", 'pa_q', ['Is that everything for {name} this month?', 'Did you pay all of {name} this month?', 'All of {name} paid this month?'], 'txt'],
  ['base', "shYearlyWhich(S.yearly[0].id)", 'yv_which_prev', ['The one that passed', 'The last one', 'The past one'], 'txt'],
];
(async () => {
  const br = await chromium.launch();
  for (const [est, prep, key, vars, kind] of C) {
    const ctx = await br.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 1, serviceWorkers: 'block', reducedMotion: 'reduce', timezoneId: 'America/Costa_Rica' });
    const pg = await ctx.newPage(); await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
    await pg.goto('file:///home/user/Homecoming/app/index.html'); await pg.waitForTimeout(1500);
    await pg.evaluate(e => { loadDemo(e === 'pro' ? 'base' : e); if (e === 'pro') S.pro = { on: true, g: [], q: { on: false, a: 0 } }; }, est); await pg.waitForTimeout(300);
    await pg.evaluate(() => { const y = document.querySelector('#confirm.open [data-action=confirm-yes]'); if (y) y.click(); });
    await pg.evaluate(() => { S.toured = true; S.lang = 'en'; save(true); render(); }); await pg.waitForTimeout(300);
    const list = kind === 'rc' ? [['due on the {day}', 'installment'], ['due the {day}', 'installment'], ['due {day}', 'installment'], ['due the {day}', 'payment']] : vars;
    for (const v of list) {
      const r = await pg.evaluate(([prep, key, v, kind]) => {
        try { closeSheet(true); } catch (e) {} try { wiz = null; setScr = null; } catch (e) {}
        if (kind === 'rc') { I18N.en.due_on = v[0]; I18N.en.due_day = v[0]; I18N.en.pay_w_loan = v[1]; } else I18N.en[key] = v;
        eval(prep); return true;
      }, [prep, key, v, kind]);
      await pg.waitForTimeout(700);
      if (kind === 'wz3') { for (let i = 0; i < 4; i++) { const h = await pg.evaluate(() => [...document.querySelectorAll('h1,h2,h3')].some(e => e.checkVisibility() && /emergenc/i.test(e.innerText))); if (h) break; await pg.evaluate(() => { const b = [...document.querySelectorAll('#view [data-action=wiz-pre],#view [data-action=wiz-next]')].find(e => e.checkVisibility() && !e.disabled); b && b.click(); }); await pg.waitForTimeout(800); } }
      const m = await pg.evaluate(([kind, v]) => {
        const lines = el => Math.round(el.getBoundingClientRect().height) + 'px alto,';
        if (kind === 'rc') { const rows = [...document.querySelectorAll('#view .rc-ruta small.rc-linea-chica')].filter(e => e.checkVisibility()); return rows.map(e => (e.classList.contains('rc-dos') ? 'DOS ' : 'una ') + Math.round(e.getBoundingClientRect().height) + 'px ' + e.innerText.replace(/\s+/g, ' ')).join(' | '); }
        const needle = (Array.isArray(v) ? v[0] : v).split('{')[0].trim().slice(0, 14);
        const els = [...document.querySelectorAll('body *')].filter(e => e.checkVisibility() && e.children.length < 3 && e.innerText && e.innerText.replace(/\s+/g, ' ').includes(needle) && e.innerText.length < 140);
        const el = els.sort((a, b) => a.innerText.length - b.innerText.length)[0];
        return el ? lines(el) + ' renglones: «' + el.innerText.replace(/\s+/g, ' ') + '» ' + Math.round(el.getBoundingClientRect().width) + 'px' : 'no hallado (' + needle + ')';
      }, [kind, v]);
      console.log(W, est, key || 'camino', JSON.stringify(v), '→', m);
    }
    await ctx.close();
  }
  await br.close();
})();
