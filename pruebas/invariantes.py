import os as _os
APP='file://'+_os.path.abspath(_os.environ.get('APP_HTML') or _os.path.join(_os.path.dirname(__file__),'..','app','index.html'))   # APP_HTML=ruta: otra copia (la usa .github/workflows/pruebas.yml con un mutante)
CHROME=_os.environ.get('CHROME') or None
import asyncio,json
from playwright.async_api import async_playwright
JS_INV=r"""
(()=>{const out={};
 S=sample();S.theme='light';save();render();
 const mp=monthPayments();out.i1_sumEqualsBudget=Math.abs(mp.reduce((s,x)=>s+x.amount,0)-S.budget)<1;
 const m0=mins(),b0=S.budget;S.method='avalanche';out.i2_orderKeepsBudget=(mins()===m0&&S.budget===b0);S.method='snowball';
 const P=plan(),P2=simulate(S.debts,S.budget+50000,S.method),L=simulate(S.debts,S.budget,S.method,{oneTime:200000});
 out.i3_moreNeverSlower=P2.months<=P.months&&P2.interest<=P.interest&&L.interest<=P.interest;
 const before=plan().months;const removed=S.debts.filter(d=>d.id!=='d1');const after=simulate(removed,S.budget,S.method).months;out.i4_removeNeverLonger=after<=before;
 tab='debts';render();shWhatIf('job');const txt=document.getElementById('wRes').textContent;out.i5_jobNoPayment=!/₡/.test(txt)&&!/mes(es)? (antes|después)|sooner|later/.test(txt);closeSheet();
 // i6: no English leaks in Spanish DOM
 S.lang='es';const leaks=[];for(const tb of ['today','debts','savings','progress']){tab=tb;render();const tx=document.getElementById('view').textContent;for(const w of ['months','hours','Your ','What ','first ','debt ']){if(tx.includes(w))leaks.push(tb+':'+w);}}out.i6_noEnglishInSpanish=leaks.length===0;out.i6_leaks=leaks;
 out.i8_badPaymentRejected=(()=>{tab='today';render();shPay('d3',215000);document.getElementById('pInt').value='300000';document.getElementById('pInt').dispatchEvent(new Event('input'));const bad=document.getElementById('pWarn').textContent.length>0; /* v7.65 · 6n.10 b: pay_bad va debajo del monto (#pWarn) */const n=S.payments.length;payConfirm('d3');const rejected=S.payments.length===n;closeSheet();return bad&&rejected;})();
 out.i18n=i18nCheck();
 return out;})()
"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME)
        errs=[]
        ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2)
        pg=await ctx.new_page()
        pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(APP); await pg.wait_for_timeout(400)
        inv=await pg.evaluate(JS_INV); print(json.dumps(inv,indent=1,ensure_ascii=False))
        # undo flow
        r=await pg.evaluate("(async()=>{S=sample();save();tab='today';render();const bal=S.debts.find(d=>d.id==='d3').balance;shPay('d3',215000);payConfirm('d3');await new Promise(r=>setTimeout(r,400));const n1=S.payments.length,b1=S.debts.find(d=>d.id==='d3').balance;tab='progress';render();/* v7.111 · spec 6cb: Deshacer al final de la hoja «Historial de pagos» (shPays); antes, en Progreso */(document.querySelector('#view [data-action=undo-pay]')||(document.querySelector('#view [data-action=pays]').click(),document.querySelector('#sheetBody [data-action=undo-pay]'))).click();await new Promise(r=>setTimeout(r,200));document.getElementById('confirmYes').click();await new Promise(r=>setTimeout(r,200));return {n1,b1,n2:S.payments.length,b2:S.debts.find(d=>d.id==='d3').balance,bal};})()")
        print('undo:',r, 'ok' if r['n2']==r['n1']-1 and abs(r['b2']-r['bal'])<1 else 'FAIL')
        # confirm dialog on remove (cancel path)
        r=await pg.evaluate("(async()=>{tab='debts';render();shDebt('d1');await new Promise(r=>setTimeout(r,100));document.querySelector('[data-action=debt-remove]').click();await new Promise(r=>setTimeout(r,200));const open=document.getElementById('confirm').classList.contains('open');document.getElementById('confirmNo').click();await new Promise(r=>setTimeout(r,200));return {open,still:S.debts.length};})()")
        print('confirm cancel:',r)
        await pg.evaluate("closeSheet()")
        # tour
        r=await pg.evaluate("(async()=>{startTour();await new Promise(r=>setTimeout(r,200));const a=document.getElementById('tourT').textContent;tourStep(1);tourStep(1);const c=document.getElementById('tourT').textContent;tourStep(1);return {a,c,hidden:document.getElementById('tour').hidden};})()")
        print('tour:',r)
        # screenshots ES light / EN dark all tabs + settings
        for lang,theme in [('es','light'),('en','dark')]:
            await pg.evaluate(f"S.lang='{lang}';S.theme='{theme}';save();applyTheme();render()")
            for tb in ['today','debts','savings','progress']:
                await pg.evaluate(f"tab='{tb}';render()"); await pg.wait_for_timeout(500)
                await pg.screenshot(path=f'f-{lang}-{tb}.png',full_page=True)
            await pg.evaluate("shSettings()"); await pg.wait_for_timeout(400)
            await pg.screenshot(path=f'f-{lang}-settings.png'); await pg.evaluate("closeSheet()")
        await pg.evaluate("S.lang='es';S.theme='light';save();applyTheme();tab='debts';render();shDebt('d1')");await pg.wait_for_timeout(300)
        await pg.evaluate("document.querySelector('[data-action=debt-remove]').click()");await pg.wait_for_timeout(400)
        await pg.screenshot(path='f-es-confirm.png');await pg.evaluate("answer(false);closeSheet();startTour()");await pg.wait_for_timeout(600)
        await pg.screenshot(path='f-es-tour.png');await pg.evaluate("endTour()")
        print('errors:',errs)
        await b.close()
asyncio.run(main())
