"""Revisión 10 nov · 6bl.3: lee lo que la app MUESTRA (Deudas, Tu lista, «Tus intereses», pasos 2, 4 y 5) en pocos estados, para comparar cada N
con el mes de la fecha que se muestra para esa misma cosa. No calcula nada con la app: solo llega (estado, reloj, abrir pantallas) y lee el texto.
Uso: APP=<carpeta app> CHROME=... python3 mes_check.py <carpeta pruebas>"""
import asyncio, json, os, sys
sys.path.insert(0, os.path.join(sys.argv[1], 'v7112'))
import _k063cifras as K
from _k063cifras import estado, deuda

def pago(i, d, date, tot, it):
    return {'id': i, 'debt': d, 'date': date, 'total': tot, 'interest': it, 'ins': 0}

def casos_viejos():
    C = {}
    # una deuda, solo el mínimo: tu plan y «solo el mínimo» son el mismo plan
    C['una_pagada'] = ('2026-11-20', estado([deuda('A', 'Tarjeta', 289000, 20000, 10, apr=36)], 20000), [pago('p1', 'A', '2026-11-10', 20000, 9000)])
    C['una_sin_pago'] = ('2026-11-05', estado([deuda('A', 'Tarjeta', 300000, 20000, 10, apr=36)], 20000), [])
    # dos deudas, la pequeña pagada este mes, con ₡20,000 de más (la pequeña es la de «la ves en cero» en el paso 4)
    C['dos_chica_pagada'] = ('2026-11-20', estado([deuda('A', 'Tarjeta', 41500, 10000, 10, apr=36), deuda('B', 'Préstamo', 800000, 30000, 25, type='loan', apr=24)], 60000),
                             [pago('p1', 'A', '2026-11-10', 10000, 1500)])
    C['dos_sin_pago'] = ('2026-11-05', estado([deuda('A', 'Tarjeta', 50000, 10000, 10, apr=36), deuda('B', 'Préstamo', 800000, 30000, 25, type='loan', apr=24)], 60000), [])
    # un pago de este mes a una deuda que ya se borró (camino viejo de planEndQ: d1State «covered»)
    C['huerfano'] = ('2026-11-20', estado([deuda('A', 'Tarjeta', 289000, 20000, 10, apr=36)], 20000),
                     [pago('p1', 'A', '2026-11-10', 20000, 9000), dict(pago('p2', 'X', '2026-11-12', 50000, 0), pre=True, name='Vieja')])
    # el paso 4 con «la ves en cero»: la pequeña no es la más cara
    C['p4_pagada'] = ('2026-11-20', estado([deuda('A', 'Tarjeta', 41500, 10000, 10, apr=12), deuda('B', 'Préstamo', 800000, 30000, 25, type='loan', apr=36)], 60000),
                      [pago('p1', 'A', '2026-11-10', 10000, 500)])
    C['p4_sin_pago'] = ('2026-11-05', estado([deuda('A', 'Tarjeta', 51000, 10000, 10, apr=12), deuda('B', 'Préstamo', 800000, 30000, 25, type='loan', apr=36)], 60000), [])
    C['p4_pagada_grande'] = ('2026-11-20', estado([deuda('A', 'Tarjeta', 241500, 10000, 10, apr=12), deuda('B', 'Préstamo', 800000, 30000, 25, type='loan', apr=36)], 45000),
                      [pago('p1', 'A', '2026-11-10', 10000, 2500)])
    return C

def casos():
    C = {}
    X = lambda tot: dict(pago('p9', 'X', '2026-11-12', tot, 0), pre=True, name='Vieja')
    # F2 con dos deudas en el camino viejo: A (pagada este mes) termina de último en el plan; B (sin pagar) es la más larga con solo el mínimo
    C['f2b_A_pagada'] = ('2026-11-20', estado([deuda('A', 'Tarjeta', 300000, 30000, 10, apr=24), deuda('B', 'Chica', 50000, 2000, 25, apr=12)], 50000),
                         [pago('p1', 'A', '2026-11-10', 30000, 6000), X(60000)])
    # al revés: B (pagada este mes) es la más larga con solo el mínimo; A (sin pagar) termina de último en el plan
    C['f2b_B_pagada'] = ('2026-11-20', estado([deuda('A', 'Tarjeta', 300000, 30000, 25, apr=24), deuda('B', 'Chica', 50000, 2000, 10, apr=12)], 50000),
                         [pago('p1', 'B', '2026-11-10', 2000, 500), X(60000)])
    # F1 en el camino viejo: la del paso 4 (la más pequeña, no la más cara) pagada este mes, con un pago a una deuda borrada
    C['f1_viejo'] = ('2026-11-20', estado([deuda('A', 'Tarjeta', 241500, 10000, 10, apr=12), deuda('B', 'Préstamo', 800000, 30000, 25, type='loan', apr=36)], 45000),
                     [pago('p1', 'A', '2026-11-10', 10000, 2500), X(50000)])
    # F1 en el camino nuevo, con un pago a medias a la del paso 4
    C['f1_medias'] = ('2026-11-20', estado([deuda('A', 'Tarjeta', 246500, 10000, 10, apr=12), deuda('B', 'Préstamo', 800000, 30000, 25, type='loan', apr=36)], 45000),
                      [pago('p1', 'A', '2026-11-10', 5000, 2500)])
    return C

LEER = """()=>{const N=s=>String(s==null?'':s).replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();const v=()=>N((document.getElementById('view')||{}).innerText);
 const o={};const fuera=()=>{try{closeSheet(true)}catch(e){}};
 tab='debts';render(true);o.deudas=N((document.getElementById('planOrder')||{}).innerText);o.deudas_todo=v().slice(0,900);
 tab='progress';render(true);o.tulista=N((document.getElementById('tuLista')||{}).innerText);
 try{shInt();o.intereses=N((document.getElementById('sheet')||{}).innerText);}catch(e){o.intereses='error '+e.message}fuera();
 const abrir=()=>{fuera();tab='today';render(true);wiz=null;wizOpen();return !!wiz;};
 for(const st of [2,4,5]){try{if(!abrir()){o['p'+st]='(no abre)';continue;}wiz.more=wiz.budget-wizMins();wiz.step=st;wiz.method=S.method;render(true);o['p'+st]=v();}catch(e){o['p'+st]='error '+e.message}}
 wiz=null;fuera();tab='today';render(true);try{const mp=monthPayments();o.diag={solo:S.debts.map(d=>[d.name,simulate([{...d,xc:0}],dueMin(d),S.method,{soloMin:1}).months,monthDone(d,mp)]),mvp:(x=>x&&{mA:x.mA,mB:x.mB})(minVsPlan()),d1:d1State(S.debts,S.budget).mode};}catch(e){o.diag='error '+e.message}return o;}"""

async def main():
    base = K.servir()
    out = {}
    async with K.async_playwright() as p:
        b = await p.chromium.launch(executable_path=K.CHROME)
        N = K.Nav(b, base)
        for k, (hoy, e, pays) in casos().items():
            e['payments'] = pays
            K.RELOJ = hoy + 'T10:00:00-06:00'
            pg = await N.abrir(e, caso=k)
            out[k] = await pg.evaluate(LEER)
        await N.cerrar(); await b.close()
    print(json.dumps(out, ensure_ascii=False, indent=1))

asyncio.run(main())
