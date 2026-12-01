// repetidos.js — inventario de cifras repetidas entre pestañas (v8 de hoy, ejemplo «base», sin PRO y con PRO; 440 de día).
// Recorre Hoy, Deudas, Tu plata y Progreso (solo la pantalla, sin abrir hojas) y anota cada cifra que se ve (₡, horas, días, meses)
// con su rótulo: el rótulo es el texto de la fila o cajita donde está la cifra (la caja más cercana con texto propio), sin cifras.
// Después lo mismo con «Deudas» en cada propuesta. Escribe datos/repetidos.json y la tabla en datos/repetidos.md. No arregla nada.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const L = require('./lib'), E = require('./estados');
const TABS = [['today', 'Hoy'], ['debts', 'Deudas'], ['savings', 'Tu plata'], ['progress', 'Progreso']];
function leer() {
  const RX = /₡-?\d{1,3}(?:,\d{3})*(?:\.\d+)?|\d[\d,.]*\s?(?:h|horas?)(?![a-záéíóú])|\d+\s(?:días?|meses|mes)(?![a-záéíóú])/g;
  const vis = e => { const r = e.getBoundingClientRect(); if (r.width < 1 || r.height < 1) return false; for (let x = e; x && x.nodeType === 1; x = x.parentElement) { const s = getComputedStyle(x); if (s.display === 'none' || s.visibility === 'hidden' || +s.opacity < 0.05) return false; } return true; };
  const CAJA = '.brk-row,.row-btn,.wz-row,.cajita,.door,.mn-tot,.tl-row,.mp-row,.pila,.fr-body,.runway,.rc-acciones,#planHead,.card,section';
  const out = []; const tw = document.createTreeWalker(document.querySelector('#view'), NodeFilter.SHOW_TEXT); let n;
  while ((n = tw.nextNode())) { const s = n.nodeValue; if (!RX.test(s)) { RX.lastIndex = 0; continue; } RX.lastIndex = 0; const p = n.parentElement; if (!p || !vis(p)) continue;
    let caja = p.closest(CAJA) || p; const lim = t => (t || '').replace(RX, '·').replace(/\s+/g, ' ').replace(/(· ?)+/g, '· ').trim();
    let rot = lim(caja.innerText); if (rot.length > 70) { const e = caja.querySelector('.eyebrow,.lbl,label,small,span'); rot = lim(p.innerText) || lim(e && e.innerText); }
    // la cifra sola en su renglón (la cifra grande de un bloque): su rótulo es el renglón de al lado (p. ej. «al mes, a tus deudas») o el de arriba
    if (!rot.replace(/[·\s]/g, '')) { const sg = p.nextElementSibling, pr = p.previousElementSibling; rot = lim(sg && sg.innerText) || lim(pr && pr.innerText) || lim(p.parentElement.innerText).slice(0, 70); }
    for (const m of s.match(RX) || []) out.push({ cifra: m.replace(/\s+/g, ' ').trim(), rotulo: rot.slice(0, 70) }); }
  return out;
}
(async () => {
  await L.servir(); const br = await chromium.launch(); const T = {};
  for (const pro of [false, true]) for (const r of [null, 'orden', 'camino']) {
    const [ctx, pg] = await L.nuevo(br, 440, 956); await E.capa(pg); await E.poner(pg, 'base', 'light');
    await pg.evaluate(pro => { if (pro) { const e = S.essentials, ids = ['casa', 'comida', 'pasajes', 'familia', 'gustos'], par = [0.4, 0.25, 0.15, 0.1, 0.1]; const a = ids.map((id, i) => Math.round(e * par[i])); a[0] += e - a.reduce((u, x) => u + x, 0);
      S.pro = { on: true, g: [], q: { on: false, a: 0 }, grp: ids.map((id, i) => ({ id, n: '', a: a[i], c: ['dorado', 'verde', 'celeste', 'rosado', 'violeta'][i] })) }; S.proTour = 2; } else S.pro = { on: false, g: [], q: { on: false, a: 0 } }; save(true); render(); }, pro);
    if (r) await pg.evaluate(r => { document.documentElement.dataset.reac = r; }, r);
    const k = (pro ? 'con PRO' : 'sin PRO') + ' · ' + (r || 'v8 de hoy'); T[k] = {};
    for (const [tb, nom] of TABS) { if (r && tb !== 'debts') continue;
      await pg.evaluate(tb => { closeSheet && typeof sheetOpen === 'function' && sheetOpen() && closeSheet(true); document.querySelector('nav [data-action=tab][data-tab=' + tb + ']').click(); }, tb); await pg.waitForTimeout(1200);
      T[k][nom] = await pg.evaluate(leer); }
    await ctx.close(); }
  await br.close(); L.cerrar();
  fs.mkdirSync(path.join(__dirname, 'datos'), { recursive: true }); fs.writeFileSync(path.join(__dirname, 'datos', 'repetidos.json'), JSON.stringify(T, null, 1));
  let md = '';
  for (const pro of ['sin PRO', 'con PRO']) {
    const base = T[pro + ' · v8 de hoy']; const por = {};
    for (const [tab, L2] of Object.entries(base)) for (const x of L2) { (por[x.cifra] = por[x.cifra] || []).push([tab, x.rotulo]); }
    md += `\n### ${pro} · v8 de hoy (las 4 pestañas)\n\n| Cifra | Veces | Dónde y con qué rótulo |\n|---|---|---|\n`;
    for (const [c, v] of Object.entries(por).sort((a, b) => b[1].length - a[1].length)) md += `| ${c} | ${v.length} | ${v.map(([t, r]) => `${t}: «${r}»`).join(' · ')} |\n`;
    md += `\n**Mismo número con dos nombres** (${pro}):\n\n`;
    for (const [c, v] of Object.entries(por)) { const rs = [...new Set(v.map(x => x[1]))]; if (rs.length > 1 && v.length > 1) md += `- ${c}: ${[...new Set(v.map(([t, r]) => `${t} «${r}»`))].join(' / ')}\n`; }
    const porR = {}; for (const [tab, L2] of Object.entries(base)) for (const x of L2) { const key = x.rotulo.replace(/[·\s]+$/, ''); if (key.length < 3) continue; (porR[key] = porR[key] || new Set()).add(x.cifra + ' (' + tab + ')'); }
    md += `\n**Mismo rótulo con cifras distintas** (${pro}; candidatos a «mismo nombre con dos significados», se revisan a mano):\n\n`;
    for (const [rot, s] of Object.entries(porR)) { const cs = new Set([...s].map(x => x.split(' (')[0])); if (cs.size > 1) md += `- «${rot}»: ${[...s].join(' · ')}\n`; }
    md += `\n**Deudas: veces que sale cada cifra** (${pro})\n\n| Cifra | v8 de hoy | Una lista, un plan | El camino a casa |\n|---|---|---|---|\n`;
    const cnt = L2 => { const m = {}; for (const x of L2 || []) m[x.cifra] = (m[x.cifra] || 0) + 1; return m; };
    const a = cnt(base['Deudas']), b = cnt(T[pro + ' · orden']['Deudas']), c = cnt(T[pro + ' · camino']['Deudas']);
    for (const z of new Set([...Object.keys(a), ...Object.keys(b), ...Object.keys(c)])) md += `| ${z} | ${a[z] || 0} | ${b[z] || 0} | ${c[z] || 0} |\n`;
    // entre pestañas: cifras de Deudas que también salen en otra pestaña
    md += `\n**Cifras de Deudas que también salen en otra pestaña** (${pro}): `;
    const otras = new Set(['Hoy', 'Tu plata', 'Progreso'].flatMap(t => (base[t] || []).map(x => x.cifra)));
    md += ['v8 de hoy', 'orden', 'camino'].map(k => { const D = T[pro + ' · ' + k]['Deudas'] || []; return `${k}: ${[...new Set(D.map(x => x.cifra).filter(x => otras.has(x)))].join(', ') || 'ninguna'}`; }).join(' · ') + '\n';
  }
  fs.writeFileSync(path.join(__dirname, 'datos', 'repetidos.md'), md); console.log(md);
})();
