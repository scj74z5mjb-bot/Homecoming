"""Sonda P038 parte 2: los puntos b1-2, b2-5..b2-15 uno por uno en la v7.114."""
import asyncio, json, os, sys
sys.argv=[sys.argv[0], '/tmp/claude-0/wprep2/app']
sys.path.insert(0,'/tmp/claude-0/wprep2/pruebas/v764')
from _v764 import *  # noqa
SOLO=[x for x in os.environ.get('SOLO','').split(',') if x]
RELOJ='2026-11-11T10:00:00-06:00'
AL="()=>[...document.querySelectorAll('[role=alert],.onb-err,.warn,#wizErr,#onbErr,#dErr,#pWarn,#xPrev,#fErr')].filter(e=>getComputedStyle(e).display!=='none').map(e=>(e.id||e.className)+': '+(e.innerText||'').replace(/\\s+/g,' ').trim()).filter(x=>!/: $/.test(x))"
async def demo(nueva):
    ctx,pg,errs=await nueva(reloj=RELOJ)
    await pg.evaluate("()=>{loadDemo('base');S.toured=true;S.tips={today:true,debts:true,money:true,savings:true,progress:true};S.diaOk=true;S.nudge=Object.assign({},S.nudge||{},{yp:'2099-01-01'});save();render()}"); await esperar(pg,400)
    return ctx,pg,errs
async def teclear(pg, sel, raw):
    f=pg.locator(sel); await f.click(); await pg.keyboard.press('Control+a'); await pg.keyboard.press('Delete')
    if raw: await pg.keyboard.type(raw)
    await esperar(pg,150); return await f.input_value()
async def vista(pg): return [l.strip() for l in (await pg.evaluate("()=>document.getElementById('view').innerText")).split('\n') if l.strip()]
async def hoja_txt(pg): return [l.strip() for l in (await pg.evaluate("()=>{const s=document.getElementById('sheet');return s&&s.classList.contains('open')?s.innerText:''}")).split('\n') if l.strip()]

async def t_b12(nueva):
    R={}
    ctx,pg,errs=await nueva(reloj=RELOJ)
    for raw in ('0,01','0.4','0'):
        await pg.evaluate("()=>{onbStep=2;render()}"); await esperar(pg,400)
        v=await teclear(pg,'#onbIn',raw); await pg.click('[data-action=onb-next]'); await esperar(pg,400)
        R['bienvenida «%s»'%raw]={'campo':v,'paso_despues':await pg.evaluate("()=>onbStep"),'debt':await pg.evaluate("()=>onbData.debt"),'avisos':await pg.evaluate(AL)}
    await ctx.close()
    ctx,pg,errs=await demo(nueva)
    for raw in ('0,01','0.01','0.4'):
        a=await pg.evaluate("()=>({n:S.payments.length,e:(S.earned||[]).length})")
        await pg.evaluate("()=>shPay(S.debts[0].id,0)"); await esperar(pg,400)
        v=await teclear(pg,'#pTotal',raw); await pg.evaluate("()=>document.querySelectorAll('#sheet details').forEach(x=>x.open=true)")
        if await pg.locator('#pInt').count(): await teclear(pg,'#pInt','0')
        await pg.click('#sheet [data-action=pay-confirm]'); await esperar(pg,700)
        d=await pg.evaluate("()=>({n:S.payments.length,e:(S.earned||[]).length,ult:S.payments.length?S.payments[S.payments.length-1]:null,bal:S.debts[0].balance})")
        R['Ya pagué «%s»'%raw]={'campo':v,'antes':a,'despues':d,'avisos':await pg.evaluate(AL),'hoja':(await hoja_txt(pg))[:6]}
        await pg.evaluate("()=>closeSheet(true)"); await esperar(pg,300)
    for raw in ('0,01','0.4'):
        a=await pg.evaluate("()=>({n:S.payments.length,e:(S.earned||[]).length})")
        await pg.evaluate("()=>shExtra()"); await esperar(pg,400)
        v=await teclear(pg,'#xAmt',raw); await pg.click('#sheet [data-action=extra-confirm]'); await esperar(pg,700)
        d=await pg.evaluate("()=>({n:S.payments.length,e:(S.earned||[]).length,ult:S.payments.length?S.payments[S.payments.length-1]:null})")
        R['pago extra «%s»'%raw]={'campo':v,'antes':a,'despues':d,'avisos':await pg.evaluate(AL)}
        await pg.evaluate("()=>closeSheet(true)"); await esperar(pg,300)
    R['errores']=errs[:5]; await ctx.close(); return R

async def t_wiz(nueva):
    R={}
    ctx,pg,errs=await nueva(reloj=RELOJ)
    await pg.evaluate("()=>{onbData.debt=500000;onbData.pay=180000;onbData.sal=950000;onbData.day='30';onbStep=6;render()}"); await esperar(pg,300)
    await pg.click('[data-action=onb-finish]'); await esperar(pg,300)
    if await pg.locator('#tourSkip').count(): await pg.click('#tourSkip'); await esperar(pg,300)
    await pg.evaluate("()=>wizOpen()"); await esperar(pg,300); await pg.click('[data-action=wiz-next]'); await esperar(pg,300)
    # b2-5: póliza >= cuota (préstamo)
    await pg.click('#wType [data-v=loan]'); await esperar(pg,200)
    await pg.fill('#wName','Préstamo'); await teclear(pg,'#wBal','2000000'); await pg.fill('#wApr','20'); await teclear(pg,'#wMin','40000'); await pg.fill('#wDue','10')
    vi=await teclear(pg,'#wIns','50000')
    await pg.click('[data-action=wiz-add]'); await esperar(pg,400)
    R['b2-5 póliza 50000 con cuota 40000']={'campo':vi,'avisos':await pg.evaluate(AL),'deudas':await pg.evaluate("()=>wiz.debts.map(d=>[d.name,d.balance,d.min,d.ins,d.apr])")}
    # b2-6: tasa > 100
    for apr in ('150','1000','3648'):
        if await pg.locator('#wType [data-v=card]').count(): await pg.click('#wType [data-v=card]'); await esperar(pg,150)
        await pg.fill('#wName','Tarjeta '+apr); await teclear(pg,'#wBal','300000'); va=await teclear(pg,'#wApr',apr); await teclear(pg,'#wMin','25000'); await pg.fill('#wDue','5')
        await pg.click('[data-action=wiz-add]'); await esperar(pg,400)
        R['b2-6 tasa «%s»'%apr]={'campo':va,'avisos':await pg.evaluate(AL),'deudas':await pg.evaluate("()=>wiz.debts.map(d=>[d.name,d.apr])")}
    # quitar las de tasa rara no hace falta; b2-7: paso 2 con lo de más enorme
    await pg.click('#view [data-action=wiz-next]'); await esperar(pg,400)
    R['paso']=await pg.evaluate("()=>wiz.step")
    if await pg.locator('#wBudget').count():
        vb=await teclear(pg,'#wBudget','50000000')
        await esperar(pg,300); antes=await vista(pg)
        await pg.click('#view [data-action=wiz-next]'); await esperar(pg,400)
        R['b2-7 lo de más 50,000,000']={'campo':vb,'paso2':antes[:25],'avisos':await pg.evaluate(AL),'paso_despues':await pg.evaluate("()=>wiz.step"),'budget':await pg.evaluate("()=>wiz.budget"),'vista':(await vista(pg))[:25]}
        for _ in range(6):
            acts=await pg.evaluate("()=>[...document.querySelectorAll('#view [data-action]')].map(e=>e.dataset.action)")
            if 'wiz-finish' in acts: break
            if 'wiz-choose' in acts: await pg.click('[data-action=wiz-choose]')
            elif 'wiz-next' in acts: await pg.click('#view [data-action=wiz-next]')
            await esperar(pg,350)
        R['b2-7 paso 5']={'paso':await pg.evaluate("()=>wiz.step"),'vista':(await vista(pg))[:40]}
    R['errores']=errs[:5]; await ctx.close(); return R

async def t_ysi(nueva):
    R={}
    ctx,pg,errs=await demo(nueva)
    for k,vals in (('extra',['','abc','0','300000']),('raise',['','abc','0','150','1000','12,5','10']),('surprise',['','abc','99999999999','450000'])):
        for raw in vals:
            await pg.evaluate("(k)=>shWhatIf(k)",k); await esperar(pg,400)
            v=await teclear(pg,'#wAmt',raw); await esperar(pg,400)
            R['%s «%s»'%(k,raw)]={'campo':v,'resultado':await pg.evaluate("()=>(document.getElementById('wRes').innerText||'').replace(/\\s+/g,' ').trim()")}
            await pg.evaluate("()=>closeSheet(true)"); await esperar(pg,250)
    # b2-10: gasto sorpresa cuando el plan de hoy sí termina y con el gasto no
    R['plan_hoy']=await pg.evaluate("()=>{const P=plan();return {ok:P.ok,months:P.months,fund:S.fund.balance,budget:S.budget,mins:mins()}}")
    R['errores']=errs[:5]; await ctx.close(); return R

async def t_varios(nueva):
    R={}
    ctx,pg,errs=await demo(nueva)
    base=await pg.evaluate("()=>localStorage.getItem(KEY)")
    async def reset():
        await pg.evaluate("(b)=>localStorage.setItem(KEY,b)",base); await pg.reload(); await esperar(pg,500)
    # b2-12 salario 650 por error de dedo
    e0=await pg.evaluate("()=>(S.earned||[]).slice()")
    await pg.evaluate("()=>shIng(true)"); await esperar(pg,400); await teclear(pg,'#sSal','650'); await pg.click('#sheet [data-action=ing-save]'); await esperar(pg,3200)
    e1=await pg.evaluate("()=>(S.earned||[]).slice()"); await pg.evaluate("()=>closeSheet(true)")
    await pg.evaluate("()=>shIng(true)"); await esperar(pg,400); await teclear(pg,'#sSal','650000'); await pg.click('#sheet [data-action=ing-save]'); await esperar(pg,3200)
    e2=await pg.evaluate("()=>(S.earned||[]).slice()"); await pg.evaluate("()=>closeSheet(true)")
    R['b2-12 salario 650 y luego 650000']={'antes':e0,'con_650':[x for x in e1 if x not in e0],'corregido_siguen':[x for x in e2 if x not in e0],'salary':await pg.evaluate("()=>S.salary")}
    await reset()
    e0=await pg.evaluate("()=>(S.earned||[]).slice()")
    await pg.evaluate("()=>shSetField('ess')"); await esperar(pg,400); await teclear(pg,'#sEss','800'); await pg.click('#sheet [data-action=set-save]'); await esperar(pg,3200)
    e1=await pg.evaluate("()=>(S.earned||[]).slice()")
    await pg.evaluate("()=>shSetField('ess')"); await esperar(pg,400); await teclear(pg,'#sEss','800000'); await pg.click('#sheet [data-action=set-save]'); await esperar(pg,3200)
    e2=await pg.evaluate("()=>(S.earned||[]).slice()")
    R['b2-12 lo básico 800 y luego 800000']={'con_800':[x for x in e1 if x not in e0],'corregido_siguen':[x for x in e2 if x not in e0],'fund':await pg.evaluate("()=>S.fund.balance")}
    await reset()
    # b2-13 mínimo mayor que el saldo
    await pg.evaluate("()=>shDebt('d1')"); await esperar(pg,400); await teclear(pg,'#dMin','700000'); await pg.click('#sheet [data-action=debt-save]'); await esperar(pg,600)
    R['b2-13 mínimo 700000 con saldo 620000']={'avisos':await pg.evaluate(AL),'guardado':await pg.evaluate("()=>[S.debts[0].balance,S.debts[0].min,S.budget,mins()]")}
    await pg.evaluate("()=>closeSheet(true)"); await esperar(pg,200)
    await pg.evaluate("()=>{tab='debts';render()}"); await esperar(pg,400); R['b2-13 mínimo 700000 con saldo 620000']['deudas']=[l for l in await vista(pg) if 'Tarjeta' in l or 'mínimo' in l or '700' in l or '620' in l or '638' in l][:8]
    await pg.evaluate("()=>{tab='today';render()}"); await esperar(pg,400); R['b2-13 mínimo 700000 con saldo 620000']['hoy']=(await vista(pg))[2:8]
    await pg.evaluate("()=>shMonth()"); await esperar(pg,400); R['b2-13 mínimo 700000 con saldo 620000']['pagos_mes']=(await hoja_txt(pg))[:14]
    await pg.evaluate("()=>closeSheet(true)")
    await reset()
    # b2-14 mínimo mal escrito sube el pago al mes y al corregir no baja
    b0=await pg.evaluate("()=>[S.budget,mins()]")
    await pg.evaluate("()=>shDebt('d1')"); await esperar(pg,400); await teclear(pg,'#dMin','555000'); await pg.click('#sheet [data-action=debt-save]'); await esperar(pg,600); al=await pg.evaluate(AL)
    b1=await pg.evaluate("()=>[S.budget,mins()]"); await pg.evaluate("()=>closeSheet(true)")
    await pg.evaluate("()=>shDebt('d1')"); await esperar(pg,400); await teclear(pg,'#dMin','55500'); await pg.click('#sheet [data-action=debt-save]'); await esperar(pg,600)
    b2=await pg.evaluate("()=>[S.budget,mins()]"); await pg.evaluate("()=>closeSheet(true)")
    R['b2-14 mínimo 555000 por error y corregido a 55500']={'[pago al mes, mínimos] antes':b0,'con el error':b1,'corregido':b2,'avisos':al}
    await reset()
    # b2-15 fechas viejas
    for nom,ab,campo,conf,monto in (('Ya pagué',"shPay('d1',0)",'#pDate','[data-action=pay-confirm]','#pTotal'),('pago extra',"shExtra()",'#xDate','[data-action=extra-confirm]','#xAmt')):
        for f in ('2020-01-01','1999-12-31','2026-12-25'):
            await reset()
            await pg.evaluate("()=>{"+ab+"}"); await esperar(pg,400); await teclear(pg,monto,'60000'); await pg.evaluate("()=>document.querySelectorAll('#sheet details').forEach(x=>x.open=true)"); await esperar(pg,200); vis=await pg.locator(campo).is_visible()
            if vis: await pg.fill(campo,f)
            else: await pg.evaluate("([s,v])=>{const e=document.querySelector(s);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}",[campo,f])
            await esperar(pg,150)
            attrs=await pg.evaluate("(s)=>{const e=document.querySelector(s);return {min:e.min,max:e.max,value:e.value}}",campo)
            await pg.click('#sheet '+conf); await esperar(pg,700)
            if await pg.locator('#sheet [data-action=pay-all][data-v=\"1\"]').count(): await pg.click('#sheet [data-action=pay-all][data-v=\"1\"]'); await esperar(pg,400)
            R['b2-15 %s con fecha %s'%(nom,f)]={'campo_visible':vis,'campo':attrs,'guardado':await pg.evaluate("()=>S.payments.slice(-1).map(p=>[p.date,p.total,!!p.extra])[0]"),'avisos':await pg.evaluate(AL)}
    # b2-11 largo de nombres
    await reset(); await pg.evaluate("()=>shDebt('d1')"); await esperar(pg,400); await pg.locator('#dName').click(); await pg.keyboard.press('Control+a'); await pg.keyboard.type('N'*60); 
    R['b2-11 nombre de 60 letras']={'campo_largo':len(await pg.locator('#dName').input_value()),'maxlength':await pg.evaluate("()=>['dName','yName','wName','sName'].map(i=>{const e=document.getElementById(i);return e?[i,e.maxLength]:[i,null]})")}
    await pg.evaluate("()=>closeSheet(true)"); await pg.evaluate("()=>shYearly('')"); await esperar(pg,300); R['b2-11 nombre de 60 letras']['yName']=await pg.evaluate("()=>document.getElementById('yName').maxLength")
    R['errores']=errs[:5]; await ctx.close(); return R

async def main():
    OUT={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME); nueva=hacer_nueva(b)
        for n,fn in (('b12',t_b12),('wiz',t_wiz),('ysi',t_ysi),('varios',t_varios)):
            if SOLO and n not in SOLO: continue
            try: OUT[n]=await fn(nueva)
            except Exception as ex:
                import traceback; OUT[n]={'excepcion':traceback.format_exc()[-1200:]}
            print(n, json.dumps(OUT[n],ensure_ascii=False,indent=0)[:7000], flush=True)
        await b.close()
    json.dump(OUT,open('salida_b'+('_'+'_'.join(SOLO) if SOLO else '')+'.json','w'),ensure_ascii=False,indent=1)
asyncio.run(main())
