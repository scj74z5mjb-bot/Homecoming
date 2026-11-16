"""Area 1 · un caso realista del «no termina» falso: préstamo con «No la sé» (la app supone 36,48 %) cuya cuota real queda bajo ese interés,
y una tarjeta. Mes a mes con aritmética simple (independiente de mathcheck y de la app) y lo que dice simulate().
Uso: CHROME=... python3 nunca_ejemplo.py -> nunca_ejemplo.log"""
import asyncio, json, os
from playwright.async_api import async_playwright
W=os.path.dirname(os.path.abspath(__file__)); APP='file://'+os.path.join(W,'app','index.html'); CHROME=os.environ.get('CHROME')
DS=[{'id':'p','name':'Préstamo (No la sé)','type':'loan','balance':3000000,'apr':36.48,'min':80000,'due':10,'ins':0,'aprUnknown':True,'aprAssumed':True},
    {'id':'t','name':'Microcrédito','type':'loan','balance':800000,'apr':51.51,'min':40000,'due':20,'ins':0}]
def plano(ds,budget,method,maxm=1200):
    """Aritmética simple: interés = saldo×tasa/1200 al céntimo; primero cada mínimo (sin pasar del saldo); lo que sobra a una deuda (bola de nieve: la de menor saldo; avalancha: la de mayor tasa)."""
    b=[d['balance'] for d in ds]; tot_int=0; hist=[]
    for m in range(1,maxm+1):
        for i,d in enumerate(ds):
            it=round(b[i]*d['apr']/1200+1e-9,2); b[i]=round(b[i]+it,2); tot_int+=it
        pot=budget
        for i,d in enumerate(ds):
            p=min(b[i],d['min'],pot); b[i]=round(b[i]-p,2); pot=round(pot-p,2)
        live=[i for i in range(len(ds)) if b[i]>.005]
        live.sort(key=(lambda i:b[i]) if method=='snowball' else (lambda i:(-ds[i]['apr'],b[i])))
        for i in live:
            p=min(pot,b[i]); b[i]=round(b[i]-p,2); pot=round(pot-p,2)
        hist.append(round(sum(b)))
        if sum(b)<=.005: return m,round(tot_int),hist
    return None,round(tot_int),hist
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path=CHROME); pg=await br.new_page(); await pg.goto(APP); await pg.wait_for_timeout(500)
        mins=sum(d['min'] for d in DS)
        print('mínimos',mins,'interés del mes 1',sum(d['balance']*d['apr']/1200 for d in DS))
        for extra in (0,1000,2000,3000,4000,5000,5540,6000):
            bud=mins+extra
            app=await pg.evaluate("([d,b])=>['snowball','avalanche'].map(m=>{const R=simulate(d,b,m);return [m,!!R.ok,!!R.short,R.ok?R.months:null,Math.round(R.interest)]})",[DS,bud])
            ref={m:plano(DS,bud,m) for m in ('snowball','avalanche')}
            print(json.dumps({'pago':bud,'lo_de_mas':extra,'app':app,'aritmetica':{m:{'meses':v[0],'intereses':v[1],'total_meses_1a12':v[2][:12]} for m,v in ref.items()}},ensure_ascii=False))
        # lo que pediría el paso 2 de Armá tu plan (misma búsqueda que wizNeed: lo de más mínimo para que los dos caminos den ok, hacia arriba a mil)
        need=await pg.evaluate("""(d)=>{const m=d.reduce((a,x)=>a+dueMin(x),0),ok=b=>simulate(d,m+b,'snowball').ok&&simulate(d,m+b,'avalanche').ok;if(ok(0))return 0;let lo=0,hi=1000;for(let i=0;i<40&&!ok(hi);i++)hi*=2;
          for(let i=0;i<60&&hi-lo>1;i++){const mid=(lo+hi)/2;if(ok(mid))hi=mid;else lo=mid;}let need=Math.ceil(hi/1000)*1000;if(need-1000>0&&ok(need-1000))need-=1000;return need;}""",DS)
        print('need_de_la_app (wz2_need «Con {need} al mes ya empieza a bajar.»):',need)
        await br.close()
asyncio.run(main())
