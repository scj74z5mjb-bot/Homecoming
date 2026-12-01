// cuadros.js · el movimiento, cada 100 ms, a 440 de día. El único movimiento de la maqueta es el de la v8 al abrir y cerrar una pantalla
// (la hoja de pantalla completa entra desde la derecha; al volver, sale hacia la derecha). La capa no agrega ninguno.
// Las animaciones se detienen y se ponen en 0, 100, 200… ms (document.getAnimations), así cada cuadro es exacto y repetible. También con «reducir movimiento».
const { chromium } = require('playwright'); const h = require('./h'); const fs = require('fs'), path = require('path');
const OUT = path.join(__dirname, 'cuadros'); fs.mkdirSync(OUT, { recursive: true });
(async () => {
  await h.servir(); const br = await chromium.launch(); const res = {};
  for (const reduce of [false, true]) {
    const [ctx, pg] = await h.nuevo(br, 440, 956, 'v8', { reduce }); await h.estado(pg, 'base', 'light'); await h.capa(pg, 'numeros-a-la-vista'); await h.entrar(pg);
    for (const [fase, accion] of [['abrir', () => document.querySelector('#view .aj-grupo[data-g="datos"] .aj-cab').click()], ['volver', () => document.querySelector('#fullBar button').click()]]) {
      // el toque y la pausa van en el mismo instante: nada avanza antes del cuadro 0
      const an = await pg.evaluate(a => { (0, eval)('(' + a + ')')(); const l = document.getAnimations({ subtree: true }).concat([...document.querySelectorAll('.scr-copy')].flatMap(c => c.shadowRoot ? c.shadowRoot.getAnimations({ subtree: true }) : [])); l.forEach(x => x.pause()); window.__an = l;
        return l.map(x => ({ que: (x.transitionProperty || x.animationName || 'animate()') + ' en ' + ((x.effect && x.effect.target && (x.effect.target.id || x.effect.target.className)) || '?'), ms: x.effect ? x.effect.getComputedTiming().endTime : null })); }, accion.toString());
      const dur = Math.max(0, ...an.map(x => x.ms || 0)); res[fase + (reduce ? '-reducir' : '')] = { animaciones: an, duracion: dur };
      if (!reduce) for (let t = 0; t <= 600; t += 100) { await pg.evaluate(t => window.__an.forEach(x => { try { x.currentTime = Math.min(t, x.effect.getComputedTiming().endTime); } catch (e) {} }), t); await pg.waitForTimeout(60); await pg.screenshot({ path: path.join(OUT, `a-la-vista-${fase}-tus-datos-${String(t).padStart(3, '0')}ms.png`) }); }
      await pg.evaluate(() => { window.__an.forEach(x => { try { x.finish(); } catch (e) {} }); }); await pg.waitForTimeout(700);
    }
    res['consola' + (reduce ? '-reducir' : '')] = pg._err.slice(); await ctx.close();
  }
  await br.close(); h.cerrar(); fs.writeFileSync(path.join(__dirname, 'datos', 'cuadros.json'), JSON.stringify(res, null, 1)); console.log(JSON.stringify(res, null, 1));
})();
