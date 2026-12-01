// cuadros.js · el movimiento de «El camino recorrido»: cuadros cada 100 ms a 440 de día (cuadros/) y tres pruebas que salen con 1:
//  (1) duracion: la última animación de la capa termina a 600 ms o antes y corre una sola vez (iterations 1);
//  (2) una-vez: otro render() sin cambiar de pestaña no vuelve a animar (por ejemplo, al cerrar una hoja); volver a entrar a la pestaña, sí;
//  (3) reducir: con «reducir movimiento» no hay ninguna animación y la línea y los tres puntos se ven enteros.
// FALLA=1: la línea tarda 900 ms y anima en cada render → (1) y (2) tienen que fallar.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const h = require('./h');
const D = path.join(__dirname, 'cuadros'); const FALLA = process.env.FALLA || '';
const PROP = process.env.PROP || 'camino-recorrido', SUF = PROP === 'camino-recorrido' ? '' : '-' + PROP; // PROP=todo-un-camino: lo mismo para la tercera (datos/cuadros-todo-un-camino.json)
const DE_LA_CAPA = () => document.getAnimations().filter(a => { const t = a.effect && a.effect.target; return t && t.closest && t.closest('.rp-camino'); });
(async () => { await h.servir(); fs.mkdirSync(D, { recursive: true }); const br = await chromium.launch(); const res = {};
  const falla = async pg => { if (FALLA) { await pg.addStyleTag({ content: '#view .rp-ruta.rp-anima .rp-parada::before,#view .rp-ruta.rp-anima .rp-conmes::after{animation:rp-traza 900ms linear both!important}' }); await pg.addScriptTag({ content: "window.__v8runs.push(()=>{const r=document.querySelector('#view .rp-ruta');if(r)r.classList.add('rp-anima');})" }); } };
  { const [ctx, pg] = await h.nuevo(br, 440, 956, 'v8'); await h.estado(pg, 'base', 'light'); await h.capa(pg, PROP); await falla(pg);
    await pg.evaluate(() => { tab = 'today'; render(); }); await pg.waitForTimeout(400);
    const fin = await pg.evaluate(F => { document.querySelector('#nav [data-action=tab][data-tab=progress]').click(); const A = eval('(' + F + ')')(); A.forEach(a => a.pause()); return { fin: Math.max(0, ...A.map(a => a.effect.getComputedTiming().endTime)), n: A.length, veces: Math.max(0, ...A.map(a => a.effect.getComputedTiming().iterations)) }; }, DE_LA_CAPA.toString());
    res.duracion = { finMs: Math.round(fin.fin), animaciones: fin.n, veces: fin.veces, pasa: fin.fin > 0 && fin.fin <= 600 && fin.veces === 1 };
    // cuadros: cada momento se fija con CSS (animación en pausa y retraso negativo = −t), reiniciada; lo que anima la v8 (fundido de la pestaña, carretes) se deja terminar antes
    await pg.evaluate(() => document.getAnimations().forEach(a => { const t = a.effect && a.effect.target; if (!(t && t.closest && t.closest('.rp-camino'))) a.finish(); })); await pg.waitForTimeout(1900);
    await pg.evaluate(() => { const r = document.querySelector('#rpCamino').getBoundingClientRect(); scrollTo(0, r.top + scrollY - 20); }); await pg.waitForTimeout(150);
    if (!FALLA) for (let t = 0; t <= 700; t += 100) {
      const st = await pg.addStyleTag({ content: `#view .rp-ruta.rp-anima .rp-parada::before{animation-play-state:paused!important;animation-delay:calc(450ms / var(--n) * var(--i) - ${t}ms)!important}#view .rp-ruta.rp-anima+.rp-pie.rp-mas::before{animation-play-state:paused!important;animation-delay:${450 - t}ms!important}#view .rp-ruta.rp-anima .rp-conmes::after{animation-play-state:paused!important;animation-delay:calc(450ms / var(--n) * var(--i) - ${t}ms)!important}` });
      await pg.evaluate(() => { const r = document.querySelector('#view .rp-ruta'); r.classList.remove('rp-anima'); void r.offsetWidth; r.classList.add('rp-anima'); }); await pg.waitForTimeout(150);
      const c = await pg.evaluate(() => { const r = document.querySelector('#rpCamino').getBoundingClientRect(); return { x: r.left, y: Math.max(0, r.top), width: r.width, height: Math.min(r.height, innerHeight - Math.max(0, r.top)) }; });
      await pg.screenshot({ path: path.join(D, `${PROP}-440-dia-${String(t).padStart(3, '0')}ms.png`), clip: c }); await st.evaluate(n => n.remove()); }
    await pg.evaluate(() => document.getAnimations().forEach(a => a.finish()));
    const n1 = await pg.evaluate(F => { render(); return eval('(' + F + ')')().length; }, DE_LA_CAPA.toString());
    // abrir y cerrar una hoja (el álbum) tampoco vuelve a animar
    await pg.click('#view .rp-cabeza [data-action=album]'); await pg.waitForTimeout(600); await pg.evaluate(() => closeSheet(true)); await pg.waitForTimeout(500);
    const n1b = await pg.evaluate(F => eval('(' + F + ')')().filter(a => a.playState === 'running').length, DE_LA_CAPA.toString());
    await pg.evaluate(() => { document.querySelector('#nav [data-action=tab][data-tab=today]').click(); }); await pg.waitForTimeout(500);
    const n2 = await pg.evaluate(F => { document.querySelector('#nav [data-action=tab][data-tab=progress]').click(); return eval('(' + F + ')')().length; }, DE_LA_CAPA.toString());
    res.unaVez = { animacionesConOtroRender: n1, animacionesAlCerrarUnaHoja: n1b, animacionesAlEntrarOtraVez: n2, pasa: n1 === 0 && n1b === 0 && n2 > 0 };
    await ctx.close(); }
  { const [ctx, pg] = await h.nuevo(br, 440, 956, 'v8', { reducedMotion: 'reduce' }); await h.estado(pg, 'base', 'light'); await h.capa(pg, PROP); await falla(pg);
    await pg.evaluate(() => { tab = 'today'; render(); }); await pg.waitForTimeout(400);
    const r = await pg.evaluate(F => { document.querySelector('#nav [data-action=tab][data-tab=progress]').click(); const A = eval('(' + F + ')')().length; const p = document.querySelector('#view .rp-ruta .rp-parada'), pie = document.querySelector('#view .rp-pie.rp-mas');
      return { animaciones: A, lineaEscala: getComputedStyle(p, '::before').transform, puntosOpacidad: pie ? +getComputedStyle(pie, '::before').opacity : null }; }, DE_LA_CAPA.toString());
    res.reducir = { ...r, pasa: r.animaciones === 0 && (r.lineaEscala === 'none' || r.lineaEscala === 'matrix(1, 0, 0, 1, 0, 0)') && r.puntosOpacidad === 1 };
    await pg.waitForTimeout(100); await pg.evaluate(() => { const r = document.querySelector('#rpCamino').getBoundingClientRect(); scrollTo(0, r.top + scrollY - 20); }); await pg.waitForTimeout(100);
    if (!FALLA) await pg.screenshot({ path: path.join(D, `${PROP}-440-dia-reducir-movimiento-000ms.png`) });
    await ctx.close(); }
  await br.close(); h.cerrar();
  const ok = Object.values(res).filter(x => x.pasa).length; console.log(JSON.stringify(res, null, 1)); console.log(`movimiento ${ok} de ${Object.keys(res).length}` + (FALLA ? ' (sabotaje)' : ''));
  fs.writeFileSync(path.join(__dirname, 'datos', FALLA ? `cuadros${SUF}-falla.json` : `cuadros${SUF}.json`), JSON.stringify(res, null, 1));
  process.exit(ok < Object.keys(res).length ? 1 : 0); })();
