"""k20-ajustes-fondo · spec 6r.16 (v7.66.8, Wilmer «3 A»): en Ajustes, la hoja de un dato sale abajo y Ajustes se queda atrás, oscurecido.

Qué mide, con los datos de EST, a 440 × 956 y 320 × 568, de día y de noche, en cada una de las 10 filas de Ajustes (11 con «Contanos» de última
en la beta, v7.112, spec U4):
  · control: antes de tocar, las filas se ven; al tocar, se abre la hoja; en las 8 filas de un dato (hojas «set:») la app pone body.set-dato,
    que es justo el caso en que antes se escondían las filas (en «Moneda» y «Más» no: ahí nunca se escondían);
  · con la hoja abierta, la lista de filas y la fila tocada siguen visibles (visibility, display y tamaño), en su lugar;
  · el fondo de la hoja (#shade) es rgba(10,12,18,.55) de noche y rgba(32,37,50,.55) de día (spec 6r.16);
  · en la pantalla: la franja de arriba de la pantalla (de 8 px hasta 40 px más abajo, siempre arriba de la hoja) queda más oscuro con la hoja abierta (luz media con hoja < 0,7 × sin hoja; con la v7.66.7 de noche da 0,76–0,81, con la v7.66.8 0,55–0,57), de día y
    de noche. De noche, con la v7.66.7, el fondo era del mismo color que --ink y la luz no bajaba.
Falla con la v7.66.7 (7b966da): las filas quedan con visibility hidden en las 8 hojas «set:», el fondo de noche es el de antes y de noche no oscurece.
Escrita por quien construye (regla 12): lo esperado sale del spec 6r.16 y de la maqueta de la pregunta 3, no del código.
"""
import io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7662 import esperar, solo_este, EST  # noqa: E402
from PIL import Image  # noqa: E402

FONDO = {'dark': 'rgba(10, 12, 18, 0.55)', 'light': 'rgba(32, 37, 50, 0.55)'}
FILAS = "()=>[...document.querySelectorAll('.set-scr .set-rows > *')].map((e,i)=>({i,txt:(e.innerText||'').split('\\n')[0].trim()}))"
MIDE = r"""(i)=>{const rows=document.querySelector('.set-scr .set-rows');const f=rows?rows.children[i]:null;
  const vis=e=>{if(!e)return false;const cs=getComputedStyle(e);const r=e.getBoundingClientRect();
    return cs.visibility==='visible'&&cs.display!=='none'&&parseFloat(cs.opacity)>0&&r.width>20&&r.height>20;};
  const sh=document.getElementById('shade');const s=document.getElementById('sheet');
  return {full:!!s&&s.classList.contains('full'),hoja:!!s&&s.classList.contains('open'),k:SHCUR&&SHCUR.k,setDato:document.body.classList.contains('set-dato'),
    filas:vis(rows),fila:vis(f),filaTop:f?Math.round(f.getBoundingClientRect().top):null,
    fondo:sh?getComputedStyle(sh).backgroundColor:null,fondoAbierto:!!sh&&sh.classList.contains('open'),
    hojaTop:s?Math.round(s.getBoundingClientRect().top):null}}"""


def luz(png, y0, y1):
    """Luz media (0–255) de una franja de una foto de la pantalla, de borde a borde, entre y0 e y1."""
    im = Image.open(io.BytesIO(png)).convert('L')
    px = list(im.crop((0, y0, im.width, y1)).getdata())
    return sum(px) / len(px)


async def ajustes(pg):
    await pg.evaluate("()=>{closeSheet(true);setScr=null;tab='today';render(true);}"); await esperar(pg, 250)
    await pg.click('header [data-action=settings]'); await esperar(pg, 650)


async def caso(nueva):
    R = {}
    for W, H in ((440, 956), (320, 568)):
        for tema in ('light', 'dark'):
            g = f'{W}_{"dia" if tema == "light" else "noche"}'
            ctx, pg, errs = await nueva(W=W, H=H, est=EST(theme=tema))
            await ajustes(pg)
            filas = await pg.evaluate(FILAS)
            R[f'info_{g}_filas'] = [f['txt'] for f in filas]
            # v7.112 · spec U4: «Contanos ›» es «una fila al final de Ajustes, solo en la beta (BETA=true) … de última, debajo de «Más ›». Es una puerta
            # como las demás»: con BETA son 11 filas y la última es «Contanos» (abre su hoja, que se mide igual que las otras); sin BETA, las 10 de antes
            beta = await pg.evaluate("typeof BETA!=='undefined'&&BETA===true")
            R[f'info_{g}_beta'] = beta
            R[f'ok_control_{g}_diez_filas'] = len(filas) == 10 + (1 if beta else 0) and [f['txt'] for f in filas][9].startswith('Más') and \
                ([f['txt'] for f in filas][10:] == (['Contanos'] if beta else []))
            n_set = 0
            for f in filas:
                i = f['i']; k = f'{g}_{i}'
                await ajustes(pg)
                await pg.locator('.set-scr .set-rows > *').nth(i).scroll_into_view_if_needed()
                await esperar(pg, 200)
                antes = await pg.evaluate(MIDE, i)
                f0 = await pg.screenshot()
                await pg.locator('.set-scr .set-rows > *').nth(i).click(); await esperar(pg, 750)
                m = await pg.evaluate(MIDE, i)
                f1 = await pg.screenshot()
                y0 = 8; y1 = min(48, (m['hojaTop'] or 0) - 4)   # la franja de arriba, siempre por encima de la hoja
                l0 = luz(f0, y0, y1) if y1 - y0 >= 12 else 0; l1 = luz(f1, y0, y1) if y1 - y0 >= 12 else 0
                R[f'info_{k}'] = {'fila': f['txt'], 'antes': antes, 'con_hoja': m, 'luz_sin': round(l0, 1), 'luz_con': round(l1, 1)}
                R[f'ok_control_{k}_antes_se_ven'] = antes['filas'] and antes['fila'] and not antes['hoja']
                R[f'ok_control_{k}_abre_la_hoja'] = m['hoja'] and m['fondoAbierto']
                es_dato = str(m['k'] or '').startswith('set:')
                n_set += es_dato
                R[f'ok_control_{k}_set_dato_si_es_dato'] = m['setDato'] == es_dato
                if m['k'] == 'more':
                    # v7.81 · spec 6v.1: «Más» abre una pantalla completa (lista PANT), no una hoja: tapa Ajustes desde arriba, no hay franja ni fondo oscurecido
                    R[f'ok_{k}_mas_es_pantalla_completa'] = m['full'] and m['hojaTop'] == 0
                    continue
                R[f'ok_{k}_es_hoja_no_pantalla'] = not m['full']
                R[f'ok_control_{k}_franja_sobre_la_hoja'] = y1 - y0 >= 12
                R[f'ok_{k}_filas_se_ven'] = m['filas']
                R[f'ok_{k}_fila_tocada_se_ve'] = m['fila'] and m['filaTop'] == antes['filaTop']
                R[f'ok_{k}_fondo_del_tema'] = m['fondo'] == FONDO[tema]
                R[f'ok_{k}_oscurece'] = l1 < 0.7 * l0
            R[f'ok_control_{g}_ocho_hojas_de_un_dato'] = n_set == 8
            R[f'errores_{g}'] = errs
            await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('k20-ajustes-fondo', caso)
