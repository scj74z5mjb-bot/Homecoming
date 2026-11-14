#!/usr/bin/env python3
"""Galería de estados de la v8 · arma la página para ver la galería en el teléfono.

Lee SALIDA/resultado.json (lo escribe galeria.cjs) y escribe SALIDA/pagina/:
  index.html  la página (sin dependencias; se abre con doble clic o se publica como Artifact)
  s/NNN.webp  las fotos juntadas en pliegos (pocos archivos: un Artifact admite 511), cada foto con día y noche lado a lado
Las fotos de una vista que salen idénticas en varios estados se guardan una vez y la página dice «igual que en …» (nunca entre vistas distintas).

Uso (desde pruebas/galeria-v8/):  python3 pagina.py   (SALIDA=carpeta · CALIDAD=80 · MAX_MP=7)
"""
import hashlib, json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
SALIDA = os.path.abspath(os.environ.get('SALIDA', os.path.join(AQUI, 'salida')))
CALIDAD = int(os.environ.get('CALIDAD', '80'))
MAX_MP = float(os.environ.get('MAX_MP', '7'))   # megapíxeles por pliego: el iPhone decodifica cada uno entero
HUECO = 16                                        # entre día y noche, y entre partes
FONDO = (232, 228, 218)

def letra(px, negrita=True):
    for f in (['DejaVuSans-Bold.ttf', 'LiberationSans-Bold.ttf'] if negrita else ['DejaVuSans.ttf', 'LiberationSans-Regular.ttf']):
        for d in ('/usr/share/fonts/truetype/dejavu', '/usr/share/fonts/truetype/liberation', '/usr/share/fonts/truetype', '/usr/share/fonts'):
            p = os.path.join(d, f)
            if os.path.exists(p):
                return ImageFont.truetype(p, px)
    return ImageFont.load_default()

def main():
    res = json.load(open(os.path.join(SALIDA, 'resultado.json'), encoding='utf-8'))
    sys.path.insert(0, AQUI)
    js = ("const c=require(process.argv[1]);console.log(JSON.stringify({e:c.ESTADOS.map(x=>({id:x.id,nombre:x.nombre,que:x.que,pedido:x.pedido||''})),"
          "v:c.VISTAS.map(x=>({id:x.id,nombre:x.nombre,grupo:x.grupo}))}))")
    cat = json.loads(subprocess.run(['node', '-e', js, os.path.join(AQUI, 'catalogo.cjs')], capture_output=True, text=True, check=True).stdout)
    VN = {v['id']: v for v in cat['v']}
    esc = res['escala']; col_w = res['ancho'] * esc
    temas = ['light', 'dark']
    banda = 30 * esc
    f_banda = letra(18 * esc)

    # una tesela por estado × vista: columnas día | noche, partes una debajo de otra
    filas = {}
    for f in res['filas']:
        if f['vista'] not in VN:  # una vista que ya no está en el catálogo (de una corrida juntada)
            continue
        filas.setdefault((f['estado'], f['vista']), {})[f['tema']] = f
    teselas, por_huella = [], {}
    for (e, v), por_tema in filas.items():
        cols, h_cols, huella = [], [], hashlib.sha256(v.encode())  # solo se junta la misma vista: la banda de la foto dice su nombre
        for t in temas:
            f = por_tema.get(t)
            ims = [Image.open(os.path.join(SALIDA, p)).convert('RGB') for p in (f['fotos'] if f else [])]
            for im in ims:
                huella.update(im.tobytes())
            huella.update(b'|')
            cols.append(ims); h_cols.append(sum(i.height for i in ims) + HUECO * max(0, len(ims) - 1))
        info = {t: {'r': por_tema[t]['resultado'], 'razon': por_tema[t]['razon'], 'titulo': por_tema[t]['titulo'], 'partes': len(por_tema[t]['fotos']),
                    'consola': por_tema[t]['consola'][:2]} for t in temas if t in por_tema}
        tes = {'e': e, 'v': v, 'info': info}
        if max(h_cols) == 0:
            teselas.append(tes); continue
        hx = huella.hexdigest()
        if hx in por_huella:
            tes['igual'] = por_huella[hx]['e']; tes['ref'] = por_huella[hx]; teselas.append(tes); continue
        W = col_w * 2 + HUECO; H = banda + max(h_cols)
        im = Image.new('RGB', (W, H), FONDO); d = ImageDraw.Draw(im)
        for i, t in enumerate(temas):
            x = i * (col_w + HUECO)
            d.text((x + 10 * esc, 5 * esc), ('DÍA' if t == 'light' else 'NOCHE') + ' · ' + VN[v]['nombre'][:38], fill=(37, 43, 58), font=f_banda)
            y = banda
            for p in cols[i]:
                im.paste(p, (x, y)); y += p.height + HUECO
        tes['img'] = im; tes['w'] = W; tes['h'] = H; por_huella[hx] = tes; teselas.append(tes)

    # pliegos: teselas una debajo de otra hasta MAX_MP (WebP admite 16383 px de alto)
    dirp = os.path.join(SALIDA, 'pagina'); dirs = os.path.join(dirp, 's'); os.makedirs(dirs, exist_ok=True)
    for viejo in os.listdir(dirs):
        os.remove(os.path.join(dirs, viejo))
    lim = min(16383, int(MAX_MP * 1e6 / (col_w * 2 + HUECO)))
    pliegos, actual, alto = [], [], 0
    for t in [t for t in teselas if 'img' in t]:
        if actual and alto + t['h'] > lim:
            pliegos.append(actual); actual, alto = [], 0
        actual.append(t); alto += t['h']
    if actual:
        pliegos.append(actual)
    bytes_total = 0
    for n, grupo in enumerate(pliegos):
        H = sum(t['h'] for t in grupo); W = grupo[0]['w']
        hoja = Image.new('RGB', (W, H), FONDO); y = 0
        for t in grupo:
            hoja.paste(t['img'], (0, y)); t['s'] = n; t['y'] = y; t['sh'] = H; y += t['h']
        nombre = os.path.join(dirs, f'{n:03d}.webp')
        hoja.save(nombre, 'WEBP', quality=CALIDAD, method=6)
        bytes_total += os.path.getsize(nombre)
    for t in teselas:
        if 'ref' in t:
            r = t.pop('ref'); t.update({k: r[k] for k in ('s', 'y', 'sh', 'w', 'h')})
        t.pop('img', None)

    n = lambda k: sum(1 for f in res['filas'] if f['resultado'] == k)
    datos = {'app': res['app'], 'huella': res['huella'], 'hecho': res['hecho'], 'reloj': res['reloj'], 'escala': esc, 'ancho': res['ancho'],
             'completa': res['completa'], 'cuentas': {'ok': n('ok'), 'no': n('no-aplica'), 'falla': n('falla'), 'fotos': sum(len(f['fotos']) for f in res['filas'])},
             'estados': [e for e in cat['e'] if e['id'] in res['estados']], 'vistas': cat['v'], 'teselas': teselas, 'pliegos': len(pliegos), 'hueco': HUECO, 'banda': banda}
    plantilla = open(os.path.join(AQUI, 'pagina.html'), encoding='utf-8').read()
    out = plantilla.replace('/*DATOS*/null', json.dumps(datos, ensure_ascii=False).replace('</', '<\\/'))
    open(os.path.join(dirp, 'index.html'), 'w', encoding='utf-8').write(out)
    print(f'{len(teselas)} teselas · {sum(1 for t in teselas if "igual" in t)} iguales a otra · {len(pliegos)} pliegos · {bytes_total / 1e6:.1f} MB · {dirp}/index.html')

if __name__ == '__main__':
    main()
