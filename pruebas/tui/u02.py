"""u02 · T4a (Wilmer, 6 oct: «revisá otros textos como Atrás, que esté en blanco también»): en las filas de Ajustes el valor (.door .val) va en --text
(blanco de noche, tinta de día); el rótulo sigue en azul (--accent). También en las filas de Progreso que tienen valor («Tu álbum › 9 de 26»).
Maquetas 04 (noche) y 05 (día).
CONTROL: el rótulo de cada fila en --accent, de día y de noche (pasa con 1ab6204).
Falla con 1ab6204: .door .val no tiene color propio y hereda --accent de .door (videos-HALLAZGOS E13)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _tui import *

COLORES = """()=>{const out=[];document.querySelectorAll('.door').forEach(d=>{if(!d.getClientRects().length||d.closest('#confirm'))return;const v=d.querySelector('.val');
  const dl=d.querySelector('.dl');const rot=dl||d;const tn=[...rot.childNodes].find(n=>n.nodeType===3&&n.textContent.trim());
  out.push({fila:d.innerText.replace(/\\s+/g,' ').trim().slice(0,40),val:v?v.innerText.trim():null,colVal:v?getComputedStyle(v).color:null,
    colRot:getComputedStyle(tn?tn.parentElement:rot).color,danger:d.classList.contains('danger')});});return out}"""


async def caso(nueva, motor):
    R = {}
    for tema in ('dark', 'light'):
        ctx, pg, errs = await nueva(oscuro=(tema == 'dark'), init='window.HC_RESPALDO=true')   # v7.62 · U1: el control cuenta diez filas, con «Tu respaldo ›», que en la beta está apagado
        await inyectar(pg, estado(tres_deudas(), theme=tema, payments=[pago('p1', 'd1', '2026-10-02', 140000, 20000)]))
        txt_, acc = await token(pg, '--text'), await token(pg, '--accent')
        R[f'{tema}_tokens'] = [txt_, acc]
        await ajustes_abrir(pg)
        F = [f for f in await pg.evaluate(COLORES) if not f['danger']]
        datos = [f for f in F if f['val']]
        R[f'{tema}_ajustes'] = datos
        R[f'ok_{tema}_hay_8_valores'] = len(datos) >= 8
        R[f'ok_{tema}_valores_en_text'] = len(datos) >= 8 and all(f['colVal'] == txt_ for f in datos)
        R[f'ok_{tema}_control_rotulos_en_accent'] = len(F) >= 10 and all(f['colRot'] == acc for f in F)
        await limpiar(pg)
        if await boton_por_texto(pg, r'^(Atrás|Back)$', '#view'):
            await pg.click('[data-tui="1"]'); await esperar(pg, 500)
        await ir(pg, 'progress')
        P = [f for f in await pg.evaluate(COLORES) if f['val']]
        R[f'{tema}_progreso'] = P
        R[f'ok_{tema}_progreso_valores_en_text'] = len(P) >= 1 and all(f['colVal'] == txt_ for f in P)
        R[f'errores_{tema}'] = errs; await ctx.close()
    return R

if __name__ == '__main__':
    correr('u02', caso)
