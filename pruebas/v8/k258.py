"""spec 6v8.125 (K258; Wil 1 dic 16:14:44Z, «1. Arreglo entero y total del año»): con pagos de la bienvenida a una deuda este mes, un «Ya pagué»
con el interés (o la póliza) escrito a mano por encima de lo que proponía el campo guarda lo escrito menos lo de las copias (sin bajar de 0), el resto
va a capital y lleva l1; el siguiente «Ya pagué» ese mes propone ₡0; «Tus intereses» del año suma el interés de las copias. Reloj 13 nov 2026.
Todo por la hoja «Ya pagué» de verdad (los dos campos viven en el desplegable «Intereses incluidos»), con el estado abierto desde localStorage.
Casos:
  fijo       el caso de CASO-FORMAS.md (préstamo D0 ₡2,303,000 al 24 %, póliza ₡6,000; tres pagos de la bienvenida a D0 de ₡24,000, ₡115,150 y
             ₡2,400): «Ya pagué» ₡169,548 con ₡46,060 de interés y ₡6,000 de póliza escritos. Guarda 0 y 0 con l1; saldo ₡2,133,452; «Terminás»
             abril de 2028; la fila del historial «Bajó ₡169,548 · intereses ₡0» (las horas se imprimen); la hoja siguiente propone ₡0 y ₡0; la tarjeta «Tus
             intereses» de Progreso, antes y después del pago, dice la suma del interés de las copias, y su hoja la pone en la fila de D0;
             «Deshacer el último pago» (Historial de pagos › Deshacer › confirmar) deja ₡2,303,000.
  dos        (punto 4, 2A) sin el pago de ₡115,150: las copias cubren menos que el estimado. «Ya pagué» ₡120,000 con ₡30,000 de interés escrito:
             guarda 30,000 − copias; el mes cuenta ₡30,000; la hoja siguiente propone ₡0. Con window.__k258p=false propone más de ₡0 (así se ve
             que el ₡0 viene de 2A y no de las copias).
  poliza     solo la póliza: préstamo con póliza ₡6,000 y un pago de la bienvenida de ₡4,000 (todo póliza); «Ya pagué» ₡120,000 con el interés
             que propone el campo y ₡5,000 de póliza escritos: guarda póliza ₡1,000, el interés del campo, l1; la hoja siguiente propone ₡0 de
             póliza (con __k258p=false, ₡1,000).
  otra_vez   (punto 2, una sola vez) después de fijo, otro «Ya pagué» ₡20,000 con ₡1,000 de interés escrito: se guarda ₡1,000 tal cual, sin l1.
  campo      control: fijo con los campos sin tocar; con y sin window.__k258 lo guardado, el saldo y «Terminás» son iguales.
  sin_copias control: la misma deuda sin pagos de la bienvenida, ₡46,060 de interés escrito: se guarda ₡46,060, sin l1.
Uso (desde pruebas/): CHROME=/opt/pw-browsers/chromium python3 v8/k258.py · APPDIR= otra app · SOLO=fijo,dos · K258=0 (window.__k258=false)
tiene que fallar en fijo, dos y poliza; K258P=0 en dos y poliza; K258Y=0 en fijo. Imprime JSON por caso y «k258: N de M casos». Sale con 1 si algo
falla. No comprobado en iPhone."""
import asyncio, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, '..', 'v7116')); import _c116 as C
from playwright.async_api import async_playwright
APPDIR = os.environ.get('APPDIR') or os.path.join(AQUI, '..', '..', 'app')
RELOJ = '2026-11-13T10:00:00-06:00'
INIT = ()
if os.environ.get('K258') == '0': INIT += ('window.__k258=false;',)
if os.environ.get('K258P') == '0': INIT += ('window.__k258p=false;',)
if os.environ.get('K258Y') == '0': INIT += ('window.__k258y=false;',)

def deudas():
    d0 = C.deuda('d0', 'D0', 'loan', 2303000.0, 113032.0, 4, apr=24); d0['ins'] = 6000
    return [d0, C.deuda('d1', 'D1', 'card', 1380000, 84835.0, 10, apr=0), C.deuda('d2', 'D2', 'cuotas', 231000, 33000, 11, apr=0)]
def pre(id, date, total):
    return dict(id=id, debt='gone', date=date, total=total, interest=0, ins=0, pre=1, to='d0')
def est_fijo(sin_g2=False, sin_pre=False):
    P = [pre('g3', '2026-11-05', 24000)] + ([] if sin_g2 else [pre('g2', '2026-11-11', 115150.0)]) + [pre('g1', '2026-11-10', 2400.0)]
    return C.estado(deudas(), [] if sin_pre else P, budget=250867)
def est_poliza():
    return C.estado(deudas(), [pre('g3', '2026-11-05', 4000)], budget=250867)

async def anotar(pg, tot, interes=None, poliza=None):
    """«Ya pagué» a D0 por la hoja; devuelve lo que proponían los campos y lo guardado."""
    await pg.evaluate("()=>{closeSheet&&closeSheet(true);tab='today';render(true);shPay('d0')}"); await pg.wait_for_selector('#sheet [data-action=pay-confirm]', state='visible'); await C.esperar(pg, 400)
    await C.llenar(pg, '#pTotal', str(tot)); await C.esperar(pg, 300)
    campo = await pg.evaluate("()=>({i:num('pInt'),ins:document.getElementById('pIns')?num('pIns'):null})")
    if interes is not None or poliza is not None:
        await pg.click('#sheet details.yp-more summary'); await C.esperar(pg, 300)
        if interes is not None: await C.llenar(pg, '#pInt', str(interes)); await C.esperar(pg, 200)
        if poliza is not None: await C.llenar(pg, '#pIns', str(poliza)); await C.esperar(pg, 200)
    await pg.click('#sheet [data-action=pay-confirm]'); await C.esperar(pg, 1200)
    preg = await pg.evaluate("()=>{const b=document.querySelectorAll('#sheet.open [data-action=pay-all]');if(b.length<2)return false;b[1].click();return true}")
    await C.esperar(pg, 1500)
    g = await pg.evaluate("()=>{const p=S.payments[S.payments.length-1];return p&&{id:p.id,debt:p.debt,total:p.total,interest:p.interest,ins:p.ins,l1:p.l1||0}}")
    return campo, preg, g

async def propone(pg, tot):
    """Lo que propone la hoja «Ya pagué» a D0 (sin guardar)."""
    await pg.evaluate("()=>{closeSheet&&closeSheet(true);tab='today';render(true);shPay('d0')}"); await pg.wait_for_selector('#sheet [data-action=pay-confirm]', state='visible'); await C.esperar(pg, 400)
    await C.llenar(pg, '#pTotal', str(tot)); await C.esperar(pg, 400)
    r = await pg.evaluate("()=>({i:num('pInt'),ins:document.getElementById('pIns')?num('pIns'):null})")
    await pg.evaluate("()=>closeSheet(true)"); await C.esperar(pg, 300)
    return r

async def anio(pg):
    """La tarjeta «Tus intereses» de Progreso y su hoja, como se ven."""
    await pg.evaluate("()=>{closeSheet&&closeSheet(true);tab='progress';render(true)}"); await C.esperar(pg, 600)
    big = await pg.evaluate("()=>{const e=document.querySelector('#intCard .big');return e?e.innerText.trim():null}")
    await pg.evaluate("()=>shInt()"); await C.esperar(pg, 600)
    h = await pg.evaluate("()=>{const e=document.getElementById('intHero'),r=document.getElementById('intRows');return {hero:e?e.innerText.replace(/\\s+/g,' ').trim():null,filas:r?[...r.children].map(x=>x.innerText.replace(/\\s+/g,' ').trim()):[]}}")
    await pg.evaluate("()=>closeSheet(true)"); await C.esperar(pg, 300)
    return big, h

COPIAS = "()=>{const d=S.debts.find(x=>x.id==='d0'),c=k179Of(d);return {n:c.length,i:cents(c.reduce((t,x)=>t+(+x.interest||0),0)),ins:cents(c.reduce((t,x)=>t+(+x.ins||0),0)),money_i:money(cents(c.reduce((t,x)=>t+(+x.interest||0),0)))}}"
PLAN = "()=>{const d=S.debts.find(x=>x.id==='d0'),P=plan(),mp=monthPayments(),Q=planEndQ(S.debts,S.budget,S.method,P,mp),ym=localISO().slice(0,7);return {saldo:d.balance,terminas:monthsLabel(Q.m,Q.sh),mes_int:cents(monthRegK(d,ym).reduce((t,p)=>t+(+p.interest||0),0)),mes_ins:cents(monthRegK(d,ym).reduce((t,p)=>t+(+p.ins||0),0))}}"

async def historial(pg, pid):
    await pg.evaluate("(p)=>{closeSheet&&closeSheet(true);shHist('d0',p)}", pid); await C.esperar(pg, 600)
    h = await pg.evaluate("()=>{const r=[...document.querySelectorAll('#sheet .row-btn')].find(x=>x.classList.contains('dh-on'));return r?r.innerText.replace(/\\s+/g,' ').trim():null}")
    await pg.evaluate("()=>closeSheet(true)"); await C.esperar(pg, 300)
    return h

async def deshacer(pg):
    await pg.evaluate("()=>{closeSheet&&closeSheet(true);tab='progress';render(true);shPays()}"); await C.esperar(pg, 600)
    await pg.click('#undoPay'); await C.esperar(pg, 500); await pg.click('#confirmYes'); await C.esperar(pg, 1200)
    return await pg.evaluate("()=>S.debts.find(x=>x.id==='d0').balance")

async def main():
    res = {'app': APPDIR, 'init': INIT}; malos = []; casos = 0
    def caso(n, ok, d): nonlocal casos; casos += 1; ok = bool(ok); res[n] = dict(ok=ok, **d); (malos.append(n) if not ok else None); print(n, json.dumps(res[n], ensure_ascii=False))
    todos = ['fijo', 'dos', 'poliza', 'otra_vez', 'campo', 'sin_copias']; solo = C.SOLO or todos
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        if 'fijo' in solo or 'otra_vez' in solo:
            ctx, pg, errs = await C.abrir(b, est_fijo(), reloj=RELOJ, carpeta=APPDIR, init=INIT, fijo=True)
            cop = await pg.evaluate(COPIAS); antes_big, antes_h = await anio(pg)
            campo, preg, g = await anotar(pg, 169548, 46060, 6000)
            pl = await pg.evaluate(PLAN); hist = await historial(pg, g['id']); sig = await propone(pg, 50000)
            big, h = await anio(pg); cop2 = await pg.evaluate(COPIAS)
            if 'fijo' in solo:
                fila_d0 = [x for x in h['filas'] if x.startswith('D0')]
                ok = (g['interest'] == 0 and g['ins'] == 0 and g['l1'] == 1 and g['total'] == 169548 and abs(pl['saldo'] - 2133452) < .005
                      and 'abril de 2028' in pl['terminas'] and hist and 'Bajó ₡169,548 · intereses ₡0 ' in hist and sig['i'] == 0 and sig['ins'] == 0
                      and cop['n'] == 3 and antes_big == cop['money_i'] and big == cop2['money_i'] and cop2['i'] == cop['i']
                      and fila_d0 == ['D0 ' + cop['money_i']] and h['hero'] and cop['money_i'] in h['hero'] and not errs)
                d = dict(campo_proponia=campo, pregunta=preg, guardado=g, plan=pl, historial=hist, siguiente_propone=sig, copias=cop,
                         tus_intereses_antes=antes_big, tus_intereses=big, hoja=h, quiero='0 y 0 con l1; ₡2,133,452; abril de 2028; «Bajó ₡169,548 · intereses ₡0»; ₡0 y ₡0; la tarjeta = interés de las copias (unos ₡47,815), en la fila de D0')
                if not ('otra_vez' in solo):
                    d['deshacer_deja'] = await deshacer(pg); ok = ok and abs(d['deshacer_deja'] - 2303000) < .005
                caso('fijo', ok, dict(d, errs=errs[:3]))
            if 'otra_vez' in solo:
                _, preg2, g2 = await anotar(pg, 20000, 1000)
                ok = g2['interest'] == 1000 and g2['l1'] == 0 and g2['total'] == 20000 and not errs
                caso('otra_vez', ok, dict(pregunta=preg2, guardado=g2, quiero='interés 1,000 tal cual, sin l1', errs=errs[:3]))
                if 'fijo' in solo:
                    res['fijo']['deshacer_deja'] = None
                    b2 = await deshacer(pg); b1 = await deshacer(pg); okd = abs(b1 - 2303000) < .005
                    res['fijo']['deshacer_deja'] = b1; print('fijo deshacer (dos pagos)', b2, b1)
                    if not okd and 'fijo' not in malos: malos.append('fijo'); res['fijo']['ok'] = False
            await ctx.close()
        if 'dos' in solo:
            sal = {}
            for k in (None, 'p'):
                ctx, pg, errs = await C.abrir(b, est_fijo(sin_g2=True), reloj=RELOJ, carpeta=APPDIR, init=INIT + (('window.__k258p=false;',) if k else ()), fijo=True)
                cop = await pg.evaluate(COPIAS); campo, preg, g = await anotar(pg, 120000, 30000)
                pl = await pg.evaluate(PLAN); sig = await propone(pg, 50000)
                sal['app' if k is None else 'sin_2A'] = dict(copias=cop, campo_proponia=campo, pregunta=preg, guardado=g, plan=pl, siguiente_propone=sig, errs=errs[:3]); await ctx.close()
            a, s = sal['app'], sal['sin_2A']
            ok = (a['copias']['n'] == 2 and a['campo_proponia']['i'] > 0 and abs(a['guardado']['interest'] - round(30000 - a['copias']['i'], 2)) < .005
                  and a['guardado']['l1'] == 1 and abs(a['plan']['mes_int'] - 30000) < .005 and a['siguiente_propone']['i'] == 0
                  and s['siguiente_propone']['i'] > 0 and not a['errs'] and not s['errs'])
            caso('dos', ok, dict(sal, quiero='guarda 30,000 − copias con l1; el mes cuenta 30,000; la hoja siguiente ₡0 (sin 2A, más de ₡0)'))
        if 'poliza' in solo:
            sal = {}
            for k in (None, 'p'):
                ctx, pg, errs = await C.abrir(b, est_poliza(), reloj=RELOJ, carpeta=APPDIR, init=INIT + (('window.__k258p=false;',) if k else ()), fijo=True)
                cop = await pg.evaluate(COPIAS); campo, preg, g = await anotar(pg, 120000, None, 5000)
                pl = await pg.evaluate(PLAN); sig = await propone(pg, 50000)
                sal['app' if k is None else 'sin_2A'] = dict(copias=cop, campo_proponia=campo, pregunta=preg, guardado=g, plan=pl, siguiente_propone=sig, errs=errs[:3]); await ctx.close()
            a, s = sal['app'], sal['sin_2A']
            ok = (a['copias']['ins'] == 4000 and a['campo_proponia']['ins'] == 2000 and a['guardado']['ins'] == 1000 and a['guardado']['interest'] == a['campo_proponia']['i']
                  and a['guardado']['l1'] == 1 and abs(a['plan']['mes_ins'] - 5000) < .005 and a['siguiente_propone']['ins'] == 0 and s['siguiente_propone']['ins'] == 1000
                  and not a['errs'] and not s['errs'])
            caso('poliza', ok, dict(sal, quiero='póliza guardada 1,000, interés del campo, l1; el mes cuenta 5,000 de póliza; la hoja siguiente ₡0 (sin 2A, ₡1,000)'))
        if 'campo' in solo:
            sal = {}
            for k in (None, 'off'):
                ctx, pg, errs = await C.abrir(b, est_fijo(), reloj=RELOJ, carpeta=APPDIR, init=INIT + (('window.__k258=false;',) if k else ()), fijo=True)
                campo, preg, g = await anotar(pg, 169548); pl = await pg.evaluate(PLAN)
                g.pop('id', None); sal['app' if k is None else 'sin_k258'] = dict(campo_proponia=campo, guardado=g, plan=pl, errs=errs[:3]); await ctx.close()
            a, s = sal['app'], sal['sin_k258']
            ok = a['guardado'] == s['guardado'] and a['plan'] == s['plan'] and a['guardado']['l1'] == 0 and not a['errs'] and not s['errs']
            caso('campo', ok, dict(sal, quiero='con los campos sin tocar, igual con y sin K258, sin l1'))
        if 'sin_copias' in solo:
            ctx, pg, errs = await C.abrir(b, est_fijo(sin_pre=True), reloj=RELOJ, carpeta=APPDIR, init=INIT, fijo=True)
            campo, preg, g = await anotar(pg, 169548, 46060, 6000)
            ok = g['interest'] == 46060 and g['ins'] == 6000 and g['l1'] == 0 and not errs
            caso('sin_copias', ok, dict(campo_proponia=campo, guardado=g, quiero='46,060 y 6,000 tal cual, sin l1', errs=errs[:3])); await ctx.close()
        await b.close()
    print(f'k258: {casos - len(malos)} de {casos} casos' + (' · fallan ' + ', '.join(malos) if malos else ''))
    sys.exit(1 if malos else 0)
asyncio.run(main())
