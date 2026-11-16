// Busca quién retiene los nodos que se quedan: dos vueltas como memoria.cjs, foto del montón (HeapProfiler) y el camino más corto desde la raíz hasta un nodo nativo cuyo nombre contiene OBJ (por defecto «data-p=», las filas del Historial de pagos, que no deberían existir con la hoja cerrada).
// y el camino más corto desde la raíz hasta un nodo del DOM desconectado (detachedness = 2). Uso: node retenedor.cjs [hoja=pays] [pestaña=progress]
const L = require('./lib.cjs'); const fs = require('fs'); const path = require('path');
const ACT = process.argv[2] || 'pays', TB = process.argv[3] || 'progress';
(async () => {
  const b = await L.launch(); const { page, cdp, ctx } = await L.newPage(b); await cdp.send('HeapProfiler.enable');
  await L.seed(page, 'pesado'); await L.openApp(page); await page.waitForTimeout(2000);
  const vuelta = async () => {
    for (const tb of ['debts', 'savings', 'progress', 'today']) { await page.click(`nav .tab[data-tab=${tb}]`); await page.waitForTimeout(350); }
    for (const [tb, sel] of [['progress', '#view [data-action=pays]'], ['progress', '#view [data-action=album]'], ['savings', '#view [data-action=bg-list][data-l=all]'], ['debts', '#view [data-action=whatif]'], ['debts', '#view [data-action=dhist]']]) {
      await page.click(`nav .tab[data-tab=${tb}]`); await page.waitForTimeout(250); const h = await page.$(sel); if (h) { await h.click(); await page.waitForTimeout(450); }
      await page.evaluate(() => { if (sheetOpen()) closeSheet(true); }); await page.waitForTimeout(250); } };
  await vuelta(); await vuelta(); console.error('nodos', (await cdp.send('Memory.getDOMCounters')).nodes);
  await cdp.send('HeapProfiler.collectGarbage');
  let chunks = []; cdp.on('HeapProfiler.addHeapSnapshotChunk', e => chunks.push(e.chunk));
  await cdp.send('HeapProfiler.takeHeapSnapshot', { reportProgress: false, captureNumericValue: false });
  const snap = JSON.parse(chunks.join('')); chunks = null; console.error('campos', snap.snapshot.meta.node_fields.join(','));
  const M = snap.snapshot.meta, NF = M.node_fields.length, EF = M.edge_fields.length, S = snap.strings, N = snap.nodes, E = snap.edges;
  const nT = M.node_types[0], eT = M.edge_types[0], iType = M.node_fields.indexOf('type'), iName = M.node_fields.indexOf('name'), iEC = M.node_fields.indexOf('edge_count'), iDet = M.node_fields.indexOf('detachedness');
  const iEType = M.edge_fields.indexOf('type'), iEName = M.edge_fields.indexOf('name_or_index'), iTo = M.edge_fields.indexOf('to_node');
  const n = N.length / NF, first = new Uint32Array(n + 1); for (let i = 0, e = 0; i < n; i++) { first[i] = e; e += N[i * NF + iEC] * EF; } first[n] = E.length;
  const name = i => S[N[i * NF + iName]], type = i => nT[N[i * NF + iType]], det = i => iDet >= 0 ? N[i * NF + iDet] : 0;
  const OBJ = process.env.OBJ || 'data-p=', isDet = i => type(i) === 'native' && String(name(i)).includes(OBJ); { const c = {}; for (let i = 0; i < n; i++) { const k = name(i); if (det(i) > 0) c[type(i) + ' ' + k.slice(0, 50) + ' d' + det(i)] = (c[type(i) + ' ' + k.slice(0, 50) + ' d' + det(i)] || 0) + 1; } console.error(JSON.stringify(Object.entries(c).sort((a, b) => b[1] - a[1]).slice(0, 12))); }
  { let tot = 0; const c2 = {}; for (let i = 0; i < n; i++) if (type(i) === 'native' && String(name(i)).startsWith('<')) { tot++; const k = String(name(i)).slice(0, 70) + ' d' + det(i); c2[k] = (c2[k] || 0) + 1; } console.error('nativos <…>', tot, JSON.stringify(Object.entries(c2).sort((a, b) => b[1] - a[1]).slice(0, 15))); }
  let detached = 0; const porNombre = {}; for (let i = 0; i < n; i++) if (isDet(i)) { detached++; const k = name(i); porNombre[k] = (porNombre[k] || 0) + 1; }
  // BFS desde la raíz sin aristas débiles; se detiene en el primer nodo desconectado
  const prev = new Int32Array(n).fill(-1), prevE = new Int32Array(n).fill(-1), q = [0]; prev[0] = 0; let hit = -1;
  for (let h = 0; h < q.length && hit < 0; h++) { const u = q[h];
    for (let e = first[u]; e < first[u + 1]; e += EF) { const et = eT[E[e + iEType]]; if (et === 'weak' || et === 'shortcut') continue; const v = E[e + iTo] / NF; if (prev[v] >= 0) continue; prev[v] = u; prevE[v] = e;
      if (isDet(v)) { hit = v; break; } q.push(v); } }
  const camino = []; for (let v = hit; v > 0; v = prev[v]) { const e = prevE[v], et = eT[E[e + iEType]], nm = et === 'element' || et === 'hidden' ? '[' + E[e + iEName] + ']' : S[E[e + iEName]];
    camino.unshift(`${type(prev[v])}:${String(name(prev[v])).slice(0, 60)} --${et}:${String(nm).slice(0, 40)}--> ${type(v)}:${String(name(v)).slice(0, 60)}`); }
  const out = { act: ACT, tab: TB, nodosDesconectados: detached, top: Object.entries(porNombre).sort((a, b) => b[1] - a[1]).slice(0, 8), camino };
  fs.writeFileSync(path.join(L.DIR, 'resultados', `retenedor-${ACT}.json`), JSON.stringify(out, null, 1)); console.log(JSON.stringify(out, null, 1));
  await ctx.close(); await b.close();
})();
