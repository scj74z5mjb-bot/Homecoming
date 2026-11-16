// revisor F · Wil-1: ¿la tarjeta de copia sale en iPhone/Safari sin instalar, con o sin «Ahora no»? Día 40 tras el plan.
const L = require('/mnt/project-files/revision/2026-11-14-v8-adversarial-guiones/F/f-lib.cjs');
const UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1';
(async () => {
  const srv = await L.server(8761); const br = await L.chromium.launch();
  const casos = [['iphone','nunca tocó nada',null],['iphone','Ahora no hace 7 días',7],['iphone','Ahora no hace 20 días',20],['escritorio','nunca tocó nada',null],['escritorio','Ahora no (bk) n/a',null]];
  for (const [dev, nom, instHace] of casos.slice(0,4)) {
    const ctx = await br.newContext({ viewport:{width:390,height:844}, serviceWorkers:'block', userAgent: dev==='iphone'?UA:undefined, reducedMotion:'reduce' });
    const pg = await ctx.newPage(); const err=[]; pg.on('pageerror',e=>err.push(e.message));
    const d0 = new Date('2026-12-24T10:00:00-06:00'); // día 40 tras 2026-11-14, lejos del día 1 y de quincenas
    await pg.clock.setFixedTime(d0); await pg.goto(srv.url); await L.listo(pg);
    await pg.evaluate(h => { loadDemo('base'); delete S.demo; delete S.demoSig; S.toured=true; S.nameAsked=true; S.planDone=true; S.bkAt='2026-11-14';
      S.nudge = h==null ? {} : { inst: localISO(new Date(Date.now()-h*864e5)) }; S.nudge.k36 = '2026-12-01'; save(true); }, instHace);
    await pg.reload(); await L.listo(pg); await pg.waitForTimeout(300);
    const r = await pg.evaluate(() => ({ card: nudgeCard(), bkDue: bkDue(), gate: nudgeGate(), yp: !!ypState(), inst: !!document.querySelector('#instCard'), bk: !!document.querySelector('#bkCard') }));
    console.log(dev, '|', nom, '|', JSON.stringify(r), '| err', err.length);
    await ctx.close();
  }
  await br.close(); await srv.close();
})().catch(e => { console.error('FALLA', e); process.exit(1); });
