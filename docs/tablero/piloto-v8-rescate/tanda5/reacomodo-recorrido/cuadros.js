// cuadros.js — el movimiento de «Un solo recorrido, por paradas» a 440 de día: los cuadros del viaje entre dos paradas, cada 100 ms
// (cuadros/viaje-<de>-a-<a>-NNNNms.png), tomados de la grabación de pantalla del navegador mientras el recorrido corre de verdad
// (no se pausa nada: cada cuadro es el último que el navegador pintó antes de ese momento). Mide además cuánto tarda cada «Siguiente»
// desde el toque hasta que el paso queda encendido y quieto, y comprueba tres reglas que salen con 1:
//   (1) capa-600: lo que la capa AGREGA en un cambio de pestaña (apagar la ventana y el fundido de la pestaña, hasta que la app da el paso) dura 600 ms o menos
//       (la regla de la tanda). Lo que sigue es el viaje entre pasos de la app, que ya existe y ya pasa de 600 ms (0,75–0,95 s, spec 6l T5): se mide y se informa aparte;
//   (2) encendido-1500: cada «Siguiente» queda encendido y quieto en 1500 ms o menos;
//   (3) reducir: con «reducir movimiento» el paso cambia sin viaje (ninguna animación en la capa del recorrido 50 ms después del toque) y queda bien puesto.
// FALLA=lento: cada paso espera 900 ms de más → (1) y (2) tienen que fallar. FALLA=mueve: una animación de adorno en la tarjeta → (3) tiene que fallar.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const H = require('./h'), R = require('./rec');
// PROP=recorrido-en-la-barra mide la tercera propuesta: cuadros en cuadros-barra/, datos en datos/cuadros-en-la-barra.json, y una regla más (franja-quieta)
const PROP = process.env.PROP || 'recorrido-por-paradas', BARRA = PROP === 'recorrido-en-la-barra', SUF = BARRA ? '-en-la-barra' : '';
const OUT = path.join(__dirname, BARRA ? 'cuadros-barra' : 'cuadros'); fs.mkdirSync(OUT, { recursive: true });
const FALLA = process.env.FALLA || '';
if (!FALLA) for (const f of fs.readdirSync(OUT)) if (/\.png$/.test(f)) fs.unlinkSync(path.join(OUT, f)); // una corrida buena empieza con la carpeta limpia
// FALLA=salta (solo «en la barra»): la franja deja de ir fija sobre la barra → franja-quieta tiene que fallar
const SAB = { salta: 'html[data-rec=barra] .tour.rec-barra{position:absolute!important;bottom:auto!important;top:120px!important}html[data-rec=barra] .tour.rec-barra h3{margin-top:0}', lento: '', mueve: '@keyframes sab{from{transform:scale(.9)}to{transform:scale(1)}}.tour{animation:sab 1.2s infinite alternate!important}' };
const SABJS = { lento: `(function(){const o=window.tourStep;window.tourStep=function(d){const a=arguments;if(typeof tourI==='number'&&tourI>=0){setTimeout(()=>o.apply(window,a),900);return;}return o.apply(this,a);};})()` };
(async () => {
  await H.servir(); const br = await chromium.launch(); const res = { pasos: [], reducir: null };
  { const [ctx, pg] = await H.nuevo(br, 440, 956, { dsf: 1 });
    await H.estado(pg, 'base', 'light'); await H.capa(pg, PROP, SAB[FALLA] || ''); if (SABJS[FALLA]) await pg.addScriptTag({ content: SABJS[FALLA] });
    await pg.evaluate(() => document.querySelector('[data-action=settings]').click()); await pg.waitForTimeout(600);
    await pg.evaluate(() => document.querySelector('[data-action=tour]:not([data-tt])').click()); await R.espera(pg); await pg.waitForTimeout(600);
    const cdp = await ctx.newCDPSession(pg); let frames = [];
    cdp.on('Page.screencastFrame', f => { frames.push({ ts: f.metadata.timestamp * 1000, data: f.data }); cdp.send('Page.screencastFrameAck', { sessionId: f.sessionId }).catch(() => {}); });
    const n = await pg.evaluate(() => tourL.length);
    for (let i = 0; i < n - 1; i++) {
      const de = await pg.evaluate(R.PASO); frames = [];
      await cdp.send('Page.startScreencast', { format: 'png', everyNthFrame: 1 }); await pg.waitForTimeout(250);
      const t0 = Date.now();
      // el toque y el reloj del paso, dentro de la página: cuándo cambia la pestaña y cuándo queda encendido y quieto
      const tiempos = await pg.evaluate(QUIETA => new Promise(res => { const q = new Function('return (' + QUIETA + ')()'); const a = performance.now(), tab0 = tab, i0 = tourI; let tTab = null, tPaso = null;
        document.getElementById('tourNext').click();
        (function mira() { const t = performance.now() - a; if (tTab == null && tab !== tab0) tTab = t; if (tPaso == null && tourI !== i0) tPaso = t;
          if (tourI !== i0 && q() && !document.getElementById('tourLayer').classList.contains('rec-cruza') && !document.getAnimations().some(x => x.id === 'tv' && x.playState === 'running')) return res({ cambiaPestana: tTab == null ? null : Math.round(tTab), cambiaPaso: Math.round(tPaso), encendido: Math.round(t) });
          if (t > 6000) return res({ cambiaPestana: tTab, cambiaPaso: tPaso, encendido: null }); requestAnimationFrame(mira); })(); }), R.QUIETA.toString());
      await pg.waitForTimeout(350); await cdp.send('Page.stopScreencast'); await pg.waitForTimeout(100);
      const a = await pg.evaluate(R.PASO);
      const fin = Math.ceil(((tiempos.encendido || 2000) + 100) / 100) * 100, nombres = [];
      for (let t = 0; t <= Math.min(fin, 3000); t += 100) { const f = frames.filter(x => x.ts <= t0 + t + 8).pop() || frames[0]; if (!f) continue;
        const nom = `viaje-${i + 1}-${de.tab}-a-${i + 2}-${a.tab}-${String(t).padStart(4, '0')}ms.png`; if (!FALLA) fs.writeFileSync(path.join(OUT, nom), Buffer.from(f.data, 'base64')); nombres.push(nom); } // los sabotajes no dejan cuadros
      res.pasos.push({ de: `${i + 1} ${de.tab} «${de.titulo}»`, a: `${i + 2} ${a.tab} «${a.titulo}»`, cruzaPestana: de.tab !== a.tab, ...tiempos, cuadrosGrabados: frames.length, cuadros: nombres.length, bordeDe: +(de.tarjeta.y + de.tarjeta.h).toFixed(1), bordeA: +(a.tarjeta.y + a.tarjeta.h).toFixed(1), pasa: tiempos.encendido != null && tiempos.encendido <= 1500, capaPasa: de.tab === a.tab || (tiempos.cambiaPaso != null && tiempos.cambiaPaso <= 600), menosDe600: tiempos.encendido != null && tiempos.encendido <= 600 });
    }
    await ctx.close(); }
  { const [ctx, pg] = await H.nuevo(br, 440, 956, { dsf: 1, quieto: true });
    await H.estado(pg, 'base', 'light'); await H.capa(pg, PROP, SAB[FALLA] || ''); if (SABJS[FALLA]) await pg.addScriptTag({ content: SABJS[FALLA] });
    await pg.evaluate(() => document.querySelector('[data-action=settings]').click()); await pg.waitForTimeout(600);
    await pg.evaluate(() => document.querySelector('[data-action=tour]:not([data-tt])').click()); await R.espera(pg);
    const r = await pg.evaluate(() => new Promise(res => { const a = performance.now(); document.getElementById('tourNext').click(); const sinc = { tab, i: tourI };
      setTimeout(() => { const A = document.getAnimations().filter(x => x.playState === 'running' && x.effect && x.effect.target && x.effect.target.closest && x.effect.target.closest('#tourLayer,#tour,#view')).length;
        const h = document.getElementById('tourHole').getBoundingClientRect(), e = tourEl().getBoundingClientRect();
        res({ pestanaEnElMismoToque: sinc.tab, pasoEnElMismoToque: sinc.i, animaciones50ms: A, ventanaSobreLoIluminado: Math.abs(h.left - (e.left - 9)) < 2 && Math.abs(h.top - (e.top - 9)) < 2, tarjetaOpaca: getComputedStyle(document.getElementById('tour')).opacity === '1' }); }, 50); }));
    await pg.screenshot({ path: path.join(OUT, 'viaje-1-a-2-reducir-movimiento-0050ms.png') });
    res.reducir = { ...r, pasa: r.pestanaEnElMismoToque === 'debts' && r.pasoEnElMismoToque === 1 && r.animaciones50ms === 0 && r.ventanaSobreLoIluminado && r.tarjetaOpaca };
    await ctx.close(); }
  await br.close(); H.cerrar();
  const reglas = { 'capa-600': res.pasos.length > 0 && res.pasos.every(p => p.capaPasa), 'encendido-1500': res.pasos.length > 0 && res.pasos.every(p => p.pasa), reducir: res.reducir.pasa };
  if (BARRA) reglas['franja-quieta'] = res.pasos.length > 0 && res.pasos.every(p => Math.abs(p.bordeDe - p.bordeA) < 1); // la franja no cambia de lugar entre pasos (su borde de abajo, pegado a la barra)
  for (const p of res.pasos) console.log(`${p.pasa ? '✓' : '✗'} ${p.de} → ${p.a}: ${p.cruzaPestana ? 'cambia de pestaña a los ' + p.cambiaPestana + ' ms, ' : ''}encendido a los ${p.encendido} ms${p.cruzaPestana ? ' (la capa agrega ' + p.cambiaPaso + ' ms)' : ''} · ${p.cuadros} cuadros`);
  console.log(`${res.reducir.pasa ? '✓' : '✗'} reducir movimiento: ${JSON.stringify(res.reducir)}`);
  console.log(`encendido en 600 ms o menos (la regla de la tanda, contando el viaje de la app): ${res.pasos.filter(p => p.menosDe600).length} de ${res.pasos.length}`);
  const ok = Object.values(reglas).filter(Boolean).length, N = Object.keys(reglas).length; console.log(`movimiento ${ok} de ${N} · ${Object.entries(reglas).map(([k, v]) => (v ? '✓ ' : '✗ ') + k).join(' · ')}`);
  fs.writeFileSync(path.join(__dirname, 'datos', 'cuadros' + (FALLA ? '-falla-' + FALLA : '') + SUF + '.json'), JSON.stringify({ reglas, ...res }, null, 1));
  // cada corrida buena queda anotada: los tiempos dependen de qué tan ocupada esté la máquina, y una sola corrida engaña
  if (!FALLA) { const fc = path.join(__dirname, 'datos', 'cuadros-corridas' + SUF + '.json'); const prev = fs.existsSync(fc) ? JSON.parse(fs.readFileSync(fc, 'utf8')) : [];
    prev.push({ hora: new Date().toISOString(), encendido: res.pasos.map(p => p.encendido), agrega: res.pasos.map(p => p.cruzaPestana ? p.cambiaPaso : 0), menosDe600: res.pasos.filter(p => p.menosDe600).length }); fs.writeFileSync(fc, JSON.stringify(prev, null, 1)); }
  process.exit(ok < N ? 1 : 0);
})();
