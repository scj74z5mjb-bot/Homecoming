# Revisión de la fecha quieta en «Tu lista» y «Se va primero» (spec 6w.12.1 y 6w.12.2), v7.82 cf5da032 contra fca724d8.
# Solo lee. Corre la app con el estado escrito a mano y mira, antes y después de cada pago:
#   tlData().live (id, mes, corrimiento), las filas que se ven en «Tu lista», la cajita «Se va primero» de Hoy,
#   «Terminás» (planEndQ), la deuda y el mes del paso 5 (la misma expresión del código, y el texto real del paso 5).
# Después, un barrido al azar dentro de la página (sin pintar): Q1 (¿falta una deuda viva en el plan quieto?),
# la última fila contra «Terminás», la primera fila contra el paso 5 y si las fechas saltan al anotar el monto exacto de una fila.
# Uso: CHROME=... PRUEBAS=<carpeta pruebas> python fecha_quieta.py <carpeta-de-la-app> <salida.json>
import asyncio, copy, json, os, sys
PRUEBAS = os.environ['PRUEBAS']
sys.path.insert(0, os.path.join(PRUEBAS, 'v765')); sys.path.insert(0, os.path.join(PRUEBAS, 'v764')); sys.path.insert(0, os.path.join(PRUEBAS, 'lista6l'))
from _v765 import deuda, pago, estado, a_pestana, esperar  # noqa: E402
from _v764 import hacer_nueva, CHROME, FUENTE  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

SALIDA = sys.argv[2]
N_AZAR = int(os.environ.get('N_AZAR', '600'))

# Lo que se calcula: la lista, «Terminás» y el paso 5 (la expresión de la línea del paso 5 con W = las deudas guardadas y mp = monthPayments()).
LEE = r"""()=>{const o={};const T=tlData();o.tl=T?T.live.map(x=>[x.d.id,x.m,x.sh,x.left]):null;o.tachadas=T?T.paid.map(x=>x.d.id):null;
 const P=plan(),mp=monthPayments();o.plan_hoy=P.ok?Object.fromEntries(S.debts.map(d=>[d.id,P.payoff[d.id]||0])):null;o.hechas=S.debts.filter(d=>monthDone(d,mp)).map(d=>d.id);
 if(P.ok){const e=planEndQ(S.debts,S.budget,S.method,P,mp);o.termina={m:e.m,sh:e.sh,q:e.q,txt:monthShort(e.m,e.sh)};o.quieto=e.q?Object.fromEntries(S.debts.map(d=>[d.id,e.R.payoff[d.id]||0])):null;}
 const W=S.debts.map(d=>({...d})),R=simulate(W,S.budget,S.method);
 if(R.ok){const f=firstToFall(W,R,S.method),e5=planEndQ(W,S.budget,S.method,R,mp,{}),Z=e5.q?e5.E:W,RZ=e5.q?e5.R:R;
  const fz=(e5.q&&firstToFall(Z.filter((x,i)=>liveName(W[i])),RZ,S.method))||(f&&liveName(f)?f:firstToFall(W.filter(liveName),R,S.method))||f;
  o.paso5=fz?{id:fz.id,m:e5.q?RZ.payoff[fz.id]:R.payoff[fz.id]+(monthDone(fz,mp)?1:0),q:e5.q}:null;}
 o.saldos=S.debts.map(d=>[d.id,d.balance]);return o}"""

VISTO_PROG = r"""()=>{const n=s=>String(s||'').replace(/\s+/g,' ').trim();return [...document.querySelectorAll('#tuLista .tl-row')].map(r=>n(r.innerText))}"""
VISTO_HOY = r"""()=>{const n=s=>String(s||'').replace(/\s+/g,' ').trim();const b=document.querySelector('[data-scroll="tuLista"]');return b?n(b.innerText):null}"""
PASO5 = r"""()=>{try{closeSheet&&closeSheet(true)}catch(e){}wizOpen();wiz.step=5;render();const n=s=>String(s||'').replace(/\s+/g,' ').trim();const z=document.querySelector('.wz-zero .wz-k');return {zero:z?n(z.textContent):null}}"""

# El pago como la hoja «Ya pagué»: el monto (el de la fila, uno escrito, o el de la fila más algo), el interés que la hoja propone (payInt) y la póliza que falta (insLeft).
PAGAR = r"""([id,tot,all,mas,frac])=>{const x=monthPayments().find(r=>r.d.id===id),d=S.debts.find(z=>z.id===id),ym=localISO().slice(0,7);
  let T=tot==null?Math.round(x.amount):tot;if(frac)T=Math.round(T*frac);if(mas)T+=mas;const ins=d.type==='loan'?insLeft(d,ym):0;
  const pi=payInt(d,T,ins,ym);payCommit(id,T,pi.field,ins,localISO(),!!all);return {id,T,interes:pi.field,ins}}"""


def base_estado(debts, payments=(), **k):
    return estado(debts, list(payments), fund={'balance': 0, 'monthly': 0}, name='Ana', nameAsked=True, **k)


def casos(ej):
    C = {}
    # A y B: los datos de ejemplo (tres deudas, una con póliza). Se paga cada fila en orden, a mitad del mes.
    C['ejemplo_bola'] = (copy.deepcopy(ej), [('d1', None, 0, 0, 0), ('d2', None, 0, 0, 0), ('d3', None, 0, 0, 0)])
    e = copy.deepcopy(ej); e['method'] = 'avalanche'
    C['ejemplo_avalancha'] = (e, [('d1', None, 0, 0, 0), ('d2', None, 0, 0, 0), ('d3', None, 0, 0, 0)])
    # C: con avalancha, una compra a cuotas termina primero aunque va al final del orden del plan.
    C['cuotas_primero_avalancha'] = (base_estado([deuda('a', 'Tarjeta A', 'card', 300000, 15000, 5, apr=36), deuda('b', 'Préstamo B', 'loan', 500000, 25000, 15, apr=20),
                                                  deuda('t', 'Tele', 'cuotas', 60000, 15000, 10)], budget=80000, method='avalanche'), [('t', None, 0, 0, 0), ('a', None, 0, 0, 0)])
    # D: empate de mes. Hoy Y queda más pequeña que X al pagarle de más; en la base del mes (lo que usa el paso 5) X sigue más pequeña.
    C['empate_bola'] = (base_estado([deuda('x', 'Préstamo X', 'loan', 60000, 20000, 5, apr=0), deuda('y', 'Préstamo Y', 'loan', 90000, 30000, 10, apr=0)], budget=50000),
                        [('y', 40000, 0, 0, 0)])
    # D2: el mismo empate sin pagar de más: Y paga su fila exacta (30,000) y queda en 60,000 = X.
    C['empate_bola_exacto'] = (base_estado([deuda('x', 'Préstamo X', 'loan', 60000, 20000, 5, apr=0), deuda('y', 'Préstamo Y', 'loan', 90000, 30000, 10, apr=0)], budget=50000),
                               [('y', None, 0, 0, 0)])
    # D3: empate que se da vuelta pagando solo la fila exacta: Y ₡65,000 (cuota ₡30,000) queda en ₡35,000 hoy, menos que X; en la base sigue en ₡65,000.
    C['empate_bola_fila'] = (base_estado([deuda('x', 'Préstamo X', 'loan', 60000, 20000, 5, apr=0), deuda('y', 'Préstamo Y', 'loan', 65000, 30000, 10, apr=0)], budget=50000),
                             [('y', None, 0, 0, 0)])
    # E: una deuda quitada con un pago de este mes (8d.1: sale del pago del mes 1).
    e = base_estado([deuda('a', 'Tarjeta A', 'card', 200000, 10000, 5, apr=36), deuda('b', 'Préstamo B', 'loan', 300000, 15000, 15, apr=20)])
    g = pago('g1', 'z', '2026-10-01', 95000); g['name'] = 'Visa vieja'; e['payments'] = [g]
    C['quitada'] = (e, [('a', None, 0, 0, 0)])
    # F: D1 cubierto (sin fecha quieta: q = false). Se paga la compra a cuotas.
    e = base_estado([deuda('a', 'Tarjeta A', 'card', 200000, 10000, 5, apr=36), deuda('t', 'Tele', 'cuotas', 60000, 10000, 10)])
    pp = pago('pre1', 'onb1', '2026-10-01', 95000); pp['pre'] = 1; pp['name'] = 'Todas mis deudas'; e['payments'] = [pp]
    C['cubierto_sin_q'] = (e, [('t', None, 0, 0, 0)])
    # G: una deuda queda en ₡0 este mes (pago entero) y la otra sigue.
    C['cero_este_mes'] = (base_estado([deuda('a', 'Tarjeta A', 'card', 30000, 5000, 5, apr=36), deuda('b', 'Préstamo B', 'loan', 400000, 20000, 15, apr=20)], budget=60000),
                          [('a', 30900, 1, 0, 0)])
    # H: pago a medias (P6) y después lo que falta.
    C['a_medias'] = (base_estado([deuda('a', 'Tarjeta A', 'card', 200000, 10000, 5, apr=36), deuda('b', 'Préstamo B', 'loan', 300000, 15000, 15, apr=20)]),
                     [('a', None, 0, 0, 0.5), ('a', None, 0, 0, 0)])
    # I: pago de más (F5 A: cuenta como plata extra; la fecha puede adelantarse con razón).
    C['de_mas'] = (base_estado([deuda('a', 'Tarjeta A', 'card', 200000, 10000, 5, apr=36), deuda('b', 'Préstamo B', 'loan', 300000, 15000, 15, apr=20)]),
                   [('a', None, 0, 50000, 0)])
    # J: sin fecha quieta por D1 asignado (el pago «Todas mis deudas» de la bienvenida va a X): X queda hecha este mes y su fecha corre un mes;
    # X e Y terminan el mismo mes en el plan de hoy.
    e = base_estado([deuda('x', 'Préstamo X', 'loan', 60000, 20000, 5, apr=0), deuda('y', 'Préstamo Y', 'loan', 60000, 20000, 10, apr=0)], budget=40000)
    pp = pago('pre1', 'onb1', '2026-10-01', 20000); pp['pre'] = 1; pp['to'] = 'x'; pp['name'] = 'Todas mis deudas'; e['payments'] = [pp]
    C['d1_asignado_empate'] = (e, [])
    SOLO = os.environ.get('SOLO')
    return {k: v for k, v in C.items() if not SOLO or k in SOLO.split(',')}


AZAR = r"""([seed,N])=>{let s=seed>>>0;const rnd=()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return s/4294967296;},pick=a=>a[Math.floor(rnd()*a.length)],ri=(a,b)=>a+Math.floor(rnd()*(b-a+1));
 const S0=JSON.parse(JSON.stringify(S)),ym=localISO().slice(0,7),hoy=localISO();
 const snap=()=>{const T=tlData();return T?T.live.map(x=>[x.d.id,x.m+x.sh]):[]};
 const p5=()=>{const W=S.debts.map(d=>({...d})),R=simulate(W,S.budget,S.method);if(!R.ok)return null;const mp=monthPayments(),f=firstToFall(W,R,S.method),e5=planEndQ(W,S.budget,S.method,R,mp,{}),Z=e5.q?e5.E:W,RZ=e5.q?e5.R:R;
   const fz=(e5.q&&firstToFall(Z.filter((x,i)=>liveName(W[i])),RZ,S.method))||(f&&liveName(f)?f:firstToFall(W.filter(liveName),R,S.method))||f;return fz?{id:fz.id,m:e5.q?RZ.payoff[fz.id]:R.payoff[fz.id]+(monthDone(fz,mp)?1:0)}:null};
 const pay=(d,T,all)=>{const ins=d.type==='loan'?insLeft(d,ym):0,pi=payInt(d,T,ins,ym),i=pi.field,pr=T-i-ins,k=Math.min(pr,d.balance);if(pr<0)return false;
   S.payments.push({id:'r'+Math.floor(rnd()*1e9),debt:d.id,date:hoy,total:T,interest:cents(i+pr-k),ins,...(all?{all:1}:{})});d.balance=cents(Math.max(0,d.balance-k));return true;};
 const mk=()=>{const n=ri(2,4),ds=[];for(let j=0;j<n;j++){const ty=pick(['card','card','loan','loan','cuotas']);let bal,apr,min;
    if(ty==='cuotas'){const k=ri(2,10),c=ri(2,40)*1000;bal=c*ri(1,k);min=c;apr=0;}else{bal=pick([ri(5,40),ri(40,300),ri(300,900)])*1000+pick([0,0,0,ri(1,999)]);apr=ty==='card'?pick([24,30,36,36,45,52]):pick([0,8,12,18,18,24]);min=ty==='card'?Math.max(2000,Math.round(bal*pick([.03,.05,.08])/100)*100):Math.max(3000,Math.round(bal/pick([6,12,24,36])/100)*100);}
    ds.push({id:'d'+j,onb:false,name:'Deuda '+j,type:ty,balance:bal,apr,min,due:ri(1,28),ins:ty==='loan'&&rnd()<.25?ri(1,20)*1000:0});}
   const mins=ds.reduce((a,d)=>a+d.min+(d.ins||0),0);return {debts:ds,budget:mins+pick([0,0,2000,10000,30000,80000,200000]),method:pick(['snowball','avalanche'])};};
 const out={n:0,q:0,viejo:0,no_ok:0,falta_en_E:[],ultima_vs_termina:[],primera_vs_paso5_mes:[],primera_vs_paso5_empate:[],salto:[],salto_n:0,pagos_probados:0,errores:[],orden_mal:[]};
 for(let c=0;c<N;c++){try{
   const g=mk();S=JSON.parse(JSON.stringify(S0));S.debts=g.debts;S.budget=g.budget;S.method=g.method;S.payments=[];
   if(rnd()<.2)S.payments.push({id:'gq',debt:'zz',date:ym+'-01',total:ri(5,120)*1000,interest:0,ins:0,name:'Vieja'});
   // pagos de este mes, uno por deuda al azar: nada, la fila exacta, a medias, de más, o entera
   for(const d of S.debts){const r=rnd();const x=monthPayments().find(z=>z.d.id===d.id);if(!x||!(x.amount>0))continue;
     if(r<.35)continue;else if(r<.6)pay(d,Math.round(x.amount));else if(r<.72)pay(d,Math.round(x.amount/2));else if(r<.86)pay(d,Math.round(x.amount)+ri(1,60)*1000);else pay(d,Math.ceil(d.balance+d.balance*d.apr/1200)+(d.type==='loan'?insLeft(d,ym):0),1);}
   const P=plan();if(!P.ok){out.no_ok++;continue;}out.n++;const mp=monthPayments(),e=planEndQ(S.debts,S.budget,S.method,P,mp),T=tlData();
   if(e.q)out.q++;else out.viejo++;
   const live=T.live,caso=()=>({debts:S.debts.map(d=>[d.id,d.type,d.balance,d.apr,d.min,d.ins]),budget:S.budget,method:S.method,pagos:S.payments.map(p=>[p.debt,p.total,p.interest,p.ins,p.all||0])});
   if(e.q){const miss=live.filter(x=>!(e.R.payoff[x.d.id]>0)).map(x=>x.d.id);if(miss.length&&out.falta_en_E.length<5)out.falta_en_E.push({miss,caso:caso()});if(miss.length)out.falta_en_E_n=(out.falta_en_E_n||0)+1;}
   for(let j=1;j<live.length;j++){const a=live[j-1],b=live[j],ka=a.m>0?a.m+a.sh:1e9,kb=b.m>0?b.m+b.sh:1e9;if(ka>kb){out.orden_mal.push(caso());break;}}
   const conMes=live.filter(x=>x.m>0);if(conMes.length&&conMes.length===live.length){const mx=Math.max(...conMes.map(x=>x.m+x.sh));if(mx!==e.m+e.sh){out.ultima_vs_termina_n=(out.ultima_vs_termina_n||0)+1;if(out.ultima_vs_termina.length<6)out.ultima_vs_termina.push({q:e.q,ultima:mx,termina:e.m+e.sh,caso:caso()});}}
   const f5=p5(),f0=live[0];if(f5&&f0){if(f5.id!==f0.d.id){const k={q:e.q,lista:[f0.d.id,f0.m+f0.sh],paso5:[f5.id,f5.m],lista_toda:live.map(x=>[x.d.id,x.m+x.sh]),caso:caso()};
      if(f5.m===f0.m+f0.sh){out.empate_n=(out.empate_n||0)+1;if(out.primera_vs_paso5_empate.length<6)out.primera_vs_paso5_empate.push(k);}else{out.mes_n=(out.mes_n||0)+1;if(out.primera_vs_paso5_mes.length<6)out.primera_vs_paso5_mes.push(k);}}
     else if(f5.m!==f0.m+f0.sh){out.misma_deuda_otro_mes_n=(out.misma_deuda_otro_mes_n||0)+1;}}
   // ¿salta la fecha al anotar el monto exacto de una fila que falta? (lo que pide «Fecha quieta»)
   const A=snap(),SJ=JSON.stringify(S);
   for(const x of monthPayments()){if(x.paid||!(x.amount>0)||x.d.gone)continue;const d=S.debts.find(z=>z.id===x.d.id);if(!d||!liveName(d))continue;
     out.pagos_probados++;const qAntes=e.q;pay(d,Math.round(x.amount));const P2=plan();const e2=P2.ok?planEndQ(S.debts,S.budget,S.method,P2,monthPayments()):null;const B=snap();
     const mov=A.filter(([id,m])=>{const y=B.find(z=>z[0]===id);return y&&y[1]!==m;});
     if(mov.length){out.salto_n++;const k={pagada:d.id,q_antes:qAntes,q_despues:e2&&e2.q,antes:A,despues:B,caso:JSON.parse(SJ)};k.caso={debts:k.caso.debts.map(d=>[d.id,d.type,d.balance,d.apr,d.min,d.ins]),budget:k.caso.budget,method:k.caso.method,pagos:k.caso.payments.map(p=>[p.debt,p.total,p.interest,p.ins,p.all||0])};
       (out['salto_'+(qAntes&&e2&&e2.q?'qq':'otro')]=(out['salto_'+(qAntes&&e2&&e2.q?'qq':'otro')]||0)+1);if(out.salto.length<8)out.salto.push(k);}
     S=JSON.parse(SJ);}
 }catch(err){out.errores.push(String(err&&err.message||err).slice(0,200));}}
 S=S0;return out}"""


async def leer(pg):
    o = await pg.evaluate(LEE)
    await a_pestana(pg, 'progress'); o['visto_lista'] = await pg.evaluate(VISTO_PROG)
    await a_pestana(pg, 'today'); o['visto_hoy'] = await pg.evaluate(VISTO_HOY)
    return o


async def paso5_real(nueva, S):
    ctx, pg, errs = await nueva(390, 844, est=copy.deepcopy(S))
    try:
        r = await pg.evaluate(PASO5); await esperar(pg, 400)
    except Exception as ex:  # noqa: BLE001
        r = 'ERR ' + str(ex)[:200]
    await ctx.close()
    return r, errs


async def main():
    R = {'app': os.path.basename(os.path.abspath(FUENTE))}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        nueva = hacer_nueva(b)
        ctx, pg, errs = await nueva(390, 844, est=base_estado([]))
        ej = await pg.evaluate("()=>JSON.parse(JSON.stringify(sample()))")
        await ctx.close()
        e = base_estado([]); e.update(ej); e.update({'onboarded': True, 'toured': True, 'nameAsked': True, 'name': 'Ana', 'theme': 'light', 'planDone': True})
        for nombre, (est, pagos) in casos(e).items():
            ctx, pg, errs = await nueva(390, 844, est=copy.deepcopy(est))
            pasos = []
            o = await leer(pg); o['paso'] = 'antes'
            S = await pg.evaluate("()=>JSON.parse(JSON.stringify(S))"); o['paso5_real'], e5 = await paso5_real(nueva, S); errs += e5
            pasos.append(o)
            for (i, tot, all_, mas, frac) in pagos:
                h = await pg.evaluate(PAGAR, [i, tot, all_, mas, frac]); await esperar(pg, 700)
                o = await leer(pg); o['paso'] = h
                S = await pg.evaluate("()=>JSON.parse(JSON.stringify(S))"); o['paso5_real'], e5 = await paso5_real(nueva, S); errs += e5
                pasos.append(o)
            R[nombre] = {'pasos': pasos, 'errores': errs}
            await ctx.close()
        if N_AZAR:
            ctx, pg, errs = await nueva(390, 844, est=base_estado([deuda('a', 'A', 'card', 1000, 100, 5)]))
            R['azar'] = await pg.evaluate(AZAR, [int(os.environ.get('SEMILLA', '7')), N_AZAR])
            R['azar']['errores_consola'] = errs
            await ctx.close()
        await b.close()
    json.dump(R, open(SALIDA, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('listo', SALIDA)

asyncio.run(main())
