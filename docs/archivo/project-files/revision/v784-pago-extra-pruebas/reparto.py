# Revisión de 6aa (v7.84): el pago extra que se pasa de la deuda. Solo lee.
# Corre la hoja real «Anotar un pago extra» (shExtra) con estados al azar y montos en los bordes; lee lo que se ve
# (el aviso, el campo «¿A dónde va lo que sobra?», el botón y las cajitas); anota con el botón; lee los pagos y saldos;
# después «Deshacer el último pago» con su pregunta, y mira que todo vuelva exacto. Compara con modelo_6aa.py,
# escrito solo desde el spec. Al final, casos fijos de logros (extraCount, extra1, extra5, s_double).
# Uso: CHROME=... PRUEBAS=<carpeta pruebas> python reparto.py <carpeta-de-la-app> <salida.json>
import asyncio, copy, json, os, sys
from decimal import Decimal
AQUI = os.path.dirname(os.path.abspath(__file__))
PRUEBAS = os.environ['PRUEBAS']
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(PRUEBAS, 'v765')); sys.path.insert(0, os.path.join(PRUEBAS, 'v764')); sys.path.insert(0, os.path.join(PRUEBAS, 'lista6l'))
from _v765 import deuda, pago, estado, esperar  # noqa: E402
from _v764 import hacer_nueva, CHROME, FUENTE  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402
from modelo_6aa import reparto as modelo, c2  # noqa: E402

SALIDA = sys.argv[2]
N_ESTADOS = int(os.environ.get('N_ESTADOS', '60'))
SEMILLA = int(os.environ.get('SEMILLA', '11'))

# Un estado al azar (en la página, con la misma semilla para la base y la nueva) y la lista de montos a probar.
GEN = r"""([seed,k])=>{let s=(seed*7919+k*104729)>>>0;const rnd=()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return s/4294967296;},pick=a=>a[Math.floor(rnd()*a.length)],ri=(a,b)=>a+Math.floor(rnd()*(b-a+1));
 const ym=localISO().slice(0,7),n=ri(1,4),ds=[];
 for(let j=0;j<n;j++){const ty=pick(['card','card','loan','cuotas']);let bal=pick([ri(1,60),ri(60,400),ri(400,2000)])*1000+pick([0,0,0,ri(1,99)/100,ri(1,999)]);
   if(rnd()<.08)bal=pick([0.4,0.75,1.2,3.5]);const apr=ty==='cuotas'?0:pick([0,12,24,36,52]);const min=ty==='cuotas'?Math.max(1000,Math.round(bal/ri(2,10))):Math.max(2000,Math.round(bal*.05));
   ds.push({id:'d'+j,onb:false,name:'Deuda '+j,type:ty,balance:bal,apr,min,due:ri(1,28),ins:ty==='loan'&&rnd()<.2?ri(1,9)*1000:0});}
 const pays=[];ds.forEach((d,j)=>{if(rnd()<.3){const tot=Math.min(d.min,Math.floor(d.balance));if(tot>0){pays.push({id:'r'+j,debt:d.id,date:ym+'-02',total:tot,interest:0,ins:0});d.balance=Math.round((d.balance-tot)*100)/100;}}});
 const mins=ds.reduce((a,d)=>a+d.min+d.ins,0);return {debts:ds,payments:pays,budget:mins+pick([0,5000,30000,150000]),method:pick(['snowball','avalanche'])};}"""

LEE_ORDEN = r"""()=>({orden:wiOrder().map(i=>S.debts[i].id),vivas:Object.fromEntries(S.debts.map(d=>[d.id,liveName(d)])),saldos:Object.fromEntries(S.debts.map(d=>[d.id,d.balance])),
  elegibles:S.debts.filter(d=>d.balance>.005).map(d=>d.id),nombres:Object.fromEntries(S.debts.map(d=>[d.id,d.name]))})"""

# Una prueba: abre la hoja, escribe el monto, elige la deuda y (si se pide) la del campo; lee la hoja; anota; lee; deshace; lee.
UNA = r"""async([el,monto,campo,fecha])=>{const W=ms=>new Promise(r=>setTimeout(r,ms)),n=s=>String(s||'').replace(/\s+/g,' ').trim();
 window.__toasts=window.__toasts||[];if(!window.__tw){const _t=toast;toast=m=>{window.__toasts.push(m);_t(m)};window.__tw=1;}window.__toasts.length=0;
 const snap=JSON.stringify(S),earned0=JSON.stringify(S.earned||[]),xc0=extraCount();
 closeSheet(true);await W(30);shExtra();await W(60);const a=$('xAmt');a.value=amtIn(monto);a.dispatchEvent(new Event('input',{bubbles:true}));
 const sd=$('xDebt');sd.value=el;sd.dispatchEvent(new Event('change',{bubbles:true}));if(fecha){$('xDate').value=fecha;}
 const sr=$('xRest');if(campo!=null&&sr){sr.value=campo;sr.dispatchEvent(new Event('change',{bubbles:true}));}
 const bt=document.querySelector('[data-action="extra-confirm"]'),rw=$('xRestW');const o={leido:num('xAmt'),aviso:n($('xPrev').textContent),aviso_rojo:$('xPrev').classList.contains('warn'),campo_visible:!!rw&&rw.style.display!=='none',
   opciones:sr?[...sr.options].map(x=>x.value):null,campo_valor:sr?sr.value:null,boton:n(bt.textContent),bajo:n($('xB').querySelector('.num').textContent),horas:n($('xH').querySelector('.num').textContent)};
 const d=S.debts.find(x=>x.id===el),R=typeof extraRest==='function'?extraRest(d):[];
 o.cand={pass:R.length?t('extra_pass',{name:esc(d.name),balance:money(d.balance),rest:money(cents(monto-d.balance)),next:esc(R[0].name)}):null,
   all:I18N[S.lang].extra_over_all===undefined?null:t('extra_over_all',{total:money(cents(R.reduce((q,x)=>q+x.balance,d.balance)))}),one:t('extra_over_one',{name:esc(d.name),balance:money(d.balance)}),
   bp:I18N[S.lang].confirm_extra_pass?t('confirm_extra_pass'):null,b1:t('confirm_extra')};
 const n0=S.payments.length;document.querySelector('[data-action="extra-confirm"]').click();await W(380);
 const nuevos=S.payments.slice(n0);o.pagos=nuevos.map(p=>({debt:p.debt,total:p.total,interest:p.interest,ins:p.ins,extra:!!p.extra,date:p.date,grp:p.grp===undefined?null:p.grp,cero:p.cero===undefined?null:p.cero,gave:p.gave||null}));
 o.saldos_despues=Object.fromEntries(S.debts.map(x=>[x.id,x.balance]));o.toasts=window.__toasts.slice();o.xc=[xc0,extraCount()];o.hoja_abierta=!!document.querySelector('#xAmt');
 o.okShared=okShared(cleanPays(JSON.parse(JSON.stringify(shared()))));
 if(nuevos.length){window.__toasts.length=0;const b=document.createElement('button');b.dataset.action='undo-pay';b.style.cssText='position:fixed;top:0;left:0;z-index:99999';document.body.appendChild(b);b.click();await W(120);
   o.pregunta=n($('confirmText').textContent);$('confirmYes').click();await W(380);b.remove();
   const S0=JSON.parse(snap);o.deshacer={saldos_iguales:S.debts.every((x,i)=>S0.debts[i]&&S0.debts[i].id===x.id&&S0.debts[i].balance===x.balance)&&S.debts.length===S0.debts.length,
     pagos_iguales:JSON.stringify(S.payments.map(p=>p.id))===JSON.stringify(S0.payments.map(p=>p.id)),earned_igual:JSON.stringify(S.earned||[])===earned0,xc:extraCount(),
     saldos:Object.fromEntries(S.debts.map(x=>[x.id,x.balance]))};}
 closeSheet(true);S=JSON.parse(snap);save();render(true);await W(60);return o;}"""


def montos(info, el):
    S = {k: Decimal(str(v)) for k, v in info['saldos'].items()}
    b = S[el]
    ops = [i for i in info['orden'] if i != el and info['vivas'].get(i)]
    tot = b + sum(S[i] for i in ops)
    L = [b, b + Decimal('0.5'), b + Decimal('0.51'), b + 1400]
    if ops:
        r0 = S[ops[0]]
        L += [b + r0 - Decimal('0.3'), b + r0, b + r0 + Decimal('0.3'), b + r0 + 1000, tot, tot + Decimal('0.5'), tot + Decimal('0.51'), tot + 1000]
    return sorted({c2(x) for x in L if x > 0})


async def main():
    R = {'app': os.path.basename(os.path.abspath(FUENTE)), 'casos': [], 'logros': {}}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        nueva = hacer_nueva(b)
        base = estado([deuda('a', 'A', 'card', 1000, 100, 5)], [], fund={'balance': 0, 'monthly': 0}, name='Ana', nameAsked=True)
        ctx, pg, errs = await nueva(390, 844, est=base)
        tiene = await pg.evaluate("()=>typeof extraParts==='function'")
        R['tiene_6aa'] = tiene
        for k in range(N_ESTADOS):
            g = await pg.evaluate(GEN, [SEMILLA, k])
            await pg.evaluate("(g)=>{closeSheet(true);S.debts=g.debts;S.payments=g.payments;S.budget=g.budget;S.method=g.method;S.earned=[];save();render(true)}", g)
            info = await pg.evaluate(LEE_ORDEN)
            for el in info['elegibles']:
                ops = [i for i in info['orden'] if i != el and info['vivas'].get(i)]
                for m in montos(info, el):
                    for campo in ([None] + ([ops[-1]] if len(ops) > 1 else [])):
                        try:
                            o = await pg.evaluate(UNA, [el, float(m), campo, None])
                        except Exception as ex:  # noqa: BLE001
                            o = {'error': str(ex)[:300]}
                        esp = modelo(info['saldos'], info['vivas'], info['orden'], el, m, campo)
                        R['casos'].append({'estado': k, 'g': g, 'info': info, 'elegida': el, 'monto': str(m), 'campo': campo, 'app': o,
                                           'modelo': json.loads(json.dumps(esp, default=str))})
        R['errores_consola'] = list(errs)
        await ctx.close()
        await b.close()
    json.dump(R, open(SALIDA, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('listo', SALIDA, len(R['casos']))

asyncio.run(main())
