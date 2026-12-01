// Bienvenida v8 · capturas de ANTES (7.114) y DESPUÉS (maqueta) con la MISMA caja de recorte, para la imagen «Antes | Después».
// Cada caso: lado/<nombre>-antes.png, lado/<nombre>-despues.png y lado/<nombre>.json (caja en px de CSS: x, y, ancho, alto, y qué zona es).
// La caja es la unión de la zona en las dos versiones (si una es más alta, la caja toma la más alta), así las dos se recortan igual.
// Uso: cd /mnt/project-files/diseno/v8-piloto/ && HC_PUERTO=8121 bash ./con-servidor-p.sh node tanda1/bienvenida/lado.js
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun');
const OUT = path.join(C.B, 'lado'); fs.mkdirSync(OUT, { recursive: true });
// [nombre, ancho, alto, tema, paso, estado, zona (selectores cuya unión se recorta; 'pantalla' = toda la vista), camino de la bienvenida]
const CASOS = [
  ['bienvenida-390-dia', 390, 844, 'light', 0, 'normal', 'pantalla'],
  ['bienvenida-390-noche', 390, 844, 'dark', 0, 'normal', 'pantalla'],
  ['bienvenida-375x667-dia', 375, 667, 'light', 0, 'normal', 'pantalla'],
  ['bienvenida-320-dia', 320, 568, 'light', 0, 'normal', 'pantalla'],
  ['bienvenida-casa-sobre-crema-390-dia', 390, 844, 'light', 0, 'normal', 'pantalla', 'casa-sobre-crema'],
  ['bienvenida-casa-sobre-crema-390-noche', 390, 844, 'dark', 0, 'normal', 'pantalla', 'casa-sobre-crema'],
  ['nombre-largo-390-dia', 390, 844, 'light', 1, 'nombre-largo', 'pantalla'],
  ['debes-vacio-tocado-390-dia', 390, 844, 'light', 2, 'vacio-tocado', 'pantalla'],
  ['debes-vacio-tocado-390-noche', 390, 844, 'dark', 2, 'vacio-tocado', 'pantalla'],
  ['te-llega-monto-largo-320-dia', 320, 568, 'light', 4, 'monto-largo', ['label[for=onbIn]', '#onbIn', '#onbDay', '.onb-note3']],
  ['te-llega-dia-mal-390-dia', 390, 844, 'light', 4, 'dia-mal', 'pantalla'],
  ['semana-elegida-390-dia', 390, 844, 'light', 5, 'elegida', 'pantalla'],
  ['semana-elegida-390-noche', 390, 844, 'dark', 5, 'elegida', 'pantalla'],
  ['horas-largas-320-dia', 320, 568, 'light', 6, 'nombre-y-monto-largos', ['#view .big', '#view .eyebrow', '#view .lead']],
];
async function foto(br, v, caso) {
  const [n, w, h, th, paso, est, zona, camino] = caso;
  const [ctx, pg] = await C.nuevo(br, w, h, th, true); await C.maqueta(pg, v, [], camino || '');
  let geo = null, buf = null;
  const ESTE = async (p, e) => { if (p !== paso || e !== est || geo) return;
    geo = zona === 'pantalla' ? { x: 0, y: 0, w, h } : await pg.evaluate(sels => { const rs = sels.map(s => document.querySelector(s)).filter(Boolean).map(e => e.getBoundingClientRect()); const x0 = Math.min(...rs.map(r => r.left)), y0 = Math.min(...rs.map(r => r.top)), x1 = Math.max(...rs.map(r => r.right)), y1 = Math.max(...rs.map(r => r.bottom)); return { x: x0, y: y0, w: x1 - x0, h: y1 - y0 }; }, zona);
    buf = await pg.screenshot(); };
  if (paso === 0) await C.recorrer(pg, ESTE, { soloBienvenida: true }); else await C.recorrer(pg, ESTE);
  await ctx.close(); return { geo, buf };
}
(async () => { const br = await chromium.launch();
  await C.enParalelo(CASOS.map(caso => async () => {
    const a = await foto(br, 'antes', caso), d = await foto(br, 'despues', caso); const [n, w, h] = caso;
    const pad = 12; const x = Math.max(0, Math.floor(Math.min(a.geo.x, d.geo.x) - (caso[6] === 'pantalla' ? 0 : pad))), y = Math.max(0, Math.floor(Math.min(a.geo.y, d.geo.y) - (caso[6] === 'pantalla' ? 0 : pad)));
    const x1 = Math.min(w, Math.ceil(Math.max(a.geo.x + a.geo.w, d.geo.x + d.geo.w) + (caso[6] === 'pantalla' ? 0 : pad))), y1 = Math.min(h, Math.ceil(Math.max(a.geo.y + a.geo.h, d.geo.y + d.geo.h) + (caso[6] === 'pantalla' ? 0 : pad)));
    const caja = { x, y, ancho: x1 - x, alto: y1 - y, zona: caso[6], antes: a.geo, despues: d.geo, pantalla: [w, h], tema: caso[3] };
    fs.writeFileSync(path.join(OUT, n + '.json'), JSON.stringify(caja));
    for (const [k, r] of [['antes', a], ['despues', d]]) { const pg = await br.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 2 });
      await pg.setContent(`<body style="margin:0"><img src="data:image/png;base64,${r.buf.toString('base64')}" style="width:${w}px;height:${h}px;display:block">`); await pg.screenshot({ path: path.join(OUT, `${n}-${k}.png`), clip: { x, y, width: x1 - x, height: y1 - y } }); await pg.close(); }
    console.log(n, JSON.stringify({ x, y, ancho: x1 - x, alto: y1 - y }));
  }), 4);
  await br.close(); })();
