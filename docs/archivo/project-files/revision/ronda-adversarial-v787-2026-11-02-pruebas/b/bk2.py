# Área 1, casos extra: clave desconocida enorme (cuota de localStorage), textos enormes en pagos, ids repetidos, miles de deudas
import asyncio,json,os,time
from playwright.async_api import async_playwright
from h import *
from bk import restore,wf,F,TABTXT
async def main():
  R={}
  G=json.load(open(os.path.join(F,'exp_cards_homecoming-respaldo-2026-11-02.json')))
  cases={
   'clave_desconocida_enorme.json':{**G,'junk':'A'*6_000_000},
   'pago_nombre_enorme.json':{**G,'payments':[{**G['payments'][0],'name':'B'*6_000_000}]+G['payments'][1:]},
   'gasto_anual_enorme.json':{**G,'yearly':[{'id':'y1','name':'C'*6_000_000,'amount':1000,'month':5}]},
   'ids_repetidos.json':{**G,'debts':[G['debts'][0],{**G['debts'][1],'id':G['debts'][0]['id']}]+G['debts'][2:]},
   'mil_deudas.json':{**G,'debts':[{**G['debts'][0],'id':'d%d'%i,'name':'D%d'%i} for i in range(3000)]},
  }
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    for name,obj in cases.items():
      ctx,pg,errs=await nueva(b); await al_hoy(pg)
      before=await pg.evaluate("localStorage.getItem(KEY).length")
      t0=time.time(); r=await restore(pg,wf(name,json.dumps(obj))); dt=round(time.time()-t0,1)
      info=await pg.evaluate("({inS:S.debts.length,lsLen:(localStorage.getItem(KEY)||'').length,lsDebts:JSON.parse(localStorage.getItem(KEY)).debts.length,junk:typeof S.junk==='string'?S.junk.length:null,pay0:(S.payments[0]&&S.payments[0].name||'').length,yr0:(S.yearly[0]&&S.yearly[0].name||'').length})")
      # anotar un pago después (¿se guarda?)
      await pg.evaluate("S.payments.push({id:'zz1',debt:S.debts[0].id,date:'2026-11-02',total:1000,interest:0,ins:0});save()")
      saved=await pg.evaluate("JSON.parse(localStorage.getItem(KEY)).payments.some(p=>p.id==='zz1')")
      await pg.reload(); await pg.wait_for_timeout(800)
      after=await pg.evaluate("({debts:S.debts.length,names:S.debts.slice(0,2).map(d=>d.name),hasZZ:S.payments.some(p=>p.id==='zz1')})")
      R[name]={'restore':r,'seconds':dt,'before_ls_len':before,'after_restore':info,'later_payment_saved':saved,'after_reload':after,'errs':errs[:4]}
      if name=='ids_repetidos.json':
        t=await pg.evaluate(TABTXT); R[name]['debts_text']=t['debts'][:400]
      await ctx.close()
    await b.close()
  print(json.dumps(R,indent=1,ensure_ascii=False))
asyncio.run(main())
