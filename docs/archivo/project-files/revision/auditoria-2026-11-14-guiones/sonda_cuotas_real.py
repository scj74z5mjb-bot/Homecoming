import sys, asyncio, json
from playwright.async_api import async_playwright
CH='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
PASO1 = r"""() => {
  loadDemo('cuotas'); S.toured = true; S.lang = 'es'; save(true); tab='debts'; render();
  const d = S.debts.find(d => d.id === 'k3');
  const nov = S.payments.filter(p => p.debt==='k3').map(p=>({date:p.date,mes:p.mes||null,total:p.total}));
  return {k3: d && {name:d.name, balance:d.balance, type: debtType(d)}, pagos_k3: nov.slice(-4), monthDone: monthDone(d), ypMes: ypMes(d,'2026-12')};
}"""
PAGA_NOV = r"""() => { closeSheet&&closeSheet(); shPay('k3'); const b=document.querySelector('#sheet.open [data-action=pay-confirm]'); const r={btn:!!b, mes:b&&b.dataset.mes}; if(b) b.click(); return r; }"""
ADEL = r"""() => { closeSheet&&closeSheet(); const d=S.debts.find(d=>d.id==='k3'); const b0=d.balance; shPay('k3', undefined, '2026-12'); const b=document.querySelector('#sheet.open [data-action=pay-confirm]');
  const r={btn:!!b, mes:b&&b.dataset.mes, pDate: document.getElementById('pDate')&&document.getElementById('pDate').value, total: document.getElementById('pTotal')&&document.getElementById('pTotal').value};
  const tt=document.getElementById('pTotal'); if(tt){tt.value='35000'; tt.dispatchEvent(new Event('input',{bubbles:true}));} if(b) b.click(); const pa=document.querySelector('#sheet.open [data-action=pay-all][data-v="1"]'); if(pa){r.payAll=true; pa.click();}
  r.bal_antes=b0; r.bal_despues=S.debts.find(d=>d.id==='k3').balance; r.ult=S.payments.filter(p=>p.debt==='k3').slice(-2); return r; }"""
LEE = r"""() => {
  const mp = monthPayments().find(x => x.d && x.d.id === 'k3');
  let cuo=null; try { closeSheet && closeSheet(); shCuotas(); const b = document.querySelector('#sheet.open #cuoList [data-action=dhist][data-id=k3]');
    cuo = b ? b.querySelector('.name>small').textContent.replace(/\s+/g,' ').trim() : 'sin fila'; } catch (e) { cuo = 'error ' + e.message; }
  let mes=null; try { closeSheet && closeSheet(); shMonth(); const r = [...document.querySelectorAll('#sheet.open [data-id=k3]')].map(e => (e.closest('.mp-row')||e.parentElement).textContent.replace(/\s+/g,' ').trim());
    mes = r.find(x => /pagad|toca/.test(x)) || r[0] || 'sin fila'; } catch (e) { mes = 'error ' + e.message; }
  return {hoy: localISO(), pagos_k3: S.payments.filter(p=>p.debt==='k3').slice(-3).map(p=>({date:p.date,mes:p.mes||null})), paid_date: mp&&mp.paid&&mp.paid.date, tus_cuotas: cuo, pagos_de_este_mes: mes};
}"""
async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CH)
        for app in sys.argv[1:]:
            ctx = await br.new_context(viewport={'width':390,'height':900}, service_workers='block', reduced_motion='reduce')
            pg = await ctx.new_page(); err=[]; pg.on('pageerror', lambda e: err.append(str(e)[:150]))
            await pg.clock.install(time='2026-11-28T10:00:00-06:00')
            await pg.goto('file://' + app); await pg.wait_for_function("typeof loadDemo==='function' && typeof shCuotas==='function'")
            a = await pg.evaluate(PASO1); print('28nov', json.dumps(a, ensure_ascii=False))
            if not a['monthDone']:
                print('paga nov', json.dumps(await pg.evaluate(PAGA_NOV), ensure_ascii=False))
                print('monthDone/ypMes', await pg.evaluate("()=>{const d=S.debts.find(d=>d.id==='k3');return [monthDone(d), ypMes(d,'2026-12')]}"))
            print('adelanto', json.dumps(await pg.evaluate(ADEL), ensure_ascii=False))
            await pg.clock.set_system_time('2026-12-01T10:00:00-06:00')
            await pg.reload(); await pg.wait_for_function("typeof loadDemo==='function' && typeof shCuotas==='function'")
            print('1dic', json.dumps(await pg.evaluate(LEE), ensure_ascii=False), 'errores', err)
            await ctx.close()
        await br.close()
asyncio.run(main())
