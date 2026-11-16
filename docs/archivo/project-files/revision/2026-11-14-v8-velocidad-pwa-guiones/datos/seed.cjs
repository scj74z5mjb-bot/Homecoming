// Generador de datos de prueba para Homecoming (v8, 0ed1af8c). Solo usa campos que la app ya guarda:
//   deudas  S.debts   {id,name,type:'card'|'loan'|'cuotas',balance,apr,min,due,ins}
//   pagos   S.payments{id,debt,date,total,interest,ins}            (como demoData, app/index.html:3248-3256)
//   ahorro  S.fund    {balance,monthly,log:[{id,date,amount}]}     (sample(), app/index.html:3207)
//   gastos  S.pro.g   [{id,d,a,k,g,m,src}]  k en PRO_K, g=proGrp(k), src en PRO_SRC (app/index.html:3863-3867, proAdd 3908)
//   grupos  S.pro.grp [{id,n,a,c}] 5 grupos, Σa = S.essentials       (bgGrpClean, app/index.html:3922)
// Uso: node seed.cjs   -> escribe normal.json y pesado.json en esta carpeta. Determinista (semilla fija).
//      MESES=12,48 node seed.cjs -> pesado-12m.json, pesado-48m.json (50 deudas, 7 gastos al día, esa cantidad de meses)
const fs = require('fs'), path = require('path');
let seed = 12345; const rnd = () => (seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648;
const pick = a => a[Math.floor(rnd() * a.length)], ri = (a, b) => Math.floor(a + rnd() * (b - a + 1));
const HOY = new Date(process.env.HOY || '2026-11-14T12:00:00');
const iso = d => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
const cents = x => Math.round(x * 100) / 100;
const PRO_K = ['casa', 'comida', 'pasajes', 'familia', 'gustos', 'otros'];
const COM = ['SUPER LA ESQUINA', 'PANADERIA CENTRAL', 'GASOLINERA SUR', 'FARMACIA 2', 'SODA MARIA', 'BUS SAN JOSE', 'FERRETERIA 1', 'CARNICERIA', 'VERDULERIA', 'TIENDA ROPA', ''];

function build({ nDebts, months, perDay, name }) {
  seed = name === 'pesado' ? 777 : 4242;
  const debts = [];
  for (let i = 0; i < nDebts; i++) {
    const r = rnd(); let d;
    if (r < 0.45) { // tarjeta
      const bal = ri(150, 3500) * 1000, apr = pick([24, 28, 30, 32, 34, 36, 36.48]);
      d = { id: 'd' + (i + 1), name: 'Tarjeta ' + String.fromCharCode(65 + (i % 26)) + (i >= 26 ? '2' : ''), type: 'card', balance: bal, apr, min: Math.max(10000, Math.round(bal * 0.045 / 100) * 100), due: ri(1, 28), ins: 0 };
    } else if (r < 0.9) { // préstamo
      const bal = ri(400, 12000) * 1000, apr = pick([8.5, 11, 12, 14, 16, 18, 20, 24, 26]), n = ri(36, 96), m = bal * (apr / 1200) / (1 - Math.pow(1 + apr / 1200, -n));
      d = { id: 'd' + (i + 1), name: 'Préstamo ' + (i + 1), type: 'loan', balance: bal, apr, min: Math.round(m / 100) * 100, due: ri(1, 28), ins: rnd() < 0.3 ? ri(3, 20) * 1000 : 0 };
      if (d.ins) d.min += d.ins;
    } else { // compra a cuotas
      const c = ri(10, 45) * 1000, n = ri(6, 30);
      d = { id: 'd' + (i + 1), name: 'Cuotas ' + (i + 1), type: 'cuotas', balance: c * n, apr: 0, min: c, due: ri(1, 28), ins: 0 };
    }
    debts.push(d);
  }
  // historia hacia adelante, como demoData: los saldos de arriba son los de hace `months` meses; cada mes se paga el mínimo (+ algo a la primera viva)
  const payments = []; let pn = 0;
  for (let m = months; m >= 1; m--) {
    let extraLeft = 60000 + nDebts * 2000;
    debts.forEach(d => {
      if (d.balance <= 0.005) return;
      const dt = new Date(HOY.getFullYear(), HOY.getMonth() - m, Math.min(d.due, 28)), it = Math.round(d.balance * d.apr / 1200), ins = d.ins || 0;
      let tot = Math.min(Math.max(d.min, it + ins), Math.ceil(d.balance + it + ins));
      if (extraLeft > 0 && d.type !== 'cuotas') { const x = Math.min(extraLeft, Math.ceil(d.balance + it + ins) - tot); tot += x; extraLeft -= x; }
      const ii = Math.min(it, tot - ins);
      payments.push({ id: 'q' + (++pn), debt: d.id, date: iso(dt), total: tot, interest: ii, ins });
      d.balance = cents(Math.max(0, d.balance - (tot - ii - ins)));
      if (d.balance < 1) d.balance = 0;
    });
  }
  payments.sort((a, b) => a.date.localeCompare(b.date));
  const sumMin = debts.filter(d => d.balance > 0.005).reduce((s, d) => s + d.min, 0);
  const essentials = name === 'pesado' ? 1250000 : 650000;
  const budget = Math.ceil((sumMin + (name === 'pesado' ? 150000 : 80000)) / 1000) * 1000;
  const salary = Math.ceil((essentials + budget + 250000) / 10000) * 10000;
  // ahorro: un movimiento al mes (día de pago) y un retiro cada 5 meses
  const log = []; let fb = 0, fn = 0;
  for (let m = months; m >= 0; m--) {
    const dt = iso(new Date(HOY.getFullYear(), HOY.getMonth() - m, 15)); if (dt > iso(HOY)) continue;
    log.push({ id: 'f' + (++fn), date: dt, amount: 40000 }); fb += 40000;
    if (m % 5 === 2) { log.push({ id: 'f' + (++fn), date: iso(new Date(HOY.getFullYear(), HOY.getMonth() - m, 22)), amount: -25000 }); fb -= 25000; }
  }
  // gastos (S.pro.g): perDay al día durante `months` meses, del más viejo al más nuevo (proAdd hace push)
  const g = []; const start = new Date(HOY.getFullYear(), HOY.getMonth() - months, HOY.getDate()); let gn = 0;
  for (let d = new Date(start); d <= HOY; d.setDate(d.getDate() + 1)) {
    const n = Math.max(0, Math.round(perDay + (rnd() - 0.5) * 4));
    for (let j = 0; j < n; j++) {
      const k = pick(PRO_K), m = pick(COM);
      g.push({ id: 'g' + (++gn).toString(36) + 'x' + Math.floor(rnd() * 1e6).toString(36), d: iso(d), a: ri(5, 300) * 100, k, g: k === 'otros' ? 'q' : 'b', m, src: m ? 'pegado' : 'mano' });
    }
  }
  const ga = [0.35, 0.3, 0.15, 0.1, 0.1].map(x => Math.floor(essentials * x)); ga[0] += essentials - ga.reduce((a, b) => a + b, 0);
  const grp = ['casa', 'comida', 'pasajes', 'familia', 'gustos'].map((id, i) => ({ id, n: '', a: ga[i], c: ['dorado', 'verde', 'celeste', 'rosado', 'violeta'][i] }));
  return {
    lang: 'es', theme: 'light', cur: '₡', salary, hours: 173, essentials, payday: 15, budget, method: 'snowball', planDone: true,
    debts, fund: { balance: fb, monthly: 40000, log },
    yearly: [{ id: 'y1', name: 'Marchamo', amount: 210000, month: 12 }, { id: 'y2', name: 'Riteve', amount: 14500, month: 3 }],
    aguinaldo: 900000, aguiYear: HOY.getFullYear(), payments,
    pro: { on: true, g, q: { on: false, a: 0 }, grp },
    onboarded: true, toured: true, tips: { today: true, debts: true, money: true, progress: true }, proTour: 0, name: 'Ana', nameAsked: true,
    bkAt: iso(HOY), diaOk: true,
  };
}
const out = process.env.MESES ? Object.fromEntries(process.env.MESES.split(',').map(m => ['pesado-' + m + 'm', build({ nDebts: 50, months: +m, perDay: 7, name: 'pesado' })])) : { normal: build({ nDebts: 5, months: 3, perDay: 5, name: 'normal' }), pesado: build({ nDebts: 50, months: 24, perDay: 7, name: 'pesado' }) };
for (const [k, v] of Object.entries(out)) {
  const s = JSON.stringify(v); fs.writeFileSync(path.join(__dirname, k + '.json'), s);
  console.log(k, 'deudas', v.debts.length, 'vivas', v.debts.filter(d => d.balance > 0.005).length, 'pagos', v.payments.length, 'gastos', v.pro.g.length, 'ahorro', v.fund.log.length,
    'salario', v.salary, 'budget', v.budget, 'chars', s.length, 'bytesUTF8', Buffer.byteLength(s));
}
