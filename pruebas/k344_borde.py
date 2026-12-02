"""K344 punto 2 (directora 2 dic 13:03Z; hallazgo del revisor de Revisión 3: con la fila del botón pintada de rojo, v7105test y k046 seguían
pasando, porque comparaban el relleno con el token de la hoja y nunca con lo que se ve). Lo usan v7105test.py y v7111/k046_teclado.py.

borde(pg, y0, W): foto de la franja del borde de abajo de la hoja (y0, en px CSS) y el peor ΔE2000, cada 4 px a lo ancho, entre lo que se ve
de 8 a 2 px arriba del borde y el relleno de 2 a 8 px y de 26 a 32 px abajo (la mediana de cada tramo: una raya de 1 px del contenido que se
ve a través de la fila del botón, que es translúcida, no cuenta como el fondo). Devuelve (peor, dónde, xs). No es una prueba."""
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


COLUMNAS_MIN = 5   # al menos 5 columnas de fondo a lo ancho (en «Cuánto va a cada grupo» el contenido llega al borde: quedan 15 de 80 a 320)
BORDE_MAX = 6.0   # spec 6v8.131 punto 8: el peor punto medido con la segunda vuelta es 5,7 (la fila del botón más arriba del borde; CSS no sabe si está pegada); antes de K344, de noche 6,1–6,6 y de día 59–73


FONDO = r"""([y,W])=>{const sh=document.getElementById('sheet'),out=[];if(!sh)return out;
  const TAG=/^(BUTTON|INPUT|TEXTAREA|SELECT|A|LABEL|IMG|SVG|CANVAS|PICTURE|VIDEO)$/i;
  const tinta=(e,x,y)=>[...e.childNodes].some(t=>{if(t.nodeType!==3||!t.textContent.trim())return false;const r=document.createRange();r.selectNodeContents(t);return [...r.getClientRects()].some(q=>x>=q.left-1&&x<=q.right+1&&y>=q.top-1&&y<=q.bottom+1);});
  const st=document.createElement('style');st.textContent='*,*::before,*::after{pointer-events:auto!important}';document.head.appendChild(st);
  for(let x=1;x<W-1;x+=4){const pila=document.elementsFromPoint(x,y),k=pila.indexOf(sh);if(k<0)continue;let ok=true;
    /* todo lo que está encima de la hoja en ese punto, y sus padres hasta la hoja: sin fondo propio, sin botón ni campo, sin texto ahí (la fila del botón sí vale) */
    for(const e of pila.slice(0,k))for(let n=e;n&&n!==sh;n=n.parentElement){const q=getComputedStyle(n);if(n.classList.contains('kb-pie'))continue;
      const fondo=!/^(rgba\(0, 0, 0, 0\)|transparent)$/.test(q.backgroundColor)||q.backgroundImage!=='none'||q.boxShadow!=='none'&&n===e;
      if(fondo||TAG.test(n.tagName)||tinta(n,x,y)){ok=false;break;}}
    if(ok)out.push(x);}
  st.remove();return out}"""


async def borde(pg, y0, W, xs=None):
    """El peor ΔE2000 entre el fondo que se ve de 8 a 2 px arriba del borde de abajo de la hoja (la hoja o la fila del botón: sin botones,
    campos, textos ni bloques con fondo propio encima, a 3 y a 8 px, que el relleno no puede seguir) y el relleno de 2 a 8 px y de 26 a 32 px
    abajo, cada 4 px a lo ancho; cada tramo vale por su mediana. Devuelve (peor, dónde, xs): xs son las columnas medidas (se pasan otra vez
    para medir lo de antes en las mismas)."""
    y0 = int(round(y0))
    if xs is None:
        a3 = await pg.evaluate(FONDO, [y0 - 3, W]); a8 = set(await pg.evaluate(FONDO, [y0 - 8, W]))
        xs = [x for x in a3 if x in a8]
    png = await pg.screenshot(clip={'x': 0, 'y': y0 - 10, 'width': W, 'height': 44})
    im = Image.open(io.BytesIO(png)).convert('RGB'); px = im.load(); e = im.size[0] / W; peor = (0, None)

    def tramo(x, d0, d1):   # mediana de los renglones de y0+d0 a y0+d1 (px CSS), canal por canal
        ys = range(int((10 + d0) * e), int((10 + d1) * e) + 1)
        cs = [px[int(x * e), y] for y in ys]
        return tuple(sorted(c[i] for c in cs)[len(cs) // 2] for i in range(3))
    for x in xs:
        a = tramo(x, -8, -2)
        for d0, d1 in ((2, 8), (26, 32)):
            b = tramo(x, d0, d1)
            d = de2000(a, b)
            if d > peor[0]:
                peor = (round(d, 2), {'x': x, 'abajo': [d0, d1], 'hoja': a, 'relleno': b})
    return peor[0], dict(peor[1] or {}, columnas=len(xs), de=len(range(1, W - 1, 4))), xs


def parejo(im, tol=4):
    """Fracción de los píxeles del relleno iguales (±tol) a la mediana de su columna: el relleno sigue derecho hacia abajo."""
    q = im.load(); W, H = im.size; bien = 0
    for x in range(W):
        col = sorted(q[x, y] for y in range(H)); m = col[len(col) // 2]
        bien += sum(1 for y in range(H) if all(abs(u - v) <= tol for u, v in zip(q[x, y], m)))
    return round(bien / max(1, W * H), 4)
