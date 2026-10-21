# Ejemplos para el borrador de la v7.67 «¿Ya pagaste?» (no es una prueba: no usa assert y no puede fallar contra el código).
# Corre las funciones de la v7.64 (proto/v764 @ f4a47a6) con reloj fijo para ver qué dan HOY los casos del borrador.
# Versión 6 (21 oct): corre sobre el PRO (proto/v770 @ 8c7d826; la v7.67 se construye encima). P1 es ahora «la hoja entera» (punto 1 de la revisión del 21 oct):
#   intereses = el campo de payInt (con su tope), póliza = insLeft, el capital no pasa del saldo (payConfirm); una deuda sin fila este mes queda con su saldo de hoy;
#   el mes siguiente se reparte con el pago al mes redondeado (Math.round, como monthPayments) y el interés ya anotado para ese mes (ninguno sin adelantos).
#   P1 de la versión 5 (h) y de la 4 (céntimos) quedan para comparar. Nuevos: E13b (a medias), E16 (el tope), E17 (covered; y la regla de «pagada», punto 2),
#   E18 (dólares), E15b y E12b (la 4B y la 1 A, punto 3), E19 (la hoja «Ya pagué» de noviembre: las cuatro llamadas de shPay, punto 4) y E20 (Y25 con el PRO, punto 5).
# Versión 6.1 (21 oct, ronda corta de la versión 6): E19_anotado (C1: con ₡0 de intereses «Terminás» pasa a jul. 2028 desde el 1 de noviembre), E19_20000 y E19_fecha
#   (C2: la línea que elige upd y la fecha en la hoja de noviembre) y E20 el 24 y el 29 de octubre (la cajita «Hasta el 30»). Lo de antes da lo mismo.
# Versión 5 (20 oct): P1 se calcula aquí sin el atajo de monthEnd y con el interés que falta redondeado como la hoja «Ya pagué» (estInterest), y suma los
#   pagos adelantados de cada deuda (F1′ b) cuando la copia los tiene. Nuevo: E11 (el caso de la Tienda que quedó atrás, día 15: la 4A y la 4C dan distinto),
#   E12 (febrero sin pagos: el atajo con la 4D), E13 (el redondeo de P1), E14 (el orden de «Sí» y la 1 B con la fila de hoy a medias) y E15 (la 4B, con candado).
# Versión 4 (20 oct): E7 con el Préstamo que vence el 10 (como dice el borrador; antes vencía el 5). Nuevo: E5d (modelo: una persona que cambia el día de pago),
#   E8 (copias temporales de la v7.64 que emulan M1, la pregunta 4 A), E9 (la pregunta 3a en B con las filas del mes siguiente desde P1) y E10 (casos de K3).
# Versión 3 (20 oct): E1 gana «anotado el 1 de noviembre» (pregunta 4 A) y E3 gana «la Visa de octubre anotada el 30» (foto 3E).
# Versión 2 (20 oct): agrega E5c (modelo de la opción B de la pregunta 3: cada deuda con el pago que vence en el período) y E7 (día de pago 15, las fotos de la pregunta 3).
# Las funciones que usa no cambian en la v7.65 (proto/v765 @ 4c098fc); se puede correr con esa copia también.
# Uso: APP_HTML=/ruta/a/app/index.html CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python ejemplos767.py
# Imprime JSON. El barrido de períodos (E5, E5c) y la persona que cambia el día de pago (E5d) son modelos aparte escritos desde el spec, en Python, sin leer el JS.
# E8 y E9 corren en copias temporales de APP_HTML (en una carpeta de tempfile que se borra al final); APP_HTML no se toca. Tarda unos minutos (E5d es lo lento).
import os, json, asyncio, datetime as dt, random, tempfile, shutil, calendar
from playwright.async_api import async_playwright
APP_HTML=os.environ.get('APP_HTML') or ''
APP='file://'+os.path.abspath(APP_HTML)
CHROME=os.environ.get('CHROME') or None
CR='-06:00'

SETUP="""([debts,budget,method,payday,cur])=>{S.lang='es';S.cur=cur||'₡';S.onboarded=true;S.toured=true;S.planDone=true;S.demo=undefined;S.debts=debts.map(d=>({...d}));
  S.budget=budget;S.method=method;S.payday=payday;S.salary=cur==='$'?1300:650000;S.essentials=cur==='$'?600:300000;S.fund={balance:0,monthly:0};S.yearly=[];S.payments=[];S.aguinaldo=0;save(true);return true;}"""
ROWS="()=>monthPayments().map(x=>[x.d.name,x.amount,!!x.paid,x.part||0])"
PROJ="()=>{const sp=monthSplit(S.debts,S.budget,S.method);return S.debts.map((d,i)=>[d.name,sp.amount[i]]).filter(x=>x[1]>0);}"   # P2: el mes 1 del motor con los saldos de hoy
MES2="""()=>{const g=goneSum(S.debts,S.budget),E=f5Base(S.debts,S.budget,S.method,g),me=monthEnd(S.debts,S.budget,S.method,undefined,E,g);
  const ds=me?S.debts.map((d,i)=>({...d,balance:me.bal[i],xc:0})):S.debts;const sp=monthSplit(ds,S.budget,S.method);return S.debts.map((d,i)=>[d.name,sp.amount[i]]).filter(x=>x[1]>0);}"""   # P1: como si lo que falta de este mes se pagara (fin de mes de monthEnd). Ojo: sin ningún pago este mes monthEnd da null y esto da P2 (E9d)
END="()=>{const R=simulate(S.debts,S.budget,S.method),e=planEndQ(S.debts,S.budget,S.method,R,monthPayments());return e?[e.m,e.sh,monthShort(e.m,e.sh)]:null;}"
PAYI="""([name,amount,intx])=>{const d=S.debts.find(x=>x.name===name);shPay(d.id,amount);if($('pInt'))$('pInt').value=String(intx);payConfirm(d.id);
  const p=S.payments[S.payments.length-1];return {guardado:[p.date,p.total,p.interest,p.ins],saldo:d.balance};}"""   # «Ya pagué» con los intereses escritos a mano
PAY="""([name,amount])=>{const d=S.debts.find(x=>x.name===name);shPay(d.id,amount);const f=[num('pTotal'),$('pInt')?num('pInt'):null,$('pDate').value];payConfirm(d.id);
  const p=S.payments[S.payments.length-1];return {hoja:f,guardado:[p.date,p.total,p.interest,p.ins],saldo:d.balance};}"""
MORE="()=>({saldos:S.debts.map(d=>[d.name,d.balance]),racha:onTimeStreak()})"
PARTS="()=>{const p=monthParts(),pd=paydays();return {debt:p.debt,paid:p.paid,live:p.live,last:localISO(pd.last),next:localISO(pd.next),days:pd.days};}"

# E8 · M1 emulado. El pago adelantado se guarda con fecha del día 1 del mes para el que cuenta (así lo que agrupa por mes lo ve en ese mes, como mesDe);
# la fecha de verdad va en _real. Intereses: los de payInt para ese mes (la hoja sin tocar) o a mano; el capital no pasa del saldo, como payConfirm (:2481).
ADEL_JS="""([name,amount,ym,im])=>{const d=S.debts.find(x=>x.name===name),ins=debtType(d)==='loan'?insLeft(d,ym):0,pi=payInt(d,amount,ins,ym),i=im==null?pi.field:im,pr=amount-i-ins,k=Math.min(pr,d.balance);
  const rec={id:uid(),debt:d.id,date:ym+'-01',_real:localISO(),total:amount,interest:cents(i+pr-k),ins};S.payments.push(rec);d.balance=cents(Math.max(0,d.balance-k));save(true);render(true);
  return {monto:amount,hoja_intereses:pi.field,guardado:[rec.date,rec.total,rec.interest,rec.ins],saldo:d.balance};}"""
HOJA="""(name)=>{const d=S.debts.find(x=>x.name===name),x=monthPayments().find(r=>r.d.id===d.id&&!r.paid);if(!x)return null;shPay(d.id,x.amount);
  const f={total:num('pTotal'),intereses:$('pInt')?num('pInt'):null};closeSheet(true);
  /* la mutación «la base de payInt por fecha»: la base suma solo los pagos con fecha de verdad desde el 1 del mes */
  const ym=localISO().slice(0,7),regs=S.payments.filter(p=>p.debt===d.id&&!p.extra),base=cents(d.balance+regs.filter(p=>(p._real||p.date)>=ym+'-01').reduce((a,p)=>a+principalOf(p),0)),
    est=estInterest(base,d.apr,S.cur),here=regs.filter(p=>p.date.startsWith(ym)).reduce((a,p)=>a+(+p.interest||0),0);
  f.intereses_mutacion_base_por_fecha=Math.min(cents(x.amount),Math.max(0,cents(est-here)));return f;}"""
# P1 (versión 5): el fin de mes de monthEnd (:2575), escrito aquí SIN su atajo «sin pagos este mes, null» (con ese atajo, MES2 da P2 cuando no hay ningún
# pago en el mes: E9d, E12), con el interés que falta redondeado como la hoja (estInterest, :2469; monthEnd lo deja en céntimos: E13) y con los pagos
# adelantados de cada deuda sumados al saldo (F1′ b; ADV existe solo en las copias que imitan M1). Las deudas de la lista «atras» quedan con el saldo de hoy,
# como si no se pagaran (la 4A, y la 4B para las filas que no tienen candado). P1PAR_CENT es lo mismo con el redondeo de monthEnd (la versión 4).
P1PAR="""(atras)=>{const AD=(d,ym)=>typeof ADV==='function'?ADV(d,ym):0;const ym=localISO().slice(0,7),mp=monthPayments(),F1=monthBase(S.debts),row={};mp.forEach(x=>{if(!x.d.gone)row[x.d.id]=x;});
  const bal=S.debts.map((d,i)=>{const regs=monthRegular(d,ym),rec=cents(regs.reduce((t,p)=>t+(+p.interest||0),0)),x=row[d.id];if(atras.includes(d.name)||(x&&x.paid))return cents(d.balance+AD(d,ym));
    const pi=d.balance>.005||F1[i].balance>.005?Math.max(0,cents(INTERES-rec)):0;if(!x)return cents(d.balance+AD(d,ym)+pi);
    const a=x.amount,pf=insLeft(d,ym);return x.clears?0:cents(Math.max(0,d.balance+AD(d,ym)-(a-pi-pf)));});
  const ds=S.debts.map((d,i)=>({...d,balance:bal[i],xc:0})),sp=monthSplit(ds,S.budget,S.method);return S.debts.map((d,i)=>[d.name,sp.amount[i]]).filter(x=>x[1]>0);}"""
P1PAR_CENT=P1PAR.replace('INTERES','Math.max(F1[i].balance,0)*d.apr/1200')
P1PAR=P1PAR.replace('INTERES','estInterest(Math.max(F1[i].balance,0),d.apr,S.cur)')
P1PAR_V5=P1PAR
# P1 (versión 6, punto 1 de la revisión del 21 oct): «la hoja entera». Cada fila sin pagar del mes de hoy se anota como «Ya pagué» con la hoja sin tocar:
# intereses = el campo de payInt (con su tope: no más que lo que queda del pago después de la póliza), póliza = insLeft, y el capital no pasa del saldo (payConfirm).
# Una deuda sin fila este mes (covered, o en ₡0) queda con su saldo de hoy. El mes siguiente M se reparte como monthPayments ese día: Math.round(S.budget) y el
# interés ya anotado para M (int1; ninguno sin pagos adelantados). Con las copias que imitan M1 se suman los adelantados (F1′ b), como en la versión 5.
P1PAR_V6="""(atras)=>{const AD=(d,ym)=>typeof ADV==='function'?ADV(d,ym):0;const ym=localISO().slice(0,7),y=+ym.slice(0,4),m=+ym.slice(5,7),M=m===12?(y+1)+'-01':y+'-'+String(m+1).padStart(2,'0'),mp=monthPayments(),row={};mp.forEach(x=>{if(!x.d.gone)row[x.d.id]=x;});
  const bal=S.debts.map(d=>{const x=row[d.id],b0=cents(d.balance+AD(d,ym));if(atras.includes(d.name)||!x||x.paid)return b0;
    const ty=debtType(d),ins=ty==='loan'?insLeft(d,ym):0,a=x.amount,f=ty==='cuotas'?0:payInt(d,a,ins,ym).field,pr=a-f-ins;if(pr<0||a<=0)return b0;return cents(Math.max(0,b0-Math.min(pr,b0)));});
  const int1=S.debts.map(d=>cents(monthRegular(d,M).reduce((t,p)=>t+(+p.interest||0),0)));
  const ds=S.debts.map((d,i)=>({...d,balance:bal[i],xc:0})),sp=monthSplit(ds,Math.max(0,Math.round(S.budget)),S.method,int1);return S.debts.map((d,i)=>[d.name,sp.amount[i]]).filter(x=>x[1]>0);}"""
def p1(atras=(),cent=False,v='v6'): return "()=>("+(P1PAR_CENT if cent else {'v6':P1PAR_V6,'v5':P1PAR_V5}[v])+")("+json.dumps(list(atras),ensure_ascii=False)+")"
# Los cambios de las copias. Cada texto tiene que estar una sola vez en la v7.64.
ADV="function ADV(d,ym){return S.payments.filter(p=>p.debt===d.id&&!p.extra&&p.date.slice(0,7)>ym).reduce((t,p)=>t+principalOf(p),0);}"
PARCHE={
 'base_monthPayments':("const start=debts.map((d,i)=>({...d,balance:cents(d.balance+own[i].reduce((t,p)=>t+principalOf(p),0)),xc:xcOf(d,ym)}))",
                       "const start=debts.map((d,i)=>({...d,balance:cents(d.balance+own[i].reduce((t,p)=>t+principalOf(p),0)+ADV(d,ym)),xc:xcOf(d,ym)}))"),
 'base_monthBase':("function monthBase(ds){return ds.map(d=>({...d,balance:cents(d.balance+monthRegular(d).reduce((t,p)=>t+principalOf(p),0)),xc:xcOf(d)}));}",
                   "function monthBase(ds){return ds.map(d=>({...d,balance:cents(d.balance+monthRegular(d).reduce((t,p)=>t+principalOf(p),0)+ADV(d,localISO().slice(0,7))),xc:xcOf(d)}));}"),
 'base_d1State':("st=debts.map(d=>({...d,balance:cents(d.balance+own(d).reduce((t,p)=>t+principalOf(p),0))}))",
                 "st=debts.map(d=>({...d,balance:cents(d.balance+own(d).reduce((t,p)=>t+principalOf(p),0)+ADV(d,ym))}))"),
 'fin_pagada':("const x=row[d.id];if(x&&x.paid)return d.balance;","const x=row[d.id];if(x&&x.paid)return cents(d.balance+ADV(d,ym));"),
 'fin_sin_fila':("if(!x)return cents(d.balance+pi);","if(!x)return cents(d.balance+ADV(d,ym)+pi);"),
 'fin_sin_pagar':("return x.clears?0:cents(Math.max(0,d.balance-(a-pi-pf)));","return x.clears?0:cents(Math.max(0,d.balance+ADV(d,ym)-(a-pi-pf)));"),
}
COPIAS={   # nombre: qué cambios lleva
 'm1':['base_monthPayments','base_monthBase','base_d1State','fin_pagada','fin_sin_fila','fin_sin_pagar'],   # F1′ y F1′ b en toda deuda (versión 4)
 'm1_v3':['base_monthPayments','base_monthBase','base_d1State','fin_pagada'],                               # F1′ b solo en las filas pagadas (como decía la versión 3)
 'mut_sin_o_despues':['fin_pagada','fin_sin_fila','fin_sin_pagar'],                                         # K4: F1 sin «o después»
 'mut_fin_sin_sumar':['base_monthPayments','base_monthBase','base_d1State'],                                # K4: monthEnd sin sumar los adelantados
}
HOJA_P={   # punto 4: las cuatro llamadas de shPay que eligen el mes. HM = el mes de la fila (null: el de siempre). Textos del PRO (proto/v770 @ 8c7d826, :2665–2684)
 'PI0':("PI0=ty==='cuotas'?{field:0,key:null}:payInt(d,Number(amount)||0,ty==='loan'?insLeft(d,today.slice(0,7)):0,today.slice(0,7));",
        "PI0=ty==='cuotas'?{field:0,key:null}:payInt(d,Number(amount)||0,ty==='loan'?insLeft(d,HM||today.slice(0,7)):0,HM||today.slice(0,7));"),
 'pIns':("field('pIns',t('f_ins'),insLeft(d,today.slice(0,7)),'data-amt')","field('pIns',t('f_ins'),insLeft(d,HM||today.slice(0,7)),'data-amt')"),
 'upd':("const r=ty==='cuotas'?null:payInt(d,tot,ins,dt.slice(0,7));","const r=ty==='cuotas'?null:payInt(d,tot,ins,HM||dt.slice(0,7));"),
 'sync_ins':("const v=insLeft(d,okDate($('pDate').value).slice(0,7));","const v=insLeft(d,HM||okDate($('pDate').value).slice(0,7));"),
 'sync_int':("const r=payInt(d,numK('pTotal'),$('pIns')?numK('pIns'):0,okDate($('pDate').value).slice(0,7))","const r=payInt(d,numK('pTotal'),$('pIns')?numK('pIns'):0,HM||okDate($('pDate').value).slice(0,7))"),
}
COPIAS_HOJA={'m1_hoja_abre':['PI0','pIns'],'m1_hoja_todo':['PI0','pIns','upd','sync_ins','sync_int']}   # E19: con el mes solo al abrir, y en las cuatro llamadas
COPIAS_HOJA['m1_hoja_abre_upd']=['PI0','pIns','upd']   # versión 6.1 (C2): el mes de la fila al abrir y en upd, sync todavía por la fecha (E19_20000)
# Versión 6.1 (C1 de la revisión del 21 oct): en las copias de la hoja, payConfirm guarda el pago de una fila de otro mes (HM después del mes de hoy) con fecha
# del 1 de ese mes, como el adelanto de E8 (M1 emulado). Así se puede leer «Terminás» después de anotar desde la hoja de noviembre (E19_anotado).
PC=("date:okDate($('pDate').value),total:tot","date:HM&&HM>localISO().slice(0,7)?HM+'-01':okDate($('pDate').value),total:tot")
def copias(tmp):
    src=open(APP_HTML,encoding='utf-8').read(); urls={}
    for a,_ in PARCHE.values(): assert src.count(a)==1, a[:50]
    for nom,lista in COPIAS.items():
        s=src
        for k in lista: s=s.replace(*PARCHE[k])
        s=s.replace('function monthBase(ds)',ADV+'function monthBase(ds)',1)
        os.makedirs(f'{tmp}/{nom}'); open(f'{tmp}/{nom}/index.html','w',encoding='utf-8').write(s); urls[nom]='file://'+f'{tmp}/{nom}/index.html'
    if all(src.count(a)==1 for a,_ in HOJA_P.values()) and src.count(PC[0])==1:
        base=open(f'{tmp}/m1/index.html',encoding='utf-8').read().replace('function shPay(id,amount){','var HM=null;function shPay(id,amount){',1).replace(*PC)
        for nom,lista in COPIAS_HOJA.items():
            s=base
            for k in lista: s=s.replace(*HOJA_P[k])
            os.makedirs(f'{tmp}/{nom}'); open(f'{tmp}/{nom}/index.html','w',encoding='utf-8').write(s); urls[nom]='file://'+f'{tmp}/{nom}/index.html'
        s=base; os.makedirs(f'{tmp}/m1_hoja_hoy'); open(f'{tmp}/m1_hoja_hoy/index.html','w',encoding='utf-8').write(s); urls['m1_hoja_hoy']='file://'+f'{tmp}/m1_hoja_hoy/index.html'
    return urls

def when(s): return s+CR

async def caso(b, nombre, debts, budget, method, payday, pasos, url=None, inicio='2026-10-01', cur=None):
    ctx=await b.new_context(locale='es-CR',timezone_id='America/Costa_Rica'); pg=await ctx.new_page(); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.clock.set_fixed_time(when(inicio+'T10:00:00')); await pg.goto(url or APP); await pg.wait_for_timeout(300)
    await pg.evaluate(SETUP,[debts,budget,method,payday,cur])
    out={'caso':nombre}
    for kind,fecha,arg,etq in pasos:
        await pg.clock.set_fixed_time(when(fecha)); await pg.wait_for_timeout(50)
        if kind=='pay':
            rows=await pg.evaluate(ROWS); amt=arg[1] if arg[1] is not None else next(r[1] for r in rows if r[0]==arg[0] and not r[2])
            out[etq]=await pg.evaluate(PAY,[arg[0],amt]); await pg.wait_for_timeout(400)
        elif kind=='payint':   # [deuda, monto, intereses escritos]
            out[etq]=await pg.evaluate(PAYI,arg); await pg.wait_for_timeout(400)
        elif kind=='payfull':   # «Ya pagué» con lo que pide la fila de la deuda en la lista del mes (lo que haría «Sí» si anotara)
            rows=await pg.evaluate(ROWS); amt=next((r[1] for r in rows if r[0]==arg and not r[2]),None)
            out[etq]={'monto_de_la_fila':amt,'res':(await pg.evaluate(PAY,[arg,amt])) if amt else None}; await pg.wait_for_timeout(400)
        elif kind=='read':
            out[etq]={'filas_mes_calendario':await pg.evaluate(ROWS),'P2_mes1_con_saldos_de_hoy':await pg.evaluate(PROJ),'P1_mes2_si_se_paga_lo_que_falta':await pg.evaluate(MES2),
                      'terminas':await pg.evaluate(END),'periodo_y_R6a':await pg.evaluate(PARTS),**(await pg.evaluate(MORE))}
        elif kind=='adel':   # M1 emulado: [deuda, monto (número, o 'P1'/'P2'/'fila'), mes, intereses a mano o None]
            name,amt,ym,im=arg
            if isinstance(amt,list): amt=out[amt[1]][name]   # ['de', etiqueta]: el monto que dijo la tarjeta leída antes con 'tarjeta'
            elif isinstance(amt,str):
                src={'P1':MES2,'P2':PROJ}.get(amt)
                amt=dict(await pg.evaluate(src))[name] if src else next(r[1] for r in await pg.evaluate(ROWS) if r[0]==name and not r[2])
            out[etq]=await pg.evaluate(ADEL_JS,[name,amt,ym,im]); await pg.wait_for_timeout(200)
        elif kind=='si':   # «Sí» (pregunta 1 A): los montos se leen UNA vez (los de la tarjeta) y se anotan en el orden dado
            fuente,ym,orden=arg; tar=dict(await pg.evaluate({'P1':MES2,'P2':PROJ}[fuente]))
            out[etq]={'tarjeta':tar,'anotado':[await pg.evaluate(ADEL_JS,[n,tar[n],ym,None]) for n in orden]}; await pg.wait_for_timeout(200)
        elif kind=='tarjeta':   # lee UNA vez los montos del mes siguiente (P1, P1 sin lo de atrás, el atajo o P2) y los guarda para anotarlos después
            out[etq]=dict(await pg.evaluate(arg))
        elif kind=='hoja':   # cómo arranca la hoja «Ya pagué» de la fila sin pagar de esa deuda (sin guardar)
            out[etq]=await pg.evaluate(HOJA,arg)
        elif kind=='js':
            out[etq]=await pg.evaluate(arg)
        elif kind=='p1s':   # P1 en sus tres versiones (4: céntimos; 5: como la hoja, h; 6: la hoja entera)
            out[etq]={'v4_centimos':await pg.evaluate(p1(arg or (),cent=True)),'v5_h':await pg.evaluate(p1(arg or (),v='v5')),'v6_hoja_entera':await pg.evaluate(p1(arg or ()))}
        elif kind=='pagar_todo':   # el oráculo: cada fila sin pagar del mes de hoy con «Ya pagué», con la hoja sin tocar
            filas=[(r[0],r[1]) for r in await pg.evaluate(ROWS) if not r[2]]; res=[]
            for nm,am in filas:
                if nm not in [d['name'] for d in debts]: continue
                res.append([nm,await pg.evaluate(PAY,[nm,am])]); await pg.wait_for_timeout(400)
            out[etq]=res
        elif kind=='snap':
            out[etq]=await pg.evaluate("()=>JSON.stringify(S)")
        elif kind=='restore':
            await pg.evaluate("s=>{S=JSON.parse(s);save(true);}",out[arg])
    out['errores_consola']=errs
    for k in [k for k in out if k.startswith('snap')]: del out[k]
    await ctx.close(); return out

def periodo(payday,d):
    """Spec (6l R y el borrador de la v7.66, §0): del último día de pago (incluido) al siguiente; un día que no existe en el mes pasa al último día."""
    import calendar
    def mk(y,m):
        while m<1: y-=1; m+=12
        while m>12: y+=1; m-=12
        return dt.date(y,m,min(payday,calendar.monthrange(y,m)[1]))
    last=mk(d.year,d.month)
    if last>d: last=mk(d.year,d.month-1)
    nxt=mk(last.year,last.month+1)
    return last,nxt

def barrido():
    """E5 · en cada período, ¿cuántos días 1 hay? (tiene que ser exactamente uno para que «el mes que empieza» exista y sea uno solo)."""
    malos=[]; n=0; ej={}
    d=dt.date(2026,1,1)
    while d<=dt.date(2028,12,31):
        for P in range(1,32):
            last,nxt=periodo(P,d); unos=[x for x in (last+dt.timedelta(k) for k in range((nxt-last).days)) if x.day==1]; n+=1
            if len(unos)!=1: malos.append([P,str(d),str(last),str(nxt),len(unos)])
            key=(P,str(d))
            if key in {(30,'2026-10-30'),(30,'2026-10-31'),(30,'2026-11-01'),(31,'2026-11-30'),(30,'2027-02-28'),(30,'2028-02-29'),(1,'2026-11-01'),(15,'2026-10-15'),(15,'2026-11-01'),(24,'2026-10-03'),(31,'2026-12-31'),(31,'2027-01-01')}:
                ej[f'dia {P}, hoy {d}']={'periodo':[str(last),str(nxt)],'mes_que_empieza':str(unos[0])[:7] if unos else None}
        d+=dt.timedelta(1)
    return {'periodos_revisados':n,'periodos_sin_un_solo_dia_1':len(malos),'primeros_malos':malos[:5],'ejemplos':ej}

def barrido_vence():
    """E5c · opción B de la pregunta 3 (modelo aparte, sin leer el JS): en cada período, ¿cuántos días de vencimiento de una deuda caen adentro?
    El día que no existe en el mes pasa al último día, como el día de pago. Tiene que ser uno; se cuentan los que dan 0 o 2."""
    import calendar
    def mk(y,m,day):
        while m<1: y-=1; m+=12
        while m>12: y+=1; m-=12
        return dt.date(y,m,min(day,calendar.monthrange(y,m)[1]))
    vistos=set(); n=0; raros={}
    d=dt.date(2026,1,1)
    while d<=dt.date(2028,12,31):
        for P in range(1,32):
            last,nxt=periodo(P,d)
            if (P,last) in vistos: continue
            vistos.add((P,last))
            for D in range(1,32):
                n+=1; c=[x for x in (mk(last.year,last.month+k,D) for k in (-1,0,1,2)) if last<=x<nxt]
                if len(c)!=1: raros.setdefault(len(c),[]).append([P,D,str(last),str(nxt),[str(x) for x in c]])
        d+=dt.timedelta(1)
    return {'pares_periodo_deuda':n,'con_0':len(raros.get(0,[])),'con_2':len(raros.get(2,[])),'ejemplos_0':raros.get(0,[])[:3],'ejemplos_2':raros.get(2,[])[:3]}

def cambio_de_dia():
    """E5d · modelo (Python, sin el JS): una persona abre la app todos los días (o cada 5 días), contesta cada vez que sale la tarjeta y cambia el día de pago una vez.
    Días de pago viejo y nuevo del 1 al 31 (distintos), el cambio un día sí y uno no del 1 oct 2026 al 29 mar 2027; de 1 set 2026 a 30 jun 2027.
    3a A: marca = el mes que empieza; sale con «el mes no es la marca» (N2 de la versión 3) o con «el mes es posterior a la marca» (versión 4). ¿Algún mes sale dos veces o ninguna?
    3a B: marca = la fecha del próximo día de pago; sale si la marca es anterior al próximo de hoy; ventana [max(último, marca), próximo). ¿Huecos o ventanas encimadas?
    ¿Cuántas ventanas (sin la primera) traen días de un mes anterior al día en que se contesta?"""
    def dia_en(y,m,P):
        y+= (m-1)//12; m=(m-1)%12+1
        return dt.date(y,m,min(P,calendar.monthrange(y,m)[1]))
    def per(P,d):
        a=dia_en(d.year,d.month,P)
        if a>d: a=dia_en(d.year,d.month-1,P)
        return a,dia_en(a.year,a.month+1,P)
    def mqe(P,d):
        a,b=per(P,d); u=dia_en(a.year,a.month+1,1) if a.day!=1 else a
        assert a<=u<b; return (u.year,u.month)
    ini,fin=dt.date(2026,9,1),dt.date(2027,6,30); dias=[ini+dt.timedelta(k) for k in range((fin-ini).days+1)]
    cambios=[dt.date(2026,10,1)+dt.timedelta(2*k) for k in range(91)]
    R={'A_no_es':[0,0,0,None],'A_posterior':[0,0,0,None],'B_cada_1':[0,0,0,0,None],'B_cada_5':[0,0,0,0,None]}   # corridas, con mes repetido, con mes saltado | corridas, con hueco, encimadas, ventanas con mes anterior
    for Pv in range(1,32):
        for Pn in range(1,32):
            if Pv==Pn: continue
            for c in cambios:
                for regla in ('A_no_es','A_posterior'):
                    marca=None; meses=[]
                    for d in dias:
                        m=mqe(Pv if d<c else Pn,d)
                        if marca is None or (m!=marca if regla=='A_no_es' else m>marca): meses.append(m); marca=m
                    r=R[regla]; r[0]+=1; rep=len(meses)!=len(set(meses)); sal=any((b[0]*12+b[1])-(a[0]*12+a[1])>1 for a,b in zip(meses,meses[1:]))
                    r[1]+=rep; r[2]+=sal
                    if rep and r[3] is None: r[3]={'dia_viejo':Pv,'dia_nuevo':Pn,'cambio':str(c),'meses':['%d-%02d'%m for m in meses if (2026,9)<=m<=(2027,1)]}
                for cada in (1,5):
                    marca=None; v=[]; ant=0
                    for k,d in enumerate(dias):
                        if k%cada: continue
                        a,b=per(Pv if d<c else Pn,d)
                        if marca is None or marca<b:
                            w=a if marca is None else max(a,marca); v.append((w,b))
                            if len(v)>1 and w<dt.date(d.year,d.month,1): ant+=1
                            marca=b
                    r=R['B_cada_%d'%cada]; r[0]+=1; r[1]+=any(v[k][0]>v[k-1][1] for k in range(1,len(v))); r[2]+=any(v[k][0]<v[k-1][1] for k in range(1,len(v))); r[3]+=ant
    return {'3aA_con_no_es':dict(zip(['corridas','con_un_mes_dos_veces','con_un_mes_saltado','ejemplo'],R['A_no_es'])),
            '3aA_con_posterior':dict(zip(['corridas','con_un_mes_dos_veces','con_un_mes_saltado','ejemplo'],R['A_posterior'])),
            '3aB_abre_todos_los_dias':dict(zip(['corridas','con_hueco','encimadas','ventanas_con_dias_del_mes_anterior'],R['B_cada_1'][:4])),
            '3aB_abre_cada_5_dias':dict(zip(['corridas','con_hueco','encimadas','ventanas_con_dias_del_mes_anterior'],R['B_cada_5'][:4])),
            'A1_dia_30_abre_por_primera_vez_el_3_nov':{'periodo':[str(x) for x in per(30,dt.date(2026,11,3))],
               'vencen_en_la_ventana_deuda_del_30':[str(x) for x in (dia_en(2026,m,30) for m in (10,11)) if per(30,dt.date(2026,11,3))[0]<=x<per(30,dt.date(2026,11,3))[1]],
               'vencen_en_la_ventana_deuda_del_31':[str(x) for x in (dia_en(2026,m,31) for m in (10,11)) if per(30,dt.date(2026,11,3))[0]<=x<per(30,dt.date(2026,11,3))[1]],
               'siguiente_periodo':[str(x) for x in per(30,dt.date(2026,11,30))]},
            'B6_dia_15_abre_por_primera_vez_el_3_nov':{'periodo':[str(x) for x in per(15,dt.date(2026,11,3))],
               'deuda_del_20':[str(x) for x in (dia_en(2026,m,20) for m in (10,11)) if per(15,dt.date(2026,11,3))[0]<=x<per(15,dt.date(2026,11,3))[1]],
               'deuda_del_10':[str(x) for x in (dia_en(2026,m,10) for m in (10,11)) if per(15,dt.date(2026,11,3))[0]<=x<per(15,dt.date(2026,11,3))[1]]}}

async def contra_app(b):
    """E5b · el modelo de períodos contra paydays() de la app, en 80 momentos al azar (semilla 767), con 00:05, 10:00 y 23:55."""
    rnd=random.Random(767); ctx=await b.new_context(locale='es-CR',timezone_id='America/Costa_Rica'); pg=await ctx.new_page()
    await pg.clock.set_fixed_time(when('2026-10-01T10:00:00')); await pg.goto(APP); await pg.wait_for_timeout(300)
    dif=[]; casos=[(30,'2026-10-30'),(31,'2026-11-30'),(30,'2027-02-28'),(30,'2028-02-29'),(1,'2026-11-01'),(15,'2026-10-15'),(31,'2026-12-31'),(29,'2027-02-28')]
    for _ in range(72): casos.append((rnd.randint(1,31),str(dt.date(2026,1,1)+dt.timedelta(rnd.randint(0,1095)))))
    for P,ds in casos:
        for hh in ('00:05:00','10:00:00','23:55:00'):
            await pg.clock.set_fixed_time(when(ds+'T'+hh))
            app=await pg.evaluate("P=>{S.payday=P;const p=paydays();return [localISO(p.last),localISO(p.next)];}",P)
            last,nxt=periodo(P,dt.date.fromisoformat(ds))
            if app!=[str(last),str(nxt)]: dif.append([P,ds,hh,app,[str(last),str(nxt)]])
    await ctx.close(); return {'momentos':len(casos)*3,'distintos':len(dif),'ejemplos':dif[:5]}

async def lectura_dia(b):
    """E6 · qué lee num() y qué guardaría la regla de Ajustes (:3152) y la de Armá tu plan (:2627 y :2630) con lo que alguien escribe en «Día de pago»."""
    ctx=await b.new_context(locale='es-CR',timezone_id='America/Costa_Rica'); pg=await ctx.new_page()
    await pg.clock.set_fixed_time(when('2026-10-01T10:00:00')); await pg.goto(APP); await pg.wait_for_timeout(300)
    vals=['','0','1','7',' 7 ','07','15','15,5','15.5','30','31','32','45','-5','abc','1.234.567','₡700,000','0,4','31,6','1e1']
    r=await pg.evaluate("vs=>vs.map(v=>{const n=numS(v),a=Math.min(31,Math.max(1,Math.round(n)||1)),w=Math.round(n);return [v,n,a,w>=1&&w<=31?w:'error'];})",vals)
    await ctx.close(); return [{'escrito':v,'num':n,'Ajustes_guarda':a,'regla_de_Arma_tu_plan':w} for v,n,a,w in r]

async def main():
    tarjeta=[{'id':'t1','name':'Tarjeta BAC','type':'card','balance':900000,'apr':36,'min':55500,'due':15,'ins':0}]
    dos=[{'id':'v1','name':'Visa','type':'card','balance':120000,'apr':40,'min':10000,'due':15,'ins':0},
         {'id':'p1','name':'Préstamo','type':'loan','balance':800000,'apr':24,'min':35000,'due':5,'ins':0}]
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME)
        R={}
        # E1 · una tarjeta, día de pago 30, vence el 15; el pago de octubre anotado el 15 de octubre
        R['E1']=await caso(b,'una tarjeta, día 30, vence el 15',tarjeta,55500,'snowball',30,[
            ('payfull','2026-10-15T10:00:00','Tarjeta BAC','pago_oct_15'),
            ('read','2026-10-30T10:00:00',None,'el_30_oct'),
            ('snap','2026-10-30T10:00:00',None,'snap0'),
            ('read','2026-11-01T10:00:00',None,'el_1_nov_sin_anotar_nada'),
            ('restore','2026-10-30T10:00:00','snap0','-'),
            ('pay','2026-10-30T10:00:00',['Tarjeta BAC',55500],'anotar_el_30_oct_lo_de_noviembre_regla_de_hoy'),
            ('read','2026-10-30T10:00:00',None,'el_30_oct_despues'),
            ('read','2026-11-01T10:00:00',None,'el_1_nov_despues'),
            ('restore','2026-11-01T10:00:00','snap0','-'),
            ('payfull','2026-11-01T10:00:00','Tarjeta BAC','anotar_el_1_nov_lo_de_noviembre'),
            ('read','2026-11-01T10:00:00',None,'el_1_nov_anotado_ese_dia')])   # v3: lo que la pregunta 4 A tiene que dejar igual (M1 no existe; esto es «Ya pagué» el 1)
        # E2 · dos deudas, bola de nieve, ₡80,000 al mes; octubre pagado completo
        R['E2']=await caso(b,'dos deudas, octubre pagado',dos,80000,'snowball',30,[
            ('payfull','2026-10-05T10:00:00','Préstamo','oct_5'),('payfull','2026-10-15T10:00:00','Visa','oct_15'),
            ('read','2026-10-30T10:00:00',None,'el_30_oct'),('read','2026-11-01T10:00:00',None,'el_1_nov')])
        # E3 · las mismas, con la Visa de octubre SIN anotar el 30 de octubre
        visa_chica=[dict(dos[0],balance=60000),dos[1]]   # con la Visa chica, pagar o no la de octubre cambia el reparto de noviembre (rollover)
        R['E3']=await caso(b,'dos deudas, Visa de ₡60,000, falta la Visa de octubre',visa_chica,80000,'snowball',30,[
            ('payfull','2026-10-05T10:00:00','Préstamo','oct_5'),
            ('read','2026-10-30T10:00:00',None,'el_30_oct'),
            ('snap','2026-10-30T10:00:00',None,'snap0'),
            ('read','2026-11-01T10:00:00',None,'el_1_nov_sin_anotar_la_visa'),
            ('restore','2026-10-31T10:00:00','snap0','-'),
            ('payfull','2026-10-31T10:00:00','Visa','visa_oct_anotada_el_31'),
            ('snap','2026-10-31T10:00:00',None,'snap1'),
            ('restore','2026-10-30T10:00:00','snap0','-'),
            ('payfull','2026-10-30T10:00:00','Visa','visa_oct_anotada_el_30'),
            ('read','2026-10-30T10:00:00',None,'el_30_oct_con_la_visa_anotada_el_30'),   # v3: foto 3E (la tarjeta espera a que octubre esté anotado)
            ('restore','2026-10-31T10:00:00','snap1','-'),
            ('read','2026-11-01T10:00:00',None,'el_1_nov_con_la_visa_anotada_el_31')])
        # E4 · R6 a: una deuda chica que se termina de pagar el día de pago (fecha de hoy) y el período
        R['E4']=await caso(b,'R6 a, la última deuda se paga el 30',[{'id':'c1','name':'Tienda','type':'card','balance':40000,'apr':30,'min':10000,'due':15,'ins':0}],10000,'snowball',30,[
            ('payfull','2026-10-15T10:00:00','Tienda','oct_15'),
            ('pay','2026-10-30T10:00:00',['Tienda',31000],'el_30_paga_todo'),
            ('read','2026-10-30T10:00:00',None,'el_30_oct'),('read','2026-11-01T10:00:00',None,'el_1_nov'),('read','2026-11-30T10:00:00',None,'el_30_nov')])
        # E7 · día de pago 15: Préstamo vence el 10, Visa vence el 20 (las fotos de la pregunta 3). El préstamo de octubre anotado el 10.
        quince=[dict(dos[0],due=20),dict(dos[1],due=10)]   # v4: el Préstamo vence el 10, como dice el borrador (en la v3 quedó el 5)
        R['E7']=await caso(b,'día de pago 15, préstamo el 10, Visa el 20',quince,80000,'snowball',15,[
            ('payfull','2026-10-10T10:00:00','Préstamo','oct_10'),
            ('read','2026-10-15T10:00:00',None,'el_15_oct'),
            ('read','2026-11-01T10:00:00',None,'el_1_nov_sin_anotar_la_visa')])
        visa60=[dict(dos[0],balance=60000),dos[1]]; q60=[dict(visa60[0],due=20),dict(dos[1],due=10)]
        tmp=tempfile.mkdtemp(); U=copias(tmp)
        # E8 · M1 emulado (pregunta 4 A). E8a: E1 con cada copia; E8b: E1 con un adelantado a medias; E8c: E3 con «Sí» (3b C: P2) y la Visa de octubre anotada el 31;
        # E8d: E3 con «Sí» (3b D: P1) y la Visa de octubre nunca anotada; E8e: lo mismo, con la Visa de octubre anotada el 31.
        e1=[('payfull','2026-10-15T10:00:00','Tarjeta BAC','oct_15'),('read','2026-10-30T10:00:00',None,'30_oct_antes'),('hoja','2026-10-30T10:00:00','Tarjeta BAC','-'),
            ('adel','2026-10-30T10:00:00',['Tarjeta BAC',55500,'2026-11',None],'30_oct_adelantado'),('read','2026-10-30T10:00:00',None,'30_oct_despues'),('read','2026-11-01T10:00:00',None,'1_nov')]
        R['E8a']={k:await caso(b,'E1 con M1 emulado, copia '+k,tarjeta,55500,'snowball',30,e1,U[k]) for k in ('m1','m1_v3','mut_sin_o_despues','mut_fin_sin_sumar')}
        R['E8b']=await caso(b,'E1, adelantado a medias (₡30,000 con ₡10,000 de intereses)',tarjeta,55500,'snowball',30,[
            ('payfull','2026-10-15T10:00:00','Tarjeta BAC','oct_15'),('adel','2026-10-30T10:00:00',['Tarjeta BAC',30000,'2026-11',10000],'30_oct_adelantado'),
            ('read','2026-11-03T10:00:00',None,'3_nov'),('hoja','2026-11-03T10:00:00','Tarjeta BAC','3_nov_hoja_ya_pague')],U['m1'])
        for k in ('m1','m1_v3','mut_sin_o_despues'):
            for orden in (('Préstamo','Visa'),('Visa','Préstamo')):
                if k!='m1' and orden[0]=='Visa': continue
                R[f'E8c_{k}_{orden[0]}_primero']=await caso(b,f'E3, 3b C, «Sí» el 30 ({orden[0]} primero), la Visa de octubre el 31; copia {k}',visa60,80000,'snowball',30,[
                    ('payfull','2026-10-05T10:00:00','Préstamo','oct_5'),('read','2026-10-30T10:00:00',None,'30_oct_antes'),
                    ('si','2026-10-30T10:00:00',['P2','2026-11',orden],'si'),
                    ('read','2026-10-30T10:00:00',None,'30_oct_despues_de_si'),('pay','2026-10-31T10:00:00',['Visa',45000],'visa_oct_el_31'),
                    ('read','2026-10-31T10:00:00',None,'31_oct'),('read','2026-11-01T10:00:00',None,'1_nov')],U[k])
        d_si=[('payfull','2026-10-05T10:00:00','Préstamo','oct_5'),('si','2026-10-30T10:00:00',['P1','2026-11',('Préstamo','Visa')],'si')]
        R['E8d']=await caso(b,'E3, 3b D, «Sí» el 30, la Visa de octubre nunca se anota',visa60,80000,'snowball',30,d_si+[('read','2026-11-01T10:00:00',None,'1_nov')],U['m1'])
        R['E8e']=await caso(b,'E3, 3b D, «Sí» el 30, la Visa de octubre anotada el 31',visa60,80000,'snowball',30,d_si+[
            ('pay','2026-10-31T10:00:00',['Visa',45000],'visa_oct_el_31'),('read','2026-11-01T10:00:00',None,'1_nov')],U['m1'])
        # E9 · día de pago 15, Visa de ₡60,000 que vence el 20, Préstamo que vence el 10 (anotado el 10). La tarjeta del 15 con la 3a en B: la Visa de octubre y el Préstamo de noviembre.
        # E9a: el Préstamo de noviembre con P2 (versión 3): según el orden. E9b: con P1 (versión 4): en los dos órdenes. E9c: la 3a en A con la 3b D: «Sí» el 15 y la Visa de octubre el 20.
        q=[('payfull','2026-10-10T10:00:00','Préstamo','oct_10'),('read','2026-10-15T10:00:00',None,'15_oct')]
        for fuente in ('P2','P1'):
            R[f'E9_{fuente}_prestamo_primero']=await caso(b,f'3a B, Préstamo de noviembre con {fuente}, primero',q60,80000,'snowball',15,q+[
                ('adel','2026-10-15T10:00:00',['Préstamo',fuente,'2026-11',None],'si_prestamo_nov'),('pay','2026-10-15T10:00:00',['Visa',45000],'si_visa_oct'),('read','2026-11-01T10:00:00',None,'1_nov')],U['m1'])
            R[f'E9_{fuente}_visa_primero']=await caso(b,f'3a B, Préstamo de noviembre con {fuente} (calculado el 15, antes de anotar), la Visa primero',q60,80000,'snowball',15,q+[
                ('js','2026-10-15T10:00:00',PROJ if fuente=='P2' else MES2,'monto_del_15'),('pay','2026-10-15T10:00:00',['Visa',45000],'si_visa_oct'),
                ('adel','2026-10-15T10:00:00',['Préstamo',35000 if fuente=='P2' else 62433,'2026-11',None],'si_prestamo_nov'),('read','2026-11-01T10:00:00',None,'1_nov')],U['m1'])
        for k in ('m1','m1_v3','mut_sin_o_despues','mut_fin_sin_sumar'):
            R[f'E9e_K4_{k}']=await caso(b,f'3a B, el Préstamo de noviembre (P1) anotado el 15, la Visa de octubre todavía no; copia {k}',q60,80000,'snowball',15,q+[
                ('adel','2026-10-15T10:00:00',['Préstamo',62433,'2026-11',None],'si_prestamo_nov'),('read','2026-10-15T10:00:00',None,'15_oct_despues')],U[k])
        R['E9c_3aA_3bD']=await caso(b,'3a A, 3b D: «Sí» el 15 con lo de noviembre (P1) y la Visa de octubre el 20',q60,80000,'snowball',15,q+[
            ('si','2026-10-15T10:00:00',['P1','2026-11',('Préstamo','Visa')],'si'),
            ('pay','2026-10-20T10:00:00',['Visa',45000],'visa_oct_el_20'),('read','2026-11-01T10:00:00',None,'1_nov')],U['m1'])
        R['E9c_3aA_3bC']=await caso(b,'3a A, 3b C: «Sí» el 15 con lo de noviembre (P2) y la Visa de octubre el 20',q60,80000,'snowball',15,q+[
            ('si','2026-10-15T10:00:00',['P2','2026-11',('Préstamo','Visa')],'si'),
            ('pay','2026-10-20T10:00:00',['Visa',45000],'visa_oct_el_20'),('read','2026-11-01T10:00:00',None,'1_nov')],U['m1'])
        # E9d · 3b C con la 3a en B y algo que quedó atrás: día 15, el Préstamo del 10 de octubre SIN anotar, la Visa del 20 en la tarjeta (v7.64, sin M1).
        R['E9d']=await caso(b,'3a B, 3b C: el Préstamo del 10 oct quedó atrás; la Visa del 20 oct se anota el 20',q60,80000,'snowball',15,[
            ('read','2026-10-15T10:00:00',None,'15_oct'),('js','2026-10-15T10:00:00',p1(['Préstamo']),'15_oct_P1_sin_lo_de_atras'),('js','2026-10-15T10:00:00',p1(),'15_oct_P1_sin_el_atajo'),
            ('pay','2026-10-20T10:00:00',['Visa',45000],'visa_oct_el_20'),('read','2026-11-01T10:00:00',None,'1_nov_sin_anotar_el_prestamo_de_octubre')])
        # E10 · K3 con la v7.64: la mutación del interés de octubre (int1) y la de la plata extra de octubre (xc)
        R['E10a_int1']=await caso(b,'E3 con la Visa de octubre anotada el 30: int1 de octubre',visa60,80000,'snowball',30,[
            ('payfull','2026-10-05T10:00:00','Préstamo','-'),('payfull','2026-10-30T10:00:00','Visa','-'),
            ('js','2026-10-30T10:00:00',"()=>{const f=sp=>S.debts.map((d,i)=>[d.name,sp.amount[i]]);return {bien:f(monthSplit(S.debts,S.budget,S.method)),mutacion_int1_de_octubre:f(monthSplit(S.debts,S.budget,S.method,recInt(S.debts))),recInt:recInt(S.debts)};}",'30_oct')])
        tiendas=[{'id':'a1','name':'Tienda A','type':'card','balance':100000,'apr':24,'min':10000,'due':8,'ins':0},{'id':'b1','name':'Tienda B','type':'card','balance':120000,'apr':24,'min':10000,'due':12,'ins':0}]
        R['E10b_xc']=await caso(b,'Tienda A y B, ₡70,000 de plata extra a B el 3 oct',tiendas,60000,'snowball',30,[
            ('js','2026-10-03T10:00:00',"()=>{const d=S.debts[1],k=70000;S.payments.push({id:uid(),debt:d.id,date:localISO(),total:k,interest:0,ins:0,extra:true});d.balance=cents(d.balance-k);save(true);return d.balance;}",'extra_3_oct'),
            ('payfull','2026-10-08T10:00:00','Tienda A','-'),('payfull','2026-10-12T10:00:00','Tienda B','-'),
            ('js','2026-10-30T10:00:00',"()=>{const f=sp=>S.debts.map((d,i)=>[d.name,sp.amount[i]]),ds=S.debts.map(d=>({...d,xc:xcOf(d,'2026-10')}));return {bien:f(monthSplit(S.debts,S.budget,S.method)),mutacion_xc_de_octubre:f(monthSplit(ds,S.budget,S.method))};}",'30_oct')])
        # E11 · el caso del otro revisor (3a B, ahora pregunta 3 B; día 15): la Tienda de octubre (vence el 10) quedó atrás; el Préstamo vence el 20.
        # La ventana del 15 oct al 14 nov trae el Préstamo del 20 oct y la Tienda del 10 nov. E11a: lo que da cada opción el 15 y lo que pide la app el 1 nov.
        T=[{'id':'t1','name':'Tienda','type':'card','balance':50000,'apr':24,'min':10000,'due':10,'ins':0},{'id':'p1','name':'Préstamo','type':'loan','balance':800000,'apr':24,'min':35000,'due':20,'ins':0}]
        R['E11a']=await caso(b,'Tienda atrás, día 15: 4A (sin lo de atrás) contra 4C (P1 completo), y el 1 nov',T,80000,'snowball',15,[
            ('read','2026-10-15T10:00:00',None,'15_oct'),('js','2026-10-15T10:00:00',p1(['Tienda']),'15_oct_4A_P1_sin_la_Tienda'),('js','2026-10-15T10:00:00',p1(),'15_oct_4C_P1_completo'),
            ('payfull','2026-10-20T10:00:00','Préstamo','prestamo_oct_el_20'),('snap','2026-10-20T10:00:00',None,'snap0'),
            ('read','2026-11-01T10:00:00',None,'1_nov_la_Tienda_nunca'),('restore','2026-10-25T10:00:00','snap0','-'),
            ('payfull','2026-10-25T10:00:00','Tienda','tienda_oct_el_25'),('read','2026-11-01T10:00:00',None,'1_nov_la_Tienda_el_25')])
        # E11b · 4A con «Sí» (1 A) el 15: primero el Préstamo de octubre, después la Tienda de noviembre (lo único de noviembre en la ventana); la Tienda de octubre el 25
        R['E11b']=await caso(b,'Tienda atrás, 4A, «Sí» el 15 y la Tienda de octubre el 25',T,80000,'snowball',15,[
            ('tarjeta','2026-10-15T10:00:00',p1(['Tienda']),'tarjeta_15_oct'),('payfull','2026-10-15T10:00:00','Préstamo','si_prestamo_oct'),
            ('adel','2026-10-15T10:00:00',['Tienda',['de','tarjeta_15_oct'],'2026-11',None],'si_tienda_nov'),('payfull','2026-10-25T10:00:00','Tienda','tienda_oct_el_25'),
            ('read','2026-11-01T10:00:00',None,'1_nov')],U['m1'])
        # E11c · 4D: la tarjeta espera; la Tienda de octubre se anota el 16, sale la tarjeta (P1 completo) y «Sí». E11o: lo que tiene que dar (todo con «Ya pagué», noviembre el 1)
        R['E11c']=await caso(b,'Tienda atrás, 4D: la Tienda de octubre el 16 y después «Sí»',T,80000,'snowball',15,[
            ('payfull','2026-10-16T10:00:00','Tienda','tienda_oct_el_16'),('tarjeta','2026-10-16T10:00:00',p1(),'tarjeta_16_oct'),('payfull','2026-10-16T10:00:00','Préstamo','si_prestamo_oct'),
            ('adel','2026-10-16T10:00:00',['Tienda',['de','tarjeta_16_oct'],'2026-11',None],'si_tienda_nov'),('read','2026-11-01T10:00:00',None,'1_nov')],U['m1'])
        R['E11o']=await caso(b,'Tienda: lo que tiene que dar (octubre el 16, noviembre el 1 con «Ya pagué»)',T,80000,'snowball',15,[
            ('payfull','2026-10-16T10:00:00','Tienda','-'),('payfull','2026-10-16T10:00:00','Préstamo','-'),('read','2026-11-01T10:00:00',None,'1_nov_antes_de_anotar'),
            ('payfull','2026-11-01T10:00:00','Tienda','-'),('read','2026-11-01T10:00:00',None,'1_nov')])
        # E12 · febrero sin ningún pago (la 4D no espera: no hay nada atrás). Día de pago 30, las dos deudas vencen el 28. La tarjeta del 28 feb trae las filas de
        # febrero y las de marzo. «Sí» (1 A): primero febrero, después marzo con lo que dijo la tarjeta. Con el atajo (MES2) y sin él (P1). E12o: lo que tiene que dar.
        F2=[{'id':'v1','name':'Visa','type':'card','balance':60000,'apr':40,'min':10000,'due':28,'ins':0},{'id':'p1','name':'Préstamo','type':'loan','balance':800000,'apr':24,'min':35000,'due':28,'ins':0}]
        for etq,src in (('con_el_atajo',MES2),('sin_el_atajo',p1())):
            R['E12_'+etq]=await caso(b,'febrero sin pagos, «Sí» el 28, marzo '+etq,F2,80000,'snowball',30,[
                ('read','2027-02-28T10:00:00',None,'28_feb'),('tarjeta','2027-02-28T10:00:00',src,'tarjeta_marzo'),
                ('payfull','2027-02-28T10:00:00','Visa','si_visa_feb'),('payfull','2027-02-28T10:00:00','Préstamo','si_prestamo_feb'),
                ('adel','2027-02-28T10:00:00',['Visa',['de','tarjeta_marzo'],'2027-03',None],'si_visa_mar'),('adel','2027-02-28T10:00:00',['Préstamo',['de','tarjeta_marzo'],'2027-03',None],'si_prestamo_mar'),
                ('read','2027-03-01T10:00:00',None,'1_mar')],U['m1'],'2027-02-01')
        R['E12o']=await caso(b,'febrero: lo que tiene que dar (febrero el 28, marzo el 1 con «Ya pagué»)',F2,80000,'snowball',30,[
            ('payfull','2027-02-28T10:00:00','Visa','-'),('payfull','2027-02-28T10:00:00','Préstamo','-'),('read','2027-03-01T10:00:00',None,'1_mar_antes_de_anotar'),
            ('payfull','2027-03-01T10:00:00','Visa','-'),('payfull','2027-03-01T10:00:00','Préstamo','-'),('read','2027-03-01T10:00:00',None,'1_mar')],None,'2027-02-01')
        # E13 · el redondeo: el estado 56 de la revisión (céntimos, avalancha, día 23, sin pagos en octubre). P1 con el redondeo de monthEnd y con el de la hoja,
        # contra lo que pide la app el 1 nov después de anotar octubre con «Ya pagué».
        E13=[{'id':'d0','name':'Tarjeta 0','type':'card','balance':31394.59,'apr':29.9,'min':5000,'due':13,'ins':0},{'id':'d1','name':'Préstamo 1','type':'loan','balance':684614.72,'apr':27.75,'min':46135,'due':6,'ins':0}]
        R['E13']=await caso(b,'redondeo de P1',E13,71135,'avalanche',23,[
            ('js','2026-10-27T10:00:00',p1(cent=True),'27_oct_P1_en_centimos'),('js','2026-10-27T10:00:00',p1(v='v5'),'27_oct_P1_como_la_hoja_v5'),('js','2026-10-27T10:00:00',p1(),'27_oct_P1_hoja_entera_v6'),
            ('js','2026-10-27T10:00:00',"()=>S.debts.map(d=>[d.name,cents(d.balance*d.apr/1200),estInterest(d.balance,d.apr,S.cur)])",'interes_octubre_centimos_y_hoja'),
            ('payfull','2026-10-27T10:00:00','Tarjeta 0','-'),('payfull','2026-10-27T10:00:00','Préstamo 1','-'),('read','2026-11-01T10:00:00',None,'1_nov')])
        # E14 · el orden (febrero, día de pago 30; la Visa vence el 28 y tiene dos filas en la tarjeta: 28 feb y 28 mar; el Préstamo vence el 5, el de febrero anotado el 5).
        F1d=[dict(F2[0]),dict(F2[1],due=5)]
        base14=[('payfull','2027-02-05T10:00:00','Préstamo','-')]
        R['E14a_hoy_primero']=await caso(b,'«Sí»: febrero primero',F1d,80000,'snowball',30,base14+[('tarjeta','2027-02-28T10:00:00',p1(),'tarjeta_marzo'),
            ('payfull','2027-02-28T10:00:00','Visa','visa_feb'),('adel','2027-02-28T10:00:00',['Visa',['de','tarjeta_marzo'],'2027-03',None],'visa_mar'),
            ('adel','2027-02-28T10:00:00',['Préstamo',['de','tarjeta_marzo'],'2027-03',None],'prestamo_mar'),('read','2027-03-01T10:00:00',None,'1_mar')],U['m1'],'2027-02-01')
        R['E14a_siguiente_primero']=await caso(b,'«Sí»: marzo primero',F1d,80000,'snowball',30,base14+[('tarjeta','2027-02-28T10:00:00',p1(),'tarjeta_marzo'),
            ('adel','2027-02-28T10:00:00',['Visa',['de','tarjeta_marzo'],'2027-03',None],'visa_mar'),('adel','2027-02-28T10:00:00',['Préstamo',['de','tarjeta_marzo'],'2027-03',None],'prestamo_mar'),
            ('payfull','2027-02-28T10:00:00','Visa','visa_feb'),('read','2027-03-01T10:00:00',None,'1_mar')],U['m1'],'2027-02-01')
        # E14b · la 1 B: la Visa de febrero a medias (₡20,000); la de marzo se anota «porque la de febrero ya está anotada»; después el resto de febrero.
        # E14c · lo mismo con la regla de la versión 5: la de marzo solo cuando la de febrero está pagada.
        R['E14b_anotada']=await caso(b,'1 B, febrero a medias, marzo, resto de febrero',F1d,80000,'snowball',30,base14+[('pay','2027-02-28T10:00:00',['Visa',20000],'visa_feb_a_medias'),
            ('tarjeta','2027-02-28T10:00:00',p1(),'tarjeta_marzo'),('adel','2027-02-28T10:00:00',['Visa',['de','tarjeta_marzo'],'2027-03',None],'visa_mar'),
            ('payfull','2027-02-28T10:00:00','Visa','resto_visa_feb'),('read','2027-03-01T10:00:00',None,'1_mar')],U['m1'],'2027-02-01')
        R['E14c_pagada']=await caso(b,'1 B, febrero a medias, resto de febrero, marzo',F1d,80000,'snowball',30,base14+[('pay','2027-02-28T10:00:00',['Visa',20000],'visa_feb_a_medias'),
            ('payfull','2027-02-28T10:00:00','Visa','resto_visa_feb'),('tarjeta','2027-02-28T10:00:00',p1(),'tarjeta_marzo'),
            ('adel','2027-02-28T10:00:00',['Visa',['de','tarjeta_marzo'],'2027-03',None],'visa_mar'),('read','2027-03-01T10:00:00',None,'1_mar')],U['m1'],'2027-02-01')
        # E15 · la 4B (sale igual, con candado por deuda), con la 1 B, en E3: la Visa de noviembre queda con candado mientras la de octubre esté sin pagar.
        R['E15']=await caso(b,'4B con candado, E3, la 1 B',visa60,80000,'snowball',30,[('payfull','2026-10-05T10:00:00','Préstamo','-'),
            ('tarjeta','2026-10-30T10:00:00',p1(['Visa']),'tarjeta_30_oct'),('adel','2026-10-30T10:00:00',['Préstamo',['de','tarjeta_30_oct'],'2026-11',None],'prestamo_nov'),
            ('payfull','2026-10-31T10:00:00','Visa','visa_oct_el_31'),('tarjeta','2026-10-31T10:00:00',p1(),'tarjeta_31_oct'),
            ('adel','2026-10-31T10:00:00',['Visa',['de','tarjeta_31_oct'],'2026-11',None],'visa_nov'),('read','2026-11-01T10:00:00',None,'1_nov'),
            ('payfull','2026-11-01T10:00:00','Préstamo','resto_prestamo_el_1'),('read','2026-11-01T10:00:00',None,'1_nov_final')],U['m1'])
        R['E15o']=await caso(b,'E3: lo que tiene que dar (la Visa de octubre el 31, noviembre el 1)',visa60,80000,'snowball',30,[('payfull','2026-10-05T10:00:00','Préstamo','-'),
            ('payfull','2026-10-31T10:00:00','Visa','-'),('payfull','2026-11-01T10:00:00','Préstamo','-'),('payfull','2026-11-01T10:00:00','Visa','-'),('read','2026-11-01T10:00:00',None,'1_nov')])
        # ===== Versión 6 =====
        # E13b · punto 1 a: E13 con la Tarjeta pagada a medias el 10 de octubre (₡3,000, con ₡300.40 de intereses escritos). El 27: P1 en sus tres versiones; oráculo el 1 nov.
        R['E13b']=await caso(b,'E13 con la Tarjeta a medias el 10 (₡3,000, ₡300.40 de intereses)',E13,71135,'avalanche',23,[
            ('payint','2026-10-10T10:00:00',['Tarjeta 0',3000,'300.40'],'tarjeta_a_medias_10_oct'),('p1s','2026-10-27T10:00:00',None,'27_oct_P1'),
            ('pagar_todo','2026-10-27T10:00:00',None,'oraculo_27_oct'),('read','2026-11-01T10:00:00',None,'1_nov')])
        # E16 · punto 1 b: el tope de la hoja (el mínimo de la Micro no cubre su interés), bola de nieve, hoy 27 de octubre, sin pagos
        TOPE=[{'id':'s','name':'Tienda','type':'card','balance':20000,'apr':24,'min':5000,'due':8,'ins':0},{'id':'m','name':'Micro','type':'card','balance':1034847.18,'apr':51.51,'min':41454,'due':10,'ins':0},
              {'id':'q','name':'Préstamo','type':'loan','balance':1067488,'apr':18,'min':30000,'due':12,'ins':0}]
        R['E16']=await caso(b,'el tope de la hoja',TOPE,91854,'snowball',30,[('read','2026-10-27T10:00:00',None,'27_oct'),('p1s','2026-10-27T10:00:00',None,'27_oct_P1'),
            ('pagar_todo','2026-10-27T10:00:00',None,'oraculo_27_oct'),('read','2026-11-01T10:00:00',None,'1_nov')])
        # E17 · punto 1 c y punto 2: covered (un pago de antes del plan de ₡80,000 el 3 de octubre cubre el mes), Visa ₡43,000; hoy 30 de octubre.
        # «R3»: ¿la Visa y el Préstamo tienen fila en «Pagos de este mes»? ¿monthDone? ¿alguna fila del mes de hoy sin pagar?
        V43=[{'id':'v1','name':'Visa','type':'card','balance':43000,'apr':40,'min':10000,'due':15,'ins':0},{'id':'p1','name':'Préstamo','type':'loan','balance':800000,'apr':24,'min':35000,'due':5,'ins':0}]
        PRE="()=>{S.payments.push({id:'pre1',debt:'onb1',date:'2026-10-03',total:80000,interest:0,ins:0,pre:1,name:'Mi deuda'});save(true);render(true);return S.payments.length;}"
        R3J="()=>{const mp=monthPayments();return {filas:mp.map(x=>[x.d.name,x.amount,!!x.paid,!!x.d.gone]),covered:[...mp.covered],por_deuda:S.debts.map(d=>({deuda:d.name,tiene_fila:mp.some(x=>x.d.id===d.id),fila_pagada:mp.some(x=>x.d.id===d.id&&x.paid),monthDone:monthDone(d,mp),ninguna_fila_sin_pagar:!mp.some(x=>x.d.id===d.id&&!x.paid)}))};}"
        R['E17']=await caso(b,'covered, Visa ₡43,000',V43,80000,'snowball',30,[('js','2026-10-03T10:00:00',PRE,'pago_de_antes_3_oct'),('read','2026-10-30T10:00:00',None,'30_oct'),
            ('js','2026-10-30T10:00:00',R3J,'30_oct_R3'),('p1s','2026-10-30T10:00:00',None,'30_oct_P1'),('pagar_todo','2026-10-30T10:00:00',None,'oraculo_30_oct'),('read','2026-11-01T10:00:00',None,'1_nov')])
        # E18 · punto 1 d: dólares, pago al mes con céntimos ($282.67), tres tarjetas, avalancha, día 30, hoy 26 de octubre, sin pagos (el estado 76 de la revisión)
        USD=[{'id':'d0','name':'Tarjeta 0','type':'card','balance':1211.01,'apr':51.51,'min':39.29,'due':10,'ins':0},{'id':'d1','name':'Tarjeta 1','type':'card','balance':1341.62,'apr':40,'min':131.41,'due':17,'ins':0},
             {'id':'d2','name':'Tarjeta 2','type':'card','balance':1569.8,'apr':12,'min':101.97,'due':27,'ins':0}]
        R['E18']=await caso(b,'dólares, $282.67 al mes',USD,282.67,'avalanche',30,[('p1s','2026-10-26T10:00:00',None,'26_oct_P1'),('pagar_todo','2026-10-26T10:00:00',None,'oraculo_26_oct'),
            ('read','2026-11-01T10:00:00',None,'1_nov')],None,'2026-10-01','$')
        # E15b · punto 3: la 4B con la 1 B, E3; la tarjeta ya se contestó el 30 (se anotó el Préstamo de noviembre) y la Visa de octubre se anota el 31: la Visa de noviembre,
        # que tenía candado, se anota el 1 con «Ya pagué» de siempre. Contra E15 (la Visa de noviembre el 31 desde la tarjeta) y E15o (cada cosa en su día).
        R['E15b']=await caso(b,'4B, la fila con candado se anota el 1 con «Ya pagué»',visa60,80000,'snowball',30,[('payfull','2026-10-05T10:00:00','Préstamo','-'),
            ('tarjeta','2026-10-30T10:00:00',p1(['Visa']),'tarjeta_30_oct'),('adel','2026-10-30T10:00:00',['Préstamo',['de','tarjeta_30_oct'],'2026-11',None],'prestamo_nov'),
            ('payfull','2026-10-31T10:00:00','Visa','visa_oct_el_31'),('read','2026-11-01T10:00:00',None,'1_nov'),
            ('payfull','2026-11-01T10:00:00','Préstamo','resto_prestamo_el_1'),('payfull','2026-11-01T10:00:00','Visa','visa_nov_el_1'),('read','2026-11-02T10:00:00',None,'2_nov')],U['m1'])
        # E12b · punto 3, con la 1 A: el candado mirado al dibujar la tarjeta (mal). La Visa de marzo tiene candado porque la de febrero, que está en la misma tarjeta,
        # no estaba pagada: «Sí» anota febrero y el Préstamo de marzo, y salta la Visa de marzo. Contra E12_sin_el_atajo (el candado mirado después de anotar febrero).
        R['E12b']=await caso(b,'febrero, «Sí» con el candado mirado al dibujar',F2,80000,'snowball',30,[('tarjeta','2027-02-28T10:00:00',p1(),'tarjeta_marzo'),
            ('payfull','2027-02-28T10:00:00','Visa','si_visa_feb'),('payfull','2027-02-28T10:00:00','Préstamo','si_prestamo_feb'),
            ('adel','2027-02-28T10:00:00',['Préstamo',['de','tarjeta_marzo'],'2027-03',None],'si_prestamo_mar'),('read','2027-03-01T10:00:00',None,'1_mar')],U['m1'],'2027-02-01')
        # E19 · punto 4: la hoja «Ya pagué» de noviembre abierta el 30 de octubre (E1, la Tarjeta de octubre pagada el 15), en copias del PRO que imitan M1.
        # m1_hoja_hoy: shPay como hoy (las cuatro llamadas con el mes de la fecha); m1_hoja_abre: el mes de la fila solo al abrir (PI0 y la póliza);
        # m1_hoja_todo: el mes de la fila también en upd y en sync. Se lee «Intereses incluidos» al abrir y después de escribir el monto (sync).
        HJ="""()=>{const d=S.debts[0];HM='2026-11';shPay(d.id,55500);const r={al_abrir:num('pInt')};const e=$('pTotal');e.value='55500';e.dispatchEvent(new Event('input',{bubbles:true}));
          r.despues_de_escribir_el_monto=num('pInt');r.baja_la_deuda=($('ypB')&&$('ypB').querySelector('.num')||{}).textContent;r.linea=($('pOver')||{}).textContent;closeSheet(true);HM=null;return r;}"""
        if 'm1_hoja_todo' in U:
            R['E19']={k:await caso(b,'E1, hoja de noviembre el 30 oct, copia '+k,tarjeta,55500,'snowball',30,[('payfull','2026-10-15T10:00:00','Tarjeta BAC','-'),
                ('js','2026-10-30T10:00:00',HJ,'hoja_nov_30_oct')],U[k]) for k in ('m1_hoja_hoy','m1_hoja_abre','m1_hoja_todo')}
        else: R['E19']='esta copia no trae el shPay del PRO (upd con payInt): no aplica'
        # E19_anotado · C1 (versión 6.1): lo mismo, pero se escribe el monto y se anota (payConfirm guarda el 1 de noviembre: PC). «Terminás» el 30 de octubre y el 1 de noviembre.
        # Contra E1 «el_1_nov_anotado_ese_dia» (lo de noviembre anotado el 1 de noviembre en el PRO tal cual: ago. 2028, saldo ₡842,145).
        HJA="""()=>{const d=S.debts[0];HM='2026-11';shPay(d.id,55500);const e=$('pTotal');e.value='55500';e.dispatchEvent(new Event('input',{bubbles:true}));
          const r={intereses_al_anotar:num('pInt')};payConfirm(d.id);HM=null;const p=S.payments[S.payments.length-1];r.guardado=[p.date,p.total,p.interest];r.saldo=d.balance;return r;}"""
        LEE="()=>({terminas:("+END+")(),saldo:S.debts[0].balance})"
        # E19_20000 · C2 (versión 6.1): ₡20,000 en la hoja de noviembre, menos que el interés de noviembre (₡26,145). Qué dicen «Bajó la deuda» (sale del campo:
        # tot − intereses − póliza, :2677/:2680) y la línea de abajo (#pOver, la elige upd con payInt, :2681), al abrir y después de escribir el monto. Sin anotar.
        H20="""()=>{const d=S.debts[0];HM='2026-11';shPay(d.id,20000);const n=x=>($(x)&&$(x).querySelector('.num')||{}).textContent;
          const r={al_abrir:{intereses:num('pInt'),bajo_la_deuda:n('ypB'),linea:($('pOver')||{}).textContent}};const e=$('pTotal');e.value='20000';e.dispatchEvent(new Event('input',{bubbles:true}));
          r.despues_de_escribir={intereses:num('pInt'),bajo_la_deuda:n('ypB'),linea:($('pOver')||{}).textContent};closeSheet(true);HM=null;return r;}"""
        # E19_fecha · C2 (versión 6.1; U2 reglas 4 y 5): en la hoja de noviembre, escribir ₡55,500 y cambiar la fecha al 15 de octubre. Con sync por la fecha,
        # el interés pasa al mes de octubre (ya pagado: ₡0); con sync por el mes de la fila, se queda en el de noviembre. Sin anotar.
        HF="""()=>{const d=S.debts[0];HM='2026-11';shPay(d.id,55500);const e=$('pTotal');e.value='55500';e.dispatchEvent(new Event('input',{bubbles:true}));const r={antes:num('pInt')};
          const f=$('pDate');f.value='2026-10-15';f.dispatchEvent(new Event('change',{bubbles:true}));r.con_fecha_15_oct=num('pInt');r.bajo_la_deuda=(($('ypB')&&$('ypB').querySelector('.num'))||{}).textContent;closeSheet(true);HM=null;return r;}"""
        if 'm1_hoja_todo' in U:
            R['E19_20000']={k:(await caso(b,'E1, ₡20,000 en la hoja de noviembre el 30 oct, copia '+k,tarjeta,55500,'snowball',30,[('payfull','2026-10-15T10:00:00','Tarjeta BAC','-'),
                ('js','2026-10-30T10:00:00',H20,'r')],U[k])) for k in ('m1_hoja_hoy','m1_hoja_abre','m1_hoja_abre_upd','m1_hoja_todo')}
            R['E19_fecha']={k:(await caso(b,'E1, hoja de noviembre con la fecha cambiada al 15 oct, copia '+k,tarjeta,55500,'snowball',30,[('payfull','2026-10-15T10:00:00','Tarjeta BAC','-'),
                ('js','2026-10-30T10:00:00',HF,'r')],U[k])) for k in ('m1_hoja_hoy','m1_hoja_abre','m1_hoja_todo')}
        if 'm1_hoja_todo' in U:
            R['E19_anotado']={k:await caso(b,'E1, hoja de noviembre anotada el 30 oct, copia '+k,tarjeta,55500,'snowball',30,[('payfull','2026-10-15T10:00:00','Tarjeta BAC','-'),
                ('js','2026-10-30T10:00:00',HJA,'anotado_30_oct'),('js','2026-10-30T12:00:00',LEE,'30_oct_despues'),('js','2026-11-01T10:00:00',LEE,'1_nov')],U[k]) for k in ('m1_hoja_hoy','m1_hoja_abre','m1_hoja_todo')}
        # E20 · punto 5 (Y25 con el PRO): la cajita «Por semana» (proBox) con el 30 que guarda la bienvenida y con el 15 real. Lo que te queda ₡650,000
        # (salario ₡1,000,000, lo básico ₡300,000, una tarjeta con ₡50,000 al mes), ₡35,000 de Gustitos el 18 de octubre. Solo con el PRO.
        Y25J="""(P)=>{if(typeof proBox!=='function')return 'sin PRO';S.salary=1000000;S.essentials=300000;S.fund={balance:0,monthly:0};S.yearly=[];
          S.pro={on:true,g:[{id:'g1',d:'2026-10-18',a:35000,k:'gus',g:'q',m:'',src:'mano'}],q:{on:false,a:0}};S.payday=P;save(true);render(true);const b=proBox();return b&&{free:freeCash(),G:b.G,d:b.d,k:b.k,por_dia:b.per,cajita:b.n};}"""
        R['E20']={}
        for hoy in ('2026-10-10','2026-10-20','2026-10-23','2026-10-24','2026-10-29'):   # versión 6.1: el 24 y el 29 (la cajita «Hasta el 30», C3 de la revisión del PRO)
            for P in (30,15):
                R['E20'][f'hoy_{hoy}_dia_{P}']=(await caso(b,'Y25 con el PRO',tarjeta[:1],55500,'snowball',30,[('js',hoy+'T10:00:00',"()=>{S.debts[0].min=50000;S.budget=50000;save(true);return 1;}",'-'),
                    ('js',hoy+'T10:00:00',f"()=>({Y25J})({P})",'r')]))['r']
        shutil.rmtree(tmp)
        R['E5d_cambio_de_dia']=cambio_de_dia()
        R['E5_periodos']=barrido()
        R['E5c_vence_en_el_periodo']=barrido_vence()
        R['E5b_modelo_contra_app']=await contra_app(b)
        R['E6_dia_de_pago_escrito']=await lectura_dia(b)
        await b.close()
    print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
