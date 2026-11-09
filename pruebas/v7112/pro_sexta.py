"""v7112/pro_sexta.py · punto 6 del pedido de App (7 nov; inventario K063 de App, fila 36: la tarjeta PRO de lo básico): la sexta cajita
«Lo básico al mes · {M}» de la tarjeta. El resto de las cifras de la tarjeta (el número grande X, r_i, «de {a_i}», la fila de «Otros») las
cuida v780/c03-fijos (en verde con la v7.112; cada una muere con +1), pero el monto de la sexta cajita no lo mira ningún caso de
v780test (el mutante `money(B.M)` → `money(B.M+1)` en la sexta vive en c03).

Lo que dice el spec:
  · 6u.4 pantalla 1: «5 cajitas de papel en 2 × 3 (…) y una sexta cajita «Lo básico al mes · {M} · Cambiar montos y colores»» (desde 6ac.1
    el tercer renglón es `bg_edit`; no se mira aquí).
  · 6u.2 / B8: con grupos buenos, M es la suma de los montos de los grupos, que es lo básico (Guardar pone lo básico = la suma).
  · 6l T6: money(): símbolo, unidades enteras (mitades hacia arriba), «,» de miles; en dólares también.
Lo esperado: la suma de los grupos que escribe la prueba, con money() de _k063cifras. El rótulo se copia del spec («Lo básico al mes»;
en inglés, 6u.5 no lo da: se mira solo el monto).

Casos (SOLO=id,id), reloj 28 oct 2026, PRO prendido, salario ₡1,150,000, día de pago 24:
  maqueta   ES, día, 390: los grupos de la maqueta de 6u (₡300,000 + 250,000 + 100,000 + 60,000 + 90,000 = ₡800,000)
  ocho      EN, noche, 320: ₡12,345,678 en cinco grupos (8 cifras) y lo básico igual
  dolares   ES, 440, en dólares: $800 + 250 + 120 + 75 + 55 = $1,300 (salario $3,000)

Prueba de que puede fallar (copia de app/index.html con UN cambio, APP=copia; 7 nov 2026, v7.112 5bbf58c0, Chromium 1243):
  | mutante (en bgCard)                                                    | falla                         |
  | `cajita('bgEdit',…,money(B.M),` → `money(B.M+1)`                       | maqueta, ocho, dolares        |
  | `M=ok?sum:p.ess` → `M=ok?sum-1:p.ess` (en bgState)                      | maqueta, ocho, dolares        |
Con la v7.112 sin cambio pasa.

Uso (desde pruebas/):  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7112/pro_sexta.py          APP=/ruta/copia/index.html python v7112/pro_sexta.py          SOLO=ocho
"""
import asyncio, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _k063cifras import (estado, c, money, norm, ok, correr)  # noqa: E402

IDS = ['casa', 'comida', 'pasajes', 'familia', 'gustos']
COLOR = dict(zip(IDS, ['dorado', 'verde', 'celeste', 'rosado', 'violeta']))

SEXTA_JS = """()=>{const e=document.getElementById('bgEdit');if(!e)return null;return {txt:(e.innerText||'').replace(/\\s+/g,' ').trim(),
  nums:[...e.querySelectorAll('*')].filter(x=>!x.children.length).map(x=>x.textContent.trim()).filter(Boolean)}}"""


async def un_caso(N, R, tg, montos, lang, tema, W, cur='₡', salary=1150000):
    ess = sum(montos)
    e = estado([], 0, lang, tema, cur=cur, salary=salary, essentials=ess, payday=24)
    e['planDone'] = False
    e['pro'] = {'on': True, 'g': [], 'q': {'on': False, 'a': 0},
                'grp': [{'id': i, 'n': '', 'a': a, 'c': COLOR[i]} for i, a in zip(IDS, montos)]}
    pg = await N.abrir(e, W, caso=tg)
    await pg.click('.tabs [data-tab=savings]'); await pg.wait_for_timeout(500)
    S6 = await pg.evaluate(SEXTA_JS)
    R[f'info_{tg}_sexta'] = S6
    esp = money(c(ess), cur)
    ok(R, f'{tg}_hay_sexta', S6 is not None, S6)
    ok(R, f'{tg}_monto', bool(S6) and esp in S6['nums'], {'visto': S6, 'esperado': esp})
    if lang == 'es':
        ok(R, f'{tg}_rotulo', bool(S6) and norm(S6['txt']).startswith('Lo básico al mes'), S6)


async def c_maqueta(N, R):
    await un_caso(N, R, 'maqueta', [300000, 250000, 100000, 60000, 90000], 'es', 'light', 390)


async def c_ocho(N, R):
    await un_caso(N, R, 'ocho', [5000000, 3345678, 2000000, 1000000, 1000000], 'en', 'dark', 320, salary=20000000)


async def c_dolares(N, R):
    await un_caso(N, R, 'dolares', [800, 250, 120, 75, 55], 'es', 'light', 440, cur='$', salary=3000)


CASOS = [('maqueta', c_maqueta), ('ocho', c_ocho), ('dolares', c_dolares)]

if __name__ == '__main__':
    asyncio.run(correr(CASOS, 'pro_sexta'))
