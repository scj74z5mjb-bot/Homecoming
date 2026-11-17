// spec 6v8.37 (PASE fila 48 b; Wil 17 nov, tarjeta de 13:46:45Z): en el paso 4 de Armá tu plan, «menos de una semana de tu trabajo» se compara
// con la semana de la persona (Math.min(40, hoursW())) y no con 40 h fijas.
// Casos:
//   A  en pantalla (copiado de la prueba de la maqueta de Diseño, semana-16nov/horas/maqueta/paso4.js): Tarjeta ₡2,000,000 al 36.48 %,
//      Préstamo personal ₡1,000,000 al 15 %, ₡150,000 al mes. 20 h por semana con ₡600,000 (el ahorro de la más cara es 30 h): no dice
//      «menos de una semana» y sí dice el monto; 40 h con ₡950,000 (37 h) sí lo dice; 48 h con ₡950,000 (45 h): no lo dice, como antes;
//      440 y 320, ES y EN; nada se sale de la pantalla; el título del paso no cambia
//   B  la capa es igual al cambio escrito en el spec: wizWhy de la app contra la función de antes con «H&&dh<40» cambiado por
//      «H&&dh<Math.min(40,hoursW()||40)» (las 3 veces), en todas las ramas (bola de nieve sola, then, gen, avalancha, misma, vago, big,
//      cuotas, bienvenida), con varias horas por semana (sin horas, 10, 20, 30, 40, 48) y varios ahorros en horas y en plata; ES y EN
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/semana-paso4.cjs · APP= otra index.html · MUTANTE=1 la capa apagada (tiene que fallar)
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const fallas = []; let casos = 0;
const ok = (c, m) => { casos++; if (!c) fallas.push(m); };
const CASOS = [{ k: '20h', hw: 20, sal: 600000, dice: false }, { k: '40h', hw: 40, sal: 950000, dice: true }, { k: '48h', hw: 48, sal: 950000, dice: false }];

async function pagina(br, W, H, lang) {
  const ctx = await br.newContext({ serviceWorkers: 'block', timezoneId: 'America/Costa_Rica', viewport: { width: W, height: H }, colorScheme: 'dark' });
  const pg = await ctx.newPage(); const err = [];
  pg.on('pageerror', e => err.push(String(e.message).slice(0, 160)));
  if (process.env.MUTANTE === '1') await pg.addInitScript(() => { window.__v8SemanaPaso4 = false; });
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function');
  await pg.evaluate(l => { loadDemo('base'); S.demo = false; S.onboarded = true; S.toured = true; S.tourStep = null; S.lang = l; S.theme = 'dark';
    S.tips = { today: 1, debts: 1, savings: 1, progress: 1 }; save(true); if (typeof applyTheme === 'function') applyTheme(); }, lang);
  return { ctx, pg, err };
}

(async () => {
  if (!fs.existsSync(APP)) { console.log('no está ' + APP); process.exit(1); }
  const br = await chromium.launch({ executablePath: CHROME });

  // ---- A: en pantalla
  for (const W of [440, 320]) for (const lang of ['es', 'en']) for (const c of CASOS) {
    const et = `${c.k}_${lang}_${W}`, { ctx, pg, err } = await pagina(br, W, W === 440 ? 956 : 568, lang);
    await pg.evaluate(c => { const a = S.debts[0], b = S.debts[1];
      Object.assign(a, { name: 'Tarjeta', balance: 2000000, apr: 36.48, min: 80000, aprUnknown: false, aprAssumed: false });
      Object.assign(b, { name: 'Préstamo personal', balance: 1000000, apr: 15, min: 40000, aprUnknown: false, aprAssumed: false });
      S.debts = [a, b]; S.budget = 150000; S.salary = c.sal; S.hours = Math.round(c.hw * 52 / 12); S.payments = []; save(true); render(); wizOpen(); wiz.step = 4; renderWiz(); }, c);
    await pg.waitForTimeout(2600);
    const m = await pg.evaluate(() => { const s = document.querySelector('section.onb.wiz'), h = s && s.querySelector('h1'), Wz = wizAll(),
      A = simulate(Wz, wiz.budget, 'avalanche'), Sn = simulate(Wz, wiz.budget, 'snowball'), diff = Sn.interest - A.interest;
      return { h1: h ? h.textContent.trim() : '', txt: s ? s.innerText : '', dh: diff / hourly(), hw: hoursW(), monto: money(diff),
        semana: S.lang === 'es' ? 'menos de una semana de tu trabajo' : 'less than a week of your work',
        sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth,
        fuera: s ? [...s.querySelectorAll('*')].filter(e => { const r = e.getBoundingClientRect(); return r.width > 0 && (r.right > innerWidth + .5 || r.left < -.5); }).length : -1 }; });
    ok(m.hw === c.hw, `${et}: la semana de la persona no es ${c.hw} (${m.hw})`);
    ok(m.h1.length > 5, `${et}: no se ve el paso 4 (${m.h1})`);
    if (c.k === '20h') ok(m.dh >= 20 && m.dh < 40, `${et}: el caso ya no es el del error: el ahorro son ${m.dh.toFixed(1)} h`);
    ok(m.txt.includes(m.semana) === c.dice, `${et}: ${c.dice ? 'no dice' : 'dice'} «${m.semana}» (ahorro ${m.dh.toFixed(1)} h, semana ${m.hw} h): ${m.txt.slice(0, 260)}`);
    ok(m.txt.includes(m.monto), `${et}: no dice el monto ${m.monto}`);
    ok(m.sw <= m.cw && m.fuera === 0, `${et}: algo se sale de la pantalla (${m.sw}/${m.cw}, ${m.fuera})`);
    ok(err.length === 0, `${et}: errores ${JSON.stringify(err)}`);
    await ctx.close();
  }

  // ---- B: igual al cambio escrito en el spec, en todas las ramas
  for (const lang of ['es', 'en']) {
    const { ctx, pg, err } = await pagina(br, 390, 844, lang);
    const r = await pg.evaluate(() => {
      const base = window.__v8WizWhyBase || wizWhy, src = base.toString(), n = src.split('H&&dh<40').length - 1;
      const ref = (0, eval)('(' + src.split('H&&dh<40').join('H&&dh<Math.min(40,hoursW()||40)') + ')');
      const me = S.debts[0], nx = S.debts[1], prev = S.debts[0], R = { payoff: { [me.id]: 14 } };
      let iguales = 0, total = 0, distintos = [], cambia = 0;
      for (const hw of [null, 10, 20, 30, 40, 48]) {
        S.hours = hw == null ? null : Math.round(hw * 52 / 12);
        for (const pick of ['snowball', 'avalanche']) for (const dh of [-3, 0, 0.5, 5, 9, 10, 19.9, 20, 25, 29.9, 30, 35, 39.9, 40, 60])
          for (const diff of [-5000, 0, 500, 203652]) for (const f of [0, 1, 2, 3, 4, 5, 6, 7]) {
            const same = f === 1, nxx = f === 2 ? nx : null, gen = f === 3, plain = f !== 4, vago = f === 5, big = f === 6, cuo = f === 7, onb = f === 0 && dh === 25;
            const args = [pick, me, R, diff, dh, same, nxx, nxx ? prev : null, plain, gen, cuo, vago, big, onb];
            let a, b; try { a = wizWhy.apply(null, args); } catch (e) { a = 'ERR ' + e.message; } try { b = ref.apply(null, args); } catch (e) { b = 'ERR ' + e.message; }
            let c0; try { c0 = base.apply(null, args); } catch (e) { c0 = 'ERR ' + e.message; }
            total++; if (a === b) iguales++; else if (distintos.length < 5) distintos.push({ hw, pick, dh, diff, f, app: a.slice(0, 120), ref: b.slice(0, 120) });
            if (b !== c0) cambia++;
          }
      }
      return { n, iguales, total, distintos, cambia };
    });
    ok(r.n === 3, `${lang}: la función de antes no tiene las 3 «H&&dh<40» (${r.n})`);
    ok(r.iguales === r.total, `${lang}: wizWhy distinto del cambio del spec en ${r.total - r.iguales} de ${r.total}: ${JSON.stringify(r.distintos)}`);
    ok(r.cambia > 0, `${lang}: control: el cambio del spec no cambia ninguna frase en la tabla (${r.cambia})`);
    console.log(lang, JSON.stringify({ iguales: r.iguales, total: r.total, frases_que_cambia_el_spec: r.cambia }));
    ok(err.length === 0, `${lang}: errores ${JSON.stringify(err)}`);
    await ctx.close();
  }

  await br.close();
  console.log(fallas.slice(0, 40).join('\n'));
  console.log(`\n${casos - fallas.length} de ${casos}` + (process.env.MUTANTE ? ` (MUTANTE=${process.env.MUTANTE})` : ''));
  process.exit(fallas.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
