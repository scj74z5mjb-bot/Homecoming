# Sonda: en Deudas, un pago adelantado (la cuota de diciembre anotada el 28 nov, mes 2026-12) visto el 1 dic.
# Junta todo texto VISIBLE de la pestaña Deudas que diga «pagado el» / «paid on». Spec 6bt.1: «pagado el 28 nov.».
# Uso: python3 sonda_deudas.py app1.html [app2.html ...]
import sys, asyncio, json
from playwright.async_api import async_playwright
CH='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
JS = r"""(demo) => {
  if (demo) loadDemo(demo); else loadDemo(); S.toured = true; S.lang = 'es';
  const vivas = S.debts.filter(d => d.balance > .005 && d.type !== 'cuotas');
  const d = vivas[0]; const base = S.payments.find(p => p.debt === d.id) || {debt: d.id, amount: 30000, date: '2026-11-05'};
  S.payments = S.payments.filter(p => !(p.debt === d.id && (p.mes || p.date.slice(0,7)) === '2026-12'));
  S.payments.push(Object.assign({}, base, {id: 'adel1', date: '2026-11-28', mes: '2026-12', amount: base.amount || 30000}));
  save(true); tab = 'debts'; render();
  const vis = e => { for (let p = e; p && p !== document.body; p = p.parentElement) { const s = getComputedStyle(p); if (s.display === 'none' || s.visibility === 'hidden' || +s.opacity < .05) return false; } const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  const out = [];
  for (const e of document.querySelectorAll('#view *')) {
    if (![...e.childNodes].some(n => n.nodeType === 3 && /pagado el|paid on/.test(n.textContent))) continue;
    out.push((vis(e) ? 'VISIBLE ' : 'oculto  ') + e.textContent.replace(/\s+/g, ' ').trim().slice(0, 90));
  }
  return {deuda: d.name, filas: out};
}"""
async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CH)
        for app in sys.argv[1:]:
            for demo in [None]:
                ctx = await br.new_context(viewport={'width':390,'height':900}, service_workers='block', reduced_motion='reduce')
                pg = await ctx.new_page(); err = []; pg.on('pageerror', lambda e: err.append(str(e)[:120]))
                await pg.clock.set_fixed_time('2026-12-01T10:00:00-06:00')
                await pg.goto('file://' + app); await pg.wait_for_function("typeof loadDemo==='function'")
                r = await pg.evaluate(JS, demo); r['errores'] = err; print(app, json.dumps(r, ensure_ascii=False))
                await ctx.close()
        await br.close()
asyncio.run(main())
