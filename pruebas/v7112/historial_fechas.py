"""v7112/historial_fechas.py · punto 8 del pedido de App (7 nov; Revisión del inventario K063, sección 1b: «lo que el mismo inventario ya
dice que no listó: … fechas largas»): las fechas de los historiales de pagos.

Lo que dice el spec:
  · 6l A F4 (Progreso B): «los tres últimos pagos con la fecha en palabras («12 de setiembre»)» y «Ver los N pagos ›»: la lista de todos
    los pagos (`shPays`) usa la misma fecha en palabras.
  · Nota v7.51, R2-09: «el historial de Progreso dice «15 de septiembre de 2026», como la hoja de la deuda, en vez de «2026-09-15»».
  · 8e/6l (l. 1225, 4793): `date_dm` es ES «{day} de {month}», EN «{month} {day}», «con el año en curso».
  Las dos primeras no dicen lo mismo de un pago de este año en Progreso: F4 (la más nueva, v7.52) lo escribe sin año, R2-09 (v7.51) con
  año. La app sigue a F4 (sin año este año, con año otro año). Aquí se exige lo que dicen las dos para un pago de otro año (con el año) y F4
  para uno de este año (sin el año); la contradicción va en el informe, no se decide aquí. La hoja de la deuda, con el año siempre
  (R2-09, «como la hoja de la deuda»).
  · El spec no fija el formato de la fecha en inglés con año; en inglés se exige solo `date_dm` (este año) y que la fecha de otro año
    traiga el mes, el día y el año.
  · Se evita setiembre/septiembre (sin decidir, ESTADO): ningún pago cae en setiembre.
Lo esperado: armado aquí con los nombres de los meses en español y en inglés y las fechas que escribe la prueba (nada de la app).

Casos (SOLO=id,id), reloj 28 oct 2026:
  es    ES, día, 390: pagos el 15 dic 2025, 2 ene 2026, 31 mar 2026 y 28 oct 2026 (hoy) en dos deudas: «Ver los pagos» (shPays) con
        «15 de diciembre de 2025», «2 de enero», «31 de marzo», «28 de octubre»; la hoja de Visa (shHist) con «28 de octubre de 2026»,
        «2 de enero de 2026» y «15 de diciembre de 2025», de la más nueva a la más vieja
  en    EN, noche, 320: los mismos pagos: «October 28», «March 31», «January 2» y, la de 2025, con «December», «15» y «2025»

Prueba de que puede fallar (copias de app/index.html con UN cambio, APP=copia; 7 nov 2026, v7.112 5bbf58c0, Chromium 1243):
  | mutante                                                                         | falla                               |
  | dateWords: `+m[1]===today().getFullYear()?` → `true?` (nunca el año)             | es a1, en a1 (el pago de 2025)      |
  | dateWords: → `false?` (siempre el año)                                           | es y en a2, a3, a4 (los de 2026)    |
  | dateWords: `monthName(mo)` → `monthName(mo+1)`                                   | es y en, todas                      |
  | dateWords: `day:+m[3]` → `day:+m[3]+1`                                           | es y en, todas                      |
  | fmtLong: `monthName(+m-1)` → `monthName(+m)`                                     | es, la hoja de la deuda             |
  | fmtLong: `day:+d` → `day:+d+1`                                                   | es, la hoja de la deuda             |
Con la v7.112 sin cambio pasa.

Uso (desde pruebas/):  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7112/historial_fechas.py          APP=/ruta/copia/index.html python v7112/historial_fechas.py          SOLO=en
"""
import asyncio, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _k063cifras import (deuda, estado, norm, ok, hoja, correr)  # noqa: E402

MESES = {'es': 'enero,febrero,marzo,abril,mayo,junio,julio,agosto,setiembre,octubre,noviembre,diciembre'.split(','),
         'en': 'January,February,March,April,May,June,July,August,September,October,November,December'.split(',')}
D = [deuda('v1', 'Visa', 400000, 20000, 10, apr=30), deuda('p1', 'Préstamo', 1500000, 60000, 20, type='loan', apr=18)]
P = [{'id': 'a1', 'debt': 'v1', 'date': '2025-12-15', 'total': 20000, 'interest': 9000, 'ins': 0},
     {'id': 'a2', 'debt': 'v1', 'date': '2026-01-02', 'total': 20000, 'interest': 8800, 'ins': 0},
     {'id': 'a3', 'debt': 'p1', 'date': '2026-03-31', 'total': 60000, 'interest': 22000, 'ins': 0},
     {'id': 'a4', 'debt': 'v1', 'date': '2026-10-28', 'total': 20000, 'interest': 8200, 'ins': 0}]
HOY_Y = 2026

LISTA_JS = """()=>[...document.querySelectorAll('#paysList .row-btn')].map(r=>{const s=r.querySelector('.name small');return [r.dataset.p||'',s?s.textContent:'']})"""
HIST_JS = """()=>[...document.querySelectorAll('#sheet div.row-btn')].map(r=>{const n=r.querySelector('.name');if(!n)return '';
  return [...n.childNodes].filter(x=>!(x.nodeType===1&&x.tagName==='SMALL')).map(x=>x.textContent).join('')})"""


def palabras(iso, lang, con_anio):
    y, m, d = map(int, iso.split('-'))
    mes = MESES[lang][m - 1]
    if lang == 'es':
        return f'{d} de {mes}' + (f' de {y}' if con_anio else '')
    return f'{mes} {d}' + (f', {y}' if con_anio else '')


async def c_es(N, R):
    e = estado(D, 200000, 'es', 'light'); e['payments'] = [dict(p) for p in P]
    pg = await N.abrir(e, 390, caso='es')
    await hoja(pg, 'shPays()')
    L = dict(await pg.evaluate(LISTA_JS))
    R['info_es_lista'] = L
    for p in P:
        esp = palabras(p['date'], 'es', int(p['date'][:4]) != HOY_Y)
        ok(R, f"es_lista_{p['id']}", norm(L.get(p['id'])) == esp, {'visto': L.get(p['id']), 'esperado': esp})
    await hoja(pg, "shHist('v1')")
    H = [norm(x) for x in await pg.evaluate(HIST_JS)]
    esp = [palabras(x['date'], 'es', True) for x in sorted([p for p in P if p['debt'] == 'v1'], key=lambda p: p['date'], reverse=True)]
    R['info_es_hoja'] = H
    ok(R, 'es_hoja_de_la_deuda', [x for x in H if x] == esp, {'visto': H, 'esperado': esp})


async def c_en(N, R):
    e = estado(D, 200000, 'en', 'dark'); e['payments'] = [dict(p) for p in P]
    pg = await N.abrir(e, 320, caso='en')
    await hoja(pg, 'shPays()')
    L = dict(await pg.evaluate(LISTA_JS))
    R['info_en_lista'] = L
    for p in P:
        v = norm(L.get(p['id']))
        if int(p['date'][:4]) == HOY_Y:
            esp = palabras(p['date'], 'en', False)
            ok(R, f"en_lista_{p['id']}", v == esp, {'visto': v, 'esperado': esp})
        else:
            y, m, d = p['date'].split('-')
            ok(R, f"en_lista_{p['id']}_otro_anio", MESES['en'][int(m) - 1] in v and str(int(d)) in v.split() + [w.strip(',') for w in v.split()] and y in v,
               {'visto': v})


CASOS = [('es', c_es), ('en', c_en)]

if __name__ == '__main__':
    asyncio.run(correr(CASOS, 'historial_fechas'))
