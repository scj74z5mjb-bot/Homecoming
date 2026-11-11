"""q26 · 6m.4 e con las pestañas: las filas de la lista de Deudas (las que se deslizan) nunca pintan encima de las pestañas ni se comen sus toques.

v7.114 · spec 6bq.5b 1 (M1): «Tus deudas» es solo la lista; ya no hay carrusel ni «Ver todas en lista» / «Ver de a una». A la lista se llega con solo abrir Deudas.

Qué mide, con EST_PAGOS más dos deudas sin pagar («Almacén» y «Moto»), en la lista de Deudas, a 320×568, 375×667 y 390×844, de día y de noche (390 también en inglés):
  baja la página de 30 en 30 px; en cada posición, el centro de cada pestaña lo recibe la pestaña (elementFromPoint dentro de nav.tabs).
Control: Deudas abre en la lista (leer_lista de _v764.py) y en alguna posición una fila de la lista (.sw-row) cruza la franja de las pestañas (si no,
la prueba no mide nada). Con la v7.113 falla el control: Deudas abre en carrusel, con «Ver todas en lista».
Las dos deudas de más (v7.114): sin el dibujo de «Debés en total» (spec 6bq.5b 6) y sin carrusel, a 390×844 las dos filas que se deslizan de EST_PAGOS
quedan de 568 a 765 px y las pestañas empiezan en 764: nunca las cruzan y el control no medía nada. Con cuatro filas sí cruzan en los tres anchos.
Con la v7.64 de 1ccf633 falla: .sw-row>.row-btn lleva z-index:1 y nav.tabs no tiene z-index, así que la fila queda encima.
Lo halló la revisión de las pruebas viejas (p10 no podía tocar la pestaña «Hoy»).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import EST_PAGOS, deuda, deudas_en_lista, esperar, js, solo_este  # noqa: E402


def EST_26(**k):
    e = EST_PAGOS(**k)
    e['debts'] = e['debts'] + [deuda('e', 'Almacén', 'card', 80000, 5000, 28, apr=30), deuda('f', 'Moto', 'loan', 200000, 10000, 28, apr=24)]
    return e

MIDE_JS = r"""
const nav=document.querySelector('nav.tabs');const nr=nav.getBoundingClientRect();
const tabs=[...nav.querySelectorAll('button,[role=tab],a')].filter(b=>{const r=b.getBoundingClientRect();return r.width>0&&r.height>0});
const malas=tabs.filter(b=>{const r=b.getBoundingClientRect();const e=document.elementFromPoint((r.left+r.right)/2,(r.top+r.bottom)/2);return !(e&&nav.contains(e))}).map(b=>b.textContent.trim());
const cruza=[...document.querySelectorAll('#view .sw-row')].some(f=>{const r=f.getBoundingClientRect();return r.bottom>nr.top+2&&r.top<nr.bottom-2});
return {tabs:tabs.length,malas,cruza}"""


async def caso(nueva):
    R = {}
    for W, H, lang, tema in ((320, 568, 'es', 'light'), (375, 667, 'es', 'dark'), (390, 844, 'es', 'light'), (390, 844, 'en', 'dark')):
        k = f'{W}_{lang}_{tema}'
        ctx, pg, errs = await nueva(W=W, H=H, est=EST_26(lang=lang, theme=tema), touch=True)
        R[f'ok_control_{k}_llega_a_la_lista'] = (await deudas_en_lista(pg, lang, [d['name'] for d in EST_26()['debts']]))['lista']   # v7.114 · spec 6bq.5b 1
        alto = await pg.evaluate('()=>document.documentElement.scrollHeight-innerHeight')
        malas, cruzo, tabs = [], False, 0
        for y in range(0, max(0, int(alto)) + 30, 30):
            await pg.evaluate(f'()=>scrollTo(0,{y})'); await esperar(pg, 60)
            m = await pg.evaluate(js(MIDE_JS))
            tabs = max(tabs, m['tabs'])
            if m['cruza']:
                cruzo = True
                if m['malas']:
                    malas.append([y, m['malas']])
        R[f'info_{k}'] = {'bajar_hasta': alto, 'pestanas': tabs, 'tapadas': malas[:6]}
        R[f'ok_control_{k}_hay_pestanas'] = tabs >= 4
        R[f'ok_control_{k}_una_fila_cruza_las_pestanas'] = cruzo
        R[f'ok_{k}_las_pestanas_reciben_su_toque'] = cruzo and not malas
        R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q26', caso)
