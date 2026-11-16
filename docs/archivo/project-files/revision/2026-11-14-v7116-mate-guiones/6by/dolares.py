"""El umbral de 116-Q37 (pi + pf >= 1) en dólares: la hoja guarda el interés al céntimo (no redondea), así que lo que no cubre una N2 por menos
de $1 es interés real. Busca en una rejilla chica estados donde completar la fila N2 (con lo que pondría la hoja: interés = el pago) mueve «Terminás».
Se arma el estado en la página (S) y se llama planEndQ antes y después. Uso: APP=116|115 python3 dolares.py"""
import asyncio, json, os
import h
from playwright.async_api import async_playwright

APP = {'116': h.APP116, '115': h.APP115}.get(os.environ.get('APP', '116')) or os.path.abspath(os.environ['APP'])
JS = r"""(cfg)=>{const out=[];const cur=cfg.cur;
 for(const bal of cfg.bals)for(const gap of cfg.gaps)for(const bud of cfg.buds){
  const it=Math.round(bal*30/1200*100)/100, mn=Math.round((it-gap)*100)/100;
  S.cur=cur;S.method='snowball';S.budget=bud;
  S.debts=[{id:'d0',onb:false,name:'Tarjeta Roja',type:'card',balance:bal,apr:30,min:mn,due:15,ins:0},{id:'d1',onb:false,name:'Banco Azul',type:'card',balance:300*cfg.k,apr:24,min:15*cfg.k,due:15,ins:0}];
  S.payments=[{id:'p1',debt:'d1',date:'2026-10-05',total:15*cfg.k,interest:6*cfg.k,ins:0,extra:false}];S.debts[1].balance=291*cfg.k;
  const row=monthPayments().find(x=>x.d.id==='d0');if(!row||row.paid)continue;const a=Math.round(row.amount*100)/100;if(!(a<it))continue;
  const e0=planEndQ(S.debts,S.budget,S.method,plan(),monthPayments());
  const pe=PI=>({id:'p2',debt:'d0',date:'2026-10-14',total:a,interest:PI,ins:0,extra:false});
  const est=payInt(S.debts[0],a,0).field; S.payments.push(pe(est));
  const r1=monthPayments().find(x=>x.d.id==='d0');const e1=planEndQ(S.debts,S.budget,S.method,plan(),monthPayments());
  if(e0.m!==e1.m||cfg.todo)out.push({bal,gap,bud,it,mn,a,est,paid:!!(r1&&r1.paid),m0:e0.m,m1:e1.m,F0:e0.F&&e0.F.bal[0],F1:e1.F&&e1.F.bal[0]});
 }
 return out;}"""


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        ds = [h.deuda('d0', 'X', 'card', 1000, 30, 20), h.deuda('d1', 'Y', 'card', 300, 24, 15)]
        st = h.estado(ds, [], 40, 'snowball')
        st['cur'] = os.environ.get('CUR', '$')
        ctx, pg = await h.abrir(b, APP, st, '2026-10-14')
        K = float(os.environ.get('K', '1')); CUR = os.environ.get('CUR', '$')
        cfg = dict(cur=CUR, k=K, bals=[round((900 + 7 * k) * K, 2) for k in range(30)], gaps=[0.2, 0.5, 0.9], buds=[round(x * K) for x in (38, 40, 45, 52, 60, 75)], todo=False)
        r = await pg.evaluate(JS, cfg)
        cfg2 = dict(cfg, todo=True, bals=[963*K], gaps=[0.2], buds=[round(60*K)])
        r2 = await pg.evaluate(JS, cfg2)
        n = len(cfg['bals']) * len(cfg['gaps']) * len(cfg['buds'])
        print(json.dumps(dict(app=APP, estados=n, se_mueve=len(r), ejemplos=r[:6], ejemplo_fijo=r2, errores=pg.errs), ensure_ascii=False))
        await ctx.close()
        await b.close()

asyncio.run(main())
