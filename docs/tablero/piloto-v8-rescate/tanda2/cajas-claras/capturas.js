// Cajas claras · capturas de antes y después con el MISMO nombre y la MISMA caja de recorte (px de CSS) en capturas/antes/ y capturas/despues/.
// Antes = la maqueta final de Vidrio (con vidrio-hoja-cajas.css); después = lo mismo + cajas-claras.css. Una captura por hallazgo distinto (hoja + selector o texto),
// a 440 de día, y también de noche y a 320 cuando el hallazgo solo sale ahí. La caja de recorte sale de la página de ANTES y se guarda en capturas/cajas.json.
// Uso: HC_PUERTO=8128 bash ./con-servidor-p.sh node tanda2/cajas-claras/capturas.js
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const C = require('./comun');
const slug = s => (s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 40);
(async () => {
  const B = JSON.parse(fs.readFileSync(path.join(C.O, 'datos', 'barrido.json'), 'utf8'));
  const rutas = JSON.parse(fs.readFileSync(path.join(C.O, 'datos', 'rutas.json'), 'utf8')).rutas.concat(JSON.parse(fs.readFileSync(path.join(C.O, 'datos', 'rutas-ajustes.json'), 'utf8')).rutas.map(r => Object.assign({}, r, { estado: 'ajustes' })));
  // un caso por hallazgo distinto: preferí 440 de día
  const orden = f => (f.ancho === 440 ? 0 : 2) + (f.tema === 'light' ? 0 : 1);
  const casos = new Map();
  // solo lo que arregla cajas-claras.css, a 440 de día (lo que no arregla, ver HALLAZGOS.md): sin el botón principal de noche, sin las letras
  // sobre las muestras de color, sin las rayas blancas de la fila o muestra elegida (falso positivo); el contraste solo cuando no está dentro de una caja ya capturada
  const arreglado = f => f.ancho === 440 && f.tema === 'light' && !(f.tipo === 'raya de día' && /bg-ci|^div\.mp-row/.test(f.selector)) && !(f.tipo === 'caja clara' && /btn\.wide|data-action=fund\]/.test(f.selector)) &&
    (f.tipo !== 'contraste' || (/#304DB5|#285F55|#B3261E/.test(f.letra) || /#ECE7DD/.test(f.fondo)));
  const hojasBase = new Set(B.hallazgos.filter(f => f.estado === 'base').map(f => f.hoja));
  for (const f of B.hallazgos.filter(arreglado).filter(f => f.estado === 'base' || f.estado === 'ajustes' || !hojasBase.has(f.hoja)).sort((a, b) => orden(a) - orden(b))) { const k = [f.estado, f.hoja, f.variante, f.tipo === 'contraste' ? 'txt:' + f.texto : f.selector + '|' + (f.ruta || []).join('.')].join('|'); if (!casos.has(k)) casos.set(k, f); }
  // y además, cada hallazgo a 440 de día cuando existe en otro tema o ancho (lo pide el encargo como mínimo)
  const br = await chromium.launch(); const cajas = {}; const fallas = [];
  const grupos = {}; for (const f of casos.values()) { const k = f.estado + '|' + f.ancho + '|' + f.tema; (grupos[k] = grupos[k] || []).push(f); }
  for (const [k, fs_] of Object.entries(grupos)) {
    const [est, w, th] = k.split('|'); const W = +w, H = W === 440 ? 956 : 568;
    const snap0 = est === 'pro' ? fs.readFileSync(path.join(C.HS, 'datos', 'estado-pro.json'), 'utf8') : est === 'vacio' ? fs.readFileSync(path.join(C.O, 'datos', 'estado-vacio.json'), 'utf8') : null;
    const pags = {}; for (const lado of ['antes', 'despues']) { pags[lado] = await C.abrir(br, W, H, th, snap0, { ajustes: est === 'ajustes', arreglo: lado === 'despues', sinCajas: false }); pags[lado].push(await pags[lado][1].evaluate(() => JSON.stringify(S))); }
    for (const f of fs_) {
      const r = rutas.find(x => x.estado === est && x.cadena.join(' › ') === f.hoja); if (!r) { fallas.push(['sin ruta', f.hoja]); continue; }
      const RAIZ = r.vista ? '#view' : '#sheet.open'; const nom = f.captura || `${slug(r.tit)}-${slug(f.tipo === 'contraste' ? 'texto-' + f.texto : f.selector.replace(/\[.*$/, '')).slice(0, 28)}-${W}-${th === 'light' ? 'dia' : 'noche'}${est !== 'base' ? '-' + est : ''}${f.variante !== 'normal' ? '-' + f.variante : ''}.png`;
      let caja = null;
      for (const lado of ['antes', 'despues']) { const [, pg, snap] = pags[lado];
        await C.volver(pg, snap, r.tab, r.pasos); await C.quieto(pg);
        if (f.variante === 'menu') await pg.evaluate(() => document.querySelectorAll('#sheet.open details:not([open])').forEach(x => x.open = true));
        if (f.variante === 'error') await pg.evaluate(() => { const ins = [...document.querySelectorAll('#sheet.open input')].filter(i => i.getBoundingClientRect().width > 0 && /text|number|tel|decimal|search|^$/.test(i.type)); ins.forEach(i => { i.value = ''; i.dispatchEvent(new Event('input', { bubbles: true })); }); const bs = [...document.querySelectorAll('#sheet.open button, #sheet.open [data-action]')].filter(b => b.getBoundingClientRect().width > 0 && (b.matches('.btn.primary, .primary') || /241, 179, 140/.test(getComputedStyle(b).backgroundColor))); if (bs.length) bs[0].click(); });
        await pg.waitForTimeout(500);
        const q = await pg.evaluate(([rt, raiz, txt, cajaYa]) => { const R = document.querySelector(raiz); let e = null;
          if (rt) { e = R; for (const i of rt) { e = e && e.children[i]; } }
          else { const tw = document.createTreeWalker(R, NodeFilter.SHOW_TEXT); let n; while ((n = tw.nextNode())) { if (n.textContent.replace(/\s+/g, ' ').trim().startsWith(txt.slice(0, 40)) && n.parentElement.getBoundingClientRect().width > 0) { e = n.parentElement; break; } } }
          if (!e) return null; e.scrollIntoView({ block: 'center' }); return true; }, [f.tipo === 'contraste' ? null : f.ruta, RAIZ, f.texto || '', caja]);
        if (!q) { fallas.push([lado, f.hoja, f.selector, f.texto]); break; }
        await pg.waitForTimeout(300);
        const rr = await pg.evaluate(([rt, raiz, txt]) => { const R = document.querySelector(raiz); let e = null;
          if (rt) { e = R; for (const i of rt) e = e.children[i]; } else { const tw = document.createTreeWalker(R, NodeFilter.SHOW_TEXT); let n; while ((n = tw.nextNode())) { if (n.textContent.replace(/\s+/g, ' ').trim().startsWith(txt.slice(0, 40)) && n.parentElement.getBoundingClientRect().width > 0) { e = n.parentElement; break; } } }
          const b = (e.closest('button,.btn,p,li,.row,.card') || e).getBoundingClientRect(); return [b.left, b.top, b.width, b.height]; }, [f.tipo === 'contraste' ? null : f.ruta, RAIZ, f.texto || '']);
        if (!caja) { const x = Math.max(0, Math.floor(rr[0] - 24)), y = Math.max(0, Math.floor(rr[1] - 24)); caja = { x, y, width: Math.min(W, Math.ceil(rr[0] + rr[2] + 24)) - x, height: Math.min(H, Math.ceil(rr[1] + rr[3] + 24)) - y }; }
        await pg.screenshot({ path: path.join(C.O, 'capturas', lado, nom), clip: caja });
      }
      if (caja) cajas[nom] = Object.assign({ hoja: f.hoja, estado: est, tipo: f.tipo, selector: f.selector, texto: f.texto, ancho: W, tema: th, variante: f.variante }, caja);
    }
    for (const lado of ['antes', 'despues']) await pags[lado][0].close();
  }
  await br.close();
  fs.writeFileSync(path.join(C.O, 'capturas', 'cajas.json'), JSON.stringify(cajas, null, 1));
  console.log(JSON.stringify({ capturas: Object.keys(cajas).length, fallas }, null, 1));
})();
