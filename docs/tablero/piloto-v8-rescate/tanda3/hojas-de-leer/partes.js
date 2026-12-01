// Hojas de leer · ¿se parte una fecha o queda un monto solo en otro renglón? (pedido del hilo que construye, 13 nov)
// En la hoja de una deuda, «Historial de pagos», «Pagos de este mes» y «Pagos hasta el…», 9 anchos, de día (la letra no cambia de noche), 7.114 y Vidrio + leer.css.
// Para cada renglón chico de las filas: (1) una fecha («5 de setiembre de 2026», «15 de noviembre») que ocupa más de un renglón;
// (2) en las líneas con «·», cada parte (entre «·») que queda partida en dos renglones. Un nombre de deuda en dos renglones no cuenta.
// Además dice si las filas del historial van dentro de un bloque (algo con fondo entre la fila y la hoja).
// Uso: HC_PUERTO=8129 bash ./con-servidor-p.sh node tanda3/hojas-de-leer/partes.js   → datos/partes.json; FOTO=1 guarda la hoja a 360 y 375 en $HC_SCRATCH/leer-tmp/partes/
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const C = require('./comun');
const medir = () => { const S0 = document.querySelector('#sheet.open'); const out = { partidas: [], bloque: [] };
  const lineas = (node, a, b) => { const rg = document.createRange(); rg.setStart(node, a); rg.setEnd(node, b); return new Set([...rg.getClientRects()].filter(r => r.width > 1).map(r => Math.round(r.top))).size; };
  const FECHA = /\d{1,2}[ \u00A0]de[ \u00A0][a-záéíóú]+([ \u00A0]de[ \u00A0]\d{4})?/gi; // también con espacios duros (leer-deuda.js)
  const tw = document.createTreeWalker(S0, NodeFilter.SHOW_TEXT); let n;
  while ((n = tw.nextNode())) { const t = n.textContent; if (!t.trim()) continue; const p = n.parentElement; if (!p || p.closest('h3,.full-bar') || !p.getBoundingClientRect().width) continue;
    let m; FECHA.lastIndex = 0; while ((m = FECHA.exec(t))) if (lineas(n, m.index, m.index + m[0].length) > 1) out.partidas.push('fecha «' + m[0] + '» en «' + t.trim().slice(0, 50) + '»');
    if (t.includes('·')) { let i = 0; for (const parte of t.split('·')) { // la parte con su «·»: se mide la parte; el «·» solo en otro renglón también cuenta
 const a = i + (parte.length - parte.trimStart().length), b = i + parte.trimEnd().length; if (b > a && lineas(n, a, b) > 1) out.partidas.push('parte «' + parte.trim() + '» de «' + t.trim().slice(0, 50) + '»'); i += parte.length + 1; } } }
  // ¿las filas del historial están dentro de un bloque con fondo?
  for (const f of [...S0.querySelectorAll('[data-action=dhist],.dh-row,.mp-row,#dhList .row-btn,.mx-runs .runway')].slice(0, 3)) { let e = f.parentElement, b = null; while (e && e !== S0) { const c = getComputedStyle(e).backgroundColor; const a = (c.match(/[\d.]+/g) || []).map(Number); if (a.length >= 3 && (a[3] === undefined || a[3] > .02)) { b = (e.className || e.tagName) + ' ' + c; break; } e = e.parentElement; } out.bloque.push((f.className || f.tagName) + ' → ' + (b || 'sin bloque')); }
  return out; };
(async () => { const br = await chromium.launch(); const res = {}; const FOT = path.join(process.env.HC_SCRATCH, 'leer-tmp', 'partes'); fs.mkdirSync(FOT, { recursive: true });
  for (const v of (process.env.VERS || 'app,leer').split(',')) for (const [w] of C.ANCHOS) { const [ctx, pg] = await C.nuevo(br, w, 'light', 'base'); await C.maqueta(pg, v);
    for (const h of (process.env.HOJAS || 'deuda,historial,mes,hasta').split(',')) { await C.abrirHoja(pg, h); const k = `${v}-${h}-${w}`; res[k] = await pg.evaluate(medir);
      if (process.env.FOTO && (w === 360 || w === 375)) { await pg.screenshot({ path: path.join(FOT, k + '.png') }); if (await C.bajar(pg)) { await pg.waitForTimeout(300); await pg.screenshot({ path: path.join(FOT, k + '-bajada.png') }); } }
      console.log(k, res[k].partidas.length ? 'PARTIDAS ' + JSON.stringify(res[k].partidas) : 'nada partido', '|', res[k].bloque.join(' ; ')); }
    await ctx.close(); }
  fs.writeFileSync(path.join(C.B, 'datos', 'partes' + (process.env.SUFIJO ? '-' + process.env.SUFIJO : '') + '.json'), JSON.stringify(res, null, 1)); await br.close();
  const malos = Object.entries(res).filter(([k, r]) => !k.startsWith('app') && r.partidas.length && +k.split('-').pop() >= +(process.env.DESDE || 0)); /* DESDE=360: la meta de la tanda 3b (a 320 se informa) */ console.log(malos.length ? `FALLA: ${malos.length} casos con algo partido` : 'PASA'); process.exitCode = malos.length ? 1 : 0; })();
