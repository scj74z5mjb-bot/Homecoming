// Par que el autor no corrió: «Tus horas» (bienvenida, v8 17-tus-horas.js) contra «Tu deuda, en horas de trabajo» de Hoy y el centro del anillo.
// Bienvenida completa por la interfaz, sin reducir movimiento; lee lo que se ve tras los carretes.
const { chromium } = require('playwright');
const APP = '/home/user/Homecoming/app/index.html';
const CASOS = [['12000000', '400000', '1450000', '40'], ['3000000', '50000', '467000', '48'], ['8765432.60', '150000', '612345', '20'], ['25000000', '300000', '980000', '60'], ['1234567', '60000', '333333', '40']];
(async () => {
  const br = await chromium.launch(); const out = [];
  try {
    for (const [deuda, pago, sal, hw] of CASOS) {
      const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, serviceWorkers: 'block', locale: 'es-CR', timezoneId: 'America/Costa_Rica' });
      const pg = await ctx.newPage(); const errs = []; pg.on('pageerror', e => errs.push(e.message)); await pg.clock.setFixedTime(new Date('2026-11-14T10:00:00-06:00'));
      await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function', null, { timeout: 30000 }); await pg.waitForTimeout(800);
      const sig = async () => { await pg.click('[data-action=onb-next]'); await pg.waitForTimeout(900); };
      await sig(); await pg.fill('#onbName', 'Ana'); await sig();
      await pg.fill('#onbIn', deuda); await sig(); await pg.fill('#onbIn', pago); await sig();
      await pg.fill('#onbIn', sal); if (await pg.locator('#onbDay').count()) await pg.fill('#onbDay', '15'); await sig();
      await pg.click(`[data-action=onb-hw][data-h="${hw}"]`); await pg.waitForTimeout(300); await sig(); await pg.waitForTimeout(2600);
      const rev = await pg.evaluate(() => { const r = document.getElementById('revealNum'); const b = r && r.closest('.big'); return { num: r && r.innerText, big: b && b.innerText.replace(/\s+/g, ' ') }; });
      await pg.evaluate("(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()");
      await pg.waitForTimeout(800); if (await pg.locator('#tourSkip').count()) { await pg.click('#tourSkip'); await pg.waitForTimeout(600); }
      await pg.waitForTimeout(2600);
      const hoy = await pg.evaluate(() => { const e = document.querySelector('#hoursCard .num'); return e ? e.innerText.replace(/\s+/g, ' ') : null; });
      let anillo = null; const tc = pg.locator('[data-action=total]:visible'); if (await tc.count()) { await tc.first().click(); await pg.waitForTimeout(2600); anillo = await pg.evaluate(() => [...document.querySelectorAll('#ringC text')].map(t => t.textContent).join(' | ')); }
      const st = await pg.evaluate(() => ({ hours: S.hours, salary: S.salary, debts: S.debts.map(d => d.balance) }));
      const n = s => s == null ? null : +String(s).replace(/[^\d]/g, '');
      out.push({ caso: { deuda, pago, sal, hw }, tusHoras: rev, hoy, anillo, estado: st, igual: n(rev.num) === n(hoy), errs });
      await ctx.close();
    }
    console.log(JSON.stringify(out, null, 1));
  } finally { await br.close(); }
})().catch(e => { console.error(e); process.exit(2); });
