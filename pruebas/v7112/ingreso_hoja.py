"""v7112/ingreso_hoja.py · punto 4 del pedido de App (7 nov; Revisión del inventario K063, sección 1b): la hoja «Lo que te llega» y sus
cifras de quincena y aguinaldo. La que miraba la quincena de la hoja, v770/t70-c03 (`ok_guarda`, «Del 1 al 15 · ₡700,000»), está roja con
la v7.112 por otra cosa (`ok_toques`: el toque `#payOrder [data-action=ess]` ya no existe), así que no cuenta como prueba en verde.
La sugerencia del aguinaldo (C15) la cuida v766/t66-sug y «Cada mes» y la fila del aguinaldo, v766/t66-ing (las dos en verde; no se tocan).

Lo que dice el spec:
  · 6q.4 10 (cajitas 19 A) y 6ba.9 1 d: con «Por quincena» anotado, la hoja del ingreso trae «Del 1 al 15 · {a}» (en filas desde la v7.101:
    «Cada mes», «Día de pago», «Del 1 al 15», «Aguinaldo» con «llega en diciembre» debajo), y la línea «Si te pagan por quincena, sumá las
    dos.» sale de la hoja cerrada. {a} es lo que te llega del 1 al 15, que se guarda solo si 0 < a < lo que te llega al mes.
  · 6o.2 a/b (C12, C32): «Cada mes» = el salario con money(); «Aguinaldo» = el monto de este año con money(), y «—» si es de otro año.
  · 6l T6: todo monto con money(): el símbolo, unidades enteras (las mitades suben, Math.round), «,» de miles.
Lo esperado: los montos que esta prueba escribe en el estado, pasados por money() escrito aquí (_k063cifras.money, en céntimos). Las frases
(«Del 1 al 15», «Cada mes», «Aguinaldo», ing_quin) se copian del spec (tabla de 6q y 6o.7), no del diccionario de la app.

Casos (SOLO=id,id):
  quincena   ES, día, 390: salario ₡1,000,000, del 1 al 15 ₡700,000, aguinaldo ₡650,000 de 2026: 4 filas en orden y sin la línea ing_quin
  centimos   EN, noche, 320: salario ₡452,317.48 (→ ₡452,317), del 1 al 15 ₡312,345.50 (→ ₡312,346), aguinaldo ₡650,000.50 (→ ₡650,001)
  sin_quin   ES, 390: la quincena apagada (q.on false, a guardado): 3 filas, sin «Del 1 al 15», con la línea ing_quin (control)
  otro_anio  ES, 390: aguinaldo guardado en 2025: la fila dice «—» (C32); con la quincena, «Del 1 al 15» sigue
  tope       ES, 390: a = lo que te llega al mes (no cumple 0 < a < salario): sin fila «Del 1 al 15» (no es quincena válida)

Prueba de que puede fallar (copias de app/index.html con UN cambio, APP=copia; 7 nov 2026, v7.112 5bbf58c0, Chromium 1243):
  | mutante (en shIng)                                                   | falla                                         |
  | `mxRun(t('pp_q1'),money(qa))` → `money(qa+1)`                        | quincena, centimos, otro_anio (filas)         |
  | `ok?money(S.aguinaldo)` → `ok?money(S.aguinaldo+1)`                  | quincena, centimos, sin_quin, tope (filas)    |
  | `mxRun(t('ing_month'),money(S.salary))` → `money(S.salary+1)`        | los cinco casos (filas)                       |
Con la v7.112 sin cambio pasa.

Uso (desde pruebas/):  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7112/ingreso_hoja.py          APP=/ruta/copia/index.html python v7112/ingreso_hoja.py          SOLO=centimos
"""
import asyncio, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _k063cifras import (deuda, estado, c, money, norm, ok, hoja, correr)  # noqa: E402

TX = {'es': {'month': 'Cada mes', 'pay': 'Día de pago', 'q1': 'Del 1 al 15', 'agui': 'Aguinaldo', 'when': 'llega en diciembre',
             'quin': 'Si te pagan por quincena, sumá las dos.'},
      'en': {'month': 'Each month', 'pay': 'Payday', 'q1': '1st to 15th', 'agui': 'Aguinaldo', 'when': 'arrives in December',
             'quin': 'If you are paid twice a month, add both.'}}

FILAS_JS = """()=>{const s=document.getElementById('sheet');const R=[...s.querySelectorAll('#ingRows .runway')].map(r=>{const sp=r.querySelector('span'),
  sub=sp&&sp.querySelector('small');const lab=sp?[...sp.childNodes].filter(n=>n!==sub).map(n=>n.textContent).join(''):'';
  return [lab.replace(/\\s+/g,' ').trim(),(r.querySelector('strong')||{}).textContent||'',sub?sub.textContent.trim():'']});
  return {filas:R,txt:(s.innerText||'').replace(/\\s+/g,' ')}}"""


async def un_caso(N, R, tg, lang, tema, W, salary, q, agui, agui_year, payday=30):
    e = estado([deuda('t1', 'Tarjeta BAC', 300000, 15000, 12, apr=30)], 60000, lang, tema, salary=salary, payday=payday)
    e['aguinaldo'] = agui; e['aguiYear'] = agui_year
    e['pro'] = {'on': False, 'g': [], 'q': q}
    pg = await N.abrir(e, W, caso=tg)
    await hoja(pg, "shSetField('sal')")
    L = await pg.evaluate(FILAS_JS)
    T = TX[lang]
    filas = [[norm(a), norm(b), norm(s)] for a, b, s in L['filas']]
    R[f'info_{tg}_filas'] = filas
    quin_ok = q.get('on') is True and 0 < q.get('a', 0) < salary
    esp = [[T['month'], money(c(salary))], [T['pay'], str(payday)]]
    if quin_ok:
        esp.append([T['q1'], money(c(q['a']))])
    esp.append([T['agui'], money(c(agui)) if agui_year == 2026 and agui > 0 else '—'])
    ok(R, f'{tg}_filas', [f[:2] for f in filas] == esp, {'visto': [f[:2] for f in filas], 'esperado': esp})
    ok(R, f'{tg}_agui_llega_en_diciembre', bool(filas) and filas[-1][2] == T['when'], filas[-1:] if filas else None)
    ok(R, f'{tg}_linea_quincena', (T['quin'] in norm(L['txt'])) == (not quin_ok), {'quincena': quin_ok, 'txt': norm(L['txt'])[:300]})


async def c_quincena(N, R):
    await un_caso(N, R, 'quincena', 'es', 'light', 390, 1000000, {'on': True, 'a': 700000}, 650000, 2026)


async def c_centimos(N, R):
    await un_caso(N, R, 'centimos', 'en', 'dark', 320, 452317.48, {'on': True, 'a': 312345.50}, 650000.50, 2026, payday=15)


async def c_sin_quin(N, R):
    await un_caso(N, R, 'sin_quin', 'es', 'light', 390, 1000000, {'on': False, 'a': 700000}, 650000, 2026)


async def c_otro_anio(N, R):
    await un_caso(N, R, 'otro_anio', 'es', 'light', 390, 1000000, {'on': True, 'a': 480000}, 650000, 2025)


async def c_tope(N, R):
    await un_caso(N, R, 'tope', 'es', 'light', 390, 800000, {'on': True, 'a': 800000}, 650000, 2026)


async def c_control(N, R):
    ok(R, 'control_money', [money(c(x)) for x in (452317.48, 312345.50, 650000.50, 700000)] == ['₡452,317', '₡312,346', '₡650,001', '₡700,000'])


CASOS = [('control', c_control), ('quincena', c_quincena), ('centimos', c_centimos), ('sin_quin', c_sin_quin), ('otro_anio', c_otro_anio),
         ('tope', c_tope)]

if __name__ == '__main__':
    asyncio.run(correr(CASOS, 'ingreso_hoja'))
