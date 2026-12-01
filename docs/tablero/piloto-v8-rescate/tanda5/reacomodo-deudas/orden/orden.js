// ¿El orden del camino (wiOrder) es el mismo que el de «Tu lista» en Progreso (tlData)? Mide en los 7 ejemplos que trae la app (con los dos
// métodos) y en casos al azar con semilla (2 a 6 deudas; tarjetas de 20 a 36 %, préstamos de 0 a 30 %: dentro del tope legal).
// Uso: node orden.js   (N=400 por defecto). Salida: JSON en la consola; se guarda en salida.json.
const R = '/mnt/project-files/diseno/v8-piloto/tanda5/reacomodo-deudas/';
const { chromium } = require('playwright'), { servir, nuevo } = require(R + 'lib.js');
(async () => {
  await servir(); const br = await chromium.launch(); const [ctx, pg] = await nuevo(br, 440, 956, 'v8');
  const N = +process.env.N || 400;
  const out = await pg.evaluate(N => {
    const viv = a => a.filter(i => S.debts[i].type !== 'cuotas').map(i => S.debts[i].name), o = { ejemplos: {}, azar: null };
    for (const k of DEMOS) for (const m of ['snowball', 'avalanche']) { loadDemo(k); S.method = m; const P = plan(); const w = viv(wiOrder()), T = tlData(), t = T ? T.live.filter(x => x.d.type !== 'cuotas').map(x => x.d.name) : [];
      o.ejemplos[k + '|' + m] = { termina: !!P.ok, igual: w.join('|') === t.join('|'), primeraIgual: w[0] === t[0], camino: w, lista: t }; }
    let s = 20261114; const rnd = () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296, ri = (a, b) => Math.round(a + rnd() * (b - a));
    let tot = 0, dif = 0, difPrim = 0;
    for (let k = 0; k < N; k++) {
      const n = ri(2, 6); loadDemo('base');
      S.debts = Array.from({ length: n }, (_, i) => { const card = rnd() < .5, bal = ri(1, 80) * 100000, apr = card ? ri(20, 36) : ri(0, 30); const min = Math.max(10000, Math.round(bal * (card ? .04 : (.015 + rnd() * .04)) / 500) * 500); return { id: 'z' + (i + 1), name: 'Deuda ' + (i + 1), type: card ? 'card' : 'loan', balance: bal, apr, min, due: ri(1, 28), ins: 0 }; });
      S.payments = []; S.budget = S.debts.reduce((a, d) => a + d.min, 0) + ri(0, 30) * 10000; S.method = rnd() < .5 ? 'snowball' : 'avalanche'; fixCols(S);
      if (!plan().ok) continue; tot++;
      const w = wiOrder().map(i => S.debts[i].name), t = tlData().live.map(x => x.d.name);
      if (w.join('|') !== t.join('|')) { dif++; if (w[0] !== t[0]) difPrim++; }
    }
    o.azar = { casos: N, conPlanQueTermina: tot, ordenDistinto: dif, primeraDistinta: difPrim }; return o;
  }, N);
  console.log(JSON.stringify(out, null, 1)); await br.close(); process.exit(0);
})();
