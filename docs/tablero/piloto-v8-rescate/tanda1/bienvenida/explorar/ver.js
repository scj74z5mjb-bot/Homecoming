// exploración: capturas de la 7.114 en cada paso (sin maqueta)
const { chromium } = require('playwright'); const path = require('path'); const L = require('../../../lib');
const OUT = __dirname;
(async () => { const br = await chromium.launch();
  for (const [w,h,th] of [[390,844,'light'],[390,844,'dark'],[375,667,'light']]) {
    const [ctx, pg] = await L.nuevo(br, w, h); await pg.evaluate(th => { S.theme = th; applyTheme(); render(); }, th); await pg.waitForTimeout(1500);
    const n = `${w}-${th}`; const shot = async s => pg.screenshot({ path: path.join(OUT, `${n}-${s}.png`) });
    const b = nm => pg.getByRole('button', { name: nm, exact: true }).first().click({ timeout: 4000 });
    await pg.waitForTimeout(2500); await shot('0');
    const info = await pg.evaluate(() => [...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&(e.tagName==='BUTTON'||e.id)}).map(e=>e.tagName+'#'+e.id+'.'+e.className+' '+(e.innerText||'').slice(0,30).replace(/\n/g,' ')).slice(0,40));
    if (w===390&&th==='light') console.log(info.join('\n'));
    await b('Empezar'); await pg.waitForTimeout(800); await shot('1');
    await b('Saltar'); await pg.waitForTimeout(800); await shot('2');
    await b('Siguiente'); await pg.waitForTimeout(400); await shot('2-err');
    await pg.fill('#onbIn','500000'); await b('Siguiente'); await pg.waitForTimeout(800); await shot('3');
    await pg.fill('#onbIn','50000'); await b('Siguiente'); await pg.waitForTimeout(800); await shot('4');
    await pg.fill('#onbIn','1450000'); await pg.fill('#onbDay','24'); await b('Siguiente'); await pg.waitForTimeout(800); await shot('5');
    await pg.click('[data-action=onb-hw] >> nth=0'); await pg.waitForTimeout(300); await shot('5-sel'); await b('Ver mis horas'); await pg.waitForTimeout(3000); await shot('6');
    console.log(n, pg._err); await ctx.close(); }
  await br.close(); })();
