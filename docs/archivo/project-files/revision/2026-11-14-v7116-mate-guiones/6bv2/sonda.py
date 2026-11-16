"""sonda.py · revisión 6bv.2 (K064): para un estado, lo que nombra cada pantalla en la v7.116, la v7.115 (y otras carpetas).
Uso: python3 sonda.py casos.json salida.json [carpeta=etiqueta ...]
Lee el estado, abre la app con reloj fijo (14 oct 2026), y devuelve: more0, g, m (mínimos de la base), liveMins (con el interés anotado, 8e.5),
bud1, modo D1, las listas de hits (nombres, mes 1 a 3), moreTo, targetDebt, extraTarget, la sugerida de «Me cayó plata extra» (shExtra),
la frase «Lo de más va a» de Tu plan, «Empezás por» del paso 5 y la primera deuda que nombra ¿Y si…? con ₡1,000.
"""
import asyncio, json, os, re, sys
sys.path.insert(0, '<revisor>/v116/tree/pruebas/v7116')
import _c116 as C  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

RELOJ = '2026-10-14T10:00:00-06:00'
PRE = r"""()=>{const ds=S.debts,budget=S.budget,method=S.method,g=goneSum(ds,budget),E=f5Base(ds,budget,method,g),D=d1State(ds,budget),i1=recInt(ds);
  const h=[];const R=simulate(E,budget,method,{hits:h,firstLess:g,int1:i1,first:D.mode==='covered'||D.att.length?null:monthEnd(ds,budget,method,undefined,E,g)});
  const nm=L=>(L||[]).map(i=>ds[i]?(ds[i].name+(liveName(ds[i])?'':'(no)')):'?'+i);
  const m=E.reduce((a,d)=>a+dueMin(d),0),lm=E.reduce((a,d,i)=>a+dueMin(d,i1[i]),0);
  const mt=moreTo(ds,budget,method).map(i=>ds[i].name);const td=targetDebt(),et=extraTarget();
  return {more0:more0(E,budget,g),g,m,liveMins:lm,bud1:bud1(E,budget,g),modo:D.mode,att:D.att.length,short:!!R.short,meses:R.months,
    h:h.slice(0,3).map(nm),hlen:h.length,moreTo:mt,target:td?td.name:null,extraTarget:et?et.name:null,
    wiOrder:wiOrder().map(i=>ds[i].name)}}"""
PLAN = r"""()=>{const N=s=>(s||'').replace(/\s+/g,' ').trim();const o=document.getElementById('planOrder')||document.getElementById('planEnd');return N(o?o.innerText:'')}"""
JS_PASO = ("n=>{closeSheet(true);wiz=null;wizOpen();for(let k=0;k<12&&wiz&&wiz.step<n;k++){const s=wiz.step;if(s===4){const c=document.querySelector('.wiz [data-action=wiz-choose][data-m='+S.method+']')"
           "||document.querySelector('.wiz [data-action=wiz-choose]');if(c)c.click();}else wizNext();if(!wiz||wiz.step===s)break;}return wiz&&wiz.step}")


def frase(o):
    m = re.search(r'Lo de más va a [^.]*\.', o or '')
    return m.group(0) if m else None


async def sondear(b, est, carpeta):
    ctx, pg, errs = await C.abrir(b, est, reloj=RELOJ, carpeta=carpeta, fijo=True)
    try:
        r = await pg.evaluate(PRE)
        r['sugiere'] = await pg.evaluate("()=>{if(!S.debts.some(d=>d.balance>.005))return null;shExtra();const s=document.querySelector('#xDebt');const v=s?s.options[s.selectedIndex].text:null;closeSheet(true);return v}")
        await C.ir(pg, 'debts')
        o = await pg.evaluate(PLAN)
        r['tu_plan'] = frase(o); r['tu_plan_linea'] = o
        nombres = [d['name'] for d in est['debts']]
        r['ysi'] = None
        if await pg.query_selector('#planCard [data-action=whatif]'):
            await pg.click('#planCard [data-action=whatif]'); await C.esperar(pg, 300)
            ch = await pg.evaluate("()=>[...document.querySelectorAll('[data-action=whatif][data-k]')].map(b=>b.dataset.k)")
            if 'extra' in ch:
                await pg.fill('#wAmt', '1000'); await C.esperar(pg, 250)
                t = C.norm(await pg.evaluate("()=>{const e=document.querySelector('#wRes');return e?e.innerText:''}"))
                pos = [(t.find(n), n) for n in nombres if t.find(n) >= 0]
                r['ysi'] = min(pos)[1] if pos else None
                r['ysi_txt'] = t[:160]
            await pg.evaluate("()=>closeSheet(true)")
        st = await pg.evaluate(JS_PASO, 5); await C.esperar(pg, 300)
        r['paso'] = st
        r['empezas'] = await pg.evaluate("()=>{const e=document.querySelector('.wz-starts .wz-v');return e?e.textContent.replace(/\\s+/g,' ').trim():null}")
        r['errores'] = list(errs)
        return r
    finally:
        await ctx.close()


async def main():
    casos = json.load(open(sys.argv[1], encoding='utf-8'))
    sal = sys.argv[2]
    vers = [a.split('=', 1) for a in sys.argv[3:]]
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        for k, est in casos.items():
            out[k] = {}
            for carpeta, et in vers:
                try:
                    out[k][et] = await sondear(b, est, carpeta)
                except Exception as ex:
                    out[k][et] = {'excepcion': str(ex)[:300]}
            print(json.dumps({k: out[k]}, ensure_ascii=False, default=str)); sys.stdout.flush()
        await b.close()
    json.dump(out, open(sal, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=str)


if __name__ == '__main__':
    asyncio.run(main())
