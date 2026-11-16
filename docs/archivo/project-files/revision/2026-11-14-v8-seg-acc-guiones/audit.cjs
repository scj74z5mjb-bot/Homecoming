// Solo lee. Revisión de seguridad (XSS con datos sembrados) y accesibilidad (axe WCAG 2.2 AA + tamaño de toque) de la v8.
const { chromium } = require('playwright'); const fs = require('fs');
const APP = process.env.APP || '/home/user/Homecoming/app/index.html';
const AXE = fs.readFileSync(__dirname + '/../ax/node_modules/axe-core/axe.min.js', 'utf8');
const TEMAS = (process.env.TEMAS || 'light,dark').split(','); const ESTADOS = (process.env.ESTADOS || 'base,cuotas').split(',');
const XSS = process.env.XSS !== '0', DOAXE = process.env.AXE !== '0';
const P1 = '<img src=x onerror=__x++>', P2 = '"><img src=x onerror=__x++>', P3 = "'><svg onload=__x++>";
const out = { xss: [], htmlInyectado: [], axe: {}, toque: {}, foco: [], errores: [], pantallas: [] };
const siembra = ([est, th, xss, P1, P2, P3]) => { loadDemo(est); S.toured = true; S.theme = th;
  if (xss) { S.name = P1; S.nameAsked = true; (S.debts || []).forEach((d, i) => d.name = [P1, P2, P3][i % 3] + i);
    (S.yearly || []).forEach((y, i) => y.name = [P2, P3, P1][i % 3] + i);
    const k = (typeof PRO_K !== 'undefined' && PRO_K[0]) || 'otros';
    S.pro = { on: true, q: { on: false, a: 0 }, g: [{ id: 'gx1', d: P2, a: 5000, k, m: (S.payments && S.payments[0] && S.payments[0].date || '2026-11-01').slice(0, 7) }],
      grp: [{ id: 'gr1', n: P1, a: 0, c: 0 }, { id: 'gr2', n: P3, a: 0, c: 1 }] }; }
  save(true); applyTheme(); tab = 'today'; render(); };
async function axe(pg, etq, th) { if (!DOAXE) return; const r = await pg.evaluate(async () => { const r = await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'] }, resultTypes: ['violations'] });
    return r.violations.map(v => ({ id: v.id, impact: v.impact, help: v.help, n: v.nodes.length, nodos: v.nodes.slice(0, 6).map(n => ({ t: n.target.join(' '), h: n.html.slice(0, 140), m: (n.any.concat(n.all)[0] || {}).message ? (n.any.concat(n.all)[0].message).slice(0, 160) : '' })) })); });
  for (const v of r) { const k = th + '|' + v.id; const o = out.axe[k] = out.axe[k] || { impact: v.impact, help: v.help, donde: [] }; o.donde.push({ etq, n: v.n, nodos: v.nodos }); } }
const TOQUE = () => { const sel = 'button,a[href],input:not([type=hidden]),select,textarea,summary,[role=button],[data-action],[tabindex]:not([tabindex="-1"])';
  const vis = e => { if (e.closest('[inert],[aria-hidden=true]')) return false; if (!e.checkVisibility || !e.checkVisibility({ opacityProperty: true, visibilityProperty: true })) return false; const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && r.bottom > 0 && r.top < innerHeight * 3; };
  const L = [...document.querySelectorAll(sel)].filter(vis).filter(e => !(e.matches('[data-action]') && e.parentElement && e.parentElement.closest('button,a[href]')));
  return L.map(e => { const r = e.getBoundingClientRect(); const txt = (e.getAttribute('aria-label') || e.textContent || e.value || e.placeholder || '').replace(/\s+/g, ' ').trim().slice(0, 40);
    return { k: (e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (e.dataset.action ? '[' + e.dataset.action + ']' : '') + (e.className && typeof e.className === 'string' ? '.' + e.className.split(' ')[0] : '')) + ' «' + txt + '»', w: Math.round(r.width), h: Math.round(r.height) }; }).filter(x => x.w < 44 || x.h < 44); };
const ESTADO = () => { const sh = document.querySelector('#sheet.open'); let scr = ''; try { scr = setScr ? 'ajustes' : ''; } catch (e) {}
  let wz = ''; try { wz = wiz ? 'arma' : ''; } catch (e) {} return { wz, tab: window.tab, hoja: sh ? ((sh.querySelector('#sheetT,#sheetBody h3,h3') || {}).textContent || '(hoja)').trim().slice(0, 50) : '', conf: !!document.querySelector('#confirm.open'), scr }; };
const ACCIONES = raiz => [...document.querySelectorAll(raiz + ' [data-action]')].filter(e => !e.closest('nav,.tabs,#toast') && e.checkVisibility && e.checkVisibility({ opacityProperty: true, visibilityProperty: true }) && e.getBoundingClientRect().width > 0).map((e, i) => i);
async function revisa(pg, etq, th) { await pg.waitForTimeout(500);
  const x = await pg.evaluate(() => ({ x: window.__x || 0, iny: document.querySelectorAll('img[src="x"],svg[onload],[onerror]').length }));
  if (x.x) out.xss.push(etq + ': se ejecutó ' + x.x); if (x.iny) out.htmlInyectado.push(etq + ': ' + x.iny + ' elementos inyectados');
  await pg.evaluate(() => { window.__x = 0; });
  const tq = await pg.evaluate(TOQUE); for (const z of tq) { const k = th + '|' + z.k; if (!out.toque[k]) out.toque[k] = { w: z.w, h: z.h, donde: etq }; }
  await axe(pg, etq, th); out.pantallas.push(th + ' ' + etq); }
(async () => { const br = await chromium.launch();
  for (const th of TEMAS) for (const est of ESTADOS) {
    const ctx = await br.newContext({ viewport: { width: 440, height: 956 }, deviceScaleFactor: 1, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica', hasTouch: true, colorScheme: th });
    const pg = await ctx.newPage(); pg.on('pageerror', e => out.errores.push(est + ' ' + th + ': ' + String(e.message).slice(0, 150)));
    pg.on('dialog', d => d.dismiss().catch(() => {})); ctx.on('page', p => p.close().catch(() => {}));
    await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
    await pg.addInitScript(AXE); await pg.addInitScript(() => { window.__x = 0; });
    const listo = () => pg.waitForFunction(() => typeof render === 'function' && typeof loadDemo === 'function', null, { timeout: 30000 });
    await pg.goto('file://' + APP); await listo(); await pg.waitForTimeout(600);
    await pg.evaluate(siembra, [est, th, XSS, P1, P2, P3]); await pg.goto('about:blank'); await pg.goto('file://' + APP); await listo(); await pg.waitForTimeout(900);
    const SNAP = await pg.evaluate(() => Object.fromEntries(Object.entries(localStorage)));
    for (const tb of (process.env.TABS || 'today,debts,savings,progress').split(',')) {
      const ir = async () => { await pg.goto('file://' + APP); await listo(); await pg.evaluate(sn => { localStorage.clear(); for (const [a, b] of Object.entries(sn)) localStorage.setItem(a, b); }, SNAP); await pg.goto('about:blank'); await pg.goto('file://' + APP); await listo(); await pg.waitForTimeout(700); await pg.evaluate(tb => { const n = document.querySelector('nav [data-action=tab][data-tab=' + tb + ']'); if (n) n.click(); else { tab = tb; render(); } scrollTo(0, 0); }, tb); await pg.waitForTimeout(500); };
      await ir(); await revisa(pg, est + '/' + tb, th);
      const n = (await pg.evaluate(ACCIONES, '#view')).length;
      for (let i = 0; i < Math.min(n, 30); i++) { await ir(); const antes = await pg.evaluate(ESTADO);
        const ok = await pg.evaluate(([i]) => { const L = [...document.querySelectorAll('#view [data-action]')].filter(e => !e.closest('nav,.tabs,#toast') && e.checkVisibility && e.checkVisibility({ opacityProperty: true, visibilityProperty: true }) && e.getBoundingClientRect().width > 0); const e = L[i]; if (!e) return null; const a = e.dataset.action; if (/^(theme|reset|wipe|del|rm|remove)/.test(a)) return null; e.click(); return a + ' «' + (e.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 30) + '»'; }, [i]);
        if (!ok) continue; await pg.waitForTimeout(700); const d = await pg.evaluate(ESTADO); if (process.env.DBG) console.log(tb, i, ok, JSON.stringify(antes), JSON.stringify(d));
        if (JSON.stringify(d) === JSON.stringify(antes)) continue;
        const etq = est + '/' + tb + ' → ' + (d.hoja ? 'hoja «' + d.hoja + '»' : d.wz ? 'Armá tu plan' : d.scr ? 'Ajustes' : d.conf ? 'confirmación' : 'pestaña ' + d.tab) + ' (' + ok + ')';
        if (d.hoja) { const f = await pg.evaluate(() => { const a = document.activeElement, sh = document.querySelector('#sheet.open'); return { dentro: !!(sh && a && sh.contains(a)), en: a ? a.tagName + (a.id ? '#' + a.id : '') : '' }; }); if (!f.dentro) out.foco.push(etq + ': el foco quedó en ' + f.en); }
        await revisa(pg, etq, th); if (d.conf) await pg.evaluate(() => { const b = document.querySelector('#confirm.open [data-action=no],#confirm.open .btn.ghost,#confirm.open button'); if (b) b.click(); }); } }
    // Anotar (barra) y Ajustes
    await pg.evaluate(() => { try { closeSheet(true); } catch (e) {} const b = document.querySelector('[data-lg-anotar]'); if (b) b.click(); }); await pg.waitForTimeout(700);
    if ((await pg.evaluate(ESTADO)).hoja) await revisa(pg, est + '/Anotar', th);
    await pg.evaluate(() => { try { closeSheet(true); } catch (e) {} const b = document.querySelector('[data-action=settings]'); if (b) b.click(); }); await pg.waitForTimeout(800);
    await revisa(pg, est + '/Ajustes', th);
    await ctx.close(); }
  fs.writeFileSync(process.env.SALIDA || __dirname + '/audit.json', JSON.stringify(out, null, 1));
  console.log('pantallas', out.pantallas.length, 'xss', out.xss.length, 'iny', out.htmlInyectado.length, 'axe', Object.keys(out.axe).length, 'toque<44', Object.keys(out.toque).length, 'foco', out.foco.length, 'err', out.errores.length);
  await br.close(); })();
