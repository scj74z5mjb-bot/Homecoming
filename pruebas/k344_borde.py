"""K344 punto 2 (directora 2 dic 13:03Z; hallazgo del revisor de Revisión 3: con la fila del botón pintada de rojo, v7105test y k046 seguían
pasando, porque comparaban el relleno con el token de la hoja y nunca con lo que se ve). Lo usan v7105test.py y v7111/k046_teclado.py.

borde(pg, y0, W): foto de la franja del borde de abajo de la hoja (y0, en px CSS) y el peor ΔE2000, cada 4 px a lo ancho, entre lo que se ve
3 px arriba del borde y el relleno 3 px y 30 px abajo. Devuelve (peor, dónde). No es una prueba."""
import io, math
from PIL import Image

def _lab(c):
    def f(u):
        u /= 255
        return ((u + 0.055) / 1.055) ** 2.4 if u > 0.04045 else u / 12.92
    r, g, b = [f(x) for x in c]
    X = (0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.95047; Y = 0.2126 * r + 0.7152 * g + 0.0722 * b; Z = (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.08883
    h = lambda t: t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116
    fx, fy, fz = h(X), h(Y), h(Z)
    return (116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz))


def de2000(c1, c2):
    """ΔE2000 (CIEDE2000, como la ve el ojo; cerca de 2 a 3 es lo mínimo que se nota de cerca). La misma cuenta que usó Revisión 3 en K344."""
    L1, a1, b1 = _lab(c1); L2, a2, b2 = _lab(c2)
    C1 = math.hypot(a1, b1); C2 = math.hypot(a2, b2); Cb = (C1 + C2) / 2
    G = 0.5 * (1 - math.sqrt(Cb ** 7 / (Cb ** 7 + 25 ** 7))); a1p = (1 + G) * a1; a2p = (1 + G) * a2
    C1p = math.hypot(a1p, b1); C2p = math.hypot(a2p, b2)
    hh = lambda a, b: (math.degrees(math.atan2(b, a)) % 360) if (a or b) else 0
    h1 = hh(a1p, b1); h2 = hh(a2p, b2)
    dL = L2 - L1; dC = C2p - C1p
    dh = 0 if C1p * C2p == 0 else (h2 - h1 if abs(h2 - h1) <= 180 else (h2 - h1 - 360 if h2 - h1 > 180 else h2 - h1 + 360))
    dH = 2 * math.sqrt(C1p * C2p) * math.sin(math.radians(dh / 2))
    Lb = (L1 + L2) / 2; Cbp = (C1p + C2p) / 2
    hb = (h1 + h2) if C1p * C2p == 0 else ((h1 + h2) / 2 if abs(h1 - h2) <= 180 else ((h1 + h2 + 360) / 2 if h1 + h2 < 360 else (h1 + h2 - 360) / 2))
    T = 1 - 0.17 * math.cos(math.radians(hb - 30)) + 0.24 * math.cos(math.radians(2 * hb)) + 0.32 * math.cos(math.radians(3 * hb + 6)) - 0.20 * math.cos(math.radians(4 * hb - 63))
    dth = 30 * math.exp(-((hb - 275) / 25) ** 2); RC = 2 * math.sqrt(Cbp ** 7 / (Cbp ** 7 + 25 ** 7))
    SL = 1 + 0.015 * (Lb - 50) ** 2 / math.sqrt(20 + (Lb - 50) ** 2); SC = 1 + 0.045 * Cbp; SH = 1 + 0.015 * Cbp * T; RT = -math.sin(math.radians(2 * dth)) * RC
    return math.sqrt((dL / SL) ** 2 + (dC / SC) ** 2 + (dH / SH) ** 2 + RT * (dC / SC) * (dH / SH))


BORDE_MAX = 6.0   # spec 6v8.131 punto 8: el peor punto medido con la segunda vuelta es 5,7 (la fila del botón más arriba del borde; CSS no sabe si está pegada); antes de K344, de noche 6,1–6,6 y de día 59–73


async def borde(pg, y0, W):
    y0 = int(round(y0))
    png = await pg.screenshot(clip={'x': 0, 'y': y0 - 4, 'width': W, 'height': 38})
    im = Image.open(io.BytesIO(png)).convert('RGB'); px = im.load(); e = im.size[0] / W; peor = (0, None)
    for x in range(1, W - 1, 4):
        a = px[int(x * e), int(1 * e)]
        for y in (7, 34):
            b = px[int(x * e), int(y * e)]
            d = de2000(a, b)
            if d > peor[0]:
                peor = (round(d, 2), {'x': x, 'abajo': y - 4, 'hoja': a, 'relleno': b})
    return peor


