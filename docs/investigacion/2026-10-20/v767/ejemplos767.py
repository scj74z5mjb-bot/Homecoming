# Ejemplos para el borrador de la v7.67 «¿Ya pagaste?» (no es una prueba: no usa assert y no puede fallar contra el código).
# Corre las funciones de la v7.64 (proto/v764 @ f4a47a6) con reloj fijo para ver qué dan HOY los casos del borrador.
# Versión 3 (20 oct): E1 gana «anotado el 1 de noviembre» (pregunta 4 A) y E3 gana «la Visa de octubre anotada el 30» (foto 3E).
# Versión 2 (20 oct): agrega E5c (modelo de la opción B de la pregunta 3: cada deuda con el pago que vence en el período) y E7 (día de pago 15, las fotos de la pregunta 3).
# Las funciones que usa no cambian en la v7.65 (proto/v765 @ 4c098fc); se puede correr con esa copia también.
# Uso: APP_HTML=/ruta/a/app/index.html CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python ejemplos767.py
# Imprime JSON. El barrido de períodos (E5) es un modelo aparte escrito desde el spec, en Python, sin leer el JS.
import os, json, asyncio, datetime as dt, random
from playwright.async_api import async_playwright
APP_HTML=os.environ.get('APP_HTML') or ''
APP='file://'+os.path.abspath(APP_HTML)
CHROME=os.environ.get('CHROME') or None
CR='-06:00'

SETUP="""([debts,budget,method,payday])=>{S.lang='es';S.cur='₡';S.onboarded=true;S.toured=true;S.planDone=true;S.demo=undefined;S.debts=debts.map(d=>({...d}));
  S.budget=budget;S.method=method;S.payday=payday;S.salary=650000;S.essentials=300000;S.fund={balance:0,monthly:0};S.yearly=[];S.payments=[];S.aguinaldo=0;save(true);return true;}"""
ROWS="()=>monthPayments().map(x=>[x.d.name,x.amount,!!x.paid,x.part||0])"
PROJ="()=>{const sp=monthSplit(S.debts,S.budget,S.method);return S.debts.map((d,i)=>[d.name,sp.amount[i]]).filter(x=>x[1]>0);}"   # P2: el mes 1 del motor con los saldos de hoy
MES2="""()=>{const g=goneSum(S.debts,S.budget),E=f5Base(S.debts,S.budget,S.method,g),me=monthEnd(S.debts,S.budget,S.method,undefined,E,g);
  const ds=me?S.debts.map((d,i)=>({...d,balance:me.bal[i],xc:0})):S.debts;const sp=monthSplit(ds,S.budget,S.method);return S.debts.map((d,i)=>[d.name,sp.amount[i]]).filter(x=>x[1]>0);}"""   # P1: como si lo que falta de este mes se pagara (fin de mes de monthEnd)
END="()=>{const R=simulate(S.debts,S.budget,S.method),e=planEndQ(S.debts,S.budget,S.method,R,monthPayments());return e?[e.m,e.sh,monthShort(e.m,e.sh)]:null;}"
PAY="""([name,amount])=>{const d=S.debts.find(x=>x.name===name);shPay(d.id,amount);const f=[num('pTotal'),$('pInt')?num('pInt'):null,$('pDate').value];payConfirm(d.id);
  const p=S.payments[S.payments.length-1];return {hoja:f,guardado:[p.date,p.total,p.interest,p.ins],saldo:d.balance};}"""
PARTS="()=>{const p=monthParts(),pd=paydays();return {debt:p.debt,paid:p.paid,live:p.live,last:localISO(pd.last),next:localISO(pd.next),days:pd.days};}"

def when(s): return s+CR

async def caso(b, nombre, debts, budget, method, payday, pasos):
    ctx=await b.new_context(locale='es-CR',timezone_id='America/Costa_Rica'); pg=await ctx.new_page(); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.clock.set_fixed_time(when('2026-10-01T10:00:00')); await pg.goto(APP); await pg.wait_for_timeout(300)
    await pg.evaluate(SETUP,[debts,budget,method,payday])
    out={'caso':nombre}
    for kind,fecha,arg,etq in pasos:
        await pg.clock.set_fixed_time(when(fecha)); await pg.wait_for_timeout(50)
        if kind=='pay':
            rows=await pg.evaluate(ROWS); amt=arg[1] if arg[1] is not None else next(r[1] for r in rows if r[0]==arg[0] and not r[2])
            out[etq]=await pg.evaluate(PAY,[arg[0],amt]); await pg.wait_for_timeout(400)
        elif kind=='payfull':   # «Ya pagué» con lo que pide la fila de la deuda en la lista del mes (lo que haría «Sí» si anotara)
            rows=await pg.evaluate(ROWS); amt=next((r[1] for r in rows if r[0]==arg and not r[2]),None)
            out[etq]={'monto_de_la_fila':amt,'res':(await pg.evaluate(PAY,[arg,amt])) if amt else None}; await pg.wait_for_timeout(400)
        elif kind=='read':
            out[etq]={'filas_mes_calendario':await pg.evaluate(ROWS),'P2_mes1_con_saldos_de_hoy':await pg.evaluate(PROJ),'P1_mes2_si_se_paga_lo_que_falta':await pg.evaluate(MES2),
                      'terminas':await pg.evaluate(END),'periodo_y_R6a':await pg.evaluate(PARTS)}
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
        quince=[dict(dos[0],due=20),dos[1]]
        R['E7']=await caso(b,'día de pago 15, préstamo el 10, Visa el 20',quince,80000,'snowball',15,[
            ('payfull','2026-10-10T10:00:00','Préstamo','oct_10'),
            ('read','2026-10-15T10:00:00',None,'el_15_oct'),
            ('read','2026-11-01T10:00:00',None,'el_1_nov_sin_anotar_la_visa')])
        R['E5_periodos']=barrido()
        R['E5c_vence_en_el_periodo']=barrido_vence()
        R['E5b_modelo_contra_app']=await contra_app(b)
        R['E6_dia_de_pago_escrito']=await lectura_dia(b)
        await b.close()
    print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
