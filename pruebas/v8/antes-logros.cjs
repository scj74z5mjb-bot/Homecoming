// K123 al unir las tandas 6 a 9 de Kimi (voto de Wil «El Constructor, al unir», 25 nov 04:44:50Z, por la directora).
// spec 6v8.54 punto 5 y P12: un pago de antes (antes: 1, de la hoja «¿Ya pagaste alguna de estas este mes?») no da logros
// ni sale como «Logro nuevo»; tampoco en el álbum, ni en los de horas. 6v8.19: un doble clic en «Guardar» no guarda dos veces.
// Toques en «Guardar»: un clic, el doble clic de Playwright, y dos clics seguidos en el mismo botón (lo que vio la sonda de Revisión).
// Camino: Armá tu plan en el paso 5 con deudas nuevas, toque en «Listo», toque en la casilla y toque en «Guardar».
// Los casos son los de la sonda de Revisión (revision/2026-11-24-kimi-t6a9/sondas/logros-antes.cjs): con la app sin el
// arreglo dan pay1, ontime1, s_early, s_dec, h8 y s_double.
// Al recargar con el pago de antes ya guardado, el primer render() del arranque tampoco gana logros (Revisión, 25 nov: salían pay1 y
// ontime1 con «Logro nuevo», porque la envoltura estaba en la capa 84, que corre después del arranque; ahora va en la base).
// Controles: con «Ya pagué» de verdad después, pay1 sí se gana; sin marcar ninguna, nada cambia.
// MUTANTE=1 (los logros ven los pagos de antes), MUTANTE=2 (sin la guarda del doble clic) y MUTANTE=3 (la envoltura después del arranque,
// como estaba en c9033198) y MUTANTE=4 (la casilla sin su estilo, de 28 × 56) tienen que fallar.
const { chromium } = require('playwright');
const fs = require('fs'), os = require('os'), path = require('path');
let APP = process.env.APP || path.join(__dirname, '../../app/index.html');
const ENV = "ACH.forEach(a=>{const f=a.done;if(typeof f!=='function'||f.__sinAntes)return;", FIN = 'a.done.__sinAntes=true;});';
const MUT = {
  1: [[ENV, 'if(false)' + ENV]],
  2: [['if (guardado) return; guardado = true;', '']],
  3: [[ENV, "addEventListener('load',()=>" + ENV], [FIN, 'a.done.__sinAntes=true;}));']],
  4: [['#sheet .q54-fila input{flex:0 0 24px;width:24px!important;height:24px;min-height:0;margin:0;padding:0;accent-color:var(--cr-indigo)}', '#sheet .q54-fila input{flex:0 0 24px;width:24px;height:24px;margin:0}']],
};
if (process.env.MUTANTE) {
  let src = fs.readFileSync(APP, 'utf8');
  for (const [a, b] of MUT[process.env.MUTANTE]) {
    if (src.split(a).length !== 2) { console.error('el texto del mutante no aparece una sola vez'); process.exit(2); }
    src = src.replace(a, b);
  }
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'antes-')), orig = path.dirname(APP);
  for (const f of fs.readdirSync(orig)) if (f !== 'index.html') fs.symlinkSync(path.join(orig, f), path.join(dir, f));
  fs.writeFileSync(path.join(dir, 'index.html'), src); APP = path.join(dir, 'index.html');
  console.log('MUTANTE ' + process.env.MUTANTE);
}
const CASOS = [
  { n: 'primer-plan-20nov', hoy: '2026-11-20T10:00:00-06:00', dias: [5] },
  { n: 'dic-dia3', hoy: '2026-12-10T10:00:00-06:00', dias: [3] },
  { n: 'dos-mismo-dia', hoy: '2026-11-20T10:00:00-06:00', dias: [7, 7] },
];
const estado = (lang, cur) => ({ lang, theme: 'light', cur, onboarded: true, name: '', nameAsked: true, salary: 900000, hours: 173, essentials: 300000,
  payday: 30, budget: 0, method: 'snowball', planDone: false, debts: [], fund: { balance: 0, monthly: 0, log: [] }, yearly: [], aguinaldo: 0,
  payments: [], toured: true, tips: { today: true, debts: true, money: true, progress: true } });
const deudas = dias => dias.map((due, i) => ({ id: 'd' + i, name: 'Tarjeta ' + (i + 1), type: 'card', balance: 440000, apr: 36, min: 46000, due, ins: 0, onb: false, b0: 440000 }));
(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME });
  let bien = 0, total = 0; const malos = [];
  const ok = (c, n, d) => { total++; if (c) bien++; else malos.push({ n, d }); };
  for (const c of CASOS) for (const lang of ['es', 'en']) for (const como of ['clic', 'doble', 'seguidos', 'ninguna']) {
    const nm = `${c.n}/${lang}/${como}`;
    const ctx = await br.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block', reducedMotion: 'reduce' });
    const pg = await ctx.newPage(); const errores = [];
    pg.on('pageerror', e => errores.push(String(e)));
    try {
      await pg.clock.setFixedTime(new Date(c.hoy));
      await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof render === 'function');
      await pg.evaluate(([st, ds]) => {
        S = st; save(true); tab = 'today'; render();
        wiz = { step: 5, edit: null, debts: ds, budget: 200000, fund: 0, method: 'snowball', more: 200000 - 46000 * ds.length, base: { debts: [], budget: 0, fund: 0, method: 'snowball' } };
        render();
      }, [estado(lang, '₡'), deudas(c.dias)]);
      await pg.waitForTimeout(400);
      await pg.locator('#view [data-action=wiz-finish]:visible').first().click(); await pg.waitForTimeout(700);
      const antes = await pg.evaluate(() => ({ earned: [...(S.earned || [])], wait: [...(S.achWait || [])], filas: document.querySelectorAll('#sheet.open .q54-fila').length }));
      ok(antes.filas === c.dias.length, nm + ': la hoja sale con una fila por deuda', antes);
      // la casilla es un solo cuadro de 24 px, como la maqueta aprobada (Revisión, galería del 25 nov, V1: salía de 28 × 56 con dos bordes)
      const cas = await pg.evaluate(() => [...document.querySelectorAll('#sheet.open [data-q54]')].map(e => { const r = e.getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height)]; }));
      ok(cas.length > 0 && cas.every(([w, h]) => Math.abs(w - 24) <= 1 && Math.abs(h - 24) <= 1), nm + ': cada casilla mide 24 × 24', cas);
      if (como !== 'ninguna') for (let i = 0; i < c.dias.length; i++) await pg.locator(`#sheet.open [data-q54="d${i}"]`).check();
      const btn = pg.locator('#sheet.open #q54Save');
      if (como === 'doble') await btn.dblclick();
      // dos clics que llegan al mismo botón antes de que la hoja se mueva (la sonda de Revisión con la hoja que no se mueve a tiempo)
      else if (como === 'seguidos') await pg.evaluate(() => { const b = document.querySelector('#sheet.open #q54Save'); b.click(); b.click(); });
      else await btn.click();
      await pg.waitForTimeout(900);
      const x = await pg.evaluate(() => ({ pagos: S.payments.length, antes: S.payments.filter(p => p.antes === 1).length, earned: [...(S.earned || [])], wait: [...(S.achWait || [])],
        toast: (document.getElementById('toast') || {}).textContent || '', album: (achievements().filter(a => a.ok).map(a => a.id)) }));
      const nuevos = x.earned.filter(id => !antes.earned.includes(id)), espera = x.wait.filter(id => !antes.wait.includes(id));
      const npagos = como === 'ninguna' ? 0 : c.dias.length;
      ok(x.pagos === npagos && x.antes === npagos, nm + `: ${npagos} pagos de antes guardados`, x);
      ok(nuevos.length === 0, nm + ': ningún logro nuevo en S.earned', nuevos);
      ok(espera.length === 0, nm + ': nada nuevo en la cola de «Logro nuevo»', espera);
      ok(!x.album.some(id => !antes.earned.includes(id)), nm + ': el álbum no muestra logros del pago de antes', x.album);
      ok(!/horas a casa|hours home/i.test(x.toast), nm + ': sin aviso de horas', x.toast);
      // el álbum, por la pantalla: Progreso › «Tus logros» sin «Primer pago anotado» hecho
      const pay1 = await pg.evaluate(() => { const a = achievements().find(z => z.id === 'pay1'); return !!(a && a.ok); });
      ok(!pay1, nm + ': «Primer pago» sin ganar en achievements()', pay1);
      // recargar con el pago de antes ya guardado: el arranque no gana logros ni los pone en la fila de «Logro nuevo»
      await pg.reload(); await pg.waitForFunction(() => typeof render === 'function'); await pg.waitForTimeout(1200);
      const r0 = await pg.evaluate(() => ({ pagos: S.payments.filter(p => p.antes === 1).length, earned: [...(S.earned || [])], wait: [...(S.achWait || [])],
        toast: (document.getElementById('toast') || {}).textContent || '', pay1: !!(achievements().find(z => z.id === 'pay1') || {}).ok }));
      const nuevosR = r0.earned.filter(id => !antes.earned.includes(id)), esperaR = r0.wait.filter(id => !antes.wait.includes(id));
      ok(r0.pagos === npagos, nm + ': al recargar siguen los pagos de antes', r0);
      ok(nuevosR.length === 0 && esperaR.length === 0 && !r0.pay1, nm + ': al recargar, ningún logro nuevo ni en la fila', { nuevosR, esperaR, r0 });
      if (como === 'clic') {
        // control: un pago de verdad con «Ya pagué» sí da el primer pago
        await pg.evaluate(() => { closeSheet(true); tab = 'today'; render(true); });
        await pg.waitForTimeout(300);
        const r = await pg.evaluate(() => { const d = S.debts[0]; const n0 = S.payments.length;
          S.payments.push({ id: 'real', debt: d.id, date: localISO(), total: 50000, interest: 0, ins: 0 }); d.balance -= 50000; render(true);
          return { n: S.payments.length - n0, earned: [...(S.earned || [])] }; });
        ok(r.earned.includes('pay1'), nm + ': control, con un pago de verdad sí sale «Primer pago»', r);
      }
      ok(errores.length === 0, nm + ': sin errores de consola', errores);
    } catch (e) { ok(false, nm + ': el caso se cayó a medio camino', String(e).slice(0, 200)); }
    await ctx.close();
  }
  await br.close();
  malos.forEach(m => console.log('FALLA', m.n, JSON.stringify(m.d).slice(0, 300)));
  console.log(`${bien} de ${total}${malos.length ? ' · ' + malos.length + ' fallas' : ''}`);
  process.exitCode = bien === total ? 0 : 1;
})().catch(e => { console.error(e); process.exit(1); });
