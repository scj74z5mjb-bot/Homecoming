// cuadros.js — el movimiento de «El camino a casa»: cuadros cada 100 ms a 440 de día (capturas/cuadros/) y tres pruebas que salen con 1:
//  (1) duracion: la última animación termina a 600 ms o antes; (2) una-vez: un render() más sin cambiar de pestaña no vuelve a animar
//  (por ejemplo, después de anotar un pago), y volver a entrar a la pestaña sí; (3) reducir: con «reducir movimiento» no hay ninguna animación y la marca se ve.
// FALLA=8: duración 900 ms y anima en cada render → (1) y (2) tienen que fallar.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const L = require('./lib'), E = require('./estados');
const D = path.join(__dirname, 'capturas', 'cuadros');
(async () => {
  await L.servir(); fs.mkdirSync(D, { recursive: true }); const br = await chromium.launch(); const res = {};
  const falla = async pg => { if (process.env.FALLA === '8') { await pg.addStyleTag({ content: '#view .rc-ruta .rc-parada::before{animation:rc-traza 900ms linear both!important}' }); await pg.addScriptTag({ content: "(window.__v8runs=window.__v8runs||[]).push(()=>{const r=document.querySelector('.rc-ruta');if(r)r.classList.add('rc-anima');})" }); } };
  { const [ctx, pg] = await L.nuevo(br, 440, 956); await E.capa(pg); await falla(pg); await E.poner(pg, 'base', 'light');
    await pg.evaluate(() => { document.documentElement.dataset.reac = 'camino'; tab = 'today'; render(); }); await pg.waitForTimeout(300);
    await pg.evaluate(() => { document.querySelector('nav [data-action=tab][data-tab=debts]').click(); document.getAnimations().forEach(a => a.pause()); });
    const fin = await pg.evaluate(() => Math.max(0, ...document.getAnimations().filter(a => a.effect && a.effect.target && a.effect.target.closest && a.effect.target.closest('.rc-ruta')).map(a => { const t = a.effect.getComputedTiming(); return t.endTime; })));
    res.duracion = { finMs: Math.round(fin), pasa: fin > 0 && fin <= 600 };
    const caja = await pg.evaluate(() => { const r = document.querySelector('#planCard').getBoundingClientRect(); return { x: r.left, y: r.top + scrollY, width: r.width, height: r.height }; });
    await pg.evaluate(y => scrollTo(0, y - 20), caja.y); await pg.waitForTimeout(100);
    // cuadros: pausar con la API deja la captura con lo que pinta el compositor (no cuadra); se fija cada momento con CSS: animación en pausa
    // y retraso negativo = −t, reiniciada. El fundido de la pestaña (de la v8, no de esta capa) se deja terminar antes, para ver solo la línea.
    await pg.evaluate(() => document.getAnimations().forEach(a => { if (!(a.effect.target.closest && a.effect.target.closest('.rc-ruta'))) a.finish(); }));
    for (let t = 0; t <= 700; t += 100) {
      const st = await pg.addStyleTag({ content: `#view .rc-ruta.rc-anima .rc-parada::before{animation-play-state:paused!important;animation-delay:calc(450ms / var(--n) * var(--i) - ${t}ms)!important}#view .rc-ruta.rc-anima .rc-marca{animation-play-state:paused!important;animation-delay:${450 - t}ms!important}` });
      await pg.evaluate(() => { const r = document.querySelector('.rc-ruta'); r.classList.remove('rc-anima'); void r.offsetWidth; r.classList.add('rc-anima'); }); await pg.waitForTimeout(150);
      const c = await pg.evaluate(() => { const r = document.querySelector('#planCard').getBoundingClientRect(); return { x: r.left, y: Math.max(0, r.top), width: r.width, height: Math.min(r.height, innerHeight - Math.max(0, r.top)) }; });
      await pg.screenshot({ path: path.join(D, `camino-440-dia-${String(t).padStart(3, '0')}ms.png`), clip: c }); await st.evaluate(n => n.remove()); }
    await pg.evaluate(() => document.getAnimations().forEach(a => a.finish()));
    const n1 = await pg.evaluate(() => { render(); return document.getAnimations().filter(a => a.effect.target.closest && a.effect.target.closest('.rc-ruta')).length; });
    await pg.evaluate(() => { document.querySelector('nav [data-action=tab][data-tab=today]').click(); }); await pg.waitForTimeout(400);
    const n2 = await pg.evaluate(() => { document.querySelector('nav [data-action=tab][data-tab=debts]').click(); return document.getAnimations().filter(a => a.effect.target.closest && a.effect.target.closest('.rc-ruta')).length; });
    res.unaVez = { animacionesAlVolverARender: n1, animacionesAlEntrarOtraVez: n2, pasa: n1 === 0 && n2 > 0 };
    await ctx.close(); }
  { const [ctx, pg] = await L.nuevo(br, 440, 956, 'v8', { reduce: true }); await E.capa(pg); await falla(pg); await E.poner(pg, 'base', 'light');
    await pg.evaluate(() => { document.documentElement.dataset.reac = 'camino'; tab = 'today'; render(); }); await pg.waitForTimeout(300);
    const r = await pg.evaluate(() => { document.querySelector('nav [data-action=tab][data-tab=debts]').click(); const A = document.getAnimations().filter(a => a.effect.target.closest && a.effect.target.closest('.rc-ruta')).length; const m = document.querySelector('.rc-marca'); return { animaciones: A, marcaOpacidad: +getComputedStyle(m).opacity }; });
    res.reducir = { ...r, pasa: r.animaciones === 0 && r.marcaOpacidad === 1 };
    const c = await pg.evaluate(() => { const r = document.querySelector('#planCard').getBoundingClientRect(); scrollTo(0, r.top + scrollY - 20); return true; }); await pg.waitForTimeout(100);
    await pg.screenshot({ path: path.join(D, 'camino-440-dia-reducir-movimiento-0ms.png') });
    await ctx.close(); }
  await br.close(); L.cerrar();
  const ok = Object.values(res).filter(x => x.pasa).length; console.log(JSON.stringify(res, null, 1)); console.log(`movimiento ${ok} de ${Object.keys(res).length}`);
  fs.writeFileSync(path.join(__dirname, 'datos', process.env.FALLA ? 'cuadros-falla.json' : 'cuadros.json'), JSON.stringify(res, null, 1));
  if (ok < Object.keys(res).length) process.exitCode = 1;
})();
