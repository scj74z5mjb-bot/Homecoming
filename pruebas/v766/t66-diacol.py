"""t66-diacol · spec 6o.1 c, nota de alineación (N4 de la revisión de la matemática del 20 oct): en la hoja «Por día», los tres montos
(«Lo que te queda», «… por día» y, desde la v7.101, el titular «Redondeado» con «… por día») ; las dos filas van en la misma columna.

Qué mide, a 320, 360, 390 y 440 px, de día y de noche, en español y en inglés (y, corrido con FONTCONFIG_FILE=$PWD/letra-angosta.conf, con la
otra letra):
  - se abre la hoja tocando la cajita «Por día» de Tu plata (rótulo del spec 6o.7);
  - los tres montos se buscan por su texto, que sale del modelo (por_dia de _v766.py: ₡650,018, ₡21,667 por día y unos ₡21,600 en 30 días);
  - el borde derecho del texto de los tres montos (el rango del texto, no la caja) es el mismo, a 1 px o menos;
  - el borde derecho de las tres filas (la raya de abajo de cada una) es el mismo, a 1 px o menos;
  - ningún monto se sale de la hoja ni se corta.
Con e7b0af2 falla: el dibujo de la esquina (float) acorta la primera fila, y «₡650,018» y su raya quedan más a la izquierda que los otros dos.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v766 import (solo_este, estado, deuda, poner, a_pestana, tocar_cajita_txt, tx, money, por_dia, fecha, esperar, js, abierta)  # noqa: E402
from _v764 import RELOJ  # noqa: E402

TIPS = {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}
ANCHOS = [(320, 568), (360, 740), (390, 844), (440, 956)]


def est(lang, tema):
    # lo que te queda: 1,450,018 − 700,000 − 100,000 = ₡650,018; del 30 sep al 30 oct (reloj del 2 oct), 30 días
    return estado([deuda('a', 'Tarjeta', 'card', 300000, 15000, 15, apr=30)], [], salary=1450017.5, essentials=700000, budget=100000, payday=30,
                  lang=lang, theme=tema, name='Ana', nameAsked=True, tips=dict(TIPS), toured=True)


MEDIR = r"""
const s=document.getElementById('sheet'),H=s.getBoundingClientRect();
const hoja=[...s.querySelectorAll('*')].filter(e=>vis(e)&&!e.closest('script,style'));
const out=[];
for(const T of arg){const L=lo(T);
  const e=hoja.filter(x=>lo(x.textContent)===L&&![...x.children].some(c=>vis(c)&&lo(c.textContent)===L))[0];
  if(!e){out.push(null);continue}
  const rg=document.createRange();rg.selectNodeContents(e);const q=rg.getBoundingClientRect();
  // la fila: el antepasado más cercano que también tiene el rótulo (más texto que el monto)
  let f=e.parentElement;while(f&&f!==s&&lo(f.textContent)===L)f=f.parentElement;
  out.push({t:n(e.textContent),texto:[Math.round(q.left*10)/10,Math.round(q.top*10)/10,Math.round(q.right*10)/10,Math.round(q.bottom*10)/10],
    fila:f?R(f):null,corta:e.scrollWidth>e.clientWidth+1})}
return {montos:out,hoja:[Math.round(H.left*10)/10,Math.round(H.right*10)/10]};
"""


async def caso(nueva):
    R = {}
    hoy = fecha(RELOJ[:10])
    for L in ('es', 'en'):
        for tema in ('light', 'dark'):
            for W, Hh in ANCHOS:
                k = f'{L}_{"dia" if tema == "light" else "noche"}_{W}'
                e = est(L, tema)
                free, d, per, dy = por_dia(e, hoy)
                montos = [money(free), tx(L, 'day_per', amount=money(per)), tx(L, 'day_per', amount=money(dy))]   # v7.101 · spec 6ba.8 4: el redondeado es el titular «{a} por día» (antes «unos {a}» en una fila); las otras dos son filas
                ctx, pg, errs = await nueva(W, Hh, tema=tema)
                await poner(pg, e)
                await a_pestana(pg, 'savings')
                ab = await tocar_cajita_txt(pg, tx(L, 'day_eb'), 700)
                m = await pg.evaluate(js(MEDIR), montos) if ab and await abierta(pg) else None
                R[f'info_{k}'] = {'esperado': montos, 'medido': m}
                ok = bool(m) and all(m['montos'])
                R[f'ok_control_{k}_hoja_con_los_tres'] = ok
                if ok:
                    # v7.101 · 6ba.8 4: la columna y el ancho se miden en las DOS filas (lo que te queda y por día); el titular redondeado va grande arriba, solo se mide que esté dentro y sin cortar
                    der = [x['texto'][2] for x in m['montos'][:2]]
                    fil = [x['fila'][2] for x in m['montos'][:2] if x['fila']]
                    R[f'ok_{k}_montos_en_columna'] = max(der) - min(der) <= 1
                    R[f'ok_{k}_filas_del_mismo_ancho'] = len(fil) == 2 and max(fil) - min(fil) <= 1
                    R[f'ok_{k}_titular_arriba_de_las_filas'] = m['montos'][2]['texto'][3] <= m['montos'][0]['texto'][1] + .5
                    R[f'ok_{k}_dentro_y_sin_cortar'] = all(x['texto'][2] <= m['hoja'][1] + .5 and x['texto'][0] >= m['hoja'][0] - .5 and not x['corta'] for x in m['montos'])
                R[f'errores_{k}'] = errs
                await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t66-diacol', caso)
