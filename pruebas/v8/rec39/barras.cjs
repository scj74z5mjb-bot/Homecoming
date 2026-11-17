// barras.cjs · spec 6v8.29 (fila 39) · las barras del iPhone (6m.1 c). Antes solo medía; desde el arreglo del 17 nov (regla 9 de v8/js/59-recorrido-ajuste.js) es una
// prueba: sale con 1 si en algún paso de los cuatro recorridos el marco o la tarjeta quedan dentro de la barra de estado, o el marco a menos de 8 px de ella.
// Chromium no tiene esa barra: se simula. No comprobado en iPhone. Estado base, de noche, a 440 × 956 (barra de 62 px), 390 × 844 (47) y 320 × 568 (20).
//   SIM=env (por defecto): env(safe-area-inset-top) de verdad, por CDP (solo Chromium). El body toma su relleno (6p), el encabezado sus 48 px de aire (6p.1 a)
//               y la variable --rec39-barra su valor por defecto. Es la que prueba la cadena entera.
//   SIM=cuerpo: lo mismo con CSS, sin CDP (body{padding-top}, .brand-bar{padding-top:48px}, :root{--rec39-barra}).
//   SIM=raiz:   la simulación de Diseño del 16 nov (:root{padding-top}): la app de base no sabe de la barra; solo la capa 59, por --rec39-barra.
//   SAB=iphone: apaga la regla 9 (<html data-rec39off="iphone">). Tiene que fallar.   MUTANTE=1: sin las capas de la fila 39.
//   ANCHOS=440,390,320   ESTADO=base   TEMA=dark   VER=1 (una línea por paso)
// Uso, desde pruebas/:  NODE_PATH=$(npm root -g) CHROME=… node v8/rec39/barras.cjs
const { chromium } = require('playwright'); const L = require('./lib.cjs');
const BARRA = L.BARRA, SIM = process.env.SIM || 'env', SAB = process.env.SAB || '', ANCHOS = (process.env.ANCHOS || '440,390,320').split(',').map(Number);
(async () => {
  if (SAB && SAB !== 'iphone') throw new Error('sabotaje desconocido');
  const br = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
  const out = []; let fallas = 0, errores = 0;
  for (const w of ANCHOS) {
    const b = BARRA[w]; if (!b) throw new Error('no hay barra para el ancho ' + w);
    const [ctx, pg] = await L.abrirCapa(br, { estado: process.env.ESTADO || 'base', tema: process.env.TEMA || 'dark', w, h: L.ALTO[w] });
    await L.simBarra(pg, w, SIM);
    if (SAB) await pg.evaluate(o => { document.documentElement.dataset.rec39off = o; }, SAB);
    let n = 0; const dentro = [], cerca = [];
    for (const tb of ['today', 'debts', 'savings', 'progress']) {
      let ok = await L.iniciar(pg, tb), antes = '';
      for (let k = 0; ok && k < 10; k++) {
        const m = await pg.evaluate(() => { if (!(typeof tourI === 'number' && tourI >= 0)) return null; const h = document.getElementById('tourHole'), c = document.getElementById('tour');
          const L = document.getElementById('tourLayer'), hv = !h.hidden && !L.hidden && !L.classList.contains('nf'), e = tourEl();
          return { id: tourTab + ':' + tourI, n: tourL.length, t: document.getElementById('tourT').textContent, hy: hv ? h.getBoundingClientRect().top : null, cy: c.getBoundingClientRect().top, lado: c.dataset.side, enBarra: !!(e && e.closest('.tabs')) }; });
        if (!m || m.id === antes) break; antes = m.id; n++;
        const que = `${m.id} «${m.t}» (marco ${m.hy == null ? '—' : Math.round(m.hy)}, tarjeta ${Math.round(m.cy)})`;
        if (process.env.VER) console.log(`  ${w} ${que} ${m.lado}`);
        if ((m.hy != null && m.hy < b - .5) || m.cy < b - .5) dentro.push(que);
        else if (m.hy != null && !m.enBarra && m.hy < b + 8 - .5) cerca.push(que);
        if (+m.id.split(':')[1] + 1 >= m.n) break;
        ok = await L.siguiente(pg);
      }
      await L.cerrar(pg);
    }
    if (pg._err.length) { errores++; console.log(`  ${w}: errores de consola: ${JSON.stringify(pg._err).slice(0, 400)}`); }
    fallas += dentro.length + cerca.length;
    out.push(`${w} (barra de ${b} px): ${dentro.length} de ${n} pasos con el marco o la tarjeta dentro de la barra` + (dentro.length ? ': ' + dentro.join(' · ') : '') + ` | ${cerca.length} de ${n} con el marco a menos de 8 px de la barra` + (cerca.length ? ': ' + cerca.join(' · ') : ''));
    await ctx.close();
  }
  await br.close();
  console.log((process.env.MUTANTE === '1' ? '[sin la fila 39] ' : '') + (SAB ? '[sabotaje ' + SAB + '] ' : '') + `[barra simulada: ${SIM}]\n` + out.join('\n'));
  process.exit(fallas || errores ? 1 : 0);
})();
