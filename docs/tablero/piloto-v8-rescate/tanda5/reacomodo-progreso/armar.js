// armar.js · capturas de Progreso, alto completo. Uso: node armar.js   (ANCHOS=440 ESTADOS=base TEMAS=light QUE=v8,lo-que-llevas para una parte)
// Salen en capturas/:  antes-7114-<estado>-<ancho>-<dia|noche>.png · v8-hoy-… · lo-que-llevas-… · camino-recorrido-… · todo-un-camino-…
//   camino-recorrido-otras-… y camino-recorrido-otras-abierto-…  (variante «Ver las otras {n}», cerrada y abierta; solo base y muchos)
//   lo-que-llevas-lista-… y camino-recorrido-lista-…              (variante «Tu lista se queda»; solo base y pagadas)
// «Préstamo Popular» del ejemplo se renombra a «Préstamo personal» en h.estado (sin marcas en las capturas).
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs'); const h = require('./h');
const ANCHOS = (process.env.ANCHOS || '440,390,320').split(',').map(Number), TEMAS = (process.env.TEMAS || 'light,dark').split(','), ESTADOS = (process.env.ESTADOS || h.ESTADOS.join(',')).split(',');
const QUE = (process.env.QUE || 'a114,v8,lo-que-llevas,camino-recorrido,todo-un-camino,camino-recorrido+otras,lo-que-llevas+lista,camino-recorrido+lista').split(',');
const VARI = { otras: { reacResto: 'otras' }, lista: { reacLista: 'queda' } }, VARI_ESTADOS = { otras: ['base', 'muchos'], lista: ['base', 'pagadas'] };
const SAL = path.join(__dirname, 'capturas'); fs.mkdirSync(SAL, { recursive: true });
(async () => { await h.servir(); const br = await chromium.launch(); const filas = [];
  const [c0, p0] = await h.nuevo(br, 440, 956, 'v8'); const CACHE = await h.guardarEstados(p0, ESTADOS); await c0.close(); // los estados, armados una vez por los caminos reales
  for (const que of QUE) for (const w of ANCHOS) {
    const alto = w <= 320 ? 568 : w <= 390 ? 844 : 956, cual = que === 'a114' ? 'a114' : 'v8', [prop, vari] = que.split('+');
    const [ctx, pg] = await h.nuevo(br, w, alto, cual);
    await h.estado(pg, 'base', 'light');
    await h.capa(pg, cual === 'a114' || que === 'v8' ? '' : prop, vari ? VARI[vari] : null);
    for (const st of ESTADOS) { if (que === 'a114' && st !== 'base') continue; if (vari && !VARI_ESTADOS[vari].includes(st)) continue;
      for (const th of TEMAS) for (const abierto of (vari === 'otras' ? [false, true] : [false])) {
        if (que === 'a114') await h.estado(pg, st, th); else await h.reponer(pg, CACHE[st], th);
        if (abierto) { await pg.evaluate(() => { const b = document.querySelector('#view .rp-pliegue'); if (b) b.click(); }); await pg.waitForTimeout(300); }
        const H = await pg.evaluate(() => document.documentElement.scrollHeight); await pg.setViewportSize({ width: w, height: Math.max(alto, H) }); await pg.waitForTimeout(350);
        const n = `${que === 'a114' ? 'antes-7114' : que === 'v8' ? 'v8-hoy' : que.replace('+', '-')}${abierto ? '-abierto' : ''}-${st}-${w}-${th === 'light' ? 'dia' : 'noche'}.png`;
        await pg.screenshot({ path: path.join(SAL, n), animations: 'disabled' }); await pg.setViewportSize({ width: w, height: alto });
        filas.push({ n, alto: H, err: pg._err.length }); if (pg._err.length) console.log('ERRORES', n, pg._err.slice(0, 2)); pg._err.length = 0;
      } }
    await ctx.close(); process.stderr.write(`${que} ${w} listo\n`);
  }
  await br.close(); h.cerrar(); const AJ = path.join(__dirname, 'datos', 'armar.json'); // con QUE (una parte), lo demás de la lista se queda como estaba
  let todas = filas; if (process.env.QUE && fs.existsSync(AJ)) { const ya = new Set(filas.map(f => f.n)); todas = JSON.parse(fs.readFileSync(AJ, 'utf8')).filter(f => !ya.has(f.n)).concat(filas); }
  fs.writeFileSync(AJ, JSON.stringify(todas, null, 1));
  console.log('capturas', filas.length, '· con errores de consola', filas.filter(f => f.err).length); process.exit(0); })();
