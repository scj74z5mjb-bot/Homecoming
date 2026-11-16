"""Sonda P038 (no es prueba del repo): lista b de la v7.50 contra la v7.114. Datos de ejemplo «base», reloj fijo."""
import asyncio, json, os, sys
sys.argv=[sys.argv[0], '/tmp/claude-0/wprep2/app']
sys.path.insert(0,'/tmp/claude-0/wprep2/pruebas/v764')
from _v764 import *  # noqa
SOLO=[x for x in os.environ.get('SOLO','').split(',') if x]
RAROS=['abc','650 mil','12abc','-5000','1e9','325000+325000','¢150.000','１２３','=1+1',"1'000.000",'$20','150.000 colones','']
# (nombre, abrir, campo, guardar, leer)
CAMPOS=[
 ('salario (sSal)',"shIng(true)",'sSal','[data-action=ing-save]',"S.salary"),
 ('aguinaldo (sAgui)',"shIng(true)",'sAgui','[data-action=ing-save]',"S.aguinaldo"),
 ('lo básico Ajustes (sEss)',"shSetField('ess')",'sEss','[data-action=set-save]',"S.essentials"),
 ('lo básico hoja (eEss)',"shEss()",'eEss','[data-action=ess-save]',"S.essentials"),
 ('ahorro al mes (sFund)',"shSetField('fund')",'sFund','[data-action=set-save]',"S.fund.monthly"),
 ('lo de más (bAmt)',"shBudget()",'bAmt','[data-action=budget-save]',"S.budget-mins()"),
 ('gasto del año (yAmt)',"shYearly('')",'yAmt','[data-action=yearly-save]',"S.yearly.map(y=>y.amount)"),
 ('saldo deuda (dBal)',"shDebt(S.debts[0].id)",'dBal','[data-action=debt-save]',"S.debts[0].balance"),
 ('mínimo deuda (dMin)',"shDebt(S.debts[0].id)",'dMin','[data-action=debt-save]',"S.debts[0].min"),
 ('tasa deuda (dApr)',"shDebt(S.debts[0].id)",'dApr','[data-action=debt-save]',"S.debts[0].apr"),
 ('día deuda (dDue)',"shDebt(S.debts[0].id)",'dDue','[data-action=debt-save]',"S.debts[0].due"),
 ('Ya pagué (pTotal)',"shPay(S.debts[0].id,0)",'pTotal','[data-action=pay-confirm]',"S.payments.filter(p=>p.date===localISO()).map(p=>[p.total,p.interest])"),
 ('pago extra (xAmt)',"shExtra()",'xAmt','[data-action=extra-confirm]',"S.payments.filter(p=>p.extra&&p.date===localISO()).map(p=>p.total)"),
 ('ahorro agregué (fAmt)',"shFund('add')",'fAmt','[data-action=fund-save]',"S.fund.balance"),
 ('horas semana (sHrs)',"shSetField('hrs')",'sHrs','[data-action=set-save]',"S.hours"),
 ('día de pago (sPay)',"shSetField('pay')",'sPay','[data-action=set-save]',"S.payday"),
]
EXTRA={'día de pago (sPay)':['a','0','32','15 y 30','1e400','15,5'], 'horas semana (sHrs)':['0','200','744','abc'], 'tasa deuda (dApr)':['abc','diecinueve','150','1000','36,48','-5'],
       'salario (sSal)':['650','5','999999999999999'], 'día deuda (dDue)':['0','32','abc']}
ESTADO="()=>{const s=document.getElementById('sheet');const open=!!s&&s.classList.contains('open');const al=[...document.querySelectorAll('[role=alert],.onb-err,.warn,#toast,.toast')].filter(e=>e.offsetParent!==null||getComputedStyle(e).display!=='none').map(e=>(e.innerText||'').replace(/\\s+/g,' ').trim()).filter(Boolean);return {open,al}}"

async def una(pg, base, abrir, campo, guardar, leer, raw, modo):
    await pg.evaluate("(b)=>{localStorage.setItem(KEY,b)}", base); await pg.reload(); await esperar(pg, 500)
    antes=await pg.evaluate("()=>("+leer+")")
    await pg.evaluate("()=>{"+abrir+"}"); await esperar(pg, 400)
    f=pg.locator('#'+campo)
    if not await f.count(): return {'error':'sin campo'}
    if modo=='tecleado':
        await f.click(); await pg.keyboard.press('Control+a'); await pg.keyboard.press('Delete')
        if raw: await pg.keyboard.type(raw)
    else:
        await f.fill(raw)
    await esperar(pg, 150)
    visto=await f.input_value()
    await pg.locator('#sheet '+guardar).first.click(); await esperar(pg, 500)
    e=await pg.evaluate(ESTADO)
    sacude=await pg.evaluate("(i)=>{const f=document.getElementById(i);return !!f&&f.classList.contains('shake')}", campo)
    desp=await pg.evaluate("()=>("+leer+")")
    await pg.reload(); await esperar(pg,400)
    rec=await pg.evaluate("()=>("+leer+")")
    txt=await pg.evaluate("()=>{let o='';for(const tb of ['today','debts','savings','progress']){tab=tb;render();o+=document.getElementById('view').innerText}return (o.match(/undefined|NaN|Infinity|₡-0|e\\+\\d+/g)||[]).slice(0,5)}")
    return {'escribi':raw,'modo':modo,'se_ve_en_el_campo':visto,'antes':antes,'guardado':desp,'tras_recargar':rec,'hoja_sigue':e['open'],'avisos':e['al'],'sacude':sacude,'feo':txt}

async def main():
    R={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME); nueva=hacer_nueva(b)
        ctx,pg,errs=await nueva(reloj='2026-11-11T10:00:00-06:00')
        await pg.evaluate("()=>{loadDemo('base');S.toured=true;S.tips={today:true,debts:true,money:true,savings:true,progress:true};S.diaOk=true;S.nudge=Object.assign({},S.nudge||{},{yp:'2099-01-01'});save();render()}"); await esperar(pg,400)
        base=await pg.evaluate("()=>localStorage.getItem(KEY)")
        R['_estado']=await pg.evaluate("()=>({v:(document.documentElement.innerHTML.match(/v7\\.\\d+/)||[''])[0],salary:S.salary,ess:S.essentials,budget:S.budget,mins:mins(),debts:S.debts.map(d=>[d.id,d.name,d.type,d.balance,d.min,d.apr,d.due]),fund:S.fund.balance,hours:S.hours,payday:S.payday})")
        for (n,ab,c,g,l) in CAMPOS:
            if SOLO and not any(s in n for s in SOLO): continue
            R[n]=[]
            for raw in RAROS+EXTRA.get(n,[]):
                for modo in ('tecleado','pegado'):
                    try: r=await una(pg,base,ab,c,g,l,raw,modo)
                    except Exception as ex: r={'escribi':raw,'modo':modo,'excepcion':str(ex).splitlines()[0][:200]}
                    R[n].append(r)
            print(n,'listo',flush=True)
        R['_errores']=[x for x in errs if 'favicon' not in x][:10]
        await ctx.close(); await b.close()
    json.dump(R,open('salida_campos'+('_'+'_'.join(SOLO) if SOLO else '')+'.json','w'),ensure_ascii=False,indent=1)
asyncio.run(main())
