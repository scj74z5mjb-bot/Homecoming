// Atrás e historial en cada toque (pedido 12 nov, para el reskin v8 y para el reacomodo P045).
// Regla (spec 6e7 A, 6e8 «una hoja abierta desde otra vuelve a ella»): el atrás del navegador o el gesto del iPhone deja a la
// persona donde estaba antes del toque. Para cada pestaña y cada toque de la pantalla que abre algo (hoja, pantalla completa,
// Ajustes, Armá tu plan, una confirmación):
//   1. toca y anota lo que se abrió;
//   2. si adentro hay un toque que abre OTRA hoja, lo toca y hace atrás: tiene que volver a la primera, con el mismo título;
//   3. hace atrás: tiene que volver a la pestaña de antes, sin hoja, sin pantalla encima, sin errores;
//   4. hace adelante y otra vez atrás: no se rompe (sin errores, termina donde empezó).
// Cada toque se prueba con la página recién abierta (historial limpio). Corre la v7.114 (V7=) y la versión nueva (V8=, por
// defecto ../app/index.html) igual: falla lo que la versión nueva hace mal, y se dice si la v7 ya lo hacía mal.
// Para el reacomodo P045 no depende de DÓNDE está cada toque: recorre lo que haya en cada pestaña.
// Uso (desde pruebas/): V7=/ruta/v7.114/app/index.html node v8/atras.cjs
//   ANCHOS=390 · TEMAS=light · ESTADOS=base,pro,cuotas · SOLO=texto · SALIDA=archivo.json (por defecto atras.json en la carpeta temporal, K346). Sale con 1 si hay alguna falla nueva.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const AQUI = path.dirname(__dirname), APP = path.join(AQUI, '..', 'app', 'index.html');
const V7 = process.env.V7 || '', V8 = process.env.V8 || APP;
if (!V7 || !fs.existsSync(V7)) { console.error('Falta V7=ruta a la app v7.114'); process.exit(2); }
if (path.resolve(V7) === path.resolve(V8)) { console.error('V7 y V8 son el mismo archivo'); process.exit(2); }
const ANCHOS = (process.env.ANCHOS || '390').split(',').map(Number);
const TEMAS = (process.env.TEMAS || 'light').split(',');
const ESTADOS = (process.env.ESTADOS || 'base,pro,cuotas').split(',');
const SOLO = process.env.SOLO || '';
const PESTANAS = ['today', 'debts', 'savings', 'progress'];
// toques que la versión nueva pasó a otro lugar con aprobación de Wil; su atrás se prueba allá (spec 6v8.1 fila 26: «Anotar» en la barra; anotar.cjs, parte D)
const MOVIDOS = { 'today|extra': 'Anotar en la barra (fila 26; atrás en anotar.cjs D)', 'savings|pf-hand': 'Anotar en la barra (fila 26; atrás en anotar.cjs D)' };
const ESPERA = 750;
// fila 35 (Tu plata, spec 6v8.1): los bloques «Gastos del año» y «Lo básico hasta tu día de pago» salen de la pantalla y sus toques pasan a las hojas de sus filas
// («agregar queda a 2 toques», «las puertas del bloque»); el atrás de ese camino nuevo se prueba aparte, en la parte F35 de abajo
Object.assign(MOVIDOS, { 'savings|yr-list': 'hoja «Gastos del año» de su fila (fila 35; atrás en la parte F35)', 'savings|yearly': 'hoja «Gastos del año» de su fila (fila 35; atrás en la parte F35)', 'savings|bg-split': 'hoja «Lo básico» del PRO (fila 35; atrás en la parte F35)' });

const EST = () => {
  const sh = document.querySelector('#sheet.open'), conf = document.querySelector('#confirm.open');
  const tit = sh ? ((sh.querySelector('#sheetT') || sh.querySelector('#sheetBody h3') || sh.querySelector('h3') || {}).textContent || '').trim().slice(0, 50) : '';
  let scr = ''; try { scr = setScr ? 'ajustes' : ''; } catch (e) {} let wz = ''; try { wz = wiz ? 'arma-tu-plan' : ''; } catch (e) {}
  let tr = ''; try { tr = typeof tourI === 'number' && tourI >= 0 ? 'recorrido' : ''; } catch (e) {}
  return { tab: window.tab, hoja: sh ? (tit || '(hoja)') : '', conf: conf ? 'confirmacion' : '', scr, wz, tr };
};
const igual = (a, b) => a && b && ['tab', 'hoja', 'conf', 'scr', 'wz', 'tr'].every(k => a[k] === b[k]);
const desc = e => e && e.fuera ? 'fuera de la app' : e ? [e.tab, e.hoja && 'hoja «' + e.hoja + '»', e.conf, e.scr, e.wz, e.tr].filter(Boolean).join(' + ') : '—';
// la fila de una deuda (dhist) se halla por su id y no por su texto: en el camino (6v8.1 fila 31) su renglón chico cambia y abre la misma hoja
// el porcentaje, la barrita y la cajita de «Lo básico» de Tu plata (6v8.1 fila 35) no entran en la clave: sin eso la fila no se halla en la v7 y sus fallas de antes salen como nuevas
// los toques visibles de la pantalla y del encabezado (fuera de la barra de pestañas; el «?» del recorrido vive arriba en la v8, 6v8.2); clave = acción + texto, para hallarlo igual en v7 y v8
const TOQUES = raiz => [...document.querySelectorAll(raiz.split(',').map(r => r.trim() + ' [data-action]').join(','))].filter(e => !e.closest('nav,.tabs,#toast') && e.checkVisibility && e.checkVisibility({ opacityProperty: true, visibilityProperty: true }) && e.getBoundingClientRect().width > 0)
  .map(e => (e.dataset.action + '|' + Object.entries(e.dataset).filter(([a]) => a !== 'action' && !/^(fit|cr|firma|monto|libre|centro)/.test(a)).sort().map(([a, v]) => a + '=' + v).join(',') + '|' + (e.dataset.action === 'dhist' ? '' : ((x => { const c = x.cloneNode(true); c.querySelectorAll('.tp-pct,.tp-q,.tp-ess').forEach(n => n.remove()); return c.textContent; })(e) || e.getAttribute('aria-label') || '')).replace(/[\s›+]+/g, ' ').trim().slice(0, 30)));
const TOCAR = ([raiz, k]) => { const l = [...document.querySelectorAll(raiz.split(',').map(r => r.trim() + ' [data-action]').join(','))].filter(e => !e.closest('nav,.tabs,#toast'));
  const e = l.find(e => (e.dataset.action + '|' + Object.entries(e.dataset).filter(([a]) => a !== 'action' && !/^(fit|cr|firma|monto|libre|centro)/.test(a)).sort().map(([a, v]) => a + '=' + v).join(',') + '|' + (e.dataset.action === 'dhist' ? '' : ((x => { const c = x.cloneNode(true); c.querySelectorAll('.tp-pct,.tp-q,.tp-ess').forEach(n => n.remove()); return c.textContent; })(e) || e.getAttribute('aria-label') || '')).replace(/[\s›+]+/g, ' ').trim().slice(0, 30)) === k); if (!e) return false; e.click(); return true; };

async function abrir(br, file, w, th) {
  const ctx = await br.newContext({ viewport: { width: w, height: 900 }, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica' });
  const pg = await ctx.newPage(); pg.__err = []; pg.__file = file; pg.__th = th;
  pg.on('pageerror', e => pg.__err.push(String(e.message).slice(0, 160)));
  pg.on('dialog', d => d.dismiss().catch(() => {})); ctx.on('page', p => p.close().catch(() => {}));
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
  return pg;
}
async function nav(pg, que) {
  try { await pg.evaluate(q => history[q](), que); } catch (e) {}
  await pg.waitForTimeout(ESPERA);
  if (!pg.url().startsWith('file:')) return { fuera: true };
  try { return await pg.evaluate(EST); } catch (e) { await pg.waitForTimeout(600); try { return await pg.evaluate(EST); } catch (e2) { return { fuera: true }; } }
}
async function limpia(pg, est, tb) {
  const listo = () => pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function', null, { timeout: 20000 }); // la página pesa 12 MB: 700 ms no siempre alcanzan
  await pg.goto('file://' + pg.__file); await listo(); await pg.waitForTimeout(700);
  await pg.evaluate(([est, th, tb]) => { loadDemo(est); S.toured = true; S.theme = th; save(true); applyTheme(); tab = 'today'; render(); }, [est, pg.__th, tb]);
  await pg.goto('about:blank'); await pg.goto('file://' + pg.__file); await listo(); await pg.waitForTimeout(800); // recargar: con los datos ya puestos; si el atrás saca de la app, cae en about:blank
  await pg.evaluate(tb => { const n = document.querySelector('nav [data-action=tab][data-tab=' + tb + ']'); if (n) n.click(); else { tab = tb; render(); } scrollTo(0, 0); }, tb);
  await pg.waitForTimeout(500); pg.__err.length = 0;
}
// una ruta: devuelve las fallas (lista de textos) y lo que se abrió
async function ruta(pg, est, tb, k) {
  await limpia(pg, est, tb); const f = [];
  const antes = await pg.evaluate(EST);
  if (!await pg.evaluate(TOCAR, ['#view, header', k])) return { nada: true };
  await pg.waitForTimeout(ESPERA); const abierto = await pg.evaluate(EST);
  if (igual(antes, abierto)) return { nada: true }; // no abre nada (cambia un dato, o se queda en la misma pantalla)
  if (abierto.tab !== antes.tab && !abierto.hoja && !abierto.conf && !abierto.scr && !abierto.wz) return { nada: true, pestana: abierto.tab }; // un toque que cambia de pestaña
  // 2: una hoja abierta desde otra
  let segunda = '';
  if (abierto.hoja) {
    const dentro = await pg.evaluate(TOQUES, '#sheet.open');
    for (const k2 of dentro.slice(0, 12)) {
      if (/^(close|back|sheet-close|cancel)/.test(k2)) continue;
      const tocado = await pg.evaluate(TOCAR, ['#sheet.open', k2]); if (!tocado) continue;
      await pg.waitForTimeout(ESPERA); const e2 = await pg.evaluate(EST);
      if (e2.hoja && e2.hoja !== abierto.hoja && !e2.conf) {
        segunda = k2; const v = await nav(pg, 'back');
        if (!igual(v, abierto)) f.push(`desde «${abierto.hoja}» abrí «${e2.hoja}» (${k2.split('|')[0]}); atrás dejó ${desc(v)}, tenía que volver a «${abierto.hoja}»`);
        if (v.fuera) return { abierto: desc(abierto), f }; break;
      }
      // no abrió otra hoja: volver a como estaba para seguir buscando
      const ahora = e2; if (!igual(ahora, abierto)) { await limpia(pg, est, tb); await pg.evaluate(TOCAR, ['#view, header', k]); await pg.waitForTimeout(ESPERA); const r = await pg.evaluate(EST); if (!igual(r, abierto)) break; }
    }
  }
  // 3: atrás vuelve a donde estaba
  const tras = await nav(pg, 'back');
  if (!igual(tras, antes)) f.push(`abrí ${desc(abierto)}; atrás dejó ${desc(tras)}, tenía que volver a ${desc(antes)}`);
  if (tras.fuera) return { abierto: desc(abierto), segunda, f };
  // 4: adelante y atrás no rompen
  await nav(pg, 'forward'); const fin = await nav(pg, 'back');
  if (!igual(fin, antes)) f.push(`adelante y atrás dejó ${desc(fin)}, tenía que quedar en ${desc(antes)}`);
  if (pg.__err.length) f.push('errores: ' + pg.__err.slice(0, 3).join(' | '));
  return { abierto: desc(abierto), segunda, f };
}

const F35 = [
  { n: '«Gastos del año» › «+ Agregar un gasto del año»', fila: '#payOrder > .row-btn[data-scroll="yearlyCard"]', hoja: /^Gastos del año$/, dentro: '[data-tp-src="#yearlyCard button.add"]', otra: /^Gasto del año$/ },
  { n: '«Lo básico» del PRO › «Repartí lo básico en grupos»', pro: true, fila: '#payOrder > .row-btn[data-action="ess"]', hoja: /^Lo básico hasta tu día de pago$/, dentro: '[data-tp-src]', texto: /Repartí lo básico en grupos/, otra: /^Cuánto va a cada grupo$/ },
];
async function f35(pg, c) {
  const f = [];
  if (c.pro) { await pg.evaluate(() => { window.__proAntes = proS().on; proS().on = true; save(true); render(); }); await pg.waitForTimeout(300); } // con el PRO encendido y sin grupos, la puerta vive en el bloque escondido
  try { return await f35b(pg, c, f); } finally { if (c.pro) await pg.evaluate(() => { proS().on = window.__proAntes; save(true); render(); }).catch(() => {}); }
}
async function f35b(pg, c, f) {
  const tocar = (sel, re) => pg.evaluate(([sel, re]) => { const l = [...document.querySelectorAll(sel)].filter(e => e.getBoundingClientRect().width > 0 && (!re || new RegExp(re).test(e.textContent))); if (!l.length) return false; l[0].click(); return true; }, [sel, re ? re.source : '']);
  if (!await tocar(c.fila)) return { nada: true };
  await pg.waitForTimeout(ESPERA); const a = await pg.evaluate(EST);
  if (!c.hoja.test(a.hoja)) { f.push(`la fila abrió ${desc(a)}, tenía que abrir la hoja «${c.hoja.source}»`); return { f }; }
  if (!await tocar('#sheet.open ' + c.dentro, c.texto)) { f.push(`en «${a.hoja}» no hallé el toque copiado (${c.dentro})`); return { f }; }
  await pg.waitForTimeout(ESPERA); const b = await pg.evaluate(EST);
  if (!c.otra.test(b.hoja)) f.push(`desde «${a.hoja}» el toque abrió ${desc(b)}, tenía que abrir «${c.otra.source}»`);
  const v1 = await nav(pg, 'back'); if (!igual(v1, a)) f.push(`desde «${b.hoja}» atrás dejó ${desc(v1)}, tenía que volver a «${a.hoja}»`);
  if (v1.fuera) return { f };
  const v2 = await nav(pg, 'back'); const tb2 = v2.fuera ? '' : await pg.evaluate(() => tab); if (v2.fuera || tb2 !== 'savings' || v2.hoja || v2.conf) f.push(`desde «${a.hoja}» atrás dejó ${desc(v2)}, tenía que volver a Tu plata sin hoja`);
  if (pg.__err.length) f.push('errores: ' + pg.__err.slice(0, 3).join(' | '));
  return { f };
}

(async () => {
  const br = await chromium.launch();
  const inf = { v7: V7, v8: V8, rutas: 0, fallasNuevas: [], fallasDeAntes: [], soloV7: [], soloV8: [], movidos: [], f35: [] };
  for (const w of ANCHOS) for (const th of TEMAS) {
    const [p7, p8] = await Promise.all([abrir(br, V7, w, th), abrir(br, V8, w, th)]);
    for (const est of ESTADOS) for (const tb of PESTANAS) {
      await Promise.all([limpia(p7, est, tb), limpia(p8, est, tb)]);
      const [k7, k8] = await Promise.all([p7.evaluate(TOQUES, '#view, header'), p8.evaluate(TOQUES, '#view, header')]);
      const cuo8 = tb !== 'debts' ? [] : await p8.evaluate(() => [...document.querySelectorAll('#view .rc-ruta [data-action=cuotas]')].some(e => e.checkVisibility()) ? S.debts.filter(d => d.type === 'cuotas').map(d => d.id) : []);
      const todos = [...new Set([...k7, ...k8])].filter(k => !SOLO || k.includes(SOLO));
      for (const k of todos) {
        const nombre = `${w} ${th} ${est} ${tb} › ${k.split('|')[0]} «${k.split('|')[2]}»${k.split('|')[1] ? ' ' + k.split('|')[1] : ''}`;
        const [r7, r8] = await Promise.all([k7.includes(k) ? ruta(p7, est, tb, k) : null, k8.includes(k) ? ruta(p8, est, tb, k) : null]);
        // fila 32: la fila de cada compra a cuotas sale de Deudas; se llega por la parada «Tus cuotas» (su atrás lo mide esta misma prueba en esa parada)
        if (r7 && !r8 && /^dhist$/.test(k.split('|')[0]) && cuo8.includes((k.split('|')[1].match(/id=([^,]+)/) || [])[1])) { inf.movidos.push(nombre + ' → la parada «Tus cuotas» (fila 32)'); continue; }
        if (r7 && !r8 && MOVIDOS[tb + '|' + k.split('|')[0]]) { inf.movidos.push(nombre + ' → ' + MOVIDOS[tb + '|' + k.split('|')[0]]); continue; }
        if (r7 && !r8) { if (!r7.nada) inf.soloV7.push(nombre + ' (abre ' + r7.abierto + '; en la versión nueva no está en esta pestaña)'); continue; }
        if (!r7 && r8) { if (!r8.nada) inf.soloV8.push(nombre); }
        if (!r8 || r8.nada) continue;
        inf.rutas++;
        if (r8.f.length) { const de7 = r7 && !r7.nada && r7.f.length ? r7.f : null; const nuevas = r8.f.filter(x => !(de7 || []).includes(x)); // solo es «de antes» si la v7 falla igual, con el mismo mensaje
          if (nuevas.length) inf.fallasNuevas.push({ ruta: nombre, fallas: nuevas, v7: de7 }); else inf.fallasDeAntes.push({ ruta: nombre, fallas: r8.f, v7: de7 }); }
      }
    }
    // F35: fila de «Tu mes» → su hoja → el toque copiado del bloque escondido → atrás vuelve a la hoja de la fila → atrás vuelve a Tu plata
    for (const est of ESTADOS) for (const c of F35) {
      await limpia(p8, est, 'savings');
      const nombre = `${w} ${th} ${est} savings › F35 ${c.n}`;
      const r = await f35(p8, c); if (r.nada) continue;
      inf.rutas++; inf.f35.push(nombre + (r.f.length ? ' ✗' : ' ✓'));
      if (r.f.length) inf.fallasNuevas.push({ ruta: nombre, fallas: r.f, v7: null });
    }
    await Promise.all([p7.context().close(), p8.context().close()]);
  }
  await br.close();
  const sal = process.env.SALIDA || path.join(require('os').tmpdir(), 'atras.json') /* K346: fuera del repo, así git status queda vacío para el último paso */; fs.writeFileSync(sal, JSON.stringify(inf, null, 1));
  const malas = inf.fallasNuevas.length + inf.fallasDeAntes.length;
  console.log(`${inf.rutas - malas} de ${inf.rutas} toques: atrás vuelve a donde estabas · ${inf.fallasNuevas.length} fallas nuevas · ${inf.fallasDeAntes.length} que la v7.114 ya tenía · ${inf.soloV7.length} toques que la v7 tiene en una pestaña y la nueva no`);
  for (const f of inf.fallasNuevas.slice(0, 15)) console.log(' ✗ ' + f.ruta + ': ' + f.fallas.join(' · '));
  for (const f of inf.soloV7.slice(0, 10)) console.log(' ? ' + f);
  console.log(`F35 (fila 35, atrás en las hojas de las filas): ${inf.f35.filter(x => x.endsWith('✓')).length} de ${inf.f35.length}`);
  if (inf.movidos.length) console.log(`${inf.movidos.length} toques que se movieron con aprobación (no fallan): ${[...new Set(inf.movidos.map(x => x.replace(/^\S+ \S+ \S+ /, '')))].join(' · ')}`);
  console.log('detalle: ' + sal);
  if (!inf.f35.length) console.log(' ✗ F35 no halló ninguna fila de «Tu mes» con su hoja (¿falta la fila 35?)');
  process.exit(inf.fallasNuevas.length || inf.soloV7.length || !inf.f35.length ? 1 : 0);
})();
