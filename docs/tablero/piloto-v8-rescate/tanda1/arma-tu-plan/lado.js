// Tanda 1 · «Armá tu plan» · antes y después con la MISMA caja de recorte, para la imagen «Antes | Después» del hilo de diseño.
// Por cada cambio: lado/<nombre>-antes.png, lado/<nombre>-despues.png y lado/<nombre>.json (caja en px de CSS, coordenadas de la página).
// La caja es la unión de la zona que cambia en los dos (antes y después), recortada al ancho de la pantalla. 390 × 844, de día (y el paso 1 de noche).
// Uso: HC_PUERTO=8122 bash ./con-servidor-p.sh node tanda1/arma-tu-plan/lado.js
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun');
const OUT = path.join(C.YO, 'lado'); fs.mkdirSync(OUT, { recursive: true });
// [nombre, estado, tema, selector de la zona (unión de sus cajas) o 'pantalla' (la primera pantalla)]
const CASOS = [
  ['paso0-inicio', 'p0-inicio', 'light', 'pantalla'],
  ['paso1-formulario', 'p1-una-deuda', 'light', 'section.wiz'],
  ['paso1-formulario-noche', 'p1-una-deuda', 'dark', 'section.wiz'],
  ['paso1-seis-deudas-lista', 'p1-seis-deudas', 'light', '.wz-list'],
  ['paso1-prestamo-poliza', 'p1-prestamo-poliza', 'light', 'section.wiz'],
  ['paso1-error', 'p1-error-tasa', 'light', 'pantalla-final'],
  ['paso2-pago', 'p2-pago', 'light', 'pantalla'],
  ['paso2-no-termina', 'p2-no-termina', 'light', 'pantalla'],
  ['paso3-ahorro', 'p3-ahorro', 'light', 'pantalla'],
  ['paso4-camino', 'p4-camino', 'light', 'pantalla'],
  ['paso4-cual-me-conviene', 'p4-cual-me-conviene', 'light', '#sheet.open'],
  ['paso5-tu-plan', 'p5-tu-plan', 'light', 'section.wiz'],
];
const caja = (sel) => { const W = innerWidth, H = innerHeight;
  if (sel === 'pantalla') return { x: 0, y: 0, width: W, height: H };
  if (sel === 'pantalla-final') { const e = document.querySelector('#wErr'); const r = e.getBoundingClientRect(); const y = Math.max(0, r.top + scrollY - H / 2); return { x: 0, y: Math.round(y), width: W, height: H }; }
  const els = [...document.querySelectorAll(sel)]; const rs = els.map(e => e.getBoundingClientRect()).filter(r => r.width);
  const top = Math.min(...rs.map(r => r.top)) + scrollY, bot = Math.max(...rs.map(r => r.bottom)) + scrollY;
  return { x: 0, y: Math.max(0, Math.round(top - 16)), width: W, height: Math.round(bot - top + 32) }; };
(async () => { const br = await chromium.launch(); const cajas = {};
  for (const th of ['light', 'dark']) { const casos = CASOS.filter(c => c[2] === th); if (!casos.length) continue;
    const pgs = {}; for (const v of ['antes', 'v8']) { const [ctx, pg] = await C.L.nuevo(br, 390, 844); await C.preparar(pg, th); await C.poner(pg, v); pgs[v] = [ctx, pg]; }
    for (const [n, est, , sel] of casos) { const bs = {};
      for (const v of ['antes', 'v8']) { const pg = pgs[v][1]; await C.reiniciar(pg); await C.ESTADOS[est](pg); await pg.waitForTimeout(300); bs[v] = await pg.evaluate(caja, sel); }
      // la misma caja para los dos: la unión, sin pasar del alto de la página más corta
      const b = { x: 0, y: Math.min(bs.antes.y, bs.v8.y), width: 390 }; b.height = Math.max(bs.antes.y + bs.antes.height, bs.v8.y + bs.v8.height) - b.y;
      if (sel.startsWith('pantalla')) { b.y = bs.v8.y; b.height = 844; }
      for (const v of ['antes', 'v8']) { const pg = pgs[v][1]; await C.reiniciar(pg); await C.ESTADOS[est](pg); await pg.waitForTimeout(300);
        const alto = await pg.evaluate(() => document.documentElement.scrollHeight); const bb = { ...b }; if (sel !== '#sheet.open') bb.height = Math.min(bb.height, alto - bb.y);
        await pg.screenshot({ path: path.join(OUT, `${n}-${v === 'antes' ? 'antes' : 'despues'}.png`), clip: bb, fullPage: sel !== '#sheet.open' }); }
      cajas[n] = b; fs.writeFileSync(path.join(OUT, n + '.json'), JSON.stringify({ ancho: 390, alto: 844, tema: th, estado: est, caja: b })); console.log(n, JSON.stringify(b)); }
    for (const v of Object.keys(pgs)) await pgs[v][0].close(); }
  await br.close(); })();
