# Tarrito por niveles (spec 6e9 G, v7.41). Reemplaza el llenado «moneda por moneda» de v7.36, que se veía parchado.
# No dibuja nada: cada nivel es una imagen de ChatGPT (Wilmer, 2026-09-29), alineada con el tarrito vacío aprobado
# buscando la escala y el corrimiento que mejor calzan la tapa, el contorno y los lentes (mover y cambiar de tamaño la
# imagen entera). La tapa es la del vacío aprobado para todos los niveles (así salta igual).
# Noche, mismo criterio de 6e7: contorno, nariz y boca sobre el vidrio pasan a crema; los lentes quedan oscuros con borde
# crema fino donde están sobre el vidrio; dentro de las monedas todo queda como de día.
# Uso (desde la raíz del repo): python herramientas/tarrito_niveles.py
# Se puede correr otra vez: reemplaza las mismas claves y no toca ninguna otra del mapa WEBP.
import json, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd

sys.path.insert(0, os.path.dirname(__file__))
from noche_nueva import convertir, DIA, NOCHE, APP, PREFIJO
from tarrito_v736 import interior, recorte, escala, uri, CORTE

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
APROB = os.path.join(RAIZ, 'arte', 'aprobadas', 'tarrito-v736')
NIV = os.path.join(RAIZ, 'arte', 'aprobadas', 'tarrito-niveles')
LV = 'const JAR_LV='
ARRIBA, ABAJO = 400, 1070   # boca y fondo del vidrio en el vacío aprobado (para medir la altura de las monedas)


def cargar(p):
    a = np.array(Image.open(p).convert('RGBA'))
    a[a[..., 3] < 13] = 0
    return a


def estructura(a, dentro):
    """Lo que no cambia entre niveles: la tapa, el contorno del vidrio y los lentes."""
    rgb, al = a[..., :3].astype(int), a[..., 3]
    tapa = (np.abs(rgb - DIA['indigo']).sum(-1) < 120) & (al > 200)
    tinta = (rgb.sum(-1) < 200) & (al > 128)
    borde = tinta & ~nd.binary_dilation(dentro, iterations=2)
    zona = np.zeros(al.shape, bool)
    zona[450:700, 360:900] = True
    lab, n = nd.label(nd.binary_opening(tinta & zona, iterations=4))
    lentes = lab == (int(np.argmax(nd.sum(tinta & zona, lab, range(1, n + 1)))) + 1) if n else np.zeros(al.shape, bool)
    return tapa | borde | lentes


def transformar(a, sx, sy, tx, ty, orden=1):
    """Imagen movida y escalada: el punto (x, y) de la salida sale de ((x − tx) / sx, (y − ty) / sy) de la entrada."""
    if a.ndim == 2:
        return nd.affine_transform(a.astype(float), [1 / sy, 1 / sx], offset=[-ty / sy, -tx / sx], order=orden, mode='constant')
    al = a[..., 3:4].astype(float) / 255
    pre = np.concatenate([a[..., :3] * al, al * 255], -1)   # alfa premultiplicado: sin halos al escalar
    out = np.stack([transformar(pre[..., c], sx, sy, tx, ty, orden) for c in range(4)], -1)
    al2 = np.clip(out[..., 3:4] / 255, 1e-6, 1)
    out[..., :3] = np.where(out[..., 3:4] > 0.5, out[..., :3] / al2, 0)
    return out.clip(0, 255)


def alinear(a, ref):
    """Busca escala (x e y por separado) y corrimiento que maximizan el calce de la estructura. Primero a 1/4, después fino."""
    def puntaje(m, sx, sy, tx, ty, f):
        t = transformar(m, sx, sy, tx, ty, orden=0) > 0.5
        return (t & ref[f]).sum() / np.sqrt(t.sum() * ref[f].sum() + 1)
    m = a
    red = m[::4, ::4].astype(float)
    mejor = (-1, None)
    for sx in np.arange(0.86, 1.045, 0.01):
        for sy in np.arange(0.86, 1.045, 0.01):
            t = transformar(red, sx, sy, 0, 0, orden=0) > 0.5
            c = np.fft.irfft2(np.fft.rfft2(ref['r'].astype(float), s=(626, 626)) * np.conj(np.fft.rfft2(t.astype(float), s=(626, 626))), s=(626, 626))
            dy, dx = np.unravel_index(np.argmax(c), c.shape)
            dy, dx = (dy - 626 if dy > 313 else dy), (dx - 626 if dx > 313 else dx)
            p = c.max() / np.sqrt(t.sum() * ref['r'].sum() + 1)
            if p > mejor[0]:
                mejor = (p, (sx, sy, dx * 4, dy * 4))
    sx, sy, tx, ty = mejor[1]
    best = (puntaje(m, sx, sy, tx, ty, 'f'), (sx, sy, tx, ty))
    for dsx in (-0.005, 0, 0.005):
        for dsy in (-0.005, 0, 0.005):
            for dtx in range(-6, 7, 2):
                for dty in range(-6, 7, 2):
                    c = (sx + dsx, sy + dsy, tx + dtx, ty + dty)
                    p = puntaje(m, *c, 'f')
                    if p > best[0]:
                        best = (p, c)
    return best


def monedas(a, dentro):
    rgb, al = a[..., :3].astype(int), a[..., 3]
    m = (al > 200) & (rgb[..., 0] > 200) & (rgb[..., 1] > 120) & (rgb[..., 1] < 200) & (rgb[..., 2] < 160) & dentro
    lab, n = nd.label(m)
    if n:
        tam = nd.sum(m, lab, range(1, n + 1))
        m = np.isin(lab, [i + 1 for i in range(n) if tam[i] > 150])
    return m


def altura(a, dentro):
    ys = np.where(monedas(a, dentro).any(1))[0]
    return 0.0 if not len(ys) else float(np.clip((ABAJO - ys.min()) / (ABAJO - ARRIBA), 0, 1))


def noche(a, dentro):
    """Contorno y cara sobre el vidrio a crema; monedas (con lo que tienen encima) como de día; lentes oscuros con borde crema sobre el vidrio."""
    N = convertir(a)
    mon = monedas(a, dentro)
    col = np.zeros_like(mon)   # v7.43 · por columna, de la moneda más alta hacia abajo: lo que está sobre una moneda (la nariz al 70 %) queda como de día
    hay, arriba = mon.any(0), np.argmax(mon, 0)
    for x in np.where(hay)[0]:
        col[arriba[x]:, x] = True
    masa = nd.binary_fill_holes(nd.binary_closing(mon, iterations=8)) | col
    masa = nd.binary_dilation(masa, iterations=3) & nd.binary_dilation(dentro, iterations=3)
    rgb = a[..., :3].astype(int)
    tinta = (rgb.sum(-1) < 200) & (a[..., 3] > 128)
    masa |= nd.binary_dilation(masa, iterations=8) & tinta & dentro   # v7.43 · el trazo de las monedas mide 5–6 px: entero como de día, sin halo crema
    peso = np.clip(nd.distance_transform_edt(masa) / 2.0, 0, 1)[..., None]      # 2 px de transición
    N[..., :3] = N[..., :3] * (1 - peso) + a[..., :3] * peso
    zona = np.zeros(tinta.shape, bool)
    zona[450:700, 360:900] = True
    lab, n = nd.label(nd.binary_opening(tinta & zona, iterations=4))
    if n:
        lentes = nd.binary_dilation(lab == int(np.argmax(nd.sum(tinta & zona, lab, range(1, n + 1)))) + 1, iterations=1)
        N[lentes, :3] = a[lentes, :3]
        anillo = nd.binary_dilation(lentes, iterations=5) & ~lentes & ~masa & (a[..., 3] > 0)
        N[anillo, :3] = NOCHE['ink']
    N[..., 3] = a[..., 3]
    return N


def limpiar(a):
    """Quita los puntitos sueltos que trae la imagen debajo de la sombra (no son parte del dibujo)."""
    al = a[..., 3] > 0
    lab, n = nd.label(nd.binary_dilation(al, iterations=2))
    if n > 1:
        tam = nd.sum(al, lab, range(1, n + 1))
        a[lab != int(np.argmax(tam)) + 1] = 0
    ys = np.where((a[..., 3] > 200).any(1))[0]
    fondo = ys.max()
    a[fondo + 3:] = 0
    return a


def main():
    E = cargar(os.path.join(APROB, 'jar-empty-day.png'))
    F = cargar(os.path.join(APROB, 'jar-full-day.png'))
    dentro = interior(E)
    se = estructura(E, dentro)
    ref = {'f': se, 'r': se[::4, ::4]}
    niveles = []
    for nombre in sorted(os.listdir(NIV)):
        if not (nombre.startswith('recibida-') and nombre.endswith('.png')):
            continue
        a = cargar(os.path.join(NIV, nombre))
        p, (sx, sy, tx, ty) = alinear(estructura(a, dentro), ref)
        al = limpiar(transformar(a, sx, sy, tx, ty).round().astype('uint8'))
        h = altura(al, dentro)
        niveles.append((h, nombre, al))
        print(f'  {nombre}: escala {sx:.3f} × {sy:.3f}, corrimiento {tx:+.0f}, {ty:+.0f}; calce {p:.3f}; monedas al {h:.0%}')
    niveles.sort(key=lambda x: x[0])

    texto = open(APP, encoding='utf-8').read()
    lineas = texto.split('\n')
    idx = [i for i, l in enumerate(lineas) if l.startswith(PREFIJO)]
    assert len(idx) == 1
    cuerpo = lineas[idx[0]][len(PREFIJO):-1]
    mapa = json.loads(cuerpo)
    assert json.dumps(mapa, separators=(',', ':'), ensure_ascii=False) == cuerpo
    nuevas = [f'jarL{i + 1}' for i in range(len(niveles))]
    viejas = [k for k in mapa if k.startswith('jarL') and k != 'jarLid']
    otras = {k: v for k, v in mapa.items() if k not in nuevas and k not in viejas}
    for k in viejas:
        del mapa[k]
    for k, (h, nombre, al) in zip(nuevas, niveles):
        n = noche(al, dentro)
        Image.fromarray(al).save(os.path.join(NIV, f'nivel-{round(h * 100):02d}-day.png'))
        Image.fromarray(n.round().clip(0, 255).astype('uint8')).save(os.path.join(NIV, f'nivel-{round(h * 100):02d}-night.png'))
        mapa[k] = {'day': uri(escala(recorte(al, 'cuerpo'))), 'night': uri(escala(recorte(n, 'cuerpo')))}
        print(f'✓ {k} ({h:.0%}): día {len(mapa[k]["day"]) * 3 // 4 // 1024} KB, noche {len(mapa[k]["night"]) * 3 // 4 // 1024} KB')
    assert all(mapa[k] == v for k, v in otras.items()), 'cambió una pieza que no es de esta tanda'
    lineas[idx[0]] = PREFIJO + json.dumps(mapa, separators=(',', ':'), ensure_ascii=False) + ';'
    lv = [0] + [round(h, 3) for h, _, _ in niveles] + [1]
    linea = LV + json.dumps(lv) + ';'
    il = [i for i, l in enumerate(lineas) if l.startswith(LV)]
    if il:
        lineas[il[0]] = linea
    else:
        lineas.insert(idx[0] + 1, linea)
    open(APP, 'w', encoding='utf-8').write('\n'.join(lineas))
    print('✓ niveles:', lv)


if __name__ == '__main__':
    main()
