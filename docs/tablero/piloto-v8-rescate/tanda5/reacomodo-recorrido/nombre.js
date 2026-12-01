// Variante por votar de «por paradas»: <html data-rec-nombre="1"> pone al lado de la línea el nombre del lugar (las mismas palabras de la barra).
// Uso: node nombre.js            FALLA=largo|mal para ver fallar las reglas. Sale con 1 si algo no pasa. Escribe datos/nombre[-falla-x].json
// Matriz corta: «base» a 320×568 y 440×956, de día y de noche; inglés a 320; «sin deudas» a 320. Capturas en capturas/paradas-nombre-…
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const H = require('./h'), R = require('./rec');
const FALLA = process.env.FALLA || '';
const ALTO = { 320: 568, 440: 956 };
const M = [['base', 320, 'light', 'es'], ['base', 320, 'dark', 'es'], ['base', 440, 'light', 'es'], ['base', 440, 'dark', 'es'], ['base', 320, 'light', 'en'], ['sin-deudas', 320, 'light', 'es']];
const SIN = (() => { try { return JSON.parse(fs.readFileSync(path.join(__dirname, 'datos', 'pasos.json'), 'utf8')); } catch (e) { return []; } })();
const res = {}; const ok = (k, c, d) => { (res[k] = res[k] || { n: 0, mal: [] }).n++; if (!c) res[k].mal.push(d); };
const DONDE = () => {
  const R = e => { if (!e) return null; const r = e.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height, r: r.right, b: r.bottom }; };
  const d = document.querySelector('#tour .rec-linea .rec-donde'), s = document.querySelector('#tour .rec-linea svg'), c = document.getElementById('tour');
  const cs = getComputedStyle(c);
  return { texto: d ? d.textContent : null, d: R(d), s: R(s), c: R(c), pd: parseFloat(cs.paddingRight) + parseFloat(cs.borderRightWidth), lineas: d ? Math.round(d.getBoundingClientRect().height / parseFloat(getComputedStyle(d).lineHeight || 16)) : 0,
    barra: [...document.querySelectorAll('#nav .tab')].map(e => { const c = e.cloneNode(true); c.querySelectorAll('svg').forEach(x => x.remove()); return c.textContent.replace(/\s+/g, ' ').trim(); }) /* sin el dibujo: el de Tu plata lleva una «¢» dentro del svg */, visible: !!d && d.checkVisibility({ opacityProperty: true, visibilityProperty: true }) };
};
(async () => {
  await H.servir(); const br = await chromium.launch(); const t0 = Date.now(); const filas = [];
  for (const [st, w, th, lang] of M) {
    const [ctx, pg] = await H.nuevo(br, w, ALTO[w], { quieto: true, dsf: 2 });
    await H.estado(pg, st, th, lang);
    await pg.evaluate(() => document.documentElement.setAttribute('data-rec-nombre', '1'));
    await H.capa(pg, 'recorrido-por-paradas', FALLA === 'largo' ? '#tour .rec-donde{letter-spacing:.9em!important}' : '');
    if (FALLA === 'mal') await pg.evaluate(() => new MutationObserver(() => { const d = document.querySelector('#tour .rec-donde'); if (d && d.textContent !== 'Hoy') d.textContent = 'Hoy'; }).observe(document.getElementById('tour'), { childList: true, subtree: true }));
    const id = `${st} ${w} ${th === 'dark' ? 'noche' : 'día'}${lang === 'en' ? ' inglés' : ''}`;
    const extra = [];
    const pasos = await R.correr(pg, pg => pg.evaluate(() => { S.toured = false; delete S.tips; delete S.tourStep; startTour(); }), async (p, n) => {
      extra.push(await pg.evaluate(DONDE));
      if (!FALLA && st === 'base' && lang === 'es') await pg.screenshot({ path: path.join(__dirname, 'capturas', `paradas-nombre-base-viaje-${n}-${w}-${th === 'dark' ? 'noche' : 'dia'}.png`) });
    }, 12, false, true);
    const sin = SIN.find(x => x.id === `por-paradas ${id} · viaje`);
    pasos.forEach((p, i) => {
      const e = extra[i], q = `${id} paso ${i + 1} (${p.kt})`;
      const par = p.parada === '' ? 0 : p.parada; // rec.js deja '' en la parada 0
      ok('nombre-es-el-de-la-barra', e.visible && e.texto === e.barra[p.linea ? p.linea.ahora : -1], `${q}: dice «${e.texto}» y la barra «${e.barra[p.linea ? p.linea.ahora : -1]}»`);
      ok('nombre-cabe', !!e.d && e.lineas === 1 && e.d.x - e.s.r >= 8 && e.d.r <= e.c.r - e.pd + .5 && e.d.y >= e.s.y - 2 && e.d.b <= e.s.b + 2, `${q}: nombre ${e.d ? Math.round(e.d.x) + '–' + Math.round(e.d.r) : 'no está'}, dibujo hasta ${Math.round(e.s.r)}, borde útil ${Math.round(e.c.r - e.pd)}, líneas ${e.lineas}`);
      ok('linea-igual', !!p.linea && p.linea.total === 5 && p.linea.ahora === par && p.linea.llenas === par, `${q}: línea ${JSON.stringify(p.linea)}`);
      const t = p.tarjeta, h = p.hueco;
      ok('tarjeta-entera', t.x >= 0 && t.y >= 0 && t.x + t.w <= p.vw + .5 && t.y + t.h <= p.vh + .5, `${q}: tarjeta ${JSON.stringify(t)}`);
      ok('tarjeta-no-tapa', !h || t.y >= h.y + h.h - .5 || t.y + t.h <= h.y + .5, `${q}: tarjeta ${JSON.stringify(t)} y ventana ${JSON.stringify(h)}`);
      if (sin && sin.pasos[i]) ok('tarjeta-del-mismo-alto', Math.abs(sin.pasos[i].tarjeta.h - t.h) <= 1, `${q}: ${t.h} px con nombre y ${sin.pasos[i].tarjeta.h} px sin nombre`);
      filas.push({ id, paso: i + 1, kt: p.kt, nombre: e.texto, anchoNombre: e.d ? +e.d.w.toFixed(1) : null, libre: e.d ? +(e.d.x - e.s.r).toFixed(1) : null, altoTarjeta: t.h });
    });
    ok('pasos', pasos.length === (sin ? sin.pasos.length : pasos.length) && pasos.length >= 5, `${id}: ${pasos.length} pasos`);
    ok('sin-errores', !pg._err.length, `${id}: ${pg._err.slice(0, 2).join(' | ')}`);
    await ctx.close();
  }
  await br.close(); H.cerrar();
  let mal = 0;
  console.log(`== nombre.js ${FALLA ? '(SABOTAJE ' + FALLA + ') ' : ''}· ${M.length} combinaciones · ${Math.round((Date.now() - t0) / 1000)} s`);
  for (const [k, r] of Object.entries(res)) { mal += r.mal.length; console.log(`${r.mal.length ? '✗' : '✓'} ${k.padEnd(26)} ${r.n - r.mal.length} de ${r.n}`); for (const m of r.mal.slice(0, 3)) console.log('     · ' + m); if (r.mal.length > 3) console.log('     · … y ' + (r.mal.length - 3) + ' más'); }
  fs.writeFileSync(path.join(__dirname, 'datos', 'nombre' + (FALLA ? '-falla-' + FALLA : '') + '.json'), JSON.stringify({ falla: FALLA, res, filas }, null, 1));
  console.log(mal ? `FALLA: ${mal} comprobaciones no pasan` : 'TODO PASA'); process.exit(mal ? 1 : 0);
})().catch(e => { console.error(e); try { H.cerrar(); } catch (x) {} process.exit(1); });
