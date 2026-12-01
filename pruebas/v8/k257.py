"""spec 6v8.121 (K257; Wil 1 dic 07:32:45Z, «2. Antes de la beta»): si lo anotado este mes a una deuda llega al mínimo de su base F1,
el final del mes 1 (8e.1 B, monthEnd) no vuelve a sumar el interés que la persona no anotó. Reloj 13 nov 2026.
Casos:
  spec        el caso de 6v8.121 punto 5 (Revisión 2): «Todas mis deudas» ₡100,000 al 20 %, mínimo ₡30,000, ₡30,000 anotados este mes con el
              interés en 0. «Con tu plan» (minVsPlan A): ₡30,000 → ₡3,802; ₡30,001 → ₡3,802 (antes ₡6,116); ₡31,000 → ₡3,632 y «te ahorrás ₡170».
  pantalla    por la hoja «Ya pagué» de verdad: una tarjeta ₡100,000 al 20 %, mínimo ₡30,000; se anotan ₡30,000 cambiando «Intereses incluidos»
              a 0. Con ₡30,001 al mes, la hoja «Tus intereses» dice en «Con tu plan» lo mismo que con ₡30,000 (antes subía), y con ₡31,000
              baja: así «Subí el pago y ahorrás» (int_same), que sale con ₡30,000 y ₡30,001, dice la verdad. Lo guardado tiene interés 0.
  campo       control: lo mismo con el interés que propone el campo (sin tocarlo): con y sin 6v8.121 (window.__k257) todo igual, en la misma
              página: A, B, «Terminás» y las filas, a ₡30,000, ₡30,001, ₡31,000 y ₡45,000.
  bajo        control: ₡20,000 anotados con el interés en 0 (menos que el mínimo): con y sin 6v8.121 todo igual.
  centimos    (6v8.121 punto 7) ₡29,999.40 anotados con un mínimo de ₡30,000: no llega; la fila pide ₡1 y con y sin 6v8.121 todo igual.
  bienvenida  (punto 7) un pago pre:1 de ₡20,000 a la tarjeta (copia de 6v8.108, con su interés estimado) y un «Ya pagué» de ₡10,000 con el
              interés en 0: juntos llegan al mínimo; con ₡30,001 el interés del mes de la tarjeta (planEndQ F.ii) es lo anotado (copia + pago),
              y sin 6v8.121 suma más (lo que falta sobre F1).
  k267        (punto 9, voto de K267) tarjeta ₡353,524 al 36 %, mínimo ₡5,000; «Ya pagué» ₡5,000 por la hoja con el interés en ₡0 y «No, me
              falta pagar»; con ₡25,000 al mes el fin del mes es ₡339,129.72 y «Terminás» mayo de 2028, como antes de 6v8.121 (el pago no llega al
              interés del mes). K257LLEGA=0 (window.__k257llega=false, sin esa condición) da ₡328,524 y abril, y tiene que fallar.
  dolares     (Revisión 3, D1) la tarjeta en dólares, $3,535.20 al 36 % (la hoja dice $106.06): $106.03 con $0 no llega y el plan suma el
              interés como sin K257; $106.06 llega y K257 actúa. Falla con estInterest(…,'₡') en la condición (mutante mDolar de Revisión 3).
  sinfila     (punto 7) un pago pre:1 sin respuesta que cubre el mes (D1 «cubierto»): la tarjeta no tiene fila; con y sin 6v8.121 todo igual.
  En spec y pantalla, la frase «te ahorrás» de la hoja con ₡31,000 es «Solo el mínimo» menos «Con tu plan» con las cifras que muestra.
Uso (desde pruebas/): CHROME=/opt/pw-browsers/chromium python3 v8/k257.py · APPDIR= otra app · SOLO=spec,pantalla · K257=0 (window.__k257=false,
la regla de antes) tiene que fallar en spec y pantalla. Imprime JSON por caso y «k257: N de M casos». Sale con 1 si algo falla. No comprobado en iPhone."""
import asyncio, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, '..', 'v7116')); import _c116 as C
from playwright.async_api import async_playwright
APPDIR = os.environ.get('APPDIR') or os.path.join(AQUI, '..', '..', 'app')
RELOJ = '2026-11-13T10:00:00-06:00'
INIT = ('window.__k257=false;',) if os.environ.get('K257') == '0' else ()
if os.environ.get('K257LLEGA') == '0': INIT += ('window.__k257llega=false;',)   # 6v8.121 punto 9: sin «llega al interés»; k267 tiene que fallar
if os.environ.get('K257REDONDEO') == '0': INIT += ('window.__k257redondeo=false;',)   # 6v8.121 punto 10: compara en céntimos; borde tiene que fallar
LEER = """(bs)=>bs.map(b=>{S.budget=b;const P=plan(),mp=monthPayments(),Q=P.ok?planEndQ(S.debts,b,S.method,P,mp):null,v=minVsPlan();
 return {b,A:v&&v.A,B:v&&v.B,save:v&&v.save,same:!!(v&&v.save===0&&v.mA>0&&v.later),t:Q&&Number.isFinite(Q.m)?calN(Q.m,Q.sh):null,filas:mp.map(x=>[x.d.id,x.amount,!!x.paid])}})"""
DOS = """(bs)=>{const k=window.__k257,L=__LEER__;try{window.__k257=true;const a=L(bs);window.__k257=false;const b=L(bs);return {con:a,sin:b}}finally{window.__k257=k}}""".replace('__LEER__', LEER)

def est_o(tot):
    d = C.deuda('o', 'Todas mis deudas', 'loan', 100000.0, 30000.0, 15, apr=20, onb=True)
    return C.estado([d], [dict(id='w1', debt='o', date='2026-11-02', total=tot, interest=0, ins=0, pre=1)], budget=30000)
def est_c():
    d = C.deuda('o', 'Todas mis deudas', 'loan', 100000.6, 30000.0, 15, apr=20, onb=True)
    return C.estado([d], [dict(id='w1', debt='o', date='2026-11-02', total=29999.4, interest=0, ins=0, pre=1)], budget=30000)
def est_b():
    return C.estado([C.deuda('v', 'Visa', 'card', 80000.0, 30000.0, 15, apr=20)], [dict(id='g1', debt='gone', date='2026-11-03', total=20000, interest=0, ins=0, pre=1, to='v'),
                    dict(id='w1', debt='v', date='2026-11-05', total=10000, interest=0, ins=0)], budget=30000)
def est_s():
    return C.estado([C.deuda('v', 'Visa', 'card', 100000.0, 30000.0, 15, apr=20)], [dict(id='g1', debt='gone', date='2026-11-03', total=30000, interest=0, ins=0, pre=1)], budget=30000)
def est_t():   # 6v8.121 punto 9 (K267): tarjeta ₡353,524 al 36 %, mínimo ₡5,000; el interés del mes es ₡10,605.72
    return C.estado([C.deuda('v', 'Tarjeta', 'card', 353524.0, 5000.0, 20, apr=36)], [], budget=25000, startAt='2026-10-01')

def est_tb(bal):   # 6v8.121 punto 10 (K279): la misma tarjeta con otro saldo
    return C.estado([C.deuda('v', 'Tarjeta', 'card', bal, 5000.0, 20, apr=36)], [], budget=25000, startAt='2026-10-01')
def est_p():   # 6v8.121 punto 10: préstamo ₡500,000 al 24 % (interés ₡10,000), cuota ₡12,000, póliza ₡3,000
    d = C.deuda('v', 'Préstamo', 'loan', 500000.0, 12000.0, 20, apr=24); d['ins'] = 3000
    return C.estado([d], [], budget=25000, startAt='2026-10-01')
FIN = """(b)=>{const k=window.__k257,f=()=>{S.budget=b;const P=plan(),mp=monthPayments(),Q=planEndQ(S.debts,b,S.method,P,mp);return {fin:Q.F&&Q.F.bal[0],lbl:monthsLabel(Q.m,Q.sh)}};
 try{window.__k257=k;const a=f();window.__k257=false;const o=f();return {app:a,sin_k257:o}}finally{window.__k257=k}}"""

def est_d(bal):   # Revisión 3 D1: la misma tarjeta en dólares; el interés de la hoja va al céntimo
    return C.estado([C.deuda('v', 'Tarjeta', 'card', bal, 50.0, 20, apr=36)], [], budget=250, startAt='2026-10-01', cur='$')

def est_v():
    return C.estado([C.deuda('v', 'Visa', 'card', 100000.0, 30000.0, 15, apr=20)], [], budget=30000)

HOJA = [None]
async def anotar(pg, tot, interes):
    await pg.evaluate("()=>{tab='today';render(true);shPay('v')}"); await pg.wait_for_selector('#sheet [data-action=pay-confirm]', state='visible'); await C.esperar(pg, 400)
    await C.llenar(pg, '#pTotal', str(tot)); await C.esperar(pg, 300)
    campo = await pg.evaluate("()=>num('pInt')")
    if interes is not None:  # «Intereses incluidos» vive en el desplegable de la hoja: se abre tocándolo, como la persona
        await pg.click('#sheet details.yp-more summary'); await C.esperar(pg, 300); await C.llenar(pg, '#pInt', str(interes)); await C.esperar(pg, 200)
    HOJA[0] = await pg.evaluate("()=>(document.getElementById('sheet').innerText||'').replace(/\\s+/g,' ')")   # lo que dice la hoja antes de anotar
    await pg.click('#sheet [data-action=pay-confirm]'); await C.esperar(pg, 1200)
    preg = await pg.evaluate("()=>{const b=document.querySelectorAll('#sheet.open [data-action=pay-all]');if(b.length<2)return false;b[1].click();return true}")
    await C.esperar(pg, 1500)
    g = await pg.evaluate("()=>{const p=S.payments[S.payments.length-1];return p&&{debt:p.debt,total:p.total,interest:p.interest,ins:p.ins}}")
    return campo, preg, g

async def hoja(pg, b):
    await pg.evaluate("(b)=>{S.budget=b;save(true);closeSheet&&closeSheet();tab='progress';render(true);shInt()}", b); await C.esperar(pg, 700)
    t = await pg.evaluate("()=>(document.getElementById('sheet').innerText||'').replace(/\\s+/g,' ')")
    await pg.evaluate("()=>closeSheet()"); await C.esperar(pg, 300)
    return t

async def main():
    res = {'app': APPDIR, 'k257': os.environ.get('K257', '1')}; malos = []; casos = 0
    def caso(n, ok, d): nonlocal casos; casos += 1; res[n] = dict(ok=ok, **d); (malos.append(n) if not ok else None); print(n, json.dumps(res[n], ensure_ascii=False))
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        solo = C.SOLO or ['spec', 'pantalla', 'campo', 'bajo']
        if 'spec' in solo:
            ctx, pg, errs = await C.abrir(b, est_o(30000), reloj=RELOJ, carpeta=APPDIR, init=INIT, fijo=True)
            r = await pg.evaluate(LEER, [30000, 30001, 31000])
            ok = [x['A'] for x in r] == [3802, 3802, 3632] and r[2]['save'] == 170 and not errs
            caso('spec', ok, dict(A=[x['A'] for x in r], save=[x['save'] for x in r], quiero='3802, 3802, 3632; te ahorrás 170', errs=errs[:3])); await ctx.close()
        if 'pantalla' in solo:
            ctx, pg, errs = await C.abrir(b, est_v(), reloj=RELOJ, carpeta=APPDIR, init=INIT, fijo=True)
            campo, preg, g = await anotar(pg, 30000, 0)
            r = await pg.evaluate(LEER, [30000, 30001, 31000])
            h1 = await hoja(pg, 30001); mA = await pg.evaluate('(x)=>money(x)', r[0]['A'])
            frase = 'Subí el pago y ahorrás' in h1
            ok = (g and g['interest'] == 0 and g['total'] == 30000 and r[1]['A'] == r[0]['A'] and r[2]['A'] < r[0]['A']
                  and mA in h1 and not errs)
            caso('pantalla', ok, dict(campo_proponia=campo, pregunta=preg, guardado=g, A=[x['A'] for x in r], same=[x['same'] for x in r], frase_30001=frase, monto=mA,
                                      hoja_30001=h1[:400], errs=errs[:3])); await ctx.close()
        AH = r"""()=>{const L=(document.getElementById('sheet').innerText||'').split('\n').map(x=>x.trim()).filter(Boolean),n=x=>+String(x).replace(/[^0-9]/g,''),i=L.indexOf('Con tu plan te ahorrás en intereses'),
          p=L.findIndex(x=>x==='Con tu plan'),m=L.findIndex(x=>x==='Solo el mínimo'),num=k=>{for(let j=k+1;j<L.length;j++)if(/₡/.test(L[j]))return n(L[j]);return null};return {ah:i<0?null:num(i),plan:p<0?null:num(p),min:m<0?null:num(m)}}"""
        if 'spec' in solo or 'pantalla' in solo:
            for n, e in (('frase_spec', est_o(30000)),):
                ctx, pg, errs = await C.abrir(b, e, reloj=RELOJ, carpeta=APPDIR, init=INIT, fijo=True)
                await pg.evaluate("()=>{S.budget=31000;save(true);tab='progress';render(true);shInt()}"); await C.esperar(pg, 700)
                h = await pg.evaluate(AH)
                ok = h['ah'] is not None and h['plan'] is not None and h['min'] is not None and h['ah'] == h['min'] - h['plan'] and not errs
                caso(n, ok, dict(hoja=h, quiero='te ahorrás = Solo el mínimo − Con tu plan, como se ven', errs=errs[:3])); await ctx.close()
        for n, e in (('centimos', est_c()), ('sinfila', est_s())):
            if n not in solo and solo != ['spec', 'pantalla', 'campo', 'bajo']: continue
            ctx, pg, errs = await C.abrir(b, e, reloj=RELOJ, carpeta=APPDIR, fijo=True)
            r = await pg.evaluate(DOS, [30000, 30001, 31000])
            fila = await pg.evaluate("()=>{S.budget=30000;return monthPayments().map(x=>[x.d.id,x.amount,!!x.paid])}")
            extra = (fila == [['o', 1, False]]) if n == 'centimos' else (not any(f[0] == 'v' for f in fila))
            caso(n, r['con'] == r['sin'] and extra and not errs, dict(filas_30000=fila, iguales=r['con'] == r['sin'], con=[[x['A'], x['B'], x['t']] for x in r['con']], errs=errs[:3])); await ctx.close()
        if 'bienvenida' in solo or solo == ['spec', 'pantalla', 'campo', 'bajo']:
            ctx, pg, errs = await C.abrir(b, est_b(), reloj=RELOJ, carpeta=APPDIR, init=INIT, fijo=True)
            r = await pg.evaluate("""()=>{const d=S.debts[0],rec=monthRegK(d).reduce((t,p)=>t+(+p.interest||0),0),tot=monthRegK(d).reduce((t,p)=>t+(+p.total||0),0);S.budget=30001;const P=plan(),mp=monthPayments(),Q=planEndQ(S.debts,30001,S.method,P,mp);
              const k=window.__k257;window.__k257=false;let s0;try{const Q2=planEndQ(S.debts,30001,S.method,plan(),monthPayments());s0=Q2.F&&Q2.F.ii[0]}finally{window.__k257=k}return {rec,tot,ii:Q.F&&Q.F.ii[0],sin:s0,copias:k179Of(d).length}}""")
            ok = r['copias'] == 1 and r['tot'] >= 30000 and r['ii'] is not None and abs(r['ii'] - r['rec']) < .005 and r['sin'] > r['rec'] + .005 and not errs
            caso('bienvenida', ok, dict(r, quiero='ii = lo anotado (copia + pago) con 6v8.121; más sin ella', errs=errs[:3])); await ctx.close()
        for n, inter, tot in (('campo', None, 30000), ('bajo', 0, 20000)):
            if n not in solo: continue
            ctx, pg, errs = await C.abrir(b, est_v(), reloj=RELOJ, carpeta=APPDIR, fijo=True)
            campo, preg, g = await anotar(pg, tot, inter)
            r = await pg.evaluate(DOS, [30000, 30001, 31000, 45000])
            ok = r['con'] == r['sin'] and g and not errs
            caso(n, ok, dict(campo_proponia=campo, pregunta=preg, guardado=g, con=[[x['A'], x['B'], x['t']] for x in r['con']], iguales=r['con'] == r['sin'], errs=errs[:3])); await ctx.close()
        if 'k267' in solo or solo == ['spec', 'pantalla', 'campo', 'bajo']:
            # punto 9: «Ya pagué» ₡5,000 por la hoja con el interés escrito en ₡0 y «No, me falta pagar»; ₡5,000 no llega al interés del mes,
            # así que el plan suma lo que falta, como antes de 6v8.121: fin del mes ₡339,129.72 y mayo de 2028. Sin la condición, ₡328,524 y abril.
            ctx, pg, errs = await C.abrir(b, est_t(), reloj=RELOJ, carpeta=APPDIR, init=INIT, fijo=True)
            campo, preg, g = await anotar(pg, 5000, 0)
            r = await pg.evaluate("()=>{S.budget=25000;const P=plan(),mp=monthPayments(),Q=planEndQ(S.debts,25000,S.method,P,mp);return {fin:Q.F&&Q.F.bal[0],m:Q.m,lbl:monthsLabel(Q.m,Q.sh),fila:mp.map(x=>[x.amount,!!x.paid])}}")
            aviso = await pg.evaluate("()=>{try{const d=S.debts[0];return payInt(d,5000,0).key}catch(e){return String(e)}}")
            ok = g and g['interest'] == 0 and g['total'] == 5000 and r['fin'] is not None and abs(r['fin'] - 339129.72) < .005 and 'mayo de 2028' in r['lbl'] and aviso == 'pay_int_over' and not errs   # R5 de Revisión 3: el aviso también
            caso('k267', ok, dict(campo_proponia=campo, pregunta=preg, guardado=g, plan=r, aviso_de_la_hoja=aviso, quiero='fin del mes ₡339,129.72, mayo de 2028 (sin la condición: ₡328,524, abril)', errs=errs[:3])); await ctx.close()
        if 'borde' in solo or solo == ['spec', 'pantalla', 'campo', 'bajo']:
            # punto 10 (K279): A no llega al interés que dice la hoja (₡10,606) y el plan lo suma, igual que sin K257 (mayo de 2028);
            # B llega (₡10,605) y K257 respeta el ₡0 escrito (abril de 2028). Comparando en céntimos (K257REDONDEO=0) A y B se invierten.
            sal = {}; bien = True
            for n, bal, tot, sube in (('A', 353520.0, 10605.60, True), ('B', 353513.0, 10605, False)):
                ctx, pg, errs = await C.abrir(b, est_tb(bal), reloj=RELOJ, carpeta=APPDIR, init=INIT, fijo=True)
                campo, preg, g = await anotar(pg, tot, 0); hoja_ = HOJA[0] or ''; r = await pg.evaluate(FIN, 25000)
                dice_sube = 'la deuda sube' in hoja_
                cuenta = r['app']['fin'] is not None and abs(r['app']['fin'] - r['sin_k257']['fin']) < .005
                o = g and g['interest'] == 0 and dice_sube == sube and cuenta == sube and (('mayo de 2028' if sube else 'abril de 2028') in r['app']['lbl']) and not errs
                bien = bien and bool(o); sal[n] = dict(ok=bool(o), guardado=g, hoja_dice_sube=dice_sube, plan=r, errs=errs[:3]); await ctx.close()
            caso('borde', bien, dict(sal, quiero='A: la hoja dice «la deuda sube» y el plan suma el interés (mayo de 2028); B: no lo dice y el plan respeta el ₡0 (abril de 2028)'))
        if 'poliza' in solo or solo == ['spec', 'pantalla', 'campo', 'bajo']:
            # punto 10 (H1 de Revisión 3): la condición resta la póliza. ₡12,999.99 con póliza ₡3,000 no llega al interés de ₡10,000; ₡13,000 sí
            sal = {}; bien = True
            for n, tot, llega in (('no_llega', 12999.99, False), ('llega', 13000, True)):
                ctx, pg, errs = await C.abrir(b, est_p(), reloj=RELOJ, carpeta=APPDIR, init=INIT, fijo=True)
                campo, preg, g = await anotar(pg, tot, 0); r = await pg.evaluate(FIN, 25000)
                cuenta = r['app']['fin'] is not None and abs(r['app']['fin'] - r['sin_k257']['fin']) < .005
                o = g and g['interest'] == 0 and abs((g['ins'] or 0) - 3000) < .005 and cuenta == (not llega) and not errs
                bien = bien and bool(o); sal[n] = dict(ok=bool(o), guardado=g, plan=r, errs=errs[:3]); await ctx.close()
            caso('poliza', bien, dict(sal, quiero='₡12,999.99 con póliza ₡3,000: el plan suma el interés (igual que sin K257); ₡13,000: K257 actúa'))
        if 'dolares' in solo or solo == ['spec', 'pantalla', 'campo', 'bajo']:
            # Revisión 3 D1 (d4450abc): en dólares la condición compara con el interés de la hoja al céntimo (estInterest con S.cur).
            # $3,535.20 al 36 %: interés $106.056, la hoja dice $106.06. $106.03 con $0 no llega: el plan suma el interés, igual que sin K257.
            # $106.06 llega: K257 actúa. Con estInterest(…,'₡') (redondea a $106) $106.03 llegaría y este caso falla.
            sal = {}; bien = True
            for n, tot, llega in (('no_llega', 106.03, False), ('llega', 106.06, True)):
                ctx, pg, errs = await C.abrir(b, est_d(3535.20), reloj=RELOJ, carpeta=APPDIR, init=INIT, fijo=True)
                campo, preg, g = await anotar(pg, tot, 0); r = await pg.evaluate(FIN, 250)
                cuenta = r['app']['fin'] is not None and abs(r['app']['fin'] - r['sin_k257']['fin']) < .005
                o = g and g['interest'] == 0 and cuenta == (not llega) and not errs
                bien = bien and bool(o); sal[n] = dict(ok=bool(o), guardado=g, plan=r, errs=errs[:3]); await ctx.close()
            caso('dolares', bien, dict(sal, quiero='$106.03 con $0: el plan suma el interés (igual que sin K257); $106.06: K257 actúa'))
        await b.close()
    print(f'k257: {casos - len(malos)} de {casos} casos' + (' · fallan ' + ', '.join(malos) if malos else ''))
    sys.exit(1 if malos else 0)
asyncio.run(main())
