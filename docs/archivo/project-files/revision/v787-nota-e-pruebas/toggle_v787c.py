# Revisión de la v7.87 (6ad; la frase de la quincena desde el 16): ¿prender o apagar el PRO cambia «Lo que te queda» o la quincena? ¿la cuenta es la del spec? Solo lee.
# Para cada estado al azar dibuja Tu plata y Hoy con el PRO apagado y prendido, abre la hoja de la quincena y lee funciones y pantalla.
# Además hay estados sin S.pro (quien nunca abrió el PRO) y con S.pro mínimo ({on:false}); en esos abre también la hoja del salario.
# v787c: además lee G1, G2 y O1 de proQuin() (6ad.2 nota E, ce596867). Uso: CHROME=... PRUEBAS=<carpeta pruebas> N_ESTADOS=840 python toggle_v787c.py <carpeta-de-la-app> <salida.json>
import asyncio, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); PRUEBAS = os.environ['PRUEBAS']
sys.path.insert(0, AQUI); sys.path.insert(0, os.path.join(PRUEBAS, 'v765')); sys.path.insert(0, os.path.join(PRUEBAS, 'v764')); sys.path.insert(0, os.path.join(PRUEBAS, 'lista6l'))
from _v765 import deuda, estado  # noqa: E402
from _v764 import hacer_nueva, CHROME, FUENTE  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

SALIDA = sys.argv[2]
N = int(os.environ.get('N_ESTADOS', '300'))
RELOJES = [d + 'T10:00:00-06:00' for d in os.environ.get('RELOJES', '2026-10-01,2026-10-02,2026-10-10,2026-10-15,2026-11-15,2026-10-16,2026-10-17,2026-10-20,2026-10-24,2026-10-30,2026-10-31,2026-11-30,2027-02-16,2027-02-28').split(',')]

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
 const v=rnd(),variant=v<.12?'nopro':v<.17?'promin':'normal';
 return {salary,essentials:ess,payday,debts,budget,fund,variant,pro:variant==='nopro'?null:variant==='promin'?{on:false}:{g,q:{on:qon&&qa>0,a:qa},...(grp?{grp}:{})}};}"""

PONER = r"""(g)=>{closeSheet(true);S.salary=g.salary;S.essentials=g.essentials;S.payday=g.payday;S.debts=g.debts;S.payments=[];S.budget=g.budget;S.fund={balance:0,monthly:g.fund};S.yearly=[];
  if(g.pro===null)delete S.pro;else{S.pro=JSON.parse(JSON.stringify(g.pro));S.pro.on=false;}S.earned=S.earned||[];save();render(true);}"""

LEER = r"""async([on,variant])=>{const W=ms=>new Promise(r=>setTimeout(r,ms)),n=s=>s==null?null:String(s).replace(/\s+/g,' ').trim(),tx=q=>{const e=document.querySelector(q);return e?n(e.textContent):null;},
   rows=q=>Array.from(document.querySelectorAll(q+' .runway')).map(r=>[n(r.querySelector('span')&&r.querySelector('span').textContent),n(r.querySelector('strong')&&r.querySelector('strong').textContent)]);
  closeSheet(true);if(S.pro&&typeof S.pro==='object')S.pro.on=on;save();const o={on,variant,proAntes:S.pro===undefined?'no':'sí'};
  const B=bgState();o.bg={ok:B.ok,on:B.on,card:B.card===undefined?null:B.card,M:B.M,X:B.X,Sg:B.Sg,O:B.O,G:B.G};
  o.free=freeCash();o.left=leftNow();o.dia=dayAmount();const Q=proQuin();o.Q=Q?{h:Q.h,q1:Q.q1,q2:Q.q2,Gh:Q.Gh,qh:Q.qh,qhp:Q.qhp,q1p:Q.q1p,q2p:Q.q2p,move:Q.move,short:Q.short,G1:Q.G1===undefined?null:Q.G1,G2:Q.G2===undefined?null:Q.G2,O1:Q.O1===undefined?null:Q.O1}:null;
  o.payLast=localISO(paydays().last);o.hoy=localISO();o.tx={bg_more_row:t('bg_more_row'),bg_other:t('bg_other'),bg_over_row:t('bg_over_row'),pp_rest:t('pp_rest'),pp_move:t('pp_move',{amount:'@'}),pf_q_short:t('pf_q_short',{amount:'@'}),mn_short:t('mn_short'),mn_left_eb:t('mn_left_eb')};
  tab='savings';render(true);await W(40);
  o.pant={grande:tx('#moneyCard .big'),eb:tx('#moneyCard .eyebrow'),dia:tx('#mnDay .num'),total:tx('#mnTot .amt'),totNombre:tx('#mnTot .name'),filaG:tx('#bgMore .amt'),filaGNombre:tx('#bgMore .name'),
    q1:tx('#pfQ1 .num'),q2:tx('#pfQ2 .num'),qFrase:tx('#pfQPh'),tarjeta:!!document.querySelector('#bgCard'),tBig:tx('#bgCard .big'),tAll:tx('#bgAll .amt'),mano:!!document.querySelector('[data-action="pf-hand"]')};
  tab='today';render(true);await W(40);o.pant.hoy=tx('#untilCard .num');
  if(Q){tab='savings';render(true);shQuin();await W(60);o.hoja={b1:rows('#pfQB1'),b2:rows('#pfQB2')};closeSheet(true);await W(20);}
  if(variant!=='normal'&&!on){shIng(true);await W(80);o.sal={ask:!!document.getElementById('pfQAsk'),dirty:pfQDirty()};closeSheet(true);await W(20);}
  o.proDespues=S.pro===undefined?'no':'sí';return o;}"""


async def main():
    R = {'app': os.path.basename(os.path.dirname(os.path.abspath(FUENTE))), 'casos': [], 'errores': []}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); nueva = hacer_nueva(b)
        for ir, reloj in enumerate(RELOJES):
            ctx, pg, errs = await nueva(390, 844, est=estado([deuda('a', 'A', 'card', 1000, 100, 5)], [], name='Ana', nameAsked=True), reloj=reloj)
            for k in range(N // len(RELOJES)):
                g = await pg.evaluate(GEN, [31 + ir, k])
                await pg.evaluate(PONER, g)
                try:
                    off = await pg.evaluate(LEER, [False, g['variant']])
                    on = await pg.evaluate(LEER, [True, g['variant']]) if g['variant'] == 'normal' else None
                except Exception as ex:  # noqa: BLE001
                    R['casos'].append({'reloj': reloj, 'k': k, 'g': g, 'error': str(ex)[:300]}); continue
                R['casos'].append({'reloj': reloj, 'k': k, 'g': g, 'off': off, 'on': on})
            R['errores'] += list(errs); await ctx.close()
        await b.close()
    json.dump(R, open(SALIDA, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('listo', SALIDA, len(R['casos']), 'errores', len(R['errores']))

asyncio.run(main())
