"""Revisión 10 nov · última vuelta: los estados de v7703/t15, para ver si el N de Deudas cuadra con la fecha. Lee lo que la app MUESTRA (Deudas, Tu lista, «Tus intereses», pasos 2, 4 y 5) en pocos estados, para comparar cada N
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

sys.path.insert(0, os.path.join(sys.argv[1], 'v7703'))
import _v7703 as V7

def casos():
    # los tres estados de v7703/t15-terminas.py (reloj 2 oct 2026): ¿el N de Deudas cuadra con la fecha que muestra la app?
    def si_y_cero():
        e = V7.con_deuda(V7.base(), 'a', balance=0)
        m = V7.pago('q1', 'a', V7.OCT1, 15000); m['all'] = 1
        e['payments'] += [m, V7.pago('q1b', 'a', '2026-10-02', 15000), V7.pago('q2', 'b', V7.OCT1, 40000)]
        return e
    C = {}
    for k, mk in (('a_x29', V7.x29), ('b_prestamo', lambda: V7.sin_pago(V7.x29(), 'q2')), ('c_si_y_cero', si_y_cero)):
        e = mk(); C[k] = ('2026-10-02', e, list(e.get('payments', [])))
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
