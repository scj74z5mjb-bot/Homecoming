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
Uso (desde pruebas/): CHROME=/opt/pw-browsers/chromium python3 v8/k257.py · APPDIR= otra app · SOLO=spec,pantalla · K257=0 (window.__k257=false,
la regla de antes) tiene que fallar en spec y pantalla. Imprime JSON por caso y «k257: N de M casos». Sale con 1 si algo falla. No comprobado en iPhone."""
import asyncio, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, '..', 'v7116')); import _c116 as C
from playwright.async_api import async_playwright
APPDIR = os.environ.get('APPDIR') or os.path.join(AQUI, '..', '..', 'app')
RELOJ = '2026-11-13T10:00:00-06:00'
INIT = ('window.__k257=false;',) if os.environ.get('K257') == '0' else ()
LEER = """(bs)=>bs.map(b=>{S.budget=b;const P=plan(),mp=monthPayments(),Q=P.ok?planEndQ(S.debts,b,S.method,P,mp):null,v=minVsPlan();
 return {b,A:v&&v.A,B:v&&v.B,save:v&&v.save,same:!!(v&&v.save===0&&v.mA>0&&v.later),t:Q&&Number.isFinite(Q.m)?calN(Q.m,Q.sh):null,filas:mp.map(x=>[x.d.id,x.amount,!!x.paid])}})"""
DOS = """(bs)=>{const k=window.__k257,L=__LEER__;try{window.__k257=true;const a=L(bs);window.__k257=false;const b=L(bs);return {con:a,sin:b}}finally{window.__k257=k}}""".replace('__LEER__', LEER)

def est_o(tot):
    d = C.deuda('o', 'Todas mis deudas', 'loan', 100000.0, 30000.0, 15, apr=20, onb=True)
    return C.estado([d], [dict(id='w1', debt='o', date='2026-11-02', total=tot, interest=0, ins=0, pre=1)], budget=30000)
def est_v():
    return C.estado([C.deuda('v', 'Visa', 'card', 100000.0, 30000.0, 15, apr=20)], [], budget=30000)

async def anotar(pg, tot, interes):
    await pg.evaluate("()=>{tab='today';render(true);shPay('v')}"); await pg.wait_for_selector('#sheet [data-action=pay-confirm]', state='visible'); await C.esperar(pg, 400)
    await C.llenar(pg, '#pTotal', str(tot)); await C.esperar(pg, 300)
    campo = await pg.evaluate("()=>num('pInt')")
    if interes is not None:  # «Intereses incluidos» vive en el desplegable de la hoja: se abre tocándolo, como la persona
        await pg.click('#sheet details.yp-more summary'); await C.esperar(pg, 300); await C.llenar(pg, '#pInt', str(interes)); await C.esperar(pg, 200)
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
        for n, inter, tot in (('campo', None, 30000), ('bajo', 0, 20000)):
            if n not in solo: continue
            ctx, pg, errs = await C.abrir(b, est_v(), reloj=RELOJ, carpeta=APPDIR, fijo=True)
            campo, preg, g = await anotar(pg, tot, inter)
            r = await pg.evaluate(DOS, [30000, 30001, 31000, 45000])
            ok = r['con'] == r['sin'] and g and not errs
            caso(n, ok, dict(campo_proponia=campo, pregunta=preg, guardado=g, con=[[x['A'], x['B'], x['t']] for x in r['con']], iguales=r['con'] == r['sin'], errs=errs[:3])); await ctx.close()
        await b.close()
    print(f'k257: {casos - len(malos)} de {casos} casos' + (' · fallan ' + ', '.join(malos) if malos else ''))
    sys.exit(1 if malos else 0)
asyncio.run(main())
