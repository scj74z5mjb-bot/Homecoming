# Revisión de 6ad.2 (v7.87, borrador): ¿prender o apagar el PRO cambia «Lo que te queda» o la quincena? Solo lee.
# Para cada estado al azar (salario, lo básico, deudas, ahorro, día de pago, quincena, gastos dentro y fuera del período, grupos válidos o no)
# dibuja Tu plata y Hoy con el PRO prendido y apagado, y lee los números de la pantalla y de las funciones. Compara:
#  (1) prendido contra apagado (el invariante de 6ad.2);
#  (2) cada número contra el modelo de 6ad.2 (modelo_6ad.py, escrito desde el spec);
#  (3) «Lo que te queda» contra la suma de las dos cajitas de la quincena (la frase «así cuadran» de 6ad.2).
# Uso: CHROME=... PRUEBAS=<carpeta pruebas> python toggle.py <carpeta-de-la-app> <salida.json>
import asyncio, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); PRUEBAS = os.environ['PRUEBAS']
sys.path.insert(0, AQUI); sys.path.insert(0, os.path.join(PRUEBAS, 'v765')); sys.path.insert(0, os.path.join(PRUEBAS, 'v764')); sys.path.insert(0, os.path.join(PRUEBAS, 'lista6l'))
from _v765 import deuda, estado  # noqa: E402
from _v764 import hacer_nueva, CHROME, FUENTE  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402
from modelo_6ad import modelo  # noqa: E402

SALIDA = sys.argv[2]
N = int(os.environ.get('N_ESTADOS', '120'))
RELOJES = ['2026-10-02T10:00:00-06:00', '2026-10-15T10:00:00-06:00', '2026-10-16T10:00:00-06:00', '2026-10-24T10:00:00-06:00', '2026-10-31T10:00:00-06:00']

GEN = r"""([seed,k])=>{let s=(seed*7919+k*104729)>>>0;const rnd=()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return s/4294967296;},pick=a=>a[Math.floor(rnd()*a.length)],ri=(a,b)=>a+Math.floor(rnd()*(b-a+1));
 const hoy=localISO(),T=new Date(hoy+'T12:00:00'),day=n=>{const d=new Date(T);d.setDate(d.getDate()-n);return localISO(d);};
 const salary=pick([0,600000,900000,1300000,2500000]),ess=pick([0,150000,400000,800000,800001,1200000]),payday=pick([1,15,16,24,30,31]);
 const nd=ri(0,3),debts=[];for(let j=0;j<nd;j++){const bal=ri(20,900)*1000;debts.push({id:'d'+j,onb:false,name:'Deuda '+j,type:pick(['card','loan']),balance:bal,apr:pick([0,24,36]),min:Math.max(2000,Math.round(bal*.05)),due:ri(1,28),ins:0});}
 const mins=debts.reduce((a,d)=>a+d.min,0),budget=mins+pick([0,20000,100000]),fund=pick([0,0,25000,60000]);
 const ids=['casa','comida','pasajes','familia','gustos'],K=[...ids,'otros'];
 const ng=pick([0,1,3,6,10]),g=[];for(let j=0;j<ng;j++){const k=pick(rnd()<.25?['otros']:K),a=pick([ri(1,9)*1000,ri(10,90)*1000,ri(100,600)*1000,ri(1,999)]);g.push({id:'x'+j,d:day(ri(0,45)),a,k,g:k==='otros'?'q':'b',m:'',src:pick(['mano','pegado'])});}
 let grp=null;const gv=rnd();if(gv<.6&&ess>0){const w=ids.map(()=>ri(0,10)),W=w.reduce((a,b)=>a+b,0)||1;let left=ess;grp=ids.map((id,i)=>{const a=i<4?Math.floor(ess*w[i]/W):left;left-=a;return {id,n:'',a,c:['dorado','verde','celeste','rosado','violeta'][i]};});}
 else if(gv<.8){grp=ids.map((id,i)=>({id,n:'',a:pick([0,100000,200000]),c:['dorado','verde','celeste','rosado','violeta'][i]}));}
 const qon=rnd()<.6,qa=salary>0?pick([Math.round(salary/2),Math.round(salary*.4),ri(1,salary-1)]):0;
 return {salary,essentials:ess,payday,debts,budget,fund,pro:{g,q:{on:qon&&qa>0,a:qa},...(grp?{grp}:{})}};}"""

PONER = r"""(g)=>{closeSheet(true);S.salary=g.salary;S.essentials=g.essentials;S.payday=g.payday;S.debts=g.debts;S.payments=[];S.budget=g.budget;S.fund={balance:0,monthly:g.fund};S.yearly=[];
  S.pro=JSON.parse(JSON.stringify(g.pro));S.pro.on=false;S.earned=S.earned||[];save();render(true);}"""

LEER = r"""async([on])=>{const W=ms=>new Promise(r=>setTimeout(r,ms)),n=s=>s==null?null:String(s).replace(/\s+/g,' ').trim(),tx=q=>{const e=document.querySelector(q);return e?n(e.textContent):null;};
  closeSheet(true);S.pro.on=on;save();const o={on};
  const B=bgState();o.bg={ok:B.ok,on:B.on,M:B.M,X:B.X,Sg:B.Sg,O:B.O,G:B.G,card:B.card===undefined?null:B.card};
  o.free=freeCash();o.left=leftNow();o.dia=dayAmount();const Q=proQuin();o.Q=Q?{h:Q.h,q1:Q.q1,q2:Q.q2,eh:Q.eh,Bh:Q.Bh,Qh:Q.Qh,Gh:Q.Gh,qh:Q.qh,qhp:Q.qhp,q1p:Q.q1p,q2p:Q.q2p,move:Q.move,short:Q.short,I:Q.I}:null;
  o.payLast=localISO(paydays().last);o.hoy=localISO();
  tab='savings';render(true);await W(40);
  o.pant={grande:tx('#moneyCard .big'),eb:tx('#moneyCard .eyebrow'),dia:tx('#mnDay .num'),total:tx('#mnTot .amt'),totNombre:tx('#mnTot .name'),filaG:tx('#bgMore .amt'),filaGNombre:tx('#bgMore .name'),
    q1:tx('#pfQ1 .num'),q2:tx('#pfQ2 .num'),qFrase:tx('#pfQPh'),tarjeta:!!document.querySelector('#bgCard')};
  tab='today';render(true);await W(40);o.pant.hoy=tx('#untilCard .num');return o;}"""


async def main():
    R = {'app': os.path.basename(os.path.dirname(os.path.abspath(FUENTE))), 'casos': [], 'errores': []}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); nueva = hacer_nueva(b)
        for ir, reloj in enumerate(RELOJES):
            ctx, pg, errs = await nueva(390, 844, est=estado([deuda('a', 'A', 'card', 1000, 100, 5)], [], name='Ana', nameAsked=True), reloj=reloj)
            for k in range(N // len(RELOJES)):
                g = await pg.evaluate(GEN, [17 + ir, k])
                await pg.evaluate(PONER, g)
                try:
                    off = await pg.evaluate(LEER, [False]); on = await pg.evaluate(LEER, [True])
                except Exception as ex:  # noqa: BLE001
                    R['casos'].append({'reloj': reloj, 'k': k, 'g': g, 'error': str(ex)[:300]}); continue
                R['casos'].append({'reloj': reloj, 'k': k, 'g': g, 'off': off, 'on': on, 'modelo': modelo(g, off['hoy'], off['payLast'], off['free'])})
            R['errores'] += list(errs); await ctx.close()
        await b.close()
    json.dump(R, open(SALIDA, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('listo', SALIDA, len(R['casos']), 'errores', len(R['errores']))

asyncio.run(main())
