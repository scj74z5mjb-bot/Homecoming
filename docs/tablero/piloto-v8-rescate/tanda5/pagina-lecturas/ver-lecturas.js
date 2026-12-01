// Capturas (BOCETO) para las ocho lecturas dudosas de «Tu plata» (v8), 14 nov 2026. Uso: node ver-lecturas.js   (CASOS=l1,l6 corre solo esos; SALIDA=carpeta cambia dónde guarda)
// Copia de ../pagina-tu-plata/ver-dudas.js. Pone la capa «Barritas con porcentaje» (reac.js y reac.css, sin cambiarlos), lleva la app a la pantalla de cada lectura,
// captura «como está» y después RETOCA LA PANTALLA (POST) para dibujar la propuesta. Los retoques son solo para la captura: NO están en la capa ni en la app.
// Todo texto que un retoque escribe sale del diccionario de la app con t('clave'); los casos y los retoques están en retoques.js. Las imágenes l-N-*.png las arma imagenes.sh con estas capturas (c-<caso>-<variante>.png).
// Nunca imprime outerHTML ni nada con imágenes en base64: solo innerText y posiciones.
// Puerto propio: 8144.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const R = '/mnt/project-files/diseno/v8-piloto/tanda5/reacomodo-tu-plata'; const h = require(R + '/h');
const S0 = process.env.HC_SCRATCH || '/tmp/claude-0/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/scratchpad';
const JS = fs.readFileSync(R + '/reac.js', 'utf8'), CSS = fs.readFileSync(R + '/reac.css', 'utf8');
const SALIDA = process.env.SALIDA || __dirname;
// Textos NUEVOS (que no existen en el diccionario de la v8): ninguno. Todo lo que escriben los retoques sale de t('clave').
const NUEVO = {};
// ---- a qué pantalla va cada caso (después de poner el estado y la capa)
const IR = {
  plata: async pg => { await pg.evaluate(() => { tab = 'today'; render(); }); await pg.waitForTimeout(300); await pg.evaluate(() => { tab = 'savings'; render(); scrollTo(0, 0); }); await pg.waitForTimeout(1600); },
  deudas: async pg => { await pg.evaluate(() => { tab = 'debts'; render(); scrollTo(0, 0); }); await pg.waitForTimeout(1400); },
  ajustes: async pg => { await pg.evaluate(() => { tab = 'savings'; render(); shSettings(); }); await pg.waitForTimeout(1400); },
  month: async pg => { await pg.evaluate(() => { tab = 'savings'; render(); shMonth(); }); await pg.waitForTimeout(1400); },
  move: async pg => { await pg.evaluate(() => { tab = 'savings'; render(); shMove(); }); await pg.waitForTimeout(1400); },
  budget: async pg => { await pg.evaluate(() => { tab = 'savings'; render(); shBudget(); }); await pg.waitForTimeout(1400); },
  // el consejo «Tu mes» del recorrido de Tu plata (paso 2 de 2), con la función de la app
  tour2: async pg => { await pg.evaluate(() => { tab = 'savings'; render(); scrollTo(0, 0); startTour('savings'); }); await pg.waitForTimeout(1500); await pg.evaluate(() => { tourStep(1); }); await pg.waitForTimeout(1800); },
  paso5: async pg => { await pg.evaluate(() => { wizOpen(); wiz.step = 5; render(); scrollTo(0, 0); }); await pg.waitForTimeout(1400); },
};
// ---- cómo se deja el estado antes de ir (pagos anotados con la función de la app, payCommit)
const PREP = {
  partida: async pg => { await pg.evaluate(() => { const mp = monthPayments().filter(x => !x.paid); payCommit(mp[0].d.id, Math.round(mp[0].amount), 0, 0, localISO(), false); }); await pg.waitForTimeout(900);
    await pg.evaluate(() => { if (typeof sheetOpen === 'function' && sheetOpen()) closeSheet(true); const mp = monthPayments().filter(x => !x.paid); payCommit(mp[0].d.id, 70000, 0, 0, localISO(), false); }); await pg.waitForTimeout(900);
    await pg.evaluate(() => { if (typeof sheetOpen === 'function' && sheetOpen()) closeSheet(true); }); },
  // el ahorro a medias, como «medio-ahorro» de ../pagina-tu-plata/probar-barritas.js: un movimiento de este mes por la mitad de lo que apartás al mes
  medioahorro: async pg => { await pg.evaluate(() => { S.fund.log.push({ id: 'zz', date: localISO(), amount: Math.round(S.fund.monthly / 2) }); save(true); render(); }); await pg.waitForTimeout(600); },
  // todos los pagos del mes anotados enteros (payCommit, uno por uno)
  todapagada: async pg => { for (let i = 0; i < 6; i++) { const hay = await pg.evaluate(() => { if (typeof sheetOpen === 'function' && sheetOpen()) closeSheet(true); const mp = monthPayments().filter(x => !x.paid); if (!mp.length) return false; payCommit(mp[0].d.id, Math.round(mp[0].amount), 0, 0, localISO(), false); return true; }); await pg.waitForTimeout(1200); if (!hay) break; }
    await pg.evaluate(() => { if (typeof sheetOpen === 'function' && sheetOpen()) closeSheet(true); }); await pg.waitForTimeout(600); },
  sinbasico: async pg => { await pg.evaluate(() => { S.essentials = 0; save(true); render(); }); await pg.waitForTimeout(500); },
  pago6: async pg => { await pg.evaluate(() => { const mp = monthPayments().filter(x => !x.paid); payCommit(mp[0].d.id, Math.round(mp[0].amount), 0, 0, '2026-11-06', false); }); await pg.waitForTimeout(900);
    await pg.evaluate(() => { if (typeof sheetOpen === 'function' && sheetOpen()) closeSheet(true); }); },
};
// ---- dónde se para la pantalla y qué se mide (selector del bloque que se recorta)
const FOCO = { l5t: '#tour', l5c: '#tour', l2h: '#sheet', l2p: '#planCard', l4p: '.wz-top', l1: '#mnTop', l2: '#moneyCard', l3: '#sheet', l3d: '#splitCard', l4: '#sheet', l5: '#payOrder', l6: '#payOrder', l6a: '#payOrder', l6p: '#payOrder', l6n: '#payOrder', l6an: '#payOrder', l6w: '#payOrder', l6aw: '#payOrder', l7: '#payOrder', l8: '.aj-filas' };
// ---- a qué altura queda el borde de arriba del bloque (px de CSS); null = no se mueve la página
const ANCLA = { l1: null, l2: null, l8: null, l4: null, l4p: null, l5t: null, l5c: null, l3: null, l2h: null };
// ---- qué partes se miden para decidir el recorte (se imprimen con su texto y su posición)
const MIDE = { l1: ['#moneyCard .big', '#mnTop .cajita', '#payOrder > .eyebrow'], l2: ['#moneyCard .big', '#mnShortTip', '#mnTop .cajita', '.mv-row'], l3: ['#sheetT', '#mpHero', '#payList .mp-row'], l3d: ['#splitCard .wz-row'], l2h: ['#sheetT', '.mv-doors .door'], l4: ['#sheetBody > *'], l5: ['#payOrder > button.row-btn', '#pfOkHint'], l6: ['#payOrder > button.row-btn'], l6a: ['#payOrder > button.row-btn'], l6p: ['#payOrder > button.row-btn'], l6n: ['#payOrder > button.row-btn'], l6an: ['#payOrder > button.row-btn'], l6w: ['#payOrder > button.row-btn'], l6aw: ['#payOrder > button.row-btn'], l7: ['#payOrder > button.row-btn', '#pfOkHint'], l8: ['.aj-filas > button'], l5t: ['#payOrder'], l5c: ['#payOrder'] };
// ---- los retoques (corren dentro de la página)
const POST = {};
// ---- lo que se cambia ANTES de ir a la pantalla (textos candidatos puestos en el diccionario de la página, solo para la captura)
const ANTES = {};
// ---- lo que se mide de la barrita de dos tonos después del retoque (colores calculados por el navegador, anchos de la leyenda y puntos donde tomar el color en la captura)
const MEDIR = {};
const CASOS0 = [];
module.exports = { POST, CASOS0, IR, PREP, FOCO, NUEVO, ANCLA, MIDE, MEDIR, ANTES };
require('./retoques.js');
const CASOS = process.env.CASOS ? CASOS0.filter(c => process.env.CASOS.split(',').includes(c[0])) : CASOS0;
(async () => { h.PUERTOS.v8 = 8144; const srv = spawn('/usr/local/bin/python3', ['-m', 'http.server', '8144', '--bind', '127.0.0.1'], { cwd: S0 + '/wv8/app', stdio: 'ignore' }); await new Promise(r => setTimeout(r, 1500));
  const br = await chromium.launch();
  try { for (const [caso, st, prep, ir, vars, tema, ancho0] of CASOS) for (const v of vars) { /* tema: 'dark' = de noche; ancho: el del nombre del caso («n1_375») o el séptimo dato; si no, 440 */
    const base = caso.replace(/_\d+$/, ''), ancho = +(caso.match(/_(\d+)$/) || [])[1] || ancho0 || 440;
    const [ctx, pg] = await h.nuevo(br, ancho, 956, 'v8'); await h.estado(pg, st, tema || 'light'); await h.capa(pg, null);
    await pg.evaluate(() => { S.debts.forEach(d => { if (/Popular/.test(d.name)) d.name = 'Préstamo personal'; }); save(true); });
    if (prep) await PREP[prep](pg);
    await pg.evaluate(() => { document.documentElement.setAttribute('data-reac', 'barritas'); document.documentElement.setAttribute('data-reac-pct', '1'); });
    await pg.addStyleTag({ content: CSS }); await pg.addScriptTag({ content: JS });
    const pk = base + '-' + v; if (ANTES[pk]) await pg.evaluate('(' + ANTES[pk].toString() + ')()');
    await IR[ir](pg);
    let post = null; if (POST[pk]) { post = await pg.evaluate('(' + POST[pk].toString() + ')(' + JSON.stringify(NUEVO) + ')'); await pg.waitForTimeout(500); }
    await pg.evaluate(() => document.fonts.ready);
    // la página se para igual en todas las variantes de un caso: el bloque del caso queda con su borde de arriba en ANCLA px (los retoques solo cambian cosas dentro o debajo)
    const d = await pg.evaluate(([sel, ancla]) => { const el = document.querySelector(sel); if (!el) return { falta: sel };
      const hoja = !!el.closest('#sheet') || el.id === 'sheet' || !!el.closest('#tour'); if (!hoja && ancla != null) { if (!document.getElementById('lecAire')) { const z = document.createElement('div'); z.id = 'lecAire'; z.style.height = '900px'; document.body.appendChild(z); } /* aire al final: la página siempre puede subir hasta el ancla */ const r0 = el.getBoundingClientRect(); scrollTo(0, Math.max(0, scrollY + r0.top - ancla)); }
      return { texto: el.innerText.replace(/\s*\n+\s*/g, ' | ').slice(0, 700) }; }, [FOCO[base], base in ANCLA ? ANCLA[base] : 100]);
    await pg.waitForTimeout(500);
    const d2 = await pg.evaluate(([sel, mide, cuatro]) => { const R = e => { const r = e.getBoundingClientRect(); return cuatro ? [Math.round(r.top), Math.round(r.bottom), Math.round(r.left), Math.round(r.right)] : [Math.round(r.top), Math.round(r.bottom)]; }; const el = document.querySelector(sel); if (!el) return null;
      return { desborde: document.documentElement.scrollWidth - innerWidth, bloque: R(el), partes: (mide || []).flatMap(m => [...document.querySelectorAll(m)].filter(e => e.checkVisibility()).map(e => [(e.innerText || '').replace(/\s+/g, ' ').slice(0, 28), ...R(e)])) }; }, [FOCO[base], MIDE[base], /^n/.test(base)]);
    const med = MEDIR[pk] ? await pg.evaluate('(' + MEDIR[pk].toString() + ')()') : null; if (med) { console.log(caso, v, 'MEDIDA', JSON.stringify(med)); fs.writeFileSync(path.join(SALIDA, `m-${caso}-${v}.json`), JSON.stringify(med)); }
    await pg.waitForTimeout(1500); /* máquina cargada: que terminen los carretes y las transiciones */
    console.log(caso, v, 'post', JSON.stringify(post), 'y', JSON.stringify(d2), JSON.stringify(d.texto || d), 'errores', pg._err.length, JSON.stringify(pg._err.slice(0, 2)));
    await pg.screenshot({ path: path.join(SALIDA, `c-${caso}-${v}.png`), animations: 'disabled' }); await ctx.close(); }
  } finally { await br.close(); srv.kill(); } process.exit(0); })();
