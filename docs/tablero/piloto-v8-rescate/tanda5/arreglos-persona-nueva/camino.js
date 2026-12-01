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
