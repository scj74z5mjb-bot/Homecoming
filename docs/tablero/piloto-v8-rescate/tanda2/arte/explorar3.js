// Exploración 3: en cuál ejemplo salen «Qué podés mover» (Tu plata) y «¿Cuál me conviene?» (Deudas).
const { chromium } = require('playwright'); const L = require('../../lib');
(async () => { const br = await chromium.launch(); const [ctx, pg] = await L.nuevo(br, 440, 956);
  for (const k of ['base','cards','small','house','tight','split','cuotas']) { await L.estado(pg, k, 'light'); const r = {};
    for (const tab of ['today','debts','savings','progress']) { await pg.click(`nav [data-action=tab][data-tab=${tab}]`); await pg.waitForTimeout(900);
      r[tab] = await pg.evaluate(() => [...document.querySelectorAll('#view [data-action=move],#view [data-action=method-info],#view #wizBanner,#view #tipCard,#view .card-art,#view .fr-art')].map(e => (e.dataset.action || e.id || e.className) + ':' + (e.offsetParent ? 've' : 'oculto'))); }
    console.log(k, JSON.stringify(r)); }
  await br.close(); })();
