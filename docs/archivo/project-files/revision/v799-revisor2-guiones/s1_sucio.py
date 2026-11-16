"""s1: ¿alguna hoja queda «con algo escrito» sin que la persona escriba? (abrir, enfocar cada campo, tocar botones que no guardan)"""
from _r2 import *
CALLS=["shPay('d1')","shPay('d2')","shExtra()","shYearly()","shYearly('y1')","shBgGroup('casa')","shBgGroup('gustos')","shEss()","shBudget()","shFund('in')","shFund('out')","shMove()","shPerDay()","shQuin()","shSetField('name')","shSetField('salary')","shSetField('payday')","shWhatIf()","shGasto()","shPaste()","shCurrency()","shSyncJoin()","shCal()"]
async def main(b):
    ctx,pg,errs=await pagina(b,390,844)
    out=[]
    for c in CALLS:
        await pg.evaluate("()=>{for(let i=0;i<5;i++)closeSheet(true)}"); await esperar(pg,450)
        try:
            await pg.evaluate(f"()=>{{tab='today';render(true);{c}}}")
        except Exception as e:
            out.append((c,'ERR',str(e)[:80])); continue
        await esperar(pg,800)
        r=await pg.evaluate("""async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms));const s=document.getElementById('sheet');if(!s.classList.contains('open'))return {open:false};
          const res={full:s.classList.contains('full'),h3:((s.querySelector('h3')||{}).textContent||'').slice(0,30),d0:shDirty(),f:[],btn:[]};
          const fs=[...s.querySelectorAll('#sheetBody input,#sheetBody select,#sheetBody textarea')].filter(x=>x.offsetParent);
          for(const x of fs){x.focus();await w(60);x.blur();await w(60);if(shDirty())res.f.push(x.id||x.className);}
          // botones que no guardan ni cierran: los que abren algo dentro (yp-more, chev, toggles)
          const bs=[...s.querySelectorAll('#sheetBody [data-action]')].filter(x=>x.offsetParent&&/more|toggle|show|open|chev|ver|cambiar|edit|int/i.test(x.dataset.action)&&!/save|del|close|done|pay-ok|commit/i.test(x.dataset.action));
          for(const x of bs){const a=x.dataset.action;try{x.click()}catch(e){}await w(400);if(!s.classList.contains('open'))break;res.btn.push([a,shDirty(),((s.querySelector('h3')||{}).textContent||'').slice(0,20)]);}
          return res}""")
        out.append((c,r))
    for o in out: print(json.dumps(o,ensure_ascii=False))
    print('errs',errs[:5])
run(main)
