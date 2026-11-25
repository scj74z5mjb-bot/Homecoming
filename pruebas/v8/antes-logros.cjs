// K123 al unir las tandas 6 a 9 de Kimi (voto de Wil «El Constructor, al unir», 25 nov 04:44:50Z, por la directora).
// spec 6v8.54 punto 5 y P12: un pago de antes (antes: 1, de la hoja «¿Ya pagaste alguna de estas este mes?») no da logros
// ni sale como «Logro nuevo»; tampoco en el álbum, ni en los de horas. 6v8.19: un doble clic en «Guardar» no guarda dos veces.
// Toques en «Guardar»: un clic, el doble clic de Playwright, y dos clics seguidos en el mismo botón (lo que vio la sonda de Revisión).
// Camino: Armá tu plan en el paso 5 con deudas nuevas, toque en «Listo», toque en la casilla y toque en «Guardar».
// Los casos son los de la sonda de Revisión (revision/2026-11-24-kimi-t6a9/sondas/logros-antes.cjs): con la app sin el
// arreglo dan pay1, ontime1, s_early, s_dec, h8 y s_double.
// Controles: con «Ya pagué» de verdad después, pay1 sí se gana; sin marcar ninguna, nada cambia.
// MUTANTE=1 (los logros ven los pagos de antes) y MUTANTE=2 (sin la guarda del doble clic) tienen que fallar.
const { chromium } = require('playwright');
const fs = require('fs'), os = require('os'), path = require('path');
let APP = process.env.APP || path.join(__dirname, '../../app/index.html');
const MUT = {
  1: ['if (typeof ACH !== \'undefined\' && Array.isArray(ACH)) ACH.forEach(a => {', 'if (false) ACH.forEach(a => {'],
  2: ['if (guardado) return; guardado = true;', ''],
};
if (process.env.MUTANTE) {
  const [a, b] = MUT[process.env.MUTANTE]; const src = fs.readFileSync(APP, 'utf8');
  if (src.split(a).length !== 2) { console.error('el texto del mutante no aparece una sola vez'); process.exit(2); }
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'antes-')), orig = path.dirname(APP);
  for (const f of fs.readdirSync(orig)) if (f !== 'index.html') fs.symlinkSync(path.join(orig, f), path.join(dir, f));
  fs.writeFileSync(path.join(dir, 'index.html'), src.replace(a, b)); APP = path.join(dir, 'index.html');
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
