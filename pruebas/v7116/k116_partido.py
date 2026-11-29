"""K116 (spec 6v8.100 punto 3, arreglo del 29 nov): en el paso 5, «porque ya anotaste pagos distintos a tu plan» sale solo si la SUMA de los pagos
normales del mes de una deuda es distinta de su fila. Viene de la sonda de Revisión 2 (`revision/2026-11-29-v8-parte-d/guiones/e2_sonda.py`,
md5 924aa41d), con el caso A de P3 (mínimos con céntimos), y le agrega lo que se espera. La escribió quien construye, no un revisor.
  partido  · la fila de Tarjeta Roja en dos pagos que suman la fila: sin la frase (con la v8 de antes salía: falla con aa4b3ba8);
  exacto   · un pago igual a la fila: sin la frase (control);
  mas1     · un pago de ₡1 más que la fila: con la frase (control: la frase sigue cuando de verdad es distinto);
  sin_pago · sin pagos: sin la frase (control); enteros_partido · mínimos enteros en dos partes: sin la frase.
Uso: APPDIR=<app> python3 v7116/k116_partido.py. MUTANTE=1 (window.__v8K116=false: pago por pago, lo de antes) tiene que fallar en «partido».
"""
import asyncio, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa
import e2_pagos_distintos as E  # noqa
RELOJ = '2026-10-14T10:00:00-06:00'
INIT = ('window.__v8K116=false',) if os.environ.get('MUTANTE') == '1' else ()
FRASE = 'porque ya anotaste pagos distintos a tu plan'


def estado(enteros=False, budget=45698.68):
    ds = [C.deuda('x', 'Tarjeta Roja', 'card', 20193, 5000, 20, apr=30),
          C.deuda('y', 'Banco Azul', 'card', 27494, 5000 if enteros else 5000.3, 22, apr=0),
          C.deuda('z', 'Moto Verde', 'loan', 496000, 20001 if enteros else 20000.7, 25, apr=24)]
    return C.estado(ds, budget=budget, method='snowball')


async def correr(b, est, partes):
    """partes: lista de funciones fila -> monto de cada pago normal a Tarjeta Roja."""
    ctx, pg, errs = await C.abrir(b, est, reloj=RELOJ, init=INIT)
    fila = await pg.evaluate("()=>monthPayments().find(x=>x.d.id==='x').amount")
    for f in partes:
        await pg.evaluate("(a)=>shPay('x',a)", f(fila)); await C.esperar(pg, 400)
        await pg.locator('[data-action=pay-confirm]').click(); await C.esperar(pg, 1100)
        if await pg.locator('#confirm.open').count():
            await pg.click('#confirmNo'); await C.esperar(pg, 700)
        await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await C.esperar(pg, 300)
    await pg.reload(); await C.esperar(pg, 500)
    pays = await pg.evaluate("()=>S.payments.filter(p=>p.debt==='x').map(p=>[p.total,!!p.extra])")
    await pg.evaluate(E.PASO5, 5)
    txt = await pg.evaluate("()=>{const e=document.querySelector('.wiz');return e?e.innerText.replace(/\\s+/g,' ').trim():''}")
    linea = re.search(r'Este mes pagás ₡[\d,]+[^:]*:', txt)
    await ctx.close()
    return dict(fila=fila, pagos=pays, suma=round(sum(p[0] for p in pays), 2), linea=linea.group(0) if linea else None, errores=errs)


MITAD = lambda f: round(f / 2)  # noqa
RESTO = lambda f: round(f - round(f / 2), 2)  # noqa
CASOS = [  # nombre, estado, partes, ¿la frase sale?
    ('partido', lambda: estado(), [MITAD, RESTO], False),
    ('exacto', lambda: estado(), [lambda f: f], False),
    ('mas1', lambda: estado(), [lambda f: f + 1], True),
    ('sin_pago', lambda: estado(), [], False),
    ('enteros_partido', lambda: estado(True, 45700), [MITAD, RESTO], False),
]


async def main():
    malos = []; n = 0
    async with C.async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        for nombre, est, partes, sale in CASOS:
            r = await correr(b, est(), partes); n += 1
            dice = bool(r['linea'] and FRASE in r['linea'])
            ok = dice == sale and not r['errores'] and (not partes or abs(r['suma'] - (r['fila'] + (1 if nombre == 'mas1' else 0))) < 0.005)
            print(json.dumps({'caso': nombre, 'ok': ok, 'frase_esperada': sale, 'frase': dice, **r}, ensure_ascii=False))
            if not ok: malos.append(nombre)
        await b.close()
    print(json.dumps({'resumen': 'v7116/k116_partido.py', 'casos': n, 'pasan': n - len(malos), 'fallan': malos}, ensure_ascii=False))
    assert not malos, 'k116_partido falla: ' + ', '.join(malos)

asyncio.run(main())
