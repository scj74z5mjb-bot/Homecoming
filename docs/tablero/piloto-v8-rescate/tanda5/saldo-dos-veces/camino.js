// El camino real de una persona nueva: bienvenida desde cero, con toques y teclado de verdad.
// d = {lang:'es'|'en', name, debt, pay, sal, day, hw}
async function bienvenida(pg, d, hasta) {
  if (d.lang === 'en') { await pg.click('[data-action="onb-lang"]'); await pg.waitForTimeout(700); }
  await pg.click('[data-action="onb-next"]'); await pg.waitForTimeout(900);
  await pg.fill('#onbName', d.name); await pg.click('[data-action="onb-next"]'); await pg.waitForTimeout(900);
  if (hasta === 'q1') return;
  await pg.click('#onbIn'); await pg.keyboard.type(String(d.debt)); if (hasta === 'q1-escrito') return;
  await pg.click('[data-action="onb-next"]'); await pg.waitForTimeout(900);
  await pg.click('#onbIn'); await pg.keyboard.type(String(d.pay)); if (hasta === 'q2-escrito') return;
  await pg.click('[data-action="onb-next"]'); await pg.waitForTimeout(900);
  await pg.click('#onbIn'); await pg.keyboard.type(String(d.sal)); await pg.click('#onbDay'); await pg.keyboard.type(String(d.day)); if (hasta === 'q3-escrito') return;
  await pg.click('[data-action="onb-next"]'); await pg.waitForTimeout(900);
  await pg.click(`[data-action="onb-hw"][data-h="${d.hw || 40}"]`); await pg.waitForTimeout(300);
  await pg.click('[data-action="onb-next"]'); await pg.waitForTimeout(1500);
  if (hasta === 'revela') return;
  // la revelación: su botón de terminar
  const fin = await pg.evaluate(() => [...document.querySelectorAll('#view [data-action]')].filter(b => b.offsetParent).map(b => b.dataset.action));
  await pg.click('#view [data-action="onb-finish"]'); await pg.waitForTimeout(2500);
  return fin;
}
// cierra el recorrido como lo haría la persona: «Saltar»
async function saltarRecorrido(pg) {
  for (let i = 0; i < 6; i++) {
    const b = await pg.evaluate(() => { const x = [...document.querySelectorAll('[data-action="tour-skip"],[data-action="tour-end"],[data-action="tour-next"]')].filter(b => b.offsetParent); return x.length ? x[0].dataset.action : null; });
    if (!b) break; await pg.click(`[data-action="${b}"]`); await pg.waitForTimeout(600); if (b !== 'tour-next') break;
  }
  await pg.waitForTimeout(800);
}
module.exports = { bienvenida, saltarRecorrido };
// ---- Armá tu plan por el camino real (toques y teclado). deudas: [{t:'loan'|'card'|'cuotas', n, bal, unk, apr, min, left, due}]
// antes(pg, i, d): se llama con el formulario de la deuda i ya lleno, antes de guardarla (para capturas o para tocar la capa)
async function llenarDeuda(pg, d) {
  await pg.click(`[data-action="wiz-type"][data-v="${d.t}"]`); await pg.waitForTimeout(250);
  await pg.click('#wName'); await pg.keyboard.type(d.n);
  if (d.t !== 'cuotas') { await pg.click('#wBal'); await pg.keyboard.type(String(d.bal)); if (d.unk) await pg.click('#wUnk'); else { await pg.click('#wApr'); await pg.keyboard.type(String(d.apr)); } }
  await pg.click('#wMin'); await pg.keyboard.type(String(d.min));
  if (d.t === 'cuotas') { await pg.click('#wLeft'); await pg.keyboard.type(String(d.left)); }
  await pg.click('#wDue'); await pg.keyboard.type(String(d.due)); await pg.waitForTimeout(250);
}
async function plan(pg, deudas, o = {}) {
  await pg.click('#stepsCard .step'); await pg.waitForTimeout(1400);
  await pg.click('[data-action="wiz-next"]'); await pg.waitForTimeout(1100);
  for (let i = 0; i < deudas.length; i++) {
    await llenarDeuda(pg, deudas[i]); if (o.antes) await o.antes(pg, i, deudas[i]);
    if (i < deudas.length - 1) { await pg.click('[data-action="wiz-add"]'); await pg.waitForTimeout(1000); }
  }
  await pg.click('[data-action="wiz-next"]'); await pg.waitForTimeout(1100);       // «Ya anoté todas» → paso 2
  await pg.click('[data-action="wiz-more-zero"]').catch(() => {}); await pg.waitForTimeout(300);
  for (let i = 0; i < 5; i++) {
    const st = await pg.evaluate(() => wiz && wiz.step); if (st === 5) break;
    const A = await pg.evaluate(() => [...document.querySelectorAll('#view [data-action]')].filter(b => b.offsetParent).map(b => b.dataset.action + ':' + b.innerText.trim().replace(/\s+/g, ' ').slice(0, 30)));
    if (o.ver) console.log('paso', st, JSON.stringify(A));
    const nx = A.map(x => x.split(':')[0]).find(x => x === 'wiz-next') || A.map(x => x.split(':')[0]).filter(x => /^wiz-/.test(x) && !/back|exit|edit|type|pick|method|info/.test(x)).pop();
    await pg.click(`#view [data-action="${nx}"]`); await pg.waitForTimeout(1100);
  }
  if (o.paso5) await o.paso5(pg);
  if (o.hasta === 'paso5') return;
  await pg.click('#view [data-action="wiz-finish"]'); await pg.waitForTimeout(2200);
  await saltarRecorrido(pg);
}
async function irA(pg, t) { await pg.click(`[data-action="tab"][data-tab="${t}"]`); await pg.waitForTimeout(1200); await saltarRecorrido(pg); await pg.evaluate(() => scrollTo(0, 0)); await pg.waitForTimeout(300); }
module.exports = { bienvenida, saltarRecorrido, llenarDeuda, plan, irA };
