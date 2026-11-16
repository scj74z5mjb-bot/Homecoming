# Sonda: un adelanto (cuota de diciembre anotada el 28 nov, mes 2026-12) visto el 1 dic. Spec 6bt.1 (v7.115): «pagado el 28 nov.».
# Lee la fila de la compra en «Tus cuotas» (capa v8, fila 32) y en «Pagos de este mes» (lista de 6bt.2). Uso: python3 sonda_cuotas.py app1.html [app2.html ...]
import sys, asyncio, json
from playwright.async_api import async_playwright
CH='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
JS = r"""() => {
  loadDemo('cuotas'); S.toured = true; S.lang = 'es';
  const k = S.debts.find(d => d.id === 'k3'); const base = S.payments.find(p => p.debt === 'k3');
  S.payments = S.payments.filter(p => !(p.debt === 'k3' && (p.mes || p.date.slice(0,7)) === '2026-12'));
  const adel = Object.assign({}, base, {id: 'adel1', date: '2026-11-28', mes: '2026-12'}); S.payments.push(adel);
  save(true); tab = 'debts'; render();
  const mp = monthPayments().find(x => x.d && x.d.id === 'k3');
  let cuo = null; try { closeSheet && closeSheet(); shCuotas(); const b = document.querySelector('#sheet.open #cuoList [data-action=dhist][data-id=k3]');
    cuo = b ? b.querySelector('.name>small').textContent.replace(/\s+/g,' ').trim() : 'sin fila'; } catch (e) { cuo = 'error ' + e.message; }
  let mes = null; try { closeSheet && closeSheet(); shMonth(); const r = [...document.querySelectorAll('#sheet.open [data-id=k3]')].map(e => (e.closest('.mp-row')||e.parentElement).textContent.replace(/\s+/g,' ').trim());
    mes = r.find(x => /pagad|toca/.test(x)) || r[0] || 'sin fila'; } catch (e) { mes = 'error ' + e.message; }
  return {pagada_en_monthPayments: !!(mp && mp.paid), fecha_del_pago: mp && mp.paid && mp.paid.date, tus_cuotas: cuo, pagos_de_este_mes: mes,
          capa_v8_fila32: !!window.__v8CuoPagado, paidOn: typeof paidOn === 'function'};
}"""
async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CH)
        for app in sys.argv[1:]:
            ctx = await br.new_context(viewport={'width':390,'height':900}, service_workers='block', reduced_motion='reduce')
            pg = await ctx.new_page(); err = []; pg.on('pageerror', lambda e: err.append(str(e)[:120]))
            await pg.clock.set_fixed_time('2026-12-01T10:00:00-06:00')
            await pg.goto('file://' + app); await pg.wait_for_function("typeof loadDemo==='function' && typeof shCuotas==='function'")
            r = await pg.evaluate(JS); r['errores'] = err; print(app, json.dumps(r, ensure_ascii=False))
            await ctx.close()
        await br.close()
asyncio.run(main())
