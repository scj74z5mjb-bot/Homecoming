"""lote_ref.py · referencia de H3 (como la de k064_nombres.py, sin la interfaz): el final del mes 1 de planEndQ (8e.1 B), de ahí simulate,
y la primera lista con alguna deuda que pasa liveName. Se compara con moreTo, targetDebt y extraTarget en los estados con more0."""
import asyncio, json, sys
sys.path.insert(0, '<revisor>/v116/tree/pruebas/v7116')
import _c116 as C
from playwright.async_api import async_playwright
JS = r"""(v)=>{localStorage.setItem(KEY,v);load();const ds=S.debts,g=goneSum(ds,S.budget),E=f5Base(ds,S.budget,S.method,g);if(!more0(E,S.budget,g))return {more0:false};
  const e=planEndQ(ds,S.budget,S.method,plan(),monthPayments());if(!e||!e.q||!e.F)return {more0:true,q:false};
  const d2=ds.map((d,i)=>{const x={...d,balance:Math.max(0,e.F.bal[i])};delete x.xc;return x;}),h=[];simulate(d2,S.budget,S.method,{hits:h});
  let ref=[];for(const L of h){const nm=L.filter(i=>ds[i]&&liveName(ds[i]));if(nm.length){ref=nm.map(i=>ds[i].name);break;}}
  const t=targetDebt(),x=extraTarget(),live=ds.filter(d=>d.balance>.005);return {more0:true,q:true,ref,moreTo:moreTo(ds,S.budget,S.method).map(i=>ds[i].name),target:t?t.name:null,extra:x?x.name:null,
  sale:S.budget-mins()>0&&live.length>1&&!live.every(d=>d.type==='cuotas')}}"""
async def main():
    casos = json.load(open(sys.argv[1], encoding='utf-8')); carpeta = sys.argv[2]; out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        ctx, pg, errs = await C.abrir(b, next(iter(casos.values())), reloj='2026-10-14T10:00:00-06:00', carpeta=carpeta, fijo=True)
        for k, est in casos.items():
            e = dict(est); e['lang'] = 'es'; e['theme'] = 'light'
            out[k] = await pg.evaluate(JS, json.dumps(e, ensure_ascii=False))
        await ctx.close(); await b.close()
    m = {k: r for k, r in out.items() if r['more0']}
    malos = {k: r for k, r in m.items() if not r.get('q') or (r['ref'] and (r['target'] != r['ref'][0] or r['extra'] != r['ref'][0] or (r['sale'] and r['moreTo'] != r['ref']))) or (not r['ref'] and r['moreTo'])}
    print(json.dumps({'estados': len(out), 'more0': len(m), 'no_cuadran': malos, 'errores': errs[:3]}, ensure_ascii=False, indent=1))
asyncio.run(main())
