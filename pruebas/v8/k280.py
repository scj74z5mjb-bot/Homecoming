"""spec 6v8.126 (K280, K281 y K282; Wil 1 dic 18:49:19Z, «1. La hoja mira lo escrito»): la hoja «Ya pagué» y el plan hacen la misma cuenta del
interés del mes. Reloj 13 nov 2026. Todo por la hoja «Ya pagué» de verdad (el interés se escribe abriendo «Intereses incluidos», como la persona) y la
respuesta a «¿Pagaste todo…?» se toca. Tarjeta ₡353,524 al 36 % (interés ₡10,605.72), mínimo ₡5,000, ₡25,000 al mes. Cada caso corre con la regla
prendida y apagada (window.__k280, __k281 o __k282 = false) en páginas aparte, y las dos tienen que dar lo que dice el spec.
Casos:
  b         (punto 1) ₡12,000 con ₡0 escrito y «No»; después ₡3,000 sin tocar el interés y «No». En el segundo, #pOver no dice «la deuda sube»
            y payInt da pay_int_est; apagado lo dice. El plan igual en las dos: ₡331,524, mayo de 2028.
  a1        (punto 2) tarjeta ₡353,520: ₡10,606 con ₡0 escrito y «No». #pHint dice «Calculado con tu tasa» y no «cubre justo»; apagado, «cubre
            justo». El plan igual: ₡328,520, abril de 2028.
  a1_bajo   control del punto 2: la misma tarjeta con mínimo ₡20,000 (lo anotado no llega al mínimo): con y sin, «cubre justo».
  a1_campo  control del punto 2: ₡10,606 sin tocar el interés: con y sin, «cubre justo».
  c         (punto 3) ₡5,000 con ₡0 escrito y «Sí, era todo»: el fin del mes ₡359,129.72 y julio de 2028; apagado, ₡348,524 y junio de 2028.
  c_dolares (punto 3) la tarjeta en dólares, $3,535.24, $250 al mes: $50 con $0 y «Sí»: fin $3,591.30; apagado, $3,485.24.
  k267      control (6v8.121 punto 9): ₡5,000 con ₡0 y «No»: con y sin las tres, ₡339,129.72 y mayo de 2028, y #pOver dice «la deuda sube».
Casos dirigidos de Revisión 3 (revision/2026-12-01-k280-reglaY/guiones/dirigidos.py, hallazgo H1; copiados con su cuenta), solo con la regla prendida:
  t1_centimos (punto 3, borde) tarjeta ₡353,520: ₡10,605.80 con ₡0 y «Sí»: fin ₡353,519.80 y «la deuda sube» (comparado en céntimos daría ₡342,914.20).
  t2_poliza   (punto 3, póliza) préstamo ₡500,000 al 24 %, cuota y pago al mes ₡12,000, póliza ₡3,000: ₡12,500 con ₡0: fin ₡500,500.
  t3_poliza   (punto 1, póliza) el préstamo con cuota ₡15,000: ₡8,000 con ₡0 y «No»; después ₡4,500: la hoja sigue con «la deuda sube».
  t4_mes      (punto 2, solo este mes) «Ya pagué» con fecha 20 oct por lo que pide octubre y ₡0 escrito: la misma línea con y sin __k282.
Uso (desde pruebas/): CHROME=/opt/pw-browsers/chromium python3 v8/k280.py · APPDIR= otra app · SOLO=b,c · Imprime JSON por caso y «k280: N de M
casos». Sale con 1 si algo falla. No comprobado en iPhone."""
import asyncio, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, '..', 'v7116')); import _c116 as C
from playwright.async_api import async_playwright
APPDIR = os.environ.get('APPDIR') or os.path.join(AQUI, '..', '..', 'app')
RELOJ = '2026-11-13T10:00:00-06:00'
APAGA = {'b': 'window.__k280=false;', 'a1': 'window.__k282=false;', 'a1_bajo': 'window.__k282=false;', 'a1_campo': 'window.__k282=false;',
         'c': 'window.__k281=false;', 'c_dolares': 'window.__k281=false;', 'k267': 'window.__k280=false;window.__k281=false;window.__k282=false;'}

def est(bal=353524.0, mn=5000.0, cur='₡', budget=25000):
    return C.estado([C.deuda('v', 'Tarjeta', 'card', bal, mn, 20, apr=36)], [], budget=budget, startAt='2026-10-01', cur=cur)

async def anotar(pg, tot, interes, si):
    """«Ya pagué» a la tarjeta por la hoja; devuelve lo que decía la hoja antes de anotar y lo guardado."""
    await pg.evaluate("()=>{closeSheet&&closeSheet(true);tab='today';render(true);shPay('v')}"); await pg.wait_for_selector('#sheet [data-action=pay-confirm]', state='visible'); await C.esperar(pg, 400)
    await C.llenar(pg, '#pTotal', str(tot)); await C.esperar(pg, 300)
    if interes is not None:
        await pg.click('#sheet details.yp-more summary'); await C.esperar(pg, 300); await C.llenar(pg, '#pInt', str(interes)); await C.esperar(pg, 300)
    hoja = await pg.evaluate("""(t)=>{const g=id=>{const e=document.getElementById(id);return e?(e.innerText||e.textContent||'').replace(/\\s+/g,' ').trim():null};
      return {over:g('pOver'),hint:g('pHint'),key:payInt(S.debts[0],t,0).key}}""", tot)
    await pg.click('#sheet [data-action=pay-confirm]'); await C.esperar(pg, 1200)
    preg = await pg.evaluate("(si)=>{const b=[...document.querySelectorAll('#sheet.open [data-action=pay-all]')];const x=b.find(e=>e.dataset.v===(si?'1':'0'))||(si?null:b[1]);if(!x)return false;x.click();return true}", si)
    await C.esperar(pg, 1500)
    g = await pg.evaluate("()=>{const p=S.payments[S.payments.length-1];return p&&{total:p.total,interest:p.interest,ins:p.ins,all:p.all||0}}")
    return hoja, preg, g

PLAN = "()=>{const P=plan(),mp=monthPayments(),Q=planEndQ(S.debts,S.budget,S.method,P,mp);return {fin:Q.F&&Q.F.bal[0],lbl:monthsLabel(Q.m,Q.sh),pagada:mp.map(x=>!!x.paid)}}"

async def correr(b, nombre, apagado):
    e = {'b': est(), 'a1': est(353520.0), 'a1_bajo': est(353520.0, 20000.0), 'a1_campo': est(353520.0), 'c': est(), 'k267': est(),
         'c_dolares': est(3535.24, 50.0, '$', 250)}[nombre]
    ctx, pg, errs = await C.abrir(b, e, reloj=RELOJ, carpeta=APPDIR, init=(APAGA[nombre],) if apagado else (), fijo=True)
    pasos = {'b': [(12000, 0, False), (3000, None, False)], 'a1': [(10606, 0, False)], 'a1_bajo': [(10606, 0, False)], 'a1_campo': [(10606, None, False)],
             'c': [(5000, 0, True)], 'c_dolares': [(50, 0, True)], 'k267': [(5000, 0, False)]}[nombre]
    out = []
    for tot, i, si in pasos:
        out.append(await anotar(pg, tot, i, si))
    r = await pg.evaluate(PLAN); await ctx.close()
    return dict(hojas=[o[0] for o in out], preguntas=[o[1] for o in out], guardados=[o[2] for o in out], plan=r, errs=errs[:3])

def sube(h): return bool(h['over']) and 'la deuda sube' in h['over']
def justo(h): return bool(h['hint']) and 'cubre justo' in h['hint']

G = "(id)=>{const e=document.getElementById(id);return e?(e.innerText||e.textContent||'').replace(/\\s+/g,' ').trim():''}"
FIN = "(b)=>{S.budget=b;const ds=S.debts,g=goneSum(ds,b),E=f5Base(ds,b,S.method,g),F=monthEnd(ds,b,S.method,undefined,E,g);return F&&{bal:F.bal[0],ii:F.ii[0],fila:monthPayments().map(x=>[x.amount,!!x.paid])}}"
def prestamo(mn=15000.0, budget=30000): return C.estado([C.deuda('v', 'Préstamo', 'loan', 500000.0, mn, 20, apr=24, ins=3000.0)], [], budget=budget, startAt='2026-10-01')
async def abrir_hoja(pg):
    await pg.evaluate("()=>{closeSheet&&closeSheet(true);tab='today';render(true);shPay('v')}")
    await pg.wait_for_selector('#sheet [data-action=pay-confirm]', state='visible'); await C.esperar(pg, 400)
async def anotar2(pg, tot, interes, si, ins=None):
    await abrir_hoja(pg); await C.llenar(pg, '#pTotal', str(tot)); await C.esperar(pg, 300)
    if interes is not None or ins is not None:
        await pg.click('#sheet details.yp-more summary'); await C.esperar(pg, 300)
        if interes is not None: await C.llenar(pg, '#pInt', str(interes)); await C.esperar(pg, 250)
        if ins is not None: await C.llenar(pg, '#pIns', str(ins)); await C.esperar(pg, 250)
    vis = {'over': await pg.evaluate(G, 'pOver'), 'hint': await pg.evaluate(G, 'pHint')}
    await pg.click('#sheet [data-action=pay-confirm]'); await C.esperar(pg, 1200)
    preg = await pg.evaluate("(si)=>{const b=[...document.querySelectorAll('#sheet.open [data-action=pay-all]')];const x=b.find(e=>e.dataset.v===(si?'1':'0'));if(!x)return false;x.click();return true}", si)
    await C.esperar(pg, 1200); await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await C.esperar(pg, 300)
    g = await pg.evaluate("()=>{const p=S.payments[S.payments.length-1];return p&&{total:p.total,interest:p.interest,ins:p.ins,date:p.date}}")
    return vis, preg, g

async def dirigidos(b, cuales):
    """Los cuatro casos de Revisión 3 (dirigidos.py), con su cuenta; cada uno falla con su mutante (K281 en céntimos, K281 sin póliza, K280 sin póliza, K282 sin «solo este mes»)."""
    res = {}
    if 't1_centimos' in cuales:
        ctx, pg, errs = await C.abrir(b, est(353520.0), reloj=RELOJ, carpeta=APPDIR, fijo=True)
        vis, preg, g = await anotar2(pg, 10605.8, 0, True); f = await pg.evaluate(FIN, 25000)
        res['t1_centimos'] = (bool(preg and g['interest'] == 0 and f and abs(f['bal'] - 353519.80) < .005 and 'la deuda sube' in vis['over'] and not errs), dict(vis=vis, guardado=g, plan=f, errs=errs[:3])); await ctx.close()
    if 't2_poliza' in cuales:
        ctx, pg, errs = await C.abrir(b, prestamo(12000.0, 12000), reloj=RELOJ, carpeta=APPDIR, fijo=True)
        vis, preg, g = await anotar2(pg, 12500, 0, True, ins=3000); f = await pg.evaluate(FIN, 12000)
        res['t2_poliza'] = (bool(g['interest'] == 0 and g['ins'] == 3000 and f and f['fila'] and f['fila'][0][1] and abs(f['bal'] - 500500) < .005 and not errs), dict(vis=vis, guardado=g, plan=f, errs=errs[:3])); await ctx.close()
    if 't3_poliza' in cuales:
        ctx, pg, errs = await C.abrir(b, prestamo(), reloj=RELOJ, carpeta=APPDIR, fijo=True)
        v1, p1, g1 = await anotar2(pg, 8000, 0, False, ins=3000)
        await abrir_hoja(pg); await C.llenar(pg, '#pTotal', '4500'); await C.esperar(pg, 400)
        v2 = {'over': await pg.evaluate(G, 'pOver'), 'ins': await pg.evaluate("()=>$('pIns')?num('pIns'):null"), 'key': await pg.evaluate("()=>payInt(S.debts[0],numK('pTotal'),$('pIns')?numK('pIns'):0).key")}
        res['t3_poliza'] = (bool(g1['interest'] == 0 and g1['ins'] == 3000 and v2['ins'] == 0 and 'la deuda sube' in v2['over'] and v2['key'] == 'pay_int_over' and not errs), dict(primero=g1, segundo=v2, errs=errs[:3])); await ctx.close()
    if 't4_mes' in cuales:
        out = {}
        for nom, init in (('con', ()), ('sin282', ('window.__k282=false;',))):
            ctx, pg, errs = await C.abrir(b, est(353520.0), reloj=RELOJ, carpeta=APPDIR, init=init, fijo=True)
            await abrir_hoja(pg); await pg.click('#sheet details.yp-more summary'); await C.esperar(pg, 300)
            await pg.fill('#pDate', '2026-10-20'); await pg.dispatch_event('#pDate', 'input'); await pg.dispatch_event('#pDate', 'change'); await C.esperar(pg, 400)
            pend = await pg.evaluate("()=>payInt(S.debts[0],0,0,'2026-10').pend")
            await C.llenar(pg, '#pTotal', str(pend)); await C.esperar(pg, 300); await C.llenar(pg, '#pInt', '0'); await C.esperar(pg, 300)
            out[nom] = dict(pend=pend, fecha=await pg.evaluate("()=>$('pDate').value"), hint=await pg.evaluate(G, 'pHint'),
                            key=await pg.evaluate("()=>payInt(S.debts[0],numK('pTotal'),0,'2026-10').key"), errs=errs[:3]); await ctx.close()
        res['t4_mes'] = (bool(out['con']['fecha'] == '2026-10-20' and out['con']['hint'] == out['sin282']['hint'] and out['con']['key'] == 'pay_int_eq' and not out['con']['errs']), out)
    return res

async def main():
    res = {'app': APPDIR}; malos = []; casos = 0
    def caso(n, ok, d): nonlocal casos; casos += 1; ok = bool(ok); res[n] = dict(ok=ok, **d); (malos.append(n) if not ok else None); print(n, json.dumps(res[n], ensure_ascii=False))
    todos = ['b', 'a1', 'a1_bajo', 'a1_campo', 'c', 'c_dolares', 'k267']; dirs = ['t1_centimos', 't2_poliza', 't3_poliza', 't4_mes']; solo = C.SOLO or (todos + dirs)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        for n in todos:
            if n not in solo: continue
            con, sin = await correr(b, n, False), await correr(b, n, True)
            hc, hs = con['hojas'][-1], sin['hojas'][-1]; pc, ps = con['plan'], sin['plan']
            fin = lambda r, v: r['fin'] is not None and abs(r['fin'] - v) < .005
            if n == 'b':
                ok = not sube(hc) and hc['key'] == 'pay_int_est' and sube(hs) and hs['key'] == 'pay_int_over' and fin(pc, 331524) and fin(ps, 331524) and 'mayo de 2028' in pc['lbl'] and pc['lbl'] == ps['lbl']
            elif n == 'a1':
                ok = not justo(hc) and hc['hint'] and 'Calculado con tu tasa' in hc['hint'] and justo(hs) and fin(pc, 328520) and fin(ps, 328520) and 'abril de 2028' in pc['lbl']
            elif n in ('a1_bajo', 'a1_campo'):
                ok = justo(hc) and justo(hs) and pc == ps
            elif n == 'c':
                ok = con['guardados'][0]['all'] == 1 and fin(pc, 359129.72) and 'julio de 2028' in pc['lbl'] and fin(ps, 348524) and 'junio de 2028' in ps['lbl'] and sube(hc) and sube(hs)
            elif n == 'c_dolares':
                ok = con['guardados'][0]['all'] == 1 and fin(pc, 3591.30) and fin(ps, 3485.24)
            else:
                ok = fin(pc, 339129.72) and fin(ps, 339129.72) and 'mayo de 2028' in pc['lbl'] and sube(hc) and sube(hs)
            ok = ok and not con['errs'] and not sin['errs']
            caso(n, ok, dict(con=con, sin=sin))
        if any(n in solo for n in dirs):
            for n, (ok, d) in (await dirigidos(b, [n for n in dirs if n in solo])).items(): caso(n, ok, d)
        await b.close()
    print(f'k280: {casos - len(malos)} de {casos} casos' + (' · fallan ' + ', '.join(malos) if malos else ''))
    sys.exit(1 if malos else 0)
asyncio.run(main())
