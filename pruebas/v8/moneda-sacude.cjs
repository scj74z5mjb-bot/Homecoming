// Copia de la sonda de Revisión (17 nov, revision/2026-11-17-v8-filas-44-46-48b-guiones/fila47/sacude.cjs), igual salvo esta cabecera y la ruta por defecto.
// Hallazgo 2: el símbolo se sacude con el campo. Falla con f73c5108 (0 de 2). Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/moneda-sacude.cjs · APP= otra app
// Revisión 17 nov · fila 47: la sacudida de error (input.shake, translateX ±6 px por 0,32 s) con el símbolo de la capa 66. El spec 6v8.38 dice que
// la sacudida sigue igual y que el símbolo va dentro del campo. Se pone la clase como la pone la app (classList.add('shake')), se congela la animación
// en 20 % (−6 px) y 40 % (+6 px) y se mide dónde quedan el borde izquierdo del campo y el símbolo. Uso: APP=<index.html> node sacude.cjs
// ARREGLO=1 agrega una regla de CSS que sacude también el símbolo (una idea para el constructor, probada aquí; la app no la tiene).
const { chromium } = require('playwright');
(async () => {
  const br = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {}); const out = [];
  for (const W of [440, 320]) {
    const ctx = await br.newContext({ serviceWorkers: 'block', viewport: { width: W, height: W === 440 ? 956 : 568 } }); const pg = await ctx.newPage();
    await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00')); await pg.goto('file://' + (process.env.APP || require('path').join(__dirname, '..', '..', 'app', 'index.html'))); await pg.waitForFunction(() => typeof loadDemo === 'function');
    await pg.evaluate(() => { loadDemo('base'); S.demo = false; S.onboarded = true; S.toured = true; S.tourStep = null; S.lang = 'es'; S.cur = '₡'; S.tips = { today: 1, debts: 1, savings: 1, progress: 1 }; save(true); render(); wizOpen(); wiz.step = 2; renderWiz(); });
    if (process.env.ARREGLO === '1') await pg.addStyleTag({ content: '.mn-amt>input.shake~.mn-sym{animation:hcShake .32s ease}' });   // solo para ver si un arreglo así alcanza; no es de la app
    await pg.waitForTimeout(900);
    const r = await pg.evaluate(() => { const i = [...document.querySelectorAll('input[data-amt]')].find(x => x.checkVisibility() && !x.closest('.yp-amt')); if (!i) return null;
      const s = i.parentElement.classList.contains('mn-amt') ? i.parentElement.querySelector(':scope>.mn-sym') : null;
      const m = () => { const a = i.getBoundingClientRect(), b = s ? s.getBoundingClientRect() : null; return { borde: +a.left.toFixed(1), simbolo: b ? +b.left.toFixed(1) : null, delBorde: b ? +(b.left - a.left).toFixed(1) : null }; };
      const quieto = m(); i.classList.remove('shake'); void i.offsetWidth; i.classList.add('shake');
      const an = i.getAnimations().find(a => a.animationName === 'hcShake'); if (!an) return { id: i.id, quieto, sinAnimacion: true };
      const otras = s ? s.getAnimations() : []; const pon = ms => { an.pause(); an.currentTime = ms; otras.forEach(a => { a.pause(); a.currentTime = ms; }); };
      pon(64); const izq = m(); pon(128); const der = m(); an.cancel(); otras.forEach(a => a.cancel()); i.classList.remove('shake');
      return { id: i.id, quieto, izq, der }; });
    out.push({ W, r }); await ctx.close();
  }
  await br.close();
  let mal = 0; for (const o of out) { const r = o.r; console.log(JSON.stringify(o));
    if (r && r.quieto.delBorde !== null && r.izq) { const cambia = Math.max(Math.abs(r.izq.delBorde - r.quieto.delBorde), Math.abs(r.der.delBorde - r.quieto.delBorde)); if (cambia > .5) { mal++; console.log(`  ${o.W}: el símbolo no se mueve con el campo: su distancia al borde cambia ${cambia.toFixed(1)} px`); } } }
  console.log(`${out.length - mal} de ${out.length} anchos con el símbolo pegado al campo durante la sacudida`); process.exit(mal ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
