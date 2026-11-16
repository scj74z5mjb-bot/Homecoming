"""lote.py · sin la interfaz: para cada estado, carga S con load() en una sola página y mide more0 (la app) y more0L (el mismo, con el piso
de 8d.1 que cobra el interés anotado de 8e.5, como hace el motor), moreTo, y lo que nombraría la lista del mes 2 en adelante.
Uso: python3 lote.py casos.json salida.json carpeta"""
import asyncio, json, sys
sys.path.insert(0, '<revisor>/v116/tree/pruebas/v7116')
import _c116 as C
from playwright.async_api import async_playwright
RELOJ = '2026-10-14T10:00:00-06:00'
JS = r"""(v)=>{localStorage.setItem(KEY,v);load();const ds=S.debts,budget=S.budget,method=S.method,g=goneSum(ds,budget),E=f5Base(ds,budget,method,g),D=d1State(ds,budget),i1=recInt(ds);
  const h=[];const R=simulate(E,budget,method,{hits:h,firstLess:g,int1:i1,first:D.mode==='covered'||D.att.length?null:monthEnd(ds,budget,method,undefined,E,g)});
  const nm=L=>(L||[]).filter(i=>ds[i]&&liveName(ds[i])).map(i=>ds[i].name);const first=H=>{for(const L of H){const x=nm(L);if(x.length)return x;}return [];};
  const m=E.reduce((a,d)=>a+dueMin(d),0),mL=E.reduce((a,d,i)=>a+dueMin(d,i1[i]),0),b=Math.round(budget);
  const live=ds.filter(d=>d.balance>.005),cuoSolo=live.length>0&&live.every(d=>d.type==='cuotas'),sale=S.budget-mins()>0&&live.length>1&&!cuoSolo;
  const td=targetDebt(),et=extraTarget();
  return {more0:more0(E,budget,g),more0L:g>0&&b>m+.005&&b-g<=mL+.005,g,m,mL,b,short:!!R.short,modo:D.mode,moreTo:moreTo(ds,budget,method).map(i=>ds[i].name),
    todo:first(h),desde2:first(h.slice(1)),mes1:nm(h[0]),sale,target:td?td.name:null,extra:et?et.name:null}}"""
async def main():
    casos = json.load(open(sys.argv[1], encoding='utf-8')); sal = sys.argv[2]; carpeta = sys.argv[3]
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        primero = next(iter(casos.values()))
        ctx, pg, errs = await C.abrir(b, primero, reloj=RELOJ, carpeta=carpeta, fijo=True)
        for k, est in casos.items():
            e = dict(est); e['lang'] = 'es'; e['theme'] = 'light'
            try:
                out[k] = await pg.evaluate(JS, json.dumps(e, ensure_ascii=False))
            except Exception as ex:
                out[k] = {'excepcion': str(ex)[:200]}
        out['_errores'] = errs
        await ctx.close(); await b.close()
    json.dump(out, open(sal, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
asyncio.run(main())
