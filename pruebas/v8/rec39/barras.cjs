// barras.cjs · spec 6v8.29 (fila 39), lo que Diseño dejó SIN RESOLVER: las barras del iPhone (6m.1 c). Mide, no arregla.
// Como la maqueta de Diseño: la barra de estado se simula con :root{padding-top:62px} a 440 y 47 a 390 (Chromium no la tiene), estado base, de noche.
// En cada paso de los cuatro recorridos dice si el marco o la tarjeta quedan dentro de esa franja de arriba. Siempre sale con 0: es una medida.
// Uso, desde pruebas/:  NODE_PATH=$(npm root -g) CHROME=… node v8/rec39/barras.cjs   (MUTANTE=1: sin las capas de la fila 39, para comparar)
const { chromium } = require('playwright'); const L = require('./lib.cjs');
const BARRA = { 440: 62, 390: 47 };
(async () => {
  const br = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
  const out = [];
  for (const w of [440, 390]) {
    const [ctx, pg] = await L.abrirCapa(br, { estado: 'base', tema: 'dark', w, h: L.ALTO[w] });
    await pg.addStyleTag({ content: `:root{padding-top:${BARRA[w]}px}` });
    let n = 0, malos = [];
    for (const tb of ['today', 'debts', 'savings', 'progress']) {
      let ok = await L.iniciar(pg, tb), antes = '';
      for (let k = 0; ok && k < 10; k++) {
        const m = await pg.evaluate(() => { if (!(typeof tourI === 'number' && tourI >= 0)) return null; const h = document.getElementById('tourHole'), c = document.getElementById('tour');
          const L = document.getElementById('tourLayer'), hv = !h.hidden && !L.hidden && !L.classList.contains('nf');
          return { id: tourTab + ':' + tourI, n: tourL.length, t: document.getElementById('tourT').textContent, hy: hv ? h.getBoundingClientRect().top : null, cy: c.getBoundingClientRect().top }; });
        if (!m || m.id === antes) break; antes = m.id; n++;
        const b = BARRA[w]; if ((m.hy != null && m.hy < b - .5) || m.cy < b - .5) malos.push(`${m.id} «${m.t}» (marco ${m.hy == null ? '—' : Math.round(m.hy)}, tarjeta ${Math.round(m.cy)})`);
        if (+m.id.split(':')[1] + 1 >= m.n) break;
        ok = await L.siguiente(pg);
      }
      await L.cerrar(pg);
    }
    out.push(`${w} (barra de ${BARRA[w]} px): ${malos.length} de ${n} pasos con el marco o la tarjeta dentro de la barra` + (malos.length ? ': ' + malos.join(' · ') : ''));
    await ctx.close();
  }
  await br.close();
  console.log((process.env.MUTANTE === '1' ? '[sin la fila 39] ' : '') + out.join('\n'));
})();
