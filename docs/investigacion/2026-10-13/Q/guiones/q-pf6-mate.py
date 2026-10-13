# [Q, 13 oct: adaptada de pro-opciones/guiones/pf6-mate.py; la Q con comas al abrir y la frase «no alcanza» a la vista (#pOver); la v7.60 de origin/proto/v760 está en maq-v760/app]
# PF6 · «Ya pagué» se llena solo: la maqueta (PFV.y='si') da lo mismo que la v7.60 (origin/proto/v760 @ abcce4a, app/index.html).
# Por caso, en las dos apps con los mismos datos: (1) payInt(d, total, póliza, mes) — interés estimado, pendiente, disponible, campo y clave;
# (2) payIntText en español y en inglés; (3) la hoja: el campo «Intereses» al abrir y después de escribir otro monto, y lo que baja la deuda y las horas
# (en la maqueta, las cajitas «Bajó la deuda» y «Horas a casa»; en la v7.60, la frase de abajo, «pay_preview»).
# Casos: tarjeta y préstamo, ₡ y $, tasa «No la sé», tasa supuesta, tasa 0, monto menor que el interés, monto igual al interés, póliza mayor que el monto,
# pagos regulares de este mes (interés ya pagado entero o en parte), pagos «extra» (no cuentan), pagos de otros meses, saldos chicos y grandes.
# Uso: python3 pf6-mate.py [--romper]   --romper cambia una cifra de estInterest en una copia de la maqueta (/1200 → /1100): tiene que dar distinto.
import sys, os, asyncio, json, re, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf_comun import *
ROMPER = '--romper' in sys.argv
CASOS = []
def C(nom, cur, debt, pays, tot, tot2):
    CASOS.append({'nom': nom, 'cur': cur, 'd': debt, 'pays': pays, 'tot': tot, 'tot2': tot2})
card = lambda **k: dict({'id': 'x1', 'name': 'Tarjeta prueba', 'type': 'card', 'balance': 620000, 'apr': 36, 'min': 31000, 'ins': 0, 'due': 15}, **k)
loan = lambda **k: dict({'id': 'x1', 'name': 'Préstamo prueba', 'type': 'loan', 'balance': 6400000, 'apr': 18, 'min': 140000, 'ins': 18000, 'due': 15}, **k)
P = lambda date, total, interest=0, ins=0, extra=False: dict({'id': 'p' + date + str(total), 'debt': 'x1', 'date': date, 'total': total, 'interest': interest, 'ins': ins}, **({'extra': 1} if extra else {}))
for cur in ('₡', '$'):
    k = 1 if cur == '₡' else 0.001
    m = (lambda x: round(x * k, 2)) if cur == '$' else (lambda x: x)
    C(f'tarjeta 36 % {cur}', cur, card(balance=m(620000)), [], m(140000), m(100000))
    C(f'tarjeta, monto menor que el interés {cur}', cur, card(balance=m(620000)), [], m(5000), m(18000))
    C(f'tarjeta, monto igual al interés {cur}', cur, card(balance=m(620000)), [], m(18600), m(18601))
    C(f'tarjeta «No la sé» {cur}', cur, card(balance=m(480000), apr=36.48, aprUnknown=True), [], m(60000), m(20000))
    C(f'tarjeta tasa supuesta {cur}', cur, card(balance=m(300000), apr=20, aprAssumed=True), [], m(50000), m(4000))
    C(f'tarjeta tasa 0 {cur}', cur, card(balance=m(300000), apr=0), [], m(50000), m(20000))
    C(f'tarjeta, ya pagó intereses este mes {cur}', cur, card(balance=m(500000)), [P('2026-10-02', m(60000), m(18600))], m(40000), m(30000))
    C(f'tarjeta, pagó una parte de intereses {cur}', cur, card(balance=m(500000)), [P('2026-10-02', m(10000), m(5000))], m(40000), m(9000))
    C(f'tarjeta, pago extra este mes (no cuenta) {cur}', cur, card(balance=m(500000)), [P('2026-10-03', m(80000), 0, 0, True)], m(40000), m(70000))
    C(f'tarjeta, pago del mes pasado {cur}', cur, card(balance=m(500000)), [P('2026-09-20', m(60000), m(15000))], m(40000), m(12000))
    C(f'préstamo con póliza {cur}', cur, loan(balance=m(6400000), ins=m(18000)), [], m(140000), m(110000))
    C(f'préstamo, póliza mayor que el monto {cur}', cur, loan(balance=m(6400000), ins=m(18000)), [], m(15000), m(18000))
    C(f'préstamo, monto entre póliza e interés {cur}', cur, loan(balance=m(6400000), ins=m(18000)), [], m(60000), m(114000))
    C(f'préstamo sin póliza 11.5 % {cur}', cur, loan(balance=m(9200000), apr=11.5, ins=0), [], m(200000), m(88166))
    C(f'préstamo «No la sé» {cur}', cur, loan(balance=m(2500000), apr=36.48, aprUnknown=True, ins=0), [], m(150000), m(76000))
    C(f'préstamo con pago regular este mes {cur}', cur, loan(balance=m(6000000), ins=m(18000)), [P('2026-10-01', m(140000), m(90000), m(18000))], m(140000), m(50000))
    C(f'saldo chico {cur}', cur, card(balance=m(3333)), [], m(3500), m(100))
    C(f'saldo grande {cur}', cur, loan(balance=m(87654321), apr=24.7, ins=0), [], m(2500000), m(1804000))
async def correr(pg, app, cs):
    out = []
    for c in cs:
        await pg.evaluate("""(c)=>{closeSheet(true);S.cur=c.cur;S.debts=[c.d];S.payments=c.pays;S.lang='es';save();}""", c)
        r = await pg.evaluate("""(c)=>{const d=S.debts[0],ym=localISO().slice(0,7),ins=d.type==='loan'?(d.ins||0):0,o={};
           for(const tot of [c.tot,c.tot2]){const r=payInt(d,tot,ins,ym);let es=null,en=null;if(r.key){S.lang='es';es=payIntText(d,r);S.lang='en';en=payIntText(d,r);S.lang='es';}o[tot]={r,es,en};}return o}""", c)
        # la hoja: abrir con el monto, leer «Intereses»; escribir el otro monto, leer «Intereses», lo que baja la deuda y las horas
        await pg.evaluate("(c)=>{shPay('x1',c.tot)}", c); await pg.wait_for_timeout(250)
        h1 = await pg.evaluate("()=>{const e=document.getElementById('pInt');return e?numS(e.value):null}")
        await pg.fill('#pTotal', str(c['tot2'])); await pg.wait_for_timeout(150)
        h2 = await pg.evaluate("""(app)=>{const e=document.getElementById('pInt'),v=e?numS(e.value):null;
            if(app==='Q'){const b=document.getElementById('ypB').textContent,h=document.getElementById('ypH').textContent;const o=document.getElementById('pOver'),p=document.getElementById('pHint');return {int:v,baja:b,horas:h.replace(/\\s*h$/,''),frase:(o&&o.innerText.trim())||(p?p.textContent.trim():''),vista:!!(o&&o.innerText.trim()),key:(()=>{const d=S.debts[0];return payInt(d,numS(document.getElementById('pTotal').value),d.type==='loan'?(d.ins||0):0,localISO().slice(0,7)).key})()}}
            const t=document.getElementById('pPrev').textContent,mo=t.match(/[₡$][\\d,.]+/g)||[],hh=t.match(/([\\d,]+)\\s*(h|horas|hours)\\b/);const p=document.getElementById('pHint');return {int:v,baja:mo[0]||null,horas:hh?hh[1]:null,txt:t,frase:p?p.textContent.trim():'',key:(()=>{const d=S.debts[0];return payInt(d,numS(document.getElementById('pTotal').value),d.type==='loan'?(d.ins||0):0,localISO().slice(0,7)).key})()}}""", app)
        out.append({'nom': c['nom'], 'fn': r, 'hoja': {'al_abrir': h1, 'al_escribir': h2}})
    return out
async def main(b):
    src = 'Q'
    if ROMPER:
        d = f'{SP}/maq-Qroto/app'; shutil.rmtree(f'{SP}/maq-Qroto', ignore_errors=True); shutil.copytree(f'{SP}/maq-Q/app', d, symlinks=True)
        h = open(f'{d}/index.html', encoding='utf-8').read(); a = 'function estInterest(balance,apr,cur){const x=balance*(+apr||0)/1200;'
        assert h.count(a) == 1; open(f'{d}/index.html', 'w', encoding='utf-8').write(h.replace(a, a.replace('/1200', '/1100'))); src = 'Qroto'
    ctxA, A = await abrir(b, src, 390, 844, 'light', modo='o', nav=False)
    ctxB, B = await abrir(b, 'v760', 390, 844, 'light', modo='o', nav=False, demo='base')
    ra = await correr(A, 'Q', CASOS); rb = await correr(B, 'v760', CASOS)
    errs = A.errs + B.errs; await ctxA.close(); await ctxB.close()
    dist = []; n = 0
    for x, y in zip(ra, rb):
        n += 1
        if x['fn'] != y['fn']: dist.append((x['nom'], 'payInt/payIntText', x['fn'], y['fn']))
        if x['hoja']['al_abrir'] != y['hoja']['al_abrir'] or x['hoja']['al_escribir']['int'] != y['hoja']['al_escribir']['int']: dist.append((x['nom'], 'campo Intereses', x['hoja'], y['hoja']))
        elif x['hoja']['al_escribir']['key'] and x['hoja']['al_escribir']['frase'] != y['hoja']['al_escribir']['frase']: dist.append((x['nom'], 'la frase de abajo (en la Q a la vista si no alcanza)', x['hoja']['al_escribir']['frase'], y['hoja']['al_escribir']['frase']))
        elif x['hoja']['al_escribir']['baja'] != y['hoja']['al_escribir']['baja'] or x['hoja']['al_escribir']['horas'] != y['hoja']['al_escribir']['horas']: dist.append((x['nom'], 'baja y horas', x['hoja']['al_escribir'], y['hoja']['al_escribir']))
    claves = sorted(set(v['r']['key'] or '—' for x in ra for v in x['fn'].values()))
    print('copia:', src, '| casos:', n, '| claves cubiertas:', claves, '| distintos:', len(dist), '| errores de consola:', errs[:3] or 'ninguno')
    for d in dist[:8]: print('  ', json.dumps(d, ensure_ascii=False)[:400])
    json.dump({'Q': ra, 'v760': rb}, open(f'{SP}/salidas/pf6-mate{"-romper" if ROMPER else ""}.json', 'w'), ensure_ascii=False, indent=1)
    ok = (not dist and not errs) if not ROMPER else len(dist) > 0
    print('OK' if ok else 'FALLA'); return ok
os.makedirs(f'{SP}/salidas', exist_ok=True)
sys.exit(0 if asyncio.run(con_navegador(main)) else 1)
