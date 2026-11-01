"""k22-calendario-noche · spec 6r.18 (v7.66.8): la ventana de «Pagos de este mes», de noche, es la nueva (CALENDAR-NOCHE, Wilmer 27 oct 21:24:55Z,
«Sí, la nueva»); el día queda igual.

Qué mide.
Sin pantalla (el mapa WEBP de index.html):
  - calendar.night es 1200 × 900 RGBA y es el PNG aprobado de arte/aprobadas/calendar-noche-v7668/ (md5 del PNG comprobado; diferencia media por
    canal, con el color multiplicado por la transparencia, ≤ 1,5 sobre 255, y menor que contra la noche de antes);
  - calendar.day es, texto por texto, el de la v7.66.7 (7b966da): md5 anotado aquí;
  - control: la noche de antes (md5 anotado) es distinta de la nueva por más de 1,5.
En pantalla (datos de EST, 440 × 956): la hoja «Pagos de este mes» (shMonth), .card-art: de noche, la imagen que se ve es el PNG aprobado; de día,
el src es el día de la v7.66.7 (md5).
Con la v7.66.7 (7b966da) falla: la noche es la de antes.
Escrita por quien construye (regla 12): lo esperado sale del PNG que eligió Wilmer y de los md5 de 7b966da, no del mapa de la app.
"""
import base64, hashlib, io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7662 import carpeta_app, esperar, mapa_webp, solo_este, EST, RAIZ  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402

PNG = os.path.join(RAIZ, 'arte', 'aprobadas', 'calendar-noche-v7668', 'calendar-noche-nueva.png')
PNG_MD5 = '8c244fe2825ea6750ca56d5bb5eec3ed'
DIA_MD5 = '1815b1ff6eb128e108fc9cd8b81bb32d'      # calendar.day de la v7.66.7 (7b966da)
NOCHE_VIEJA_MD5 = 'fa9253441dd98e6f1e252ef25c46d4aa'   # calendar.night de la v7.66.7 (7b966da)
TOPE = 1.5


def md5(s):
    return hashlib.md5((s or '').encode()).hexdigest()


def arr(uri):
    try:
        im = Image.open(io.BytesIO(base64.b64decode(uri.split(',', 1)[1])))
        return im.size, im.mode, np.asarray(im.convert('RGBA'), float)
    except Exception:
        return None, None, None


def dif(a, b):
    if a is None or b is None or a.shape != b.shape:
        return 999.0
    pm = lambda x: np.concatenate([x[..., :3] * x[..., 3:] / 255, x[..., 3:]], -1)
    return float(np.abs(pm(a) - pm(b)).mean())


async def caso(nueva):
    R = {}
    R['ok_control_png_es_el_aprobado'] = hashlib.md5(open(PNG, 'rb').read()).hexdigest() == PNG_MD5
    ref = np.asarray(Image.open(PNG).convert('RGBA'), float)
    mapa = mapa_webp(os.path.join(carpeta_app(), 'index.html')) or {}
    cal = mapa.get('calendar') or {}
    tam, modo, a = arr(cal.get('night', ''))
    R['info_mapa_noche'] = {'tam': tam, 'modo': modo, 'dif_con_el_png': round(dif(a, ref), 2), 'md5': md5(cal.get('night'))}
    R['ok_mapa_noche_1200x900_rgba'] = tam == (1200, 900) and modo == 'RGBA'
    R['ok_mapa_noche_es_la_nueva'] = dif(a, ref) <= TOPE and md5(cal.get('night')) != NOCHE_VIEJA_MD5
    R['ok_mapa_dia_igual'] = md5(cal.get('day')) == DIA_MD5
    for tema in ('light', 'dark'):
        k = 'dia' if tema == 'light' else 'noche'
        ctx, pg, errs = await nueva(W=440, H=956, est=EST(theme=tema))
        await pg.evaluate("()=>{tab='today';render(true);}"); await esperar(pg, 300)
        await pg.evaluate("()=>shMonth()"); await esperar(pg, 700)
        m = await pg.evaluate("()=>{const e=document.querySelector('#sheetBody .card-art img');if(!e)return null;const r=e.getBoundingClientRect();return {src:e.currentSrc||e.src,ver:r.width>20&&r.height>15,full:document.getElementById('sheet').classList.contains('full')}}")
        # v7.86 · spec 6af: «Pagos de este mes» es pantalla completa y ya no muestra el dibujo de arriba; se sigue revisando el archivo de noche
        R[f'ok_control_{k}_se_ve'] = bool(m) and (m['ver'] != m['full'])
        src = (m or {}).get('src', '')
        if tema == 'light':
            R['ok_dia_en_pantalla_igual'] = md5(src) == DIA_MD5
        else:
            d = dif(arr(src)[2], ref)
            R['info_noche_en_pantalla'] = {'dif_con_el_png': round(d, 2), 'md5': md5(src)}
            R['ok_noche_en_pantalla_es_la_nueva'] = d <= TOPE and md5(src) != NOCHE_VIEJA_MD5
        R[f'errores_{k}'] = errs
        await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('k22-calendario-noche', caso)
