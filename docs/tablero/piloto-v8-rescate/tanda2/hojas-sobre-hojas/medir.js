// Tanda 2 · hojas sobre hojas · PRUEBA. Sale con 1 si algo falla. También guarda las capturas (armar): todas las de 440 y 390, y de los demás anchos solo con CAPTURAS=todas.
// Por ejemplo (A, B, C, D) × 9 anchos × día y noche × las dos columnas («hoy» y «sin»):
//  1) en cada paso: nada fuera, cortado ni encimado (por capa), 0 errores de consola;
//  2) en cada paso, las dos columnas tienen el mismo estado (capas por nombre, confirmación abierta, pestaña, datos S) y textos-lib da lo mismo (lista de permitidos en PERMITIDO, con su porqué en MEDIDAS);
//  3) desde cada paso, «‹ Atrás»/botón/«Cancelar», el atrás del navegador (pg.goBack) y arrastrar (si es hoja que sube) vuelven al paso anterior: mismo estado y mismos textos que cuando se llegó ahí.
// Uso: HC_PUERTO=8125 bash ./con-servidor-p.sh node tanda2/hojas-sobre-hojas/medir.js     (SOLO=A,B · ANCHOS=440,320 · TEMAS=light · FALLA=nombre · PARALELO=4)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const M = require('./motor'); const { EJ, ANCHOS, T, O } = M;
const SOLO = (process.env.SOLO || 'A,B,C,D').split(','), AN = process.env.ANCHOS ? ANCHOS.filter(([w]) => process.env.ANCHOS.split(',').includes(String(w))) : ANCHOS;
const TEMAS = (process.env.TEMAS || 'light,dark').split(','), CAPT = process.env.CAPTURAS || 'lado', PAR = +(process.env.PARALELO || 4);
// Fallas a propósito (cada una tiene que hacer fallar su prueba). Van solo en la columna «sin».
const FALLAS = {
  textos: { col: 'sin', css: '#sheet.open .full-bar{}#sheetBody .btnrow:last-of-type{display:none!important}' },
  fuera: { col: 'sin', css: '#sheetBody h3{margin-right:-120px!important;white-space:nowrap!important}' },
  consola: { col: 'sin', js: 'setInterval(()=>console.error("falla a propósito"),2000)' },
  atras: { col: 'sin', js: "document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-action=full-back],[data-action=sheet-back],[data-action=close],[data-action=confirm-no]');if(b){e.stopImmediatePropagation();e.preventDefault();}},true)" }, // los botones de volver no hacen nada
  navegador: { col: 'sin', js: "(()=>{const o=navBackOne;window.navBackOne=function(){if(NAV.pop)return false;return o.apply(this,arguments);};})()" }, // el atrás del navegador no cierra nada (el botón sí)
  arrastre: { col: 'sin', js: "document.getElementById('sheet').addEventListener('touchend',e=>e.stopImmediatePropagation(),true)" }, // soltar el dedo no cierra la hoja
  estado: { col: 'sin', js: 'S.debts[0].balance+=1;save(true);' },
};
const FALLA = process.env.FALLA ? Object.assign({ n: process.env.FALLA }, FALLAS[process.env.FALLA]) : null;
// Lo que puede sobrar o faltar entre las dos columnas, cada renglón con su porqué en MEDIDAS-hojas-sobre-hojas.md
const PERMITIDO = JSON.parse(fs.readFileSync(path.join(O, 'permitido.json'), 'utf8')).renglones;
const OUTC = path.join(O, process.env.CONF === 'encima' ? 'capturas-encima' : 'capturas'); fs.mkdirSync(OUTC, { recursive: true });
const igualEstado = (a, b) => JSON.stringify([a.capas, a.confirm, a.tab, a.datos, a.titulo]) === JSON.stringify([b.capas, b.confirm, b.tab, b.datos, b.titulo]);
async function correr(br, ej, w, h, th, col) {
  const nom = `${ej}-${w}-${th === 'light' ? 'dia' : 'noche'}-${col}`, fallas = [], pasos = [];
  const [ctx, pg] = await M.abrir(br, w, h, th, col, FALLA, EJ[ej].inicio);
  try {
    if (FALLA && FALLA.n === 'estado' && col === 'sin') await pg.evaluate(() => { S.debts[0].balance += 1; save(true); render(true); });
    for (let i = 0; i < EJ[ej].pasos.length; i++) { const P = EJ[ej].pasos[i];
      await P.hacer(pg); await M.quieto(pg);
      const f = await M.firma(pg), tx = await M.textos(pg), rv = await M.revisar(pg);
      pasos.push({ n: P.n, camino: P.camino, firma: f, textos: tx, revision: rv });
      if (rv.fuera.length + rv.cortado.length + rv.encima.length) fallas.push(`${nom} ${P.n}: revisión ${JSON.stringify(rv)}`);
      if (!FALLA && (CAPT === 'todas' || [440, 390].includes(w))) await pg.screenshot({ path: path.join(OUTC, `${ej}-${P.n}-${w}-${th === 'light' ? 'dia' : 'noche'}-${col}.png`) });
      if (i === 0) continue;
      const ant = pasos[i - 1];
      for (const modo of ['boton', 'navegador', 'arrastre']) {
        const como = await M.volver(pg, modo); if (!como) continue; await M.quieto(pg);
        const f2 = await M.firma(pg), t2 = await M.textos(pg), d = T.comparar(ant.textos, t2, []);
        const ok = igualEstado(f2, ant.firma) && !d.faltan.length && !d.sobran.length;
        (pasos[i].atras = pasos[i].atras || {})[modo] = { como, ok };
        if (!ok) { fallas.push(`${nom} ${P.n}: «${como}» no volvió a «${ant.camino}» (${JSON.stringify(f2.capas)} conf ${f2.confirm} «${f2.titulo}» vs ${JSON.stringify(ant.firma.capas)} conf ${ant.firma.confirm} «${ant.firma.titulo}»; faltan ${d.faltan.length}, sobran ${d.sobran.length})`); return { nom, fallas, pasos, err: pg._err, cortado: true }; }
        await P.hacer(pg); await M.quieto(pg);
        const f3 = await M.firma(pg); if (!igualEstado(f3, f)) { fallas.push(`${nom} ${P.n}: después de volver con «${como}», tocar otra vez no llevó al mismo paso`); return { nom, fallas, pasos, err: pg._err, cortado: true }; }
      }
    }
  } catch (e) { fallas.push(`${nom}: se trabó: ${String(e).slice(0, 200)}`); }
  if (pg._err.length) fallas.push(`${nom}: errores de consola ${JSON.stringify(pg._err).slice(0, 300)}`);
  const err = pg._err.slice(); await ctx.close(); return { nom, fallas, pasos, err };
}
(async () => {
  const br = await chromium.launch(); const trabajos = [];
  for (const ej of SOLO) for (const [w, h] of AN) for (const th of TEMAS) for (const col of ['hoy', 'sin']) trabajos.push([ej, w, h, th, col]);
  const res = {}; let k = 0;
  await Promise.all(Array.from({ length: PAR }, async () => { while (k < trabajos.length) { const t = trabajos[k++]; const r = await correr(br, ...t); res[r.nom] = r; process.stdout.write(r.fallas.length ? 'x' : '.'); } }));
  const fallas = Object.values(res).flatMap(r => r.fallas); const cruce = [];
  let pasosCmp = 0, atrasOk = 0, atrasN = 0;
  for (const ej of SOLO) for (const [w] of AN) for (const th of TEMAS) { const b = `${ej}-${w}-${th === 'light' ? 'dia' : 'noche'}`, A = res[b + '-hoy'], B = res[b + '-sin']; if (!A || !B) continue;
    for (const r of [A, B]) for (const p of r.pasos) for (const v of Object.values(p.atras || {})) { atrasN++; if (v.ok) atrasOk++; }
    for (let i = 0; i < Math.min(A.pasos.length, B.pasos.length); i++) { pasosCmp++; const a = A.pasos[i], s = B.pasos[i];
      const mismo = JSON.stringify([a.firma.capas, a.firma.confirm, a.firma.tab, a.firma.datos]) === JSON.stringify([s.firma.capas, s.firma.confirm, s.firma.tab, s.firma.datos]);
      const d = T.comparar(a.textos, s.textos, PERMITIDO);
      if (!mismo) cruce.push(`${b} ${a.n}: estado distinto hoy ${JSON.stringify([a.firma.capas, a.firma.confirm, a.firma.datos])} / sin ${JSON.stringify([s.firma.capas, s.firma.confirm, s.firma.datos])}`);
      if (d.faltan.length || d.sobran.length) cruce.push(`${b} ${a.n}: textos distintos: faltan ${JSON.stringify(d.faltan)} sobran ${JSON.stringify(d.sobran)}`);
      if (A.pasos.length !== B.pasos.length) cruce.push(`${b}: pasos ${A.pasos.length} vs ${B.pasos.length}`); } }
  const todo = fallas.concat(cruce);
  const resumen = { falla: FALLA && FALLA.n, corridas: Object.keys(res).length, pasosComparados: pasosCmp, atras: `${atrasOk} de ${atrasN}`, fallas: todo.length,
    porPaso: Object.fromEntries(Object.values(res).map(r => [r.nom, r.pasos.map(p => ({ n: p.n, capas: p.firma.capas, full: p.firma.full, confirm: p.firma.confirm, dentro: p.firma.dentro, rev: [p.revision.fuera.length, p.revision.cortado.length, p.revision.encima.length], atras: p.atras }))])) };
  fs.mkdirSync(path.join(O, 'datos'), { recursive: true });
  fs.writeFileSync(path.join(O, 'datos', FALLA ? `medir-falla-${FALLA.n}.json` : (process.env.CONF === 'encima' ? 'medir-encima.json' : 'medir.json')), JSON.stringify(Object.assign({ lista: todo }, resumen), null, 1));
  if (!FALLA && process.env.CONF !== 'encima') fs.writeFileSync(path.join(O, 'datos', 'textos-por-paso.json'), JSON.stringify(Object.fromEntries(Object.values(res).map(r => [r.nom, r.pasos.map(p => ({ n: p.n, camino: p.camino, firma: p.firma, textos: p.textos }))]))));
  await br.close();
  console.log(`\n${resumen.corridas} corridas · ${pasosCmp} pasos comparados entre columnas · atrás ${resumen.atras}`);
  if (todo.length) { console.log(`FALLA: ${todo.length}\n` + todo.slice(0, 40).join('\n')); process.exit(1); }
  console.log('PASA: mismo estado y mismos textos en las dos columnas, 0 fuera/cortado/encimado, atrás vuelve al paso anterior, 0 errores de consola');
})();
