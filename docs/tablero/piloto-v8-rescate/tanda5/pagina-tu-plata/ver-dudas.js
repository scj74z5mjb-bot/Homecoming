// Capturas (BOCETO) para tres dudas de «Barritas con porcentaje» que salieron de la segunda revisión (14 nov). Uso: node ver-dudas.js
// La capa reac.js ya tiene los votos de Wil. Las variantes «después» se pintan aquí retocando la pantalla; NO están en la capa.
//  de-que: el «%» no dice de qué es. Variantes: voto (como está) y rotulo («% de lo que te llega», texto nuevo, a la derecha de «Tu mes»).
//  sin-monto: una fila sin monto («Por apartar, lo que puedas») dice «0 %». Variantes: cero (como está) y nada (sin barrita ni porcentaje).
//  ingles (caso base con ₡5,000 de ahorro al mes, para que salga un «<1 %» con montos creíbles): en inglés, «<1 %» y «36 %» (con) o «<1%» y «36%» (sin espacio, lo usual en inglés).
//  negativo: cuando no alcanza, arriba dice «Lo que te queda este mes.», el número y debajo «No alcanza por». Variante arriba: «No alcanza por» va en el lugar y con la letra de «Lo que te queda este mes.», encima del número; el rótulo chico de abajo no sale.
//  partida: «Tus deudas» partida en «Pagado ✓» y «Por pagar». Variantes: solo (cada mitad redondea sola) y suma (las dos suman el porcentaje de la fila entera).
// Puerto propio (8143) para no depender del servidor de la prueba.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const R = path.join(__dirname, '..', 'reacomodo-tu-plata'); const h = require(R + '/h');
const S0 = process.env.HC_SCRATCH || '/tmp/claude-0/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/scratchpad';
const JS = fs.readFileSync(R + '/reac.js', 'utf8'), CSS = fs.readFileSync(R + '/reac.css', 'utf8');
const SALIDA = path.join(__dirname, '..', 'pagina-dudas');
const POST = {
  rotulo: () => { const po = document.getElementById('payOrder'); let c = po; while (c && !c.querySelector(':scope > .eyebrow')) c = c.parentElement; const eb = c && c.querySelector(':scope > .eyebrow'); if (!eb) return 'sin eyebrow';
    eb.style.display = 'flex'; eb.style.justifyContent = 'space-between'; eb.style.gap = '12px'; const s = document.createElement('span'); s.textContent = '% de lo que te llega'; s.style.whiteSpace = 'nowrap'; eb.appendChild(s); return 'ok'; },
  nada: () => { let n = 0; document.querySelectorAll('#payOrder > button.row-btn').forEach(b => { const a = b.querySelector('.amt'); if (a && /\d/.test(a.textContent)) return; b.querySelectorAll('.reac-q,.reac-pct').forEach(x => x.remove()); n++; }); return n; },
  sin: () => { let n = 0; document.querySelectorAll('#payOrder .reac-pct').forEach(x => { x.textContent = x.textContent.replace(' %', '%'); n++; }); return n; },
  arriba: () => { const f = document.querySelector('.cr-franja'), l = f.querySelector(':scope > p.lead'), eb = f.querySelector('#moneyCard .eyebrow'), big = f.querySelector('#moneyCard .big'); const antes = [getComputedStyle(eb).order, getComputedStyle(big).order, getComputedStyle(eb.parentElement).display, getComputedStyle(eb.parentElement).flexDirection];
    l.textContent = eb.textContent.trim(); eb.style.display = 'none'; return antes.concat([l.textContent]); },
  suma: () => { const po = document.getElementById('payOrder'), rows = [...po.querySelectorAll(':scope > button.row-btn')].filter(b => b.checkVisibility()); const dig = b => +(((b.querySelector('.amt') || {}).textContent || '').replace(/[^\d]/g, '') || 0);
    const inc = dig(rows[0]), g = {}; rows.slice(1).forEach(b => { const k = (b.querySelector('.name') || b).firstChild.textContent.trim(); (g[k] = g[k] || []).push(b); }); const out = [];
    Object.keys(g).forEach(k => { const bs = g[k]; if (bs.length < 2) return; const ms = bs.map(dig), tot = ms.reduce((a, x) => a + x, 0), T = Math.floor((200 * tot + inc) / (2 * inc));
      const fl = ms.map(m => Math.floor(m * 100 / inc)), re = ms.map((m, i) => m * 100 / inc - fl[i]); let falta = T - fl.reduce((a, x) => a + x, 0);
      const ord = re.map((r, i) => [r, i]).sort((a, b) => b[0] - a[0]); for (let j = 0; falta > 0 && j < ord.length; j++, falta--) fl[ord[j][1]]++;
      bs.forEach((b, i) => { const pc = b.querySelector('.reac-pct'); if (pc) pc.textContent = (ms[i] > 0 && fl[i] === 0 ? '<1' : fl[i]) + ' %'; }); out.push([k, ms, T, fl]); }); return out; } };
const PREP = { ingles: async pg => { await pg.evaluate(() => { S.lang = 'en'; S.fund.monthly = 5000; save(true); if (typeof applyLang === 'function') applyLang(); render(); }); await pg.waitForTimeout(600); }, partida: async pg => { await pg.evaluate(() => { const mp = monthPayments().filter(x => !x.paid); payCommit(mp[0].d.id, Math.round(mp[0].amount), 0, 0, localISO(), false); }); await pg.waitForTimeout(900);
    await pg.evaluate(() => { if (typeof sheetOpen === 'function' && sheetOpen()) closeSheet(true); const mp = monthPayments().filter(x => !x.paid); payCommit(mp[0].d.id, 70000, 0, 0, localISO(), false); }); await pg.waitForTimeout(900);
    await pg.evaluate(() => { if (typeof sheetOpen === 'function' && sheetOpen()) closeSheet(true); }); } };
const CASOS0 = [['de-que', 'base', null, ['voto', 'rotulo']], ['sin-monto', 'sin-ahorro', null, ['cero', 'nada']], ['partida', 'base', 'partida', ['solo', 'suma']], ['entera', 'base', null, ['voto']], ['ingles', 'base', 'ingles', ['con', 'sin']], ['negativo', 'negativo', null, ['voto', 'arriba']]];
const CASOS = process.env.CASOS ? CASOS0.filter(c => process.env.CASOS.split(',').includes(c[0])) : CASOS0;
(async () => { h.PUERTOS.v8 = 8143; const srv = spawn('/usr/local/bin/python3', ['-m', 'http.server', '8143', '--bind', '127.0.0.1'], { cwd: S0 + '/wv8/app', stdio: 'ignore' }); await new Promise(r => setTimeout(r, 1500));
  const br = await chromium.launch();
  // VARS=capa: la capa tal como está (sin retoque), para las capturas de «después» una vez que Wil votó (14 nov 09:05Z a 09:08Z)
  try { for (const [caso, st, prep, vars] of CASOS) for (const v of (process.env.VARS ? process.env.VARS.split(',') : vars)) {
    const [ctx, pg] = await h.nuevo(br, 440, 956, 'v8'); await h.estado(pg, st, 'light'); await h.capa(pg, null);
    await pg.evaluate(() => { S.debts.forEach(d => { if (/Popular/.test(d.name)) d.name = 'Préstamo personal'; }); save(true); });
    if (prep) await PREP[prep](pg);
    await pg.evaluate(() => { document.documentElement.setAttribute('data-reac', 'barritas'); document.documentElement.setAttribute('data-reac-pct', '1'); });
    await pg.addStyleTag({ content: CSS }); await pg.addScriptTag({ content: JS });
    await pg.evaluate(() => { tab = 'today'; render(); }); await pg.waitForTimeout(300);
    await pg.evaluate(() => { tab = 'savings'; render(); scrollTo(0, 0); }); await pg.waitForTimeout(1600);
    let post = null; if (POST[v]) post = await pg.evaluate('(' + POST[v].toString() + ')()');
    const d = await pg.evaluate(caso => { const po = document.getElementById('payOrder'); if (caso === 'negativo') scrollTo(0, 0); else po.scrollIntoView({ block: 'center' }); let c = po; while (c && !c.querySelector(':scope > .eyebrow')) c = c.parentElement; const r = (c || po).getBoundingClientRect();
      return { y: [Math.round(r.top), Math.round(r.bottom)], filas: [...po.querySelectorAll(':scope > button.row-btn')].filter(b => b.checkVisibility()).map(b => [(b.querySelector('.name') || b).innerText.replace(/\s+/g, ' ').slice(0, 34), (b.querySelector('.amt') || {}).textContent, (b.querySelector('.reac-pct') || {}).textContent || null, Math.round(b.getBoundingClientRect().top), Math.round(b.getBoundingClientRect().bottom)]) }; }, caso);
    await pg.waitForTimeout(400); console.log(caso, v, JSON.stringify(post), JSON.stringify(d), 'errores', pg._err.length, JSON.stringify(pg._err.slice(0, 2)));
    await pg.screenshot({ path: path.join(SALIDA, `d-${caso}-${v}.png`), animations: 'disabled' }); await ctx.close(); }
  } finally { await br.close(); srv.kill(); } process.exit(0); })();
