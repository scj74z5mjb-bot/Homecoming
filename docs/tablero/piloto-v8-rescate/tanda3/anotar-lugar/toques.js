// «Dónde vive Anotar» · TOQUES con clics reales (pg.click = un toque), 390 de día: acción × pestaña de salida × versión.
// Por cada versión, pestaña de salida y acción se prueban los caminos que existen y se queda el más corto que llega:
//   «directo»: (la pestaña del botón, si no es donde estás) + el botón de verdad (+ el gasto, en «Ya lo pagué»). Si el botón salió de la vista, no se puede tocar.
//   «anotar»: solo-hoy = (Hoy, si no estás) + el acceso «Anotar» + la fila · barra y barra-sin-repetidos = el botón «Anotar» de la barra + la fila.
// Llega = está abierta la hoja donde se anota (con el botón que guarda) y es LA MISMA que abre el botón de verdad: mismo título, mismo texto
// entero (huella) y misma pestaña detrás. La referencia de cada acción se toma en «Anotar solo en Hoy» tocando por código el botón de verdad
// (aunque esté escondido). Además: «¿Qué querés anotar?» nunca queda debajo (pila SH), y 0 errores de consola.
// Sale con 1 si: un camino «anotar» no llega o llega a otra hoja; una acción no tiene ningún camino; hay errores.
// Uso: HC_PUERTO=8130 bash ./con-servidor-p.sh node tanda3/anotar-lugar/toques.js      ST=sin-gastos|vacio otro estado · ROMPER=1 (la fila «Agregué» abre lo de «Usé»: para verla fallar)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun');
const ST = process.env.ST || 'normal', ROMPER = !!process.env.ROMPER;
const VERS = process.env.VER ? [process.env.VER] : C.VERSIONES, PEST = process.env.PEST ? process.env.PEST.split(',') : C.PESTANAS; // VER=barra PEST=debts: solo una parte (para verla fallar rápido)
const TAB = t => `nav [data-action=tab][data-tab=${t}]`, FI = k => `#sheet.open .an-fila[data-an=${k}]`, YV = '#sheet.open [data-action=yearly-view]';
// [clave, acción, pestaña del botón, botones del camino directo, botón que guarda (en la hoja final)]
const F = [
  ['pay', 'Ya pagué (pago del mes)', 'today', ['#view .pila [data-action=pay]'], '#sheet.open [data-action=pay-ok], #sheet.open [data-action=pay-confirm], #sheet.open .btn.apricot'],
  ['extra', 'Anotar un pago extra', 'today', ['#view [data-action=extra]'], '#sheet.open input'],
  ['yearly', 'Ya lo pagué (gasto del año)', 'savings', ['#view [data-action=yr-list]', YV], '#sheet.open [data-action=yearly-paid]'],
  ['hand', 'Anotar a mano (un gasto)', 'savings', ['#view [data-action=pf-hand]'], '#sheet.open input'],
  ['ess', 'Lo básico', 'savings', ['#view [data-action=ess]'], '#sheet.open input'],
  ['add', 'Agregué (al ahorro)', 'progress', ['#view [data-action=fund][data-k=add]'], '#sheet.open input'],
  ['use', 'Usé (del ahorro)', 'progress', ['#view [data-action=fund][data-k=use]'], '#sheet.open input'],
];
const foto = pg => pg.evaluate(() => { const s = document.querySelector('#sheet.open'); const b = s && s.querySelector('#sheetBody'); const tx = b ? b.innerText.replace(/\s+/g, ' ').trim() : '';
  let h = 5381; for (let i = 0; i < tx.length; i++) h = ((h << 5) + h + tx.charCodeAt(i)) >>> 0;
  return { abierta: !!s, titulo: b && b.querySelector('h3') ? b.querySelector('h3').textContent.trim() : null, huella: tx.length + '-' + h.toString(36), tab, pila: typeof SH !== 'undefined' ? SH.map(x => String(x.k)) : [] }; });
// vuelve a la pestaña de salida sin hojas abiertas (mismo estado: ningún camino guarda nada)
async function limpiar(pg, t0) {
  await pg.evaluate(() => { let n = 0; while (typeof sheetOpen === 'function' && sheetOpen() && n++ < 6) closeSheet(true); });
  await pg.waitForTimeout(400); await C.pestana(pg, t0); await pg.waitForTimeout(300);
}
async function camino(pg, pasos) { let toques = 0;
  for (const s of pasos) { const l = pg.locator(s).first(); if (!(await l.count()) || !(await l.isVisible())) return { toques, nota: 'no se ve: ' + s };
    await l.click({ timeout: 3000 }); toques++; await pg.waitForTimeout(1300); }
  return { toques, nota: '' }; }
(async () => {
  const br = await chromium.launch(); const fallas = [], tabla = {}, ref = {}, detalle = [];
  // referencias: el botón de verdad, tocado por código en «Anotar solo en Hoy»
  { const [ctx, pg] = await C.abrir(br, 390, 844, 'light', 'solo-hoy', ST);
    for (const [k, nom, home, dir, guarda] of F) { await limpiar(pg, home);
      const ok = await pg.evaluate(s => { const b = document.querySelector(s); if (!b) return false; b.click(); return true; }, dir[0]); await pg.waitForTimeout(1300);
      if (ok && dir[1]) { const l = pg.locator(dir[1]).first(); if (await l.count()) { await l.click(); await pg.waitForTimeout(1300); } }
      const f = await foto(pg); const g = await pg.locator(guarda).count(); ref[k] = ok && f.abierta && g ? f : null;
      console.log(`referencia ${k}: ${ref[k] ? '«' + f.titulo + '» ' + f.huella + ' en ' + f.tab : 'NO EXISTE en «' + ST + '»'}`); }
    if (pg._err.length) fallas.push('referencias: errores ' + JSON.stringify(pg._err)); await ctx.close(); }
  for (const v of VERS) { const o = ROMPER && v === 'barra' ? { fallaJs: "document.addEventListener('click',e=>{const f=e.target.closest&&e.target.closest('#sheet .an-fila[data-an=add]');if(f)f.dataset.an='use';},true);" } : {};
    const [ctx, pg] = await C.abrir(br, 390, 844, 'light', v, ST, o); tabla[v] = {};
    for (const t0 of PEST) for (const [k, nom, home, dir, guarda] of F) {
      const cands = { directo: (t0 === home ? [] : [TAB(home)]).concat(dir),
        anotar: (v === 'solo-hoy' ? (t0 === 'today' ? [] : [TAB('today')]).concat(['#view [data-an-acceso]']) : ['nav [data-lg-anotar]']).concat([FI(k)]).concat(k === 'yearly' ? [YV] : []) };
      const r = {};
      for (const [cn, pasos] of Object.entries(cands)) { await limpiar(pg, t0); const c = await camino(pg, pasos); const f = await foto(pg); const g = await pg.locator(guarda).count();
        const llega = !c.nota && f.abierta && g > 0; const misma = !!(llega && ref[k] && f.titulo === ref[k].titulo && f.huella === ref[k].huella && f.tab === ref[k].tab);
        r[cn] = { toques: c.toques, nota: c.nota, llega, misma, titulo: f.titulo, huella: f.huella, tab: f.tab, pila: f.pila };
        if (llega && !misma && ref[k]) fallas.push(`${v} · desde ${t0} · ${nom} · camino ${cn}: la hoja no es la misma que la del botón de verdad (${ref[k].titulo} ${ref[k].huella} ${ref[k].tab} | ${f.titulo} ${f.huella} ${f.tab})`);
        if (f.pila.includes('anotar')) fallas.push(`${v} · desde ${t0} · ${nom}: «¿Qué querés anotar?» quedó debajo`);
        // la fila tiene que llegar cuando la acción existe y el acceso se ve desde esa pestaña
        if (cn === 'anotar' && ref[k] && !llega) fallas.push(`${v} · desde ${t0} · ${nom}: la fila de «Anotar» no llega (${c.nota || JSON.stringify(f)})`);
        if (cn === 'anotar' && !ref[k] && (await pg.locator(FI(k)).count())) fallas.push(`${v} · ${nom}: no existe en «${ST}» y la hoja trae su fila`);
        detalle.push({ v, desde: t0, k, camino: cn, pasos, ...r[cn] }); }
      const ok = Object.entries(r).filter(([, x]) => x.misma).sort((a, b) => a[1].toques - b[1].toques);
      tabla[v][t0 + ':' + k] = ok.length ? { toques: ok[0][1].toques, por: ok[0][0], directo: r.directo.misma ? r.directo.toques : null, anotar: r.anotar.misma ? r.anotar.toques : null } : null;
      if (ref[k] && !ok.length) fallas.push(`${v} · desde ${t0} · ${nom}: ningún camino llega`);
    }
    if (pg._err.length) fallas.push(`${v}: errores de consola ${JSON.stringify(pg._err)}`); await ctx.close(); }
  // tabla: acción × pestaña de salida, las tres versiones
  const P = { today: 'Hoy', debts: 'Deudas', savings: 'Tu plata', progress: 'Progreso' };
  const filas = [];
  for (const [k, nom] of F) { if (!ref[k]) { console.log(`${nom.padEnd(28)} no existe en «${ST}»`); continue; }
    const cel = PEST.map(t0 => VERS.map(v => { const x = tabla[v][t0 + ':' + k]; return x ? x.toques : '—'; }).join('/'));
    filas.push({ k, nom, celdas: Object.fromEntries(PEST.map((t0, i) => [t0, cel[i]])) });
    console.log(`${nom.padEnd(28)} ` + PEST.map((t0, i) => `${P[t0]} ${cel[i]}`).join(' · ')); }
  console.log('(cada celda: Anotar solo en Hoy / Anotar en la barra / Anotar en la barra, sin repetidos)');
  fs.writeFileSync(path.join(__dirname, 'datos', `toques-${ST}${ROMPER ? '-romper' : ''}.json`), JSON.stringify({ estado: ST, fallas, referencias: ref, tabla, filas, detalle }, null, 1));
  await br.close();
  const n = filas.length * PEST.length * VERS.length, malos = new Set(fallas.map(f => f.split(':')[0])).size;
  if (fallas.length) { console.log(`\nFALLA (${fallas.length}):\n` + fallas.join('\n')); process.exit(1); }
  console.log(`\nPASA (${ST}): ${n} de ${n} celdas (acción × pestaña × versión) con un camino que llega a la misma hoja que el botón de verdad; cada fila de «Anotar» llega; «¿Qué querés anotar?» nunca queda debajo; 0 errores`);
})();
