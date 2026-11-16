// P: manifiesto e instalabilidad en Chromium (CDP Page.getAppManifest / getInstallabilityErrors)
const C = require('./comun.cjs');
(async () => {
  await C.publicar('A');
  const b = await C.lanzar(); const ctx = await C.contexto(b); const p = await ctx.newPage(); const err = []; C.vigilar(p, 't1', err);
  await p.goto(C.BASE, { waitUntil: 'load', timeout: 120000 });
  const sw = await C.esperarSW(p);
  const cdp = await ctx.newCDPSession(p);
  const man = await cdp.send('Page.getAppManifest');
  const inst = await cdp.send('Page.getInstallabilityErrors');
  let id = null; try { id = await cdp.send('Page.getAppId'); } catch (e) { id = String(e).slice(0, 120); }
  const head = await p.evaluate(() => [...document.head.querySelectorAll('meta,link')].map(e => e.outerHTML.slice(0, 160)));
  const dark = await (async () => { await p.emulateMedia({ colorScheme: 'dark' }); await p.reload({ waitUntil: 'load' }); await C.dormir(800); return p.evaluate(() => ({ meta: document.querySelector('meta[name=theme-color]').content, metas: document.querySelectorAll('meta[name=theme-color]').length, bg: getComputedStyle(document.body).backgroundColor })); })();
  const parsed = JSON.parse(man.data || '{}');
  console.log(JSON.stringify({ sw, url: man.url, errores_manifiesto: man.errors, parsed_keys: Object.keys(parsed), id_en_manifiesto: parsed.id ?? null, appId: id, installability: inst.installabilityErrors, head, oscuro: dark, consola: err }, null, 1));
  await b.close();
})();
