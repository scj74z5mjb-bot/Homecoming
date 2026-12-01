"""v8 · spec 6v8.116 (K250; M3 del informe de K242, fila K250 de Tablero, sin tarjeta: U2 regla 2 y «"Ya pagué" no repite la póliza»):
dos pagos de la bienvenida con respuesta a la misma deuda se parten juntos, como uno de la suma: el interés del mes y la póliza, una vez.
Caso de 6v8.114 punto 9 (reloj 3 oct 2026): D0 tarjeta ₡500,000 al 32.96 % (mínimo ₡26,000), D1 tarjeta ₡465,000 al 36 % (mínimo ₡24,000),
D2 compra a cuotas ₡114,000 (₡57,000 al mes); ₡300,000 al mes, bola de nieve.
  tarjeta     ₡100,000 y ₡103,500 de la bienvenida a D1: el interés de D1 del mes (k179Of) suma ₡19,471, el de un solo pago de ₡203,500
              (antes ₡16,456 + ₡16,558 = ₡33,014); «Cuánto va a cada deuda», «Terminás» (planEndQ y la pantalla de Deudas) y «Con tu plan te
              ahorrás» (minVsPlan) iguales a los del solo pago
  prestamo    préstamo P ₡200,000 al 24 %, cuota ₡20,000, póliza ₡5,000, en lugar de D1; ₡3,000 y ₡30,000 de la bienvenida a P: la póliza
              suma ₡5,000 (una vez; el primero lleva ₡3,000 y el segundo ₡2,000) y el interés, lo mismo que un solo pago de ₡33,000; las cifras de
              arriba iguales
  control_uno un solo pago (₡203,500 a D1): igual con K250 apagado
Mutante: K250=0 (window.__k250 = false) hace fallar tarjeta y prestamo. Con la punta 3e37ae5e (app da91a239) fallan los dos.
Uso (desde pruebas/): CHROME=… python3 v8/k250.py   (APPDIR=copia; SOLO=tarjeta). Usa assert; solo Chromium; no comprobado en iPhone.
"""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v7116'))
import _c116 as C  # noqa: E402

RELOJ = '2026-10-03T12:00:00-06:00'
INIT = ('window.__k250=false',) if os.environ.get('K250') == '0' else ()
LEER = """(id)=>{const d=S.debts.find(x=>x.id===id),k=k179Of(d),R=plan(),mp=monthPayments(),Q=planEndQ(S.debts,S.budget,S.method,R,mp),V=minVsPlan();
 return {int:Math.round(k.reduce((t,p)=>t+(+p.interest||0),0)),ins:Math.round(k.reduce((t,p)=>t+(+p.ins||0),0)),parte:k.map(p=>[p.total,p.interest,p.ins]),
  filas:mp.map(x=>[x.d.id,x.paid?x.paidTotal:x.amount,!!x.paid]),q:[Q.m,Q.sh],V:V&&{A:V.A,B:V.B,save:V.save,mA:V.mA,mB:V.mB}}}"""
SIN = "(id)=>{const k=window.__k250;window.__k250=false;try{const d=S.debts.find(x=>x.id===id);return Math.round(k179Of(d).reduce((t,p)=>t+(+p.interest||0),0))}finally{window.__k250=k}}"


def deudas(prestamo=False):
    d1 = C.deuda('p', 'P', 'loan', 200000, 20000, 8, apr=24, ins=5000) if prestamo else C.deuda('d1', 'D1', 'card', 465000, 24000, 8, apr=36)
    return [C.deuda('d0', 'D0', 'card', 500000, 26000, 1, apr=32.96), d1, C.deuda('d2', 'D2', 'cuotas', 114000, 57000, 25, apr=0)]


def bienvenida(i, total, to, fecha='2026-10-02'):
    return {'id': i, 'debt': 'gone', 'date': fecha, 'total': total, 'interest': 0, 'ins': 0, 'pre': 1, 'to': to}


async def leer(b, est, id):
    ctx, pg, errs = await C.abrir(b, est, reloj=RELOJ, init=INIT)
    r = await pg.evaluate(LEER, id)
    r['sin_k250'] = await pg.evaluate(SIN, id)
    await C.ir(pg, 'debts')
    v = await pg.evaluate("()=>((document.getElementById('view')||{}).innerText||'').replace(/\\s+/g,' ')")
    i = v.find('Terminás todo'); r['terminas'] = v[i:i + 40] if i >= 0 else None
    r['errores'] = errs[:3]
    await ctx.close()
    return r


async def tarjeta(b):
    dos = await leer(b, C.estado(deudas(), [bienvenida('g1', 100000, 'd1', '2026-10-01'), bienvenida('g2', 103500, 'd1')], budget=300000, method='snowball'), 'd1')
    uno = await leer(b, C.estado(deudas(), [bienvenida('g1', 203500, 'd1')], budget=300000, method='snowball'), 'd1')
    return {'dos': dos, 'uno': uno,
            'ok_interes_una_vez_19471': dos['int'] == uno['int'] == 19471,
            'ok_antes_33014': dos['sin_k250'] == 33014,
            'ok_filas_iguales': dos['filas'] == uno['filas'],
            'ok_terminas_igual': dos['q'] == uno['q'] and dos['terminas'] == uno['terminas'] and dos['terminas'] is not None,
            'ok_te_ahorras_igual': dos['V'] == uno['V'] and dos['V'] is not None,
            'errores': dos['errores'] + uno['errores']}


async def prestamo(b):
    dos = await leer(b, C.estado(deudas(True), [bienvenida('g1', 3000, 'p', '2026-10-01'), bienvenida('g2', 30000, 'p')], budget=300000, method='snowball'), 'p')
    uno = await leer(b, C.estado(deudas(True), [bienvenida('g1', 33000, 'p')], budget=300000, method='snowball'), 'p')
    return {'dos': dos, 'uno': uno,
            'ok_poliza_una_vez': dos['ins'] == uno['ins'] == 5000 and [x[2] for x in dos['parte']] == [3000, 2000],
            'ok_interes_igual': dos['int'] == uno['int'] and uno['int'] > 0,
            'ok_filas_iguales': dos['filas'] == uno['filas'],
            'ok_terminas_igual': dos['q'] == uno['q'] and dos['terminas'] == uno['terminas'] and dos['terminas'] is not None,
            'ok_te_ahorras_igual': dos['V'] == uno['V'] and dos['V'] is not None,
            'errores': dos['errores'] + uno['errores']}


async def control_uno(b):
    uno = await leer(b, C.estado(deudas(), [bienvenida('g1', 203500, 'd1')], budget=300000, method='snowball'), 'd1')
    return {'uno': uno, 'ok_control_igual_sin_k250': uno['int'] == uno['sin_k250'] == 19471, 'errores': uno['errores']}


if __name__ == '__main__':
    C.correr([('tarjeta', tarjeta), ('prestamo', prestamo), ('control_uno', control_uno)], 'k250')
