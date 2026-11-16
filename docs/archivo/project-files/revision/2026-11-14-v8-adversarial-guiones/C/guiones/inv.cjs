// Atacante C · el motor simulate() de la app contra invariantes escritas desde el spec (§3 y §5), y contra un modelo propio mes a mes.
// No usa mathcheck.py. Semilla fija. Uso: NODE_PATH=$(npm root -g) node inv.cjs   (N=2000)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const APP = process.env.APP || '/home/user/Homecoming/app/index.html', N = +(process.env.N || 2000);
(async () => {
  const br = await chromium.launch(); const pg = await br.newPage(); const errs = []; pg.on('pageerror', e => errs.push(e.message));
  await pg.clock.setFixedTime(new Date('2026-11-14T10:00:00-06:00'));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof simulate === 'function', null, { timeout: 30000 });
  const r = await pg.evaluate(N => {
    let a = 20261114; const R = () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
    const ri = (lo, hi) => lo + Math.floor(R() * (hi - lo + 1)), lu = (lo, hi) => Math.exp(Math.log(lo) + R() * (Math.log(hi) - Math.log(lo)));
    const c = x => Math.floor(x * 100 + .5) / 100;
    // modelo propio desde §3: interés = saldo × tasa / 1200; primero pólizas y mínimos; el resto a UNA deuda por orden (bola de nieve: menor saldo; avalancha: mayor tasa);
    // compras a cuotas nunca reciben lo de más (6l S 8); rollover; «no termina» si el total no baja en un mes completo después del segundo (C6).
    function mio(debts, budget, method) {
      const ds = debts.map(d => ({ ...d })); let interest = 0, fees = 0, paid = 0; const payoff = {}, porMes = [];
      if (ds.reduce((t, d) => t + d.balance, 0) <= .005) return { ok: true, months: 0, interest: 0, fees: 0, paid: 0, payoff, porMes };
      for (let m = 1; m <= 1200; m++) {
        const open = ds.reduce((t, d) => t + d.balance, 0), antes = ds.map(d => d.balance), it = [], pago = ds.map(() => 0);
        ds.forEach((d, i) => { const x = c(Math.max(d.balance, 0) * d.apr / 1200); it[i] = x; d.balance = c(d.balance + x); interest = c(interest + x); });
        let pot = c(budget);
        ds.forEach((d, i) => { if (d.balance > .005 && d.ins > 0) { const f = c(Math.min(d.ins, pot)); pot = c(pot - f); fees = c(fees + f); pago[i] += f; } });
        ds.forEach((d, i) => { const p = c(Math.min(d.balance, Math.max(0, d.min - (d.ins || 0)), pot)); d.balance = c(d.balance - p); pot = c(pot - p); pago[i] += p; });
        const idx = ds.map((d, i) => i).filter(i => ds[i].balance > .005);
        const hot = idx.some(i => ds[i].apr > 0), k = i => hot && ds[i].type === 'cuotas' ? 1 : 0;
        const ord = (method === 'avalanche' ? idx.sort((i, j) => k(i) - k(j) || ds[j].apr - ds[i].apr || ds[i].balance - ds[j].balance || i - j) : idx.sort((i, j) => k(i) - k(j) || ds[i].balance - ds[j].balance || i - j)).filter(i => ds[i].type !== 'cuotas');
        for (const i of ord) { if (pot <= .005) break; const p = c(Math.min(pot, ds[i].balance)); ds[i].balance = c(ds[i].balance - p); pot = c(pot - p); pago[i] += p; }
        paid = c(paid + pago.reduce((s, x) => s + x, 0));
        porMes.push({ antes, it, pago, despues: ds.map(d => d.balance) });
        ds.forEach(d => { if (d.balance <= .005 && !payoff[d.id]) payoff[d.id] = m; });
        const bal = c(ds.reduce((t, d) => t + Math.max(d.balance, 0), 0));
        if (bal <= .005) return { ok: true, months: m, interest, fees, paid, payoff, porMes };
        if (m > 2 && bal >= open - .005) return { ok: false, months: Infinity, interest, fees, paid, payoff, porMes };
      }
      return { ok: false, months: Infinity, interest, fees, paid, payoff, porMes };
    }
    const mk = () => { const n = R() < .1 ? ri(10, 40) : ri(1, 6), ds = [];
      for (let i = 0; i < n; i++) { const ty = ['card', 'loan', 'cuotas'][ri(0, 2)]; let bal, apr, min, ins = 0;
        if (ty === 'cuotas') { const cc = ri(5, 90) * 1000; bal = cc * ri(1, 24) - (R() < .2 ? ri(1, 999) : 0); apr = 0; min = cc; }
        else { bal = Math.round(lu(20000, ty === 'loan' ? 4e7 : 6e6) * 100) / 100; apr = R() < .1 ? 0 : Math.round(R() * 1200) / 20; const r = apr / 1200;
          min = Math.ceil(ty === 'card' ? Math.max(5000, bal * (r + .005 + R() * .05)) : (r ? bal * r / (1 - Math.pow(1 + r, -ri(6, 360))) : bal / ri(6, 120))); if (ty === 'loan' && R() < .4) { ins = ri(1, 40) * 1000; min += ins; } }
        ds.push({ id: 'i' + i, name: 'D' + i, type: ty, balance: bal, apr, min, due: ri(1, 31), ins }); }
      const mn = ds.reduce((s, d) => s + dueMin(d), 0); return { ds, mn, b: R() < .3 ? mn : mn + Math.round(R() * 400000) }; };
    const out = { casos: 0, igual: 0, distinto: [], inv: {}, malos: {}, fail: {} };
    const inv = (k, ok, ej) => { out.inv[k] = (out.inv[k] || 0) + 1; if (!ok) { out.fail[k] = (out.fail[k] || 0) + 1; out.malos[k] = out.malos[k] || []; if (out.malos[k].length < 4) out.malos[k].push(ej); } };
    for (let n = 0; n < N; n++) {
      const { ds, mn, b } = mk();
      for (const m of ['snowball', 'avalanche']) {
        out.casos++;
        const A = simulate(ds, b, m, { trace: true }), B = mio(ds, b, m);
        const same = A.ok === B.ok && (!A.ok || (A.months === B.months && Math.abs(A.interest - B.interest) < .011 && JSON.stringify(A.payoff) === JSON.stringify(B.payoff)));
        if (same) out.igual++; else if (out.distinto.length < 6) out.distinto.push({ m, b, ds, app: [A.ok, A.months, A.interest, A.payoff], mio: [B.ok, B.months, B.interest, B.payoff] });
        if (A.short) continue;
        // I1 (§5.1): lo que va a cada deuda el mes 1 suma el pago del mes (o lo que se debe, si es menos)
        const owe = c(ds.reduce((t, d) => t + (d.balance > .005 ? c(d.balance + c(Math.max(d.balance, 0) * d.apr / 1200)) + (d.ins || 0) : 0), 0));
        const sa = A.alloc ? c(A.alloc.reduce((s, x) => s + x, 0)) : null; inv('I1 suma de lo que va a cada deuda (mes 1) = pago del mes', sa == null || Math.abs(sa - Math.min(b, owe)) < .02 || ds.some(d => d.type === 'cuotas'), { m, b, sa, owe });
        const sp = monthSplit(ds, b, m); const ss = sp.amount.reduce((s, x) => s + x, 0);
        inv('I1b «Cuánto va a cada deuda» (enteros) suma el pago del mes', Math.abs(ss - Math.round(Math.min(b, Math.ceil(owe)))) <= 0 || ds.some(d => d.type === 'cuotas' && d.balance > .005), { m, b, ss, owe });
        // I2 (§5.2): cambiar el orden no cambia el pago ni los mínimos
        const o = m === 'snowball' ? 'avalanche' : 'snowball', sp2 = monthSplit(ds, b, o);
        inv('I2 cambiar el orden no cambia el total del mes', sp2.amount.reduce((s, x) => s + x, 0) === ss, { b });
        // I3 (§5.3): más pago nunca termina más tarde
        const A2 = simulate(ds, b + ri(1, 200000), m); inv('I3 más pago nunca termina más tarde', !A.ok || (A2.ok && A2.months <= A.months), { m, b, a: A.months, a2: A2.months });
        // I4 (§5.4): quitar una deuda pagada nunca alarga el plan
        if (A.ok) { const zs = ds.map(d => ({ ...d })); zs.push({ id: 'z', name: 'Z', type: 'card', balance: 0, apr: 30, min: 10000, due: 5, ins: 0 }); const A3 = simulate(zs, b, m); inv('I4 una deuda en ₡0 no cambia el plan', A3.ok && A3.months === A.months && Math.abs(A3.interest - A.interest) < .01, { a: A.months, a3: A3.months }); }
        // I5: en el modelo propio, que coincide con la app: intereses totales = pagado total − capital (− pólizas)
        if (B.ok) { const cap = c(ds.reduce((t, d) => t + d.balance, 0)); inv('I5 intereses = pagado − capital − pólizas', Math.abs(c(B.paid - cap - B.fees) - B.interest) < .05, { paid: B.paid, cap, fees: B.fees, int: B.interest }); }
        // I6: el saldo de una deuda no sube en un mes en que su pago cubre su interés y su póliza
        let sube = null; B.porMes.forEach((x, k) => x.antes.forEach((v, i) => { if (v > .005 && x.pago[i] >= x.it[i] + (ds[i].ins || 0) - .005 && x.despues[i] > v + .005) sube = sube || { mes: k + 1, i, antes: v, despues: x.despues[i] }; }));
        inv('I6 el saldo no sube si el pago cubre el interés', !sube, sube);
        // I7: el mes en que queda en cero cada deuda (payoff) ≤ meses del plan
        if (A.ok) inv('I7 cada deuda queda en cero dentro del plan', Object.values(A.payoff).every(v => v <= A.months) && Object.keys(A.payoff).length === ds.filter(d => d.balance > .005).length, { months: A.months, payoff: A.payoff });
        // I8: intereses ≥ 0 y finitos
        inv('I8 intereses finitos y ≥ 0', isFinite(A.interest) && A.interest >= 0, { i: A.interest });
      }
    }
    return out;
  }, N);
  r.errores = errs; fs.writeFileSync(path.join(__dirname, 'inv.json'), JSON.stringify(r, null, 1));
  console.log('casos', r.casos, 'igual al modelo propio', r.igual, 'distintos', r.casos - r.igual);
  for (const k in r.inv) console.log(k, ':', r.inv[k] - (r.fail[k] || 0), 'de', r.inv[k], 'pasan');
  await br.close();
})();
