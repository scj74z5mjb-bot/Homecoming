"""k1-colchon · spec 6r.1: los stickers 10, 11 y 12 con colchón (Wilmer, 21 oct, 13:56:25Z: «si»).

Qué mide (sin pantalla):
  - arte/stickers/stk-10.png, stk-11.png y stk-12.png son los aprobados: el md5 de los archivos de
    /mnt/project-files/diseno/colchon-21oct/listos/ (anotado aquí; la prueba no lee esa carpeta);
  - lo que la app dibuja se parece píxel a píxel a esos PNG: stk_fund1, stk_fund2 y stk_fund3 del mapa WEBP de index.html (288 px) y
    app/stk/stk-10.webp, stk-11.webp y stk-12.webp (960 px); diferencia media de 3 o menos (de 255) en RGBA premultiplicado;
  - control: contra el PNG de otro número (10 contra 11, 11 contra 12, 12 contra 10) la diferencia es mayor que 6, así que la medida separa.
Con la v7.66.1 (19f379c) falla: los PNG y los datos son los de los cojines.
"""
import base64, hashlib, io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7662 import RAIZ, carpeta_app, mapa_webp, solo_este  # noqa: E402
from PIL import Image, ImageChops, ImageStat  # noqa: E402

APROBADOS = {10: 'de5f58fb4673d033a297aa375350e9e0', 11: 'd2a404c3721a534db5d3a73e05edafc0', 12: '07bc21f47f4b313b9ac73773a138daa7'}
ID = {10: 'stk_fund1', 11: 'stk_fund2', 12: 'stk_fund3'}
TOPE, CONTROL = 3.0, 6.0


def premult(im, lado):
    return im.convert('RGBa').resize((lado, lado), Image.LANCZOS)


def dif(a, b):
    return round(sum(ImageStat.Stat(ImageChops.difference(a, b)).mean) / 4, 2)


async def caso(nueva=None):
    R = {}
    app = carpeta_app()
    mapa = mapa_webp(os.path.join(app, 'index.html')) or {}
    png = {}
    for n, md5 in APROBADOS.items():
        ruta = os.path.join(RAIZ, 'arte', 'stickers', f'stk-{n}.png')
        datos = open(ruta, 'rb').read()
        R[f'info_md5_{n}'] = hashlib.md5(datos).hexdigest()
        R[f'ok_png_{n}_es_el_aprobado'] = R[f'info_md5_{n}'] == md5
        png[n] = Image.open(io.BytesIO(datos)).convert('RGBA')
    for n in APROBADOS:
        otro = 10 + (n - 10 + 1) % 3
        uri = (mapa.get(ID[n]) or {}).get('day', '')
        chico = Image.open(io.BytesIO(base64.b64decode(uri.split(',', 1)[1]))).convert('RGBA') if uri.startswith('data:image/webp;base64,') else None
        grande = Image.open(os.path.join(app, 'stk', f'stk-{n}.webp')).convert('RGBA')
        R[f'info_{n}_tamanos'] = [chico and chico.size, grande.size]
        if chico is not None:
            R[f'info_{n}_dif_288'] = dif(chico.convert('RGBa'), premult(png[n], chico.size[0]))
            R[f'info_{n}_dif_288_contra_{otro}'] = dif(chico.convert('RGBa'), premult(png[otro], chico.size[0]))
        R[f'info_{n}_dif_960'] = dif(grande.convert('RGBa'), premult(png[n], grande.size[0]))
        R[f'info_{n}_dif_960_contra_{otro}'] = dif(grande.convert('RGBa'), premult(png[otro], grande.size[0]))
        R[f'ok_{n}_en_la_app_288'] = chico is not None and R[f'info_{n}_dif_288'] <= TOPE
        R[f'ok_{n}_de_cerca_960'] = R[f'info_{n}_dif_960'] <= TOPE
        R[f'ok_control_{n}_otro_numero_se_nota'] = R[f'info_{n}_dif_960_contra_{otro}'] > CONTROL
    return R


if __name__ == '__main__':
    solo_este('k1-colchon', caso)
