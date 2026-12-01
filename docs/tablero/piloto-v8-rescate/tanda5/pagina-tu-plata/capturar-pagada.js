// Captura «El mes en escalones» con una deuda ya pagada este mes (la fila «Tus deudas» se parte en «Pagado ✓» y «Por pagar»), a 440, de día.
// Uso: node capturar-pagada.js   Salida: ../reacomodo-tu-plata/capturas/escalones-tuplata-una-pagada-440-dia.png
const { chromium } = require('playwright'); const path = require('path');
const R = path.join(__dirname, '..', 'reacomodo-tu-plata'); const h = require(R + '/h');
(async () => { await h.servir(); const br = await chromium.launch(); const [ctx, pg] = await h.nuevo(br, 440, 956, 'v8');
  await h.estado(pg, 'base', 'light');
  await pg.evaluate(() => { const r = monthPayments().find(x => !x.paid); payCommit(r.d.id, Math.round(r.amount), 0, 0, localISO(), false); }); await pg.waitForTimeout(900);
  await pg.evaluate(() => { if (typeof sheetOpen === 'function' && sheetOpen()) closeSheet(true); }); await pg.waitForTimeout(600);
  await h.capa(pg, 'escalones');
  await pg.evaluate(() => { tab = 'savings'; render(); scrollTo(0, 0); }); await pg.waitForTimeout(1500);
  const H = await pg.evaluate(() => document.documentElement.scrollHeight); await pg.setViewportSize({ width: 440, height: H }); await pg.waitForTimeout(300);
  const f = path.join(R, 'capturas', 'escalones-tuplata-una-pagada-440-dia.png'); await pg.screenshot({ path: f, animations: 'disabled' });
  console.log(f, 'errores', pg._err.length, JSON.stringify(pg._err.slice(0, 2))); await br.close(); h.cerrar && h.cerrar(); process.exit(pg._err.length ? 1 : 0); })();
