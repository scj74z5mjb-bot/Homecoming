# Ronda 5 (H8): ¿la plata extra a otra deuda, después de pagar la fila de la deuda del mes, hace que «Cuánto va a cada deuda» pida más que el pago del mes?
# Estados al azar dentro de la app (sin recargar). Por caso: plan sin pagos; se paga la fila de la deuda del mes (pago normal, día 5);
# a veces también las otras filas; después «Me cayó plata extra» (día 8) a otra deuda. Se compara la suma de las filas con el pago del mes,
# con la plata extra y sin ella. Uso: CHROME=... APP=... SEMILLA=1 N=2000 python3 extra_cambia.py
import asyncio, os, sys, json, importlib.util
sys.argv = sys.argv[:1]; os.environ.setdefault('MODO', 'cero')
s = importlib.util.spec_from_file_location('ca', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'centimos_azar.py')); C = importlib.util.module_from_spec(s)
exec(compile(open(s.origin, encoding='utf8').read().replace('asyncio.run(main())', ''), s.origin, 'exec'), C.__dict__)
X = next(x for x in json.load(open(os.environ['ARCH'])) if x['k'] == 97); BASE = X['est']
JS = r"""([seed,N])=>{let a=seed>>>0;const R=()=>{a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296;};
 const ri=(x,y)=>x+Math.floor(R()*(y-x+1)),ch=L=>L[Math.floor(R()*L.length)],nm=['Tarjeta Roja','Banco Azul','Moto Verde','Casa Gris'];
 const sum=rows=>rows.reduce((t,x)=>t+(x.paid?x.amount:x.amount+(x.part||0)),0);
 const out={casos:0,sobre:0,sobre_sin_extra:0,sobre_por_extra:0,a_sugerida:0,sobre_sugerida:0,ej:[],ej_av:[],ej_sug:[],por_metodo:{snowball:[0,0],avalanche:[0,0]}};
 for(let k=0;k<N;k++){const n=ri(2,4),met=R()<0.7?'snowball':'avalanche';
  const ds=[...Array(n)].map((_,i)=>{const b=ri(30,700)*1000;return{id:'d'+i,onb:false,name:nm[i],type:ch(['card','loan']),balance:b,apr:ch([0,12,18,24,30,36,36.48]),min:Math.max(5000,Math.round(b*0.03/1000)*1000),due:15,ins:0};});
  S.debts=ds;S.payments=[];S.method=met;S.budget=ds.reduce((t,d)=>t+dueMin(d),0)+ch([5000,20000,60000,120000,250000]);
  let rows=monthPayments();if(!rows.length)continue;const tg=rows.reduce((b,x)=>x.amount-dueMin(x.d)>b.amount-dueMin(b.d)?x:b,rows[0]);
  const pay=(x,day)=>{const d=S.debts.find(y=>y.id===x.d.id),it=estInterest(d.balance,d.apr,'₡'),tot=Math.min(x.amount,Math.ceil(d.balance+it));S.payments.push({id:'r'+d.id,debt:d.id,date:'2026-10-0'+day,total:tot,interest:Math.min(it,tot),ins:0,extra:false});d.balance=cents(Math.max(0,d.balance-Math.max(0,tot-it)));};
  pay(tg,5);const otras=R()<0.5;if(otras)rows.filter(x=>x!==tg).forEach(x=>pay(x,5));
  const cand=S.debts.filter(d=>d.id!==tg.d.id&&d.balance>.005);if(!cand.length)continue;
  const sug=R()<0.3,et=typeof extraTarget==="function"?extraTarget():targetDebt(),d=sug&&et?et:ch(cand);if(!(d.balance>1000))continue;const X=Math.min(Math.round(d.balance)-1,ri(5,400)*1000);if(X<=0)continue;
  const B=Math.round(S.budget);const s0=sum(monthPayments());
  S.payments.push({id:'x'+d.id,debt:d.id,date:'2026-10-08',total:X,interest:0,ins:0,extra:true});const bal0=d.balance;d.balance=cents(d.balance-X);
  const r1=monthPayments(),s1=sum(r1);out.casos++;out.por_metodo[met][0]++;if(sug&&et&&d===et)out.a_sugerida++;
  if(s0>B+1)out.sobre_sin_extra++;if(s1>B+1)out.sobre++;
  if(s1>B+1&&s0<=B+1){out.sobre_por_extra++;out.por_metodo[met][1]++;if(sug&&et&&d===et)out.sobre_sugerida++;
   const E={k,met,B,s0,s1,otras,sug:!!(sug&&et&&d===et),extra_a:d.name,X,bal_antes:bal0,meta:tg.d.name,deudas:S.debts.map(y=>[y.name,y.balance,y.apr,y.min]),filas0:rows.map(x=>[x.d.name,x.amount]),filas:r1.map(x=>[x.d.name,x.amount,x.part||0,!!x.paid])};if(met==='avalanche'&&out.ej_av.length<3)out.ej_av.push(E);if(E.sug&&out.ej_sug.length<3)out.ej_sug.push(E);
   if(out.ej.length<6)out.ej.push({k,met,B,s0,s1,otras,extra_a:d.name,X,meta:tg.d.name,deudas:S.debts.map(y=>[y.name,y.balance,y.apr]),filas:r1.map(x=>[x.d.name,x.amount,x.part||0,!!x.paid])});}
 }return out;}"""
async def main():
    base, key = C.servir(C.APP)
    async with C.async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica'); pg = await ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.clock.install(time=C.HOY + 'T10:00:00-06:00'); await pg.goto(base + '/manifest.webmanifest')
        await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [key, json.dumps(BASE)]); await pg.goto(base + '/index.html'); await pg.wait_for_timeout(450)
        o = await pg.evaluate(JS, [int(os.environ.get('SEMILLA', '1')), int(os.environ.get('N', '2000'))]); o['errs'] = errs[:3]
        print(json.dumps(o, ensure_ascii=False, indent=1)); await b.close()
asyncio.run(main())
