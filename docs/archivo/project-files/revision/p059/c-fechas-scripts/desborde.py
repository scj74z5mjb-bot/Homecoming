"""Textos de fecha largos en inglés y español a 320 px: hojas del gasto del año (con «Paid ✓ on September 30, 2026…»), la pregunta de la gracia,
«Ya anotaste…», la hoja del día de pago, Por día, el historial, Ajustes. Busca texto que se sale de la pantalla o de su caja (cortado)."""
import json, sys
sys.path.insert(0, '/tmp/claude-0/p059/c')
from _base import *
from _comun import deuda, estado, pago
DET = r"""()=>{const W=innerWidth,out=[];const vis=e=>{const r=e.getBoundingClientRect();const s=getComputedStyle(e);return r.width>0&&r.height>0&&s.visibility!=='hidden'&&s.display!=='none'};
 const root=document.getElementById('sheet')&&document.getElementById('sheet').classList.contains('open')?document.getElementById('sheet'):document.getElementById('view');
 root.querySelectorAll('*').forEach(e=>{if(!vis(e))return;const r=e.getBoundingClientRect();const hasText=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());
  if(!hasText)return;const s=getComputedStyle(e);
  if(r.right>W+0.5||r.left<-0.5)out.push({k:'fuera',t:e.innerText.slice(0,80),l:Math.round(r.left),r:Math.round(r.right)});
  else if((e.scrollWidth>e.clientWidth+1)&&(s.overflow!=='visible'||s.textOverflow==='ellipsis'||s.whiteSpace==='nowrap')&&e.clientWidth>0)out.push({k:'cortado',t:e.innerText.slice(0,80),sw:e.scrollWidth,cw:e.clientWidth,ov:s.overflow,ws:s.whiteSpace});});
 return {out,docW:document.documentElement.scrollWidth}}"""
HOJAS = ["shYearlyView('y9')", "shYearlyWhich('y9')", "shYearlyAgain('y9')", "shYearlyView('y12')", "shPerDay()", "shYrList()", "shHist&&shHist('d1')", "shPays&&shPays()", "shSettings()", "shQuin&&shQuin()", "shMonth&&shMonth()", "shCuotas()", "shDebt('c1')"]
async def main(b):
    res = {}
    for lang in ['en', 'es']:
        for W in [320, 360]:
            yearly = [{'id': 'y9', 'name': 'Riteve y marchamo del carro', 'amount': 145000, 'month': 9, 'paid': '2026-09-30'},
                      {'id': 'y12', 'name': 'Regalos de diciembre', 'amount': 120000, 'month': 12, 'paid': '2026-10-28'}]
            debts = [deuda('d1', 'Tarjeta de crédito del banco', 'tarjeta', 800000, 40000, 30), deuda('c1', 'Refrigeradora a cuotas', 'cuotas', 300000, 25000, 31)]
            est = estado(debts, payments=[pago('p1', 'd1', '2026-09-30', 40000, 15000)], yearly=yearly, lang=lang, payday=30, salary=1250000)
            est['pro'] = {'on': True, 'g': [], 'q': {'on': True, 'a': 600000}}
            ctx, pg, errs = await pagina(b, est, reloj='2026-11-30T10:00:00-06:00', W=W, H=700, lang=lang)
            for tab in ['today', 'debts', 'savings', 'progress']:
                await V.ir(pg, tab); r = await pg.evaluate(DET)
                if r['out'] or r['docW'] > W: res[f'{lang}{W}-{tab}'] = r
            for h in HOJAS:
                try:
                    await pg.evaluate(f"()=>{{try{{closeSheet(true)}}catch(e){{}};{h}}}"); await pg.wait_for_timeout(450)
                    r = await pg.evaluate(DET)
                    txt = V.norm(await pg.evaluate("document.getElementById('sheet').innerText"))[:260]
                    if r['out'] or r['docW'] > W: res[f'{lang}{W}-{h}'] = {**r, 'texto': txt}
                except Exception as e:
                    res[f'{lang}{W}-{h}'] = 'ERR ' + str(e)[:100]
            if errs: res[f'{lang}{W}-errores'] = errs[:3]
            await ctx.close()
    print(json.dumps(res, ensure_ascii=False, indent=1))
if __name__ == "__main__":
    correr(main)
