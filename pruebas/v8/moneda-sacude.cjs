// spec 6v8.38 (fila 47), hallazgos 2 y 7 de Revisión (17 nov). Parte de la sonda de Revisión (revision/2026-11-17-v8-filas-44-46-48b-guiones/fila47/sacude.cjs):
// la sacudida de error (input.shake, hcShake: translateX −6 px al 20 % y +6 px al 40 % de 0,32 s) con el símbolo de la capa 66. Se pone la clase como la
// pone la app (classList.add('shake')), se congela la animación en 64 ms y 128 ms y se mide el borde izquierdo del campo y el símbolo.
// Hallazgo 7: la versión anterior pasaba aunque nada se sacudiera (sin animación, sin símbolo o sin campo no contaba). Ahora cada caso tiene que:
//   A  encontrar el campo, con el símbolo «₡» dentro de la envoltura
//   B  tener la animación hcShake en el campo, y el campo moverse −6 y +6 px (±0,5)
//   C  llevar el símbolo con el campo: su distancia al borde del campo no cambia (±0,5)
//   D  con reducir movimiento: ni el campo ni el símbolo tienen animación (de ningún nombre), y ninguno de los dos se mueve (hallazgo 9: también el campo)
// 440 y 320. Falla con f73c5108 (el símbolo quieto) y con SABOTAJE=1 (sin sacudida), 2 (el símbolo sin animación), 3 (el símbolo se sacude con reducir movimiento)
// y 4 (el campo se sacude con reducir movimiento).
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/moneda-sacude.cjs · APP= otra app
const { chromium } = require('playwright');
const APP = process.env.APP || require('path').join(__dirname, '..', '..', 'app', 'index.html');
const SAB = { '1': 'input.shake{animation:none!important}', '2': '.mn-amt>.mn-sym{animation:none!important}',
  '3': '@media (prefers-reduced-motion:reduce){.mn-amt>input.shake~.mn-sym{animation:hcShake .32s ease!important}}',
  '4': '@media (prefers-reduced-motion:reduce){input.shake{animation:hcShake .32s ease!important}}' }[process.env.SABOTAJE || ''];
let casos = 0; const fallas = []; const ok = (c, m) => { casos++; if (!c) fallas.push(m); };
const cerca = (a, b) => a != null && b != null && Math.abs(a - b) <= .5;
(async () => {
  const br = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
  for (const W of [440, 320]) for (const quieto of [false, true]) {
    const et = `${W}${quieto ? ' reducir movimiento' : ''}`;
    const ctx = await br.newContext({ serviceWorkers: 'block', reducedMotion: quieto ? 'reduce' : 'no-preference', viewport: { width: W, height: W === 440 ? 956 : 568 } }); const pg = await ctx.newPage();
    await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00')); await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function');
    await pg.evaluate(() => { loadDemo('base'); S.demo = false; S.onboarded = true; S.toured = true; S.tourStep = null; S.lang = 'es'; S.cur = '₡'; S.tips = { today: 1, debts: 1, savings: 1, progress: 1 }; save(true); render(); wizOpen(); wiz.step = 2; renderWiz(); });
    if (SAB) await pg.addStyleTag({ content: SAB });
    await pg.waitForTimeout(900);
    const r = await pg.evaluate(() => { const i = [...document.querySelectorAll('input[data-amt]')].find(x => x.checkVisibility() && !x.closest('.yp-amt')); if (!i) return null;
      const s = i.parentElement.classList.contains('mn-amt') ? i.parentElement.querySelector(':scope>.mn-sym') : null;
      const m = () => { const a = i.getBoundingClientRect(), b = s ? s.getBoundingClientRect() : null; return { borde: +a.left.toFixed(1), simbolo: b ? +b.left.toFixed(1) : null, delBorde: b ? +(b.left - a.left).toFixed(1) : null }; };
      const reposo = m(); i.classList.remove('shake'); void i.offsetWidth; i.classList.add('shake');
      const an = i.getAnimations().find(a => a.animationName === 'hcShake'), otras = s ? s.getAnimations() : [];
      const todasCampo = i.getAnimations(), base = { id: i.id, sym: s ? s.textContent : null, reposo, animCampo: !!an, nAnimCampo: todasCampo.length, animSimbolo: otras.length };
      // sin hcShake: se congelan en 64 y 128 ms las animaciones que haya (de cualquier nombre) y se mide igual el campo y el símbolo
      if (!an) { const ts = todasCampo.concat(otras), en = ms => ts.forEach(a => { a.pause(); a.currentTime = ms; }); en(64); const izq = m(); en(128); const der = m(); ts.forEach(a => a.cancel()); i.classList.remove('shake'); return Object.assign(base, { izq, der }); }
      const pon = ms => { an.pause(); an.currentTime = ms; otras.forEach(a => { a.pause(); a.currentTime = ms; }); };
      pon(64); const izq = m(); pon(128); const der = m(); an.cancel(); otras.forEach(a => a.cancel()); i.classList.remove('shake');
      return Object.assign(base, { izq, der }); });
    console.log(et, JSON.stringify(r));
    ok(!!r && r.sym === '₡', `${et}: A sin campo o sin el símbolo ₡ (${r && JSON.stringify(r.sym)})`);
    if (r && r.sym === '₡') {
      if (!quieto) {
        ok(r.animCampo && cerca(r.izq.borde, r.reposo.borde - 6) && cerca(r.der.borde, r.reposo.borde + 6), `${et}: B el campo no se sacude (animación ${r.animCampo}; borde ${r.reposo.borde} → ${r.izq.borde} / ${r.der.borde})`);
        ok(cerca(r.izq.delBorde, r.reposo.delBorde) && cerca(r.der.delBorde, r.reposo.delBorde), `${et}: C el símbolo no se mueve con el campo (del borde ${r.reposo.delBorde} → ${r.izq.delBorde} / ${r.der.delBorde})`);
      } else {
        ok(!r.nAnimCampo && !r.animSimbolo && cerca(r.izq.borde, r.reposo.borde) && cerca(r.der.borde, r.reposo.borde) && cerca(r.izq.simbolo, r.reposo.simbolo) && cerca(r.der.simbolo, r.reposo.simbolo),
          `${et}: D con reducir movimiento algo se sacude (animaciones: campo ${r.nAnimCampo}, símbolo ${r.animSimbolo}; campo ${r.reposo.borde} → ${r.izq.borde} / ${r.der.borde}; símbolo ${r.reposo.simbolo} → ${r.izq.simbolo} / ${r.der.simbolo})`);
      }
    }
    await ctx.close();
  }
  await br.close();
  console.log(fallas.join('\n'));
  console.log(`\nmoneda-sacude: ${casos - fallas.length} de ${casos}` + (process.env.SABOTAJE ? ` (SABOTAJE=${process.env.SABOTAJE})` : '')); process.exit(fallas.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
