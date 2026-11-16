// D · bienvenida: en cada paso, tema, recarga, atrás del navegador, idioma (donde hay) y doble toque. Mide paso, lo escrito, idioma y errores.
const { abrir, ESTADO, TEXTO } = require('./lib.cjs');
const VAL = { 1: 'Ana', 2: '600000', 3: '45000', 4: '850000' };
async function hasta(pg, s, lang) {
  await pg.evaluate(() => { localStorage.clear(); }); await pg.reload(); await pg.waitForFunction(() => typeof render === 'function' && document.querySelector('#view'));
  await pg.waitForTimeout(400);
  if (lang === 'en') { await pg.click('[data-action=onb-lang][data-l=en]'); await pg.waitForTimeout(300); }
  for (let i = 0; i < s; i++) {
    const st = await pg.evaluate(() => onbStep);
    if (st === 1) await pg.fill('#onbName', VAL[1]);
    if (st >= 2 && st <= 4) await pg.fill('#onbIn', VAL[st]);
    if (st === 4) await pg.fill('#onbDay', '24');
    if (st === 5) { await pg.click('#view [data-action=onb-hw] >> nth=1'); await pg.waitForTimeout(200); }
    if (st === 6) { await pg.click('#view [data-action=th-sig]'); await pg.waitForTimeout(150); await pg.click('#view [data-action=th-sig]'); await pg.waitForTimeout(1300); continue; }
    await pg.click('#view [data-action=onb-next]'); await pg.waitForTimeout(700);
  }
}
const ACTUAL = () => { const f = document.querySelector('#view #onbIn,#view #onbName'); let th = null; try { th = window.__v8Th ? __v8Th() : null; } catch (e) {}
  return { step: (() => { try { return onb() ? onbStep : 'fuera:' + window.tab; } catch (e) { return 'err'; } })(), val: f ? f.value : null, day: (document.querySelector('#view #onbDay') || {}).value || null,
    th: th && th.pag, lang: S.lang, theme: document.documentElement.classList.contains('light') ? 'light' : 'dark', vacia: !(document.querySelector('#view') || {}).innerText };
};
// palabras que delatan el otro idioma
const ESW = /\b(Siguiente|Atrás|Empezar|deuda|deudas|querés|ganás|pagás|Saltar|horas de tu vida|Entrar|mes|semana)\b|[¿¡ñáéíóú]/;
const ENW = /\b(Next|Back|Start|debt|debts|Skip|hours of your life|Enter|month|week|your)\b/;
(async () => { const { br, pg, errores, ir } = await abrir({ time: '2026-11-14T10:00:00-06:00' }); await ir();
  const R = []; let fallas = 0;
  for (const lang of (process.env.LANGS || 'es,en').split(',')) for (let s = 0; s <= 7; s++) for (const p of (process.env.PERT || 'tema,tema2,recarga,atras,dobleSig,idioma').split(',')) {
    if (s === 7 && !['tema','recarga','idioma'].includes(p)) continue;
    await hasta(pg, s, lang);
    let r0lang = null; const typed = s >= 1 && s <= 4 ? (s === 1 ? 'Beto' : '777') : null;
    if (typed) await pg.fill(s === 1 ? '#onbName' : '#onbIn', typed);
    await pg.waitForTimeout(100); const a = await pg.evaluate(ACTUAL); const e0 = errores.length;
    if (p === 'tema') { await pg.click('[data-action=theme]', { timeout: 3000 }).catch(e => R.push({ s, p, lang, nota: 'sin botón de tema: ' + e.message.slice(0, 60) })); }
    if (p === 'tema2') { await pg.evaluate(() => { const b = document.querySelector('[data-action=theme]'); b.click(); b.click(); b.click(); }); }
    if (p === 'idioma') { const ok = await pg.evaluate(() => { const b = [...document.querySelectorAll('[data-action=onb-lang],[data-action=lang]')].find(e => e.checkVisibility()); if (!b) return null; b.click(); return b.dataset.l; }); r0lang = ok; }
    if (p === 'recarga') { await pg.reload(); await pg.waitForFunction(() => typeof render === 'function' && document.querySelector('#view')); }
    if (p === 'atras') { await pg.evaluate(() => { window.__hl = history.length; history.back(); }).catch(()=>{}); await pg.waitForTimeout(600); }
    if (p === 'dobleSig') { await pg.evaluate(() => { const b = document.querySelector('#view [data-action=onb-next],#view [data-action=th-sig]'); if (b) { b.click(); b.click(); } }); }
    await pg.waitForTimeout(s === 7 ? 200 : 900);
    if (!pg.url().startsWith('file://')) { R.push({ lang, s, p, salio: pg.url() }); console.log(lang, s, p, 'salió de la app a', pg.url()); await pg.goBack().catch(()=>{}); await pg.goto(require('./lib.cjs').URL0); await pg.waitForFunction(() => typeof render === 'function' && document.querySelector('#view')); continue; }
    const b = await pg.evaluate(ACTUAL); const tx = await pg.evaluate(TEXTO);
    const L2 = p === 'idioma' ? b.lang : lang; const otro = L2 === 'en' ? (tx.view.match(ESW) || [])[0] : (tx.view.match(ENW) || [])[0];
    const r = { lang, s, p, antes: a, despues: b, otroIdioma: otro || '', err: errores.slice(e0) };
    let mal = [];
    if (p === 'idioma' && !r0lang) mal.push('sin botón de idioma'); if (p === 'idioma' && b.lang === lang) mal.push('idioma no cambió'); if (p === 'tema' || p === 'tema2' || p === 'recarga' || p === 'idioma') { if (b.step !== a.step && s < 7) mal.push('cambió de paso ' + a.step + '→' + b.step); if (typed && b.val !== a.val) mal.push('lo escrito: «' + a.val + '» → «' + b.val + '»'); if (a.th != null && b.th !== a.th) mal.push('página de Tus horas ' + a.th + '→' + b.th); }
    if (b.vacia) mal.push('pantalla vacía');
    if (r.err.length) mal.push('errores');
    if (otro) mal.push('otro idioma: ' + otro);
    r.mal = mal; if (mal.length) fallas++; R.push(r);
    console.log(lang, s, p, JSON.stringify(a), '→', JSON.stringify(b), mal.join('; '));
  }
  require('fs').writeFileSync(__dirname + '/onb' + (process.env.PERT ? '-' + process.env.PERT.replace(/,/g, '_') : '') + '.json', JSON.stringify(R, null, 1));
  console.log('casos', R.length, 'con algo', fallas, 'errores', errores.length); await br.close(); })();
