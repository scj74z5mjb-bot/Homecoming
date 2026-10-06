# Necesita, junto a este archivo o en las rutas que trae adentro: las 4 capturas originales de Wilmer (PNG, no están en git),
# `pares/` con los recortes y `dom/estilos.json` con los estilos de la copia v7.55. Sin eso no corre: queda como registro
# de cómo se midió (WCAG 2 y APCA) y del control negativo MALO=1. Las rutas absolutas son del scratchpad de la sesión.
# Contraste WCAG medido en píxeles: capturas de finerd (App Store, iPhone de Wilmer) y de Homecoming (base/, Chromium).
# Uso: python3 contraste.py            -> imprime JSON y guarda recortes en pares/
#      MALO=1 python3 contraste.py     -> control negativo: toma el color del texto con la MEDIANA del recorte (método malo);
#                                         la comprobación contra los estilos reales de Homecoming tiene que fallar.
# Método (lo pidió el encargo):
#  - color del texto = mediana RGB de los píxeles del recorte del glifo que están en el 5 % más extremo de luminancia
#    (el 5 % más claro si el texto es más claro que el fondo; el 5 % más oscuro si es más oscuro). Es el «percentil 95».
#  - fondo = mediana RGB de uno o más recortes vecinos sin texto.
#  - finerd: el PNG trae perfil Display P3 (captura de iPhone). La luminancia se calcula con los primarios P3
#    (misma curva que sRGB). También se calcula convirtiendo a sRGB con ImageCms y «a lo bruto» (P3 leído como sRGB).
#  - tamaño: altura de mayúscula (o de dígito) en px de la captura, contando filas donde el glifo cubre >= 50 %;
#    finerd a 3x (1320 px = 440 pt), Homecoming a 2x (780 px = 390 px CSS).
import io, json, os, sys, statistics
from PIL import Image, ImageCms, ImageDraw

SP = '/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad'
W = SP + '/wilmer'
OUT = W + '/pares'
os.makedirs(OUT, exist_ok=True)
MALO = os.environ.get('MALO') == '1'

IMGS = {
    'f1': W + '/tienda-1-presupuesto.png', 'f2': W + '/tienda-2-aburrido.png',
    'f3': W + '/tienda-3-flujo.png', 'f4': W + '/tienda-4-applepay.png',
    'hd': SP + '/base/hoy-390-dia.png', 'hn': SP + '/base/hoy-390-noche.png',
    'pd': SP + '/base/plata-390-dia.png', 'pn': SP + '/base/plata-390-noche.png',
    'dd': SP + '/base/deudas-390-dia.png', 'dn': SP + '/base/deudas-390-noche.png',
}

# ---------- color ----------
def lin(c):
    c = c / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
def Y_srgb(rgb):
    r, g, b = (lin(v) for v in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b
def Y_p3(rgb):  # Display P3, D65 (fila Y de la matriz P3 -> XYZ)
    r, g, b = (lin(v) for v in rgb)
    return 0.2289746 * r + 0.6917385 * g + 0.0792869 * b
def ratio_Y(a, b):
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)
def hx(rgb):
    return '#%02X%02X%02X' % tuple(int(round(v)) for v in rgb)

# ---------- APCA (método beta, NO es norma; se usa solo como segunda mirada) ----------
# Constantes de apca-w3 0.1.9 (0.0.98G-4g), leídas del código del paquete en scratchpad/wilmer/apca-w3.js.
def apca_Y(rgb, p3=False):
    co = (0.2289829594805780, 0.6917492625852380, 0.0792677779341829) if p3 else (0.2126729, 0.7151522, 0.0721750)
    return sum(c * (v / 255.0) ** 2.4 for c, v in zip(co, rgb))
def apca_lc(txY, bgY):
    clamp = lambda y: y if y > 0.022 else y + (0.022 - y) ** 1.414
    txY, bgY = clamp(txY), clamp(bgY)
    if abs(bgY - txY) < 0.0005:
        return 0.0
    if bgY > txY:
        sapc = (bgY ** 0.56 - txY ** 0.57) * 1.14
        return 0.0 if sapc < 0.1 else (sapc - 0.027) * 100
    sapc = (bgY ** 0.65 - txY ** 0.62) * 1.14
    return 0.0 if sapc > -0.1 else (sapc + 0.027) * 100
# prueba contra los valores que da el código oficial en node (888 sobre fff = 63,06; fff sobre 888 = -68,54)
assert abs(apca_lc(apca_Y((136,) * 3), apca_Y((255,) * 3)) - 63.06) < 0.01
assert abs(apca_lc(apca_Y((255,) * 3), apca_Y((136,) * 3)) + 68.54) < 0.01
assert abs(apca_lc(apca_Y((0xF1, 0xF6, 0xF8), True), apca_Y((0x06, 0x17, 0x14), True)) + 100.54) < 0.01

_cache = {}
def load(key):
    if key in _cache:
        return _cache[key]
    im = Image.open(IMGS[key]).convert('RGB')
    icc = Image.open(IMGS[key]).info.get('icc_profile')
    srgb = None
    if icc:
        src = ImageCms.ImageCmsProfile(io.BytesIO(icc))
        dst = ImageCms.createProfile('sRGB')
        srgb = ImageCms.profileToProfile(im, src, dst, renderingIntent=ImageCms.Intent.RELATIVE_COLORIMETRIC, outputMode='RGB')
        prof = ImageCms.getProfileDescription(src).strip()
    else:
        prof = None
    _cache[key] = (im, srgb, prof)
    return _cache[key]

def pixels(im, box):
    return list(im.crop(box).getdata())

def med(px):
    return tuple(statistics.median(p[i] for p in px) for i in range(3))

# ---------- pares ----------
# id, imagen, qué es, caja del texto, cajas de fondo, caja para la altura (mayúscula o dígito), peso, nota/escala
# Coordenadas en píxeles de la captura original (x0, y0, x1, y1).
F = []  # finerd
def f(i, img, que, txt, bg, cap, peso='regular', donde='maqueta', nota=''):
    F.append(dict(id=i, img=img, que=que, txt=txt, bg=bg, cap=cap, peso=peso, donde=donde, nota=nota))

# Captura 1: presupuesto
f('F01', 'f1', '«Planned» gris sobre verde oscuro', (556, 1280, 735, 1322), [(556, 1328, 735, 1354)], (556, 1282, 582, 1322))
f('F02', 'f1', '«Spent» gris sobre verde oscuro', (556, 1360, 686, 1402), [(556, 1328, 686, 1354)], (556, 1358, 584, 1402))
f('F03', 'f1', '«Remaining» gris sobre verde oscuro', (556, 1437, 789, 1485), [(556, 1490, 789, 1520)], (556, 1437, 584, 1482))
f('F04', 'f1', '«$6,500» blanco (Planned)', (885, 1280, 1045, 1320), [(885, 1328, 1045, 1354)], (990, 1278, 1045, 1322))
f('F05', 'f1', '«$1,235» verde (Remaining)', (895, 1437, 1045, 1480), [(895, 1490, 1045, 1520)], (985, 1435, 1045, 1482))
f('F06', 'f1', '«81%» blanco en el anillo', (336, 1365, 420, 1398), [(350, 1405, 405, 1420)], (336, 1363, 380, 1400))
f('F07', 'f1', '«Expenses» rótulo gris', (283, 1610, 447, 1650), [(283, 1572, 447, 1600)], (283, 1608, 306, 1645))
f('F08', 'f1', '«Total» blanco sobre la barra verde', (285, 1735, 388, 1772), [(430, 1735, 630, 1772)], (285, 1733, 312, 1774))
f('F09', 'f1', '«$5,265» blanco sobre la barra verde', (683, 1730, 833, 1775), [(683, 1685, 833, 1722)], (775, 1728, 833, 1776))
f('F10', 'f1', '«6,500» blanco sobre el resto gris oscuro', (915, 1730, 1027, 1775), [(915, 1682, 1040, 1722)], (970, 1728, 1027, 1776))
f('F11', 'f1', '«Home» blanco sobre la barra verde', (428, 1920, 555, 1960), [(562, 1920, 675, 1960)], (428, 1918, 458, 1962))
f('F12', 'f1', '«Fun» blanco sobre naranja (fila agrandada)', (373, 2130, 470, 2178), [(490, 2130, 730, 2178)], (373, 2126, 400, 2180), donde='agrandada')
f('F13', 'f1', '«$210 / $350» blanco sobre gris oscuro (fila agrandada)', (805, 2128, 1140, 2180), [(780, 2062, 1150, 2112)], (840, 2124, 930, 2182), donde='agrandada')
f('F14', 'f1', '«Shopping» blanco sobre rojo (fila agrandada)', (373, 2360, 633, 2420), [(645, 2360, 780, 2415)], (373, 2356, 408, 2410), donde='agrandada')
f('F15', 'f1', '«$460 / $400» blanco sobre rojo (fila agrandada)', (792, 2360, 1140, 2415), [(645, 2360, 780, 2415)], (830, 2356, 925, 2414), donde='agrandada')
f('F16', 'f1', '«Food» blanco sobre la barra verde', (428, 2578, 535, 2618), [(550, 2578, 710, 2618)], (428, 2576, 452, 2620))
f('F17', 'f1', '«$1,000» blanco sobre el resto gris oscuro', (885, 2575, 1030, 2620), [(880, 2527, 1050, 2567)], (975, 2573, 1030, 2621))
f('F18', 'f1', 'Titular «Find where» blanco sobre negro', (380, 538, 940, 610), [(380, 505, 940, 530)], (380, 536, 418, 612), donde='tienda')
# Captura 2: movimientos
f('F19', 'f2', 'Pastilla «CATEGORISATION» blanco sobre azul', (377, 902, 943, 944), [(390, 875, 910, 892), (390, 952, 910, 972)], (377, 898, 410, 948), peso='negrita', donde='tienda')
f('F20', 'f2', 'Pastilla «ADD BY VOICE» blanco sobre vino', (435, 1076, 885, 1117), [(450, 1047, 870, 1065), (450, 1128, 870, 1146)], (435, 1072, 470, 1121), peso='negrita', donde='tienda')
f('F21', 'f2', 'Pastilla «ORDERS FROM EMAIL» blanco sobre verde', (315, 1243, 1005, 1285), [(320, 1217, 1000, 1235), (320, 1295, 1000, 1313)], (315, 1239, 352, 1289), peso='negrita', donde='tienda')
f('F22', 'f2', 'Pastilla «LEARNS FROM EDITS» blanco sobre morado', (328, 1410, 993, 1452), [(330, 1382, 990, 1400), (330, 1462, 990, 1480)], (328, 1406, 356, 1456), peso='negrita', donde='tienda')
f('F23', 'f2', 'Pastilla «RECEIPT SCANNER» blanco sobre café', (362, 1578, 958, 1621), [(360, 1552, 960, 1568), (360, 1632, 960, 1648)], (362, 1574, 395, 1625), peso='negrita', donde='tienda')
f('F24', 'f2', '«Transactions» título blanco', (537, 2033, 773, 2072), [(537, 2088, 773, 2120)], (537, 2031, 562, 2074))
f('F25', 'f2', '«Saturday, 26 September» fecha gris', (287, 2150, 697, 2185), [(287, 2112, 697, 2140)], (287, 2148, 312, 2186))
f('F26', 'f2', '«Coles» blanco sobre la tarjeta', (413, 2245, 505, 2278), [(540, 2245, 890, 2278)], (413, 2243, 440, 2280))
f('F27', 'f2', '«$84.52» blanco sobre la tarjeta', (916, 2245, 1029, 2278), [(540, 2245, 890, 2278)], (990, 2243, 1029, 2280))
f('F28', 'f2', 'Chip «Groceries» gris sobre la tarjeta', (452, 2297, 591, 2332), [(780, 2297, 1040, 2327)], (452, 2295, 476, 2329))
f('F29', 'f2', 'Chip «Flowers» gris sobre la tarjeta', (651, 2297, 764, 2327), [(780, 2297, 1040, 2327)], (651, 2295, 674, 2329))
f('F30', 'f2', '«Friday, 25 September» fecha gris', (287, 2405, 649, 2440), [(287, 2368, 649, 2395)], (287, 2403, 308, 2441))
# Captura 3: flujo de caja (en perspectiva)
f('F31', 'f3', 'Titular «The most» blanco sobre negro', (360, 715, 955, 795), [(360, 672, 955, 705)], (360, 713, 410, 797), donde='tienda')
f('F32', 'f3', 'Titular «automated» verde sobre negro', (280, 825, 1035, 900), [(170, 830, 265, 900)], None, peso='negrita', donde='tienda')
f('F33', 'f3', 'Sankey «Net Change» sobre el bloque verde', (370, 1520, 542, 1575), [(390, 1632, 530, 1668)], None, donde='perspectiva')
f('F34', 'f3', 'Sankey «$21,600» sobre el bloque verde', (418, 1575, 543, 1622), [(390, 1632, 530, 1668)], None, donde='perspectiva')
f('F35', 'f3', 'Sankey «Housing» sobre la cinta rojiza', (865, 1772, 970, 1815), [(800, 1822, 850, 1860)], None, donde='perspectiva')
f('F36', 'f3', 'Sankey «$34,800» sobre la cinta rojiza', (852, 1815, 973, 1855), [(800, 1822, 850, 1860)], None, donde='perspectiva')
f('F37', 'f3', 'Sankey «Expenses» sobre la cinta café', (425, 1940, 562, 1985), [(430, 1892, 560, 1928)], None, donde='perspectiva')
f('F38', 'f3', 'Sankey «Other» gris sobre fondo oscuro', (928, 2308, 1002, 2342), [(870, 2312, 920, 2345)], None, donde='perspectiva')
f('F39', 'f3', 'Sankey «$8,400» sobre fondo oscuro', (900, 2348, 1007, 2388), [(870, 2312, 920, 2345)], None, donde='perspectiva')
f('F40', 'f3', 'Sankey «Debts» sobre la cinta azul', (498, 2325, 580, 2362), [(420, 2318, 490, 2350)], None, donde='perspectiva')
f('F41', 'f3', 'Sankey «Investments» sobre la cinta morada', (418, 2580, 592, 2622), [(375, 2585, 412, 2620)], None, donde='perspectiva')
# Captura 4: Apple Pay
f('F42', 'f4', '«CommBank» blanco sobre la notificación', (517, 912, 845, 963), [(870, 920, 960, 965)], (517, 910, 548, 965), peso='negrita', donde='tienda')
f('F43', 'f4', '«Coles» blanco negrita sobre la tarjeta', (437, 1365, 610, 1418), [(630, 1370, 830, 1415)], (437, 1363, 472, 1420), peso='negrita', donde='tienda')
f('F44', 'f4', '«$118.36» blanco sobre la tarjeta', (852, 1365, 1082, 1420), [(630, 1370, 830, 1415)], (1030, 1363, 1082, 1421), donde='tienda')
f('F45', 'f4', '«Groceries» naranja sobre la tarjeta', (520, 1455, 793, 1510), [(810, 1455, 1090, 1510)], (520, 1453, 553, 1505), donde='tienda')

H = []  # Homecoming (cada par se mide de día y de noche con las mismas cajas)
def h(i, pant, que, txt, bg, cap, dom):
    H.append(dict(id=i, pant=pant, que=que, txt=txt, bg=bg, cap=cap, dom=dom))
h('H01', 'h', 'Rótulo «TU PRÓXIMO PAGO» sobre la tarjeta azul', (87, 513, 380, 540), [(50, 513, 80, 540)], (87, 513, 104, 540), ('hoy', 'TU PRÓXIMO PAGO'))
h('H02', 'h', 'Número «₡140,000»', (87, 565, 348, 625), [(360, 565, 520, 625)], (300, 563, 348, 627), ('hoy', '₡140,000'))
h('H03', 'h', '«Toca pagar el 5.»', (87, 703, 328, 738), [(340, 703, 520, 738)], (87, 701, 105, 740), ('hoy', 'Toca pagar el 5.'))
h('H04', 'h', 'Botón «Ya pagué»', (316, 808, 465, 845), [(120, 800, 290, 850)], (316, 806, 341, 847), ('hoy', 'Ya pagué'))
h('H05', 'h', 'Puerta «Ver los 3 pagos del mes»', (87, 923, 471, 958), [(480, 923, 660, 958)], (87, 921, 111, 960), ('hoy', 'Ver los 3 pagos del mes'))
h('H06', 'h', 'Rótulo gris «TU DEUDA, EN HORAS DE TRABAJO»', (87, 1285, 640, 1310), [(87, 1250, 640, 1278)], (87, 1283, 104, 1312), ('hoy', 'TU DEUDA, EN HORAS DE TRABAJO'))
h('H07', 'h', 'Cifra gris «₡16,220,000 · a ₡8,382 la hora»', (87, 1388, 280, 1422), [(220, 1338, 640, 1370)], (112, 1386, 140, 1424), ('hoy', '₡16,220,000 · a'))
h('H08', 'h', 'Pestaña inactiva «Deudas» (barra de abajo)', (248, 1628, 343, 1657), [(350, 1628, 430, 1657)], (248, 1626, 266, 1659), ('hoy', 'Deudas'))
h('H09', 'p', 'Rótulo gris «LO QUE TE QUEDA»', (87, 568, 373, 595), [(390, 568, 500, 595)], (87, 566, 103, 597), ('plata', 'Lo que te queda'))
h('H10', 'p', '«Por semana: unos ₡9,000, para lo que…»', (87, 727, 670, 763), [(410, 782, 690, 817)], (87, 725, 105, 765), ('plata', 'Por semana: unos'))
h('H11', 'p', 'Fila: título «Lo básico»', (87, 1280, 231, 1315), [(250, 1280, 480, 1315)], (87, 1278, 103, 1317), ('plata', 'Lo básico'))
h('H12', 'p', 'Fila: bajada gris «Casa, comida, pasajes y…»', (87, 1332, 390, 1362), [(400, 1332, 500, 1362)], (87, 1330, 106, 1364), ('plata', 'Casa, comida, pasajes'))
h('H13', 'p', 'Fila: monto «₡800,000»', (512, 1325, 658, 1358), [(400, 1325, 500, 1358)], (610, 1323, 658, 1360), ('plata', '₡800,000'))
h('H14', 'd', 'Fila de deuda: bajada gris «mínimo ₡55,500 · 36% · toca»', (87, 3878, 450, 3908), [(230, 3920, 480, 3950)], None, ('deudas', 'mínimo ₡55,500 · 36%'))
h('H15', 'd', 'Gris negrita «En 3 deudas.»', (87, 675, 295, 708), [(310, 675, 500, 708)], (87, 673, 105, 710), ('deudas', 'En 3 deudas.'))
h('H16', 'h', 'Chevrón «›» de «Ver los 3 pagos» (ícono, criterio 3:1)', (680, 936, 694, 957), [(640, 936, 670, 957)], None, ('hoy', 'chevron Ver los 3 pagos'))
h('H17', 'h', '«58 h» verde (Horas a casa; la barra lo corta en la captura)', (626, 1506, 693, 1527), [(520, 1506, 600, 1527)], None, ('hoy', '58 h'))
h('H18', 'p', 'Gris negrita «Apartado ✓»', (87, 1735, 238, 1765), [(260, 1735, 500, 1765)], (87, 1733, 107, 1767), ('plata', 'Apartado ✓'))
h('H19', 'p', 'Escalón gris «3 meses»', (583, 2938, 688, 2965), [(100, 2938, 195, 2965)], (583, 2936, 598, 2967), ('plata', '3 meses'))
h('H20', 'p', 'Escalón verde «1 mes»', (205, 2938, 282, 2963), [(100, 2938, 195, 2965)], (205, 2936, 218, 2965), ('plata', '1 mes'))
h('H21', 'p', 'Barra del ahorro: parte vacía sobre la tarjeta (no es texto, criterio 3:1)', (560, 2904, 690, 2916), [(560, 2878, 690, 2893)], None, ('plata', 'barra vacía'))

def large(pt, peso):
    # WCAG «texto grande»: 18 pt tipográficos = 24 px CSS; 14 pt negrita = 18,66 px CSS. En iOS, 1 pt de pantalla ≈ 1 px CSS.
    return pt >= 24 or (peso == 'negrita' and pt >= 18.66)

def measure(im_raw, im_srgb, Yf, box, bgs, cap, p3=False):
    tp = pixels(im_raw, box)
    bp = sum((pixels(im_raw, b) for b in bgs), [])
    bg = med(bp)
    Ybg = Yf(bg)
    Ys = sorted(Yf(p) for p in tp)
    n = len(Ys)
    p5, p95 = Ys[int(0.05 * (n - 1))], Ys[int(0.95 * (n - 1))]
    claro = abs(p95 - Ybg) >= abs(p5 - Ybg)  # el texto es más claro que el fondo
    if MALO:
        idx_sel = list(range(n))  # control negativo: mediana de TODO el recorte
    elif claro:
        idx_sel = [i for i, p in enumerate(tp) if Yf(p) >= p95]
    else:
        idx_sel = [i for i, p in enumerate(tp) if Yf(p) <= p5]
    sel = [tp[i] for i in idx_sel]
    tx = med(sel)
    # sensibilidad: percentil 99 / 1
    p99, p1 = Ys[int(0.99 * (n - 1))], Ys[int(0.01 * (n - 1))]
    sel99 = [p for p in tp if (Yf(p) >= p99 if claro else Yf(p) <= p1)]
    tx99 = med(sel99)
    r = ratio_Y(Yf(tx), Ybg)
    r99 = ratio_Y(Yf(tx99), Ybg)
    # límite bajo de sensibilidad: percentil 90 / 10 (en letra fina cae en el borde suavizado y subestima)
    p90, p10 = Ys[int(0.90 * (n - 1))], Ys[int(0.10 * (n - 1))]
    tx90 = med([p for p in tp if (Yf(p) >= p90 if claro else Yf(p) <= p10)])
    r90 = ratio_Y(Yf(tx90), Ybg)
    # dispersión del fondo (degradados): percentiles 10 y 90 de luminancia del fondo
    Yb = sorted(Yf(p) for p in bp)
    bg_lo, bg_hi = Yb[int(0.1 * (len(Yb) - 1))], Yb[int(0.9 * (len(Yb) - 1))]
    r_peor = min(ratio_Y(Yf(tx), bg_lo), ratio_Y(Yf(tx), bg_hi))
    # cobertura: píxeles que pasan la mitad del camino entre fondo y texto
    mid = (Yf(tx) + Ybg) / 2
    cov = sum(1 for y in Ys if (y >= mid if claro else y <= mid)) / n
    # altura de mayúscula/dígito
    cap_px = None
    if cap:
        c = im_raw.crop(cap)
        w, hh = c.size
        ch = max(range(3), key=lambda i: abs(tx[i] - bg[i]))
        rows = []
        for y in range(hh):
            a = max((c.getpixel((x, y))[ch] - bg[ch]) / (tx[ch] - bg[ch]) if tx[ch] != bg[ch] else 0 for x in range(w))
            rows.append(a >= 0.5)
        idx = [i for i, v in enumerate(rows) if v]
        cap_px = (idx[-1] - idx[0] + 1) if idx else None
    out = dict(texto=hx(tx), fondo=hx(bg), ratio=round(r, 2), ratio_p90=round(r90, 2), ratio_p99=round(r99, 2), texto_p90=hx(tx90), ratio_peor_fondo=round(r_peor, 2),
               texto_mas_claro=claro, cobertura=round(cov, 3), cap_px=cap_px,
               apca_lc=round(apca_lc(apca_Y(tx, p3), apca_Y(bg, p3)), 1),
               apca_lc_p90=round(apca_lc(apca_Y(tx90, p3), apca_Y(bg, p3)), 1))
    if im_srgb is not None:
        sp = pixels(im_srgb, box)
        tx_s = med([sp[i] for i in idx_sel])
        bg_s = med(sum((pixels(im_srgb, b) for b in bgs), []))
        out['texto_srgb'] = hx(tx_s)
        out['fondo_srgb'] = hx(bg_s)
        out['ratio_srgb'] = round(ratio_Y(Y_srgb(tx_s), Y_srgb(bg_s)), 2)
        out['ratio_bruto'] = round(ratio_Y(Y_srgb(tx), Y_srgb(bg)), 2)
    return out

def crop_pair(key, im, pid, box, bgs, cap, sufijo, res):
    x0 = min([box[0]] + [b[0] for b in bgs]) - 12
    y0 = min([box[1]] + [b[1] for b in bgs]) - 12
    x1 = max([box[2]] + [b[2] for b in bgs]) + 12
    y1 = max([box[3]] + [b[3] for b in bgs]) + 12
    x0, y0 = max(0, x0), max(0, y0)
    x1, y1 = min(im.width, x1), min(im.height, y1)
    c = im.crop((x0, y0, x1, y1)).copy()
    d = ImageDraw.Draw(c)
    d.rectangle([box[0] - x0, box[1] - y0, box[2] - x0 - 1, box[3] - y0 - 1], outline=(255, 0, 255))
    for b in bgs:
        d.rectangle([b[0] - x0, b[1] - y0, b[2] - x0 - 1, b[3] - y0 - 1], outline=(0, 255, 255))
    if cap:
        d.rectangle([cap[0] - x0, cap[1] - y0, cap[2] - x0 - 1, cap[3] - y0 - 1], outline=(255, 220, 0))
    # muestra: texto medido sobre fondo medido
    sw = Image.new('RGB', (c.width, 46), tuple(int(v) for v in bytes.fromhex(res['fondo'][1:])))
    ds = ImageDraw.Draw(sw)
    ds.text((8, 6), '%s  %s / %s  %.2f:1' % (pid, res['texto'], res['fondo'], res['ratio']), fill=tuple(int(v) for v in bytes.fromhex(res['texto'][1:])))
    ds.text((8, 24), 'texto %s  fondo %s' % ('claro' if res['texto_mas_claro'] else 'oscuro', 'cyan=fondo magenta=texto amarillo=altura'), fill=tuple(int(v) for v in bytes.fromhex(res['texto'][1:])))
    out = Image.new('RGB', (c.width, c.height + 46))
    out.paste(c, (0, 0)); out.paste(sw, (0, c.height))
    if out.width < 500:
        out = out.resize((out.width * 2, out.height * 2), Image.NEAREST)
    out.save('%s/%s%s.png' % (OUT, pid, sufijo))

ESCALA_MAQUETA = 297.7 / 393  # pantalla del teléfono dibujado: 893 px = 297,7 pt; isla 285 px = 95 pt (real ~126 pt) -> ~0,75
AGRANDADA = 1044 / 819        # filas «Fun»/«Shopping» salen 1,27 veces más anchas que las otras

def main():
    res = {'finerd': [], 'homecoming': [], 'perfil': {}}
    for p in F:
        raw, srgb, prof = load(p['img'])
        res['perfil'][p['img']] = prof
        m = measure(raw, srgb, Y_p3, p['txt'], p['bg'], p['cap'], p3=True)
        pt_tienda = None
        if m['cap_px']:
            font_px = m['cap_px'] / 0.72  # supuesto: letra tipo Inter/SF (altura de mayúscula ~0,70–0,73 em)
            pt_tienda = font_px / 3
        pt_app = None
        if pt_tienda and p['donde'] in ('maqueta', 'agrandada'):
            pt_app = pt_tienda / ESCALA_MAQUETA / (AGRANDADA if p['donde'] == 'agrandada' else 1)
        juzgar = pt_app if pt_app else pt_tienda
        m.update(id=p['id'], que=p['que'], img=os.path.basename(IMGS[p['img']]), caja_texto=p['txt'], cajas_fondo=p['bg'], caja_altura=p['cap'],
                 peso=p['peso'], donde=p['donde'],
                 cap_pt=round(m['cap_px'] / 3, 1) if m['cap_px'] else None,
                 letra_pt_en_pantalla=round(pt_tienda, 1) if pt_tienda else None,
                 letra_pt_en_app_estimada=round(pt_app, 1) if pt_app else None,
                 grande=large(juzgar, p['peso']) if juzgar else None,
                 aa_normal=m['ratio'] >= 4.5, aa_grande=m['ratio'] >= 3.0)
        m['pasa_aa'] = m['aa_normal'] or (bool(m['grande']) and m['aa_grande'])
        res['finerd'].append(m)
        crop_pair(p['img'], raw, p['id'], p['txt'], p['bg'], p['cap'], '', m)
    dom = json.load(open(W + '/dom/estilos.json'))
    def rgbs(s):
        return tuple(int(v) for v in s[s.index('(') + 1:s.index(')')].split(',')[:3])
    for p in H:
        for tema, suf in (('dia', 'd'), ('noche', 'n')):
            key = p['pant'] + suf
            raw, _, _ = load(key)
            m = measure(raw, None, Y_srgb, p['txt'], p['bg'], p['cap'])
            dk = '%s/%s' % (p['dom'][0], 'light' if tema == 'dia' else 'dark')
            d = dom[dk][p['dom'][1]]
            tc, bc = rgbs(d['color']), rgbs(d['bg']['c'])
            if p['id'] == 'H21':  # barra: el «texto» es el fondo propio de la barra; el fondo es la tarjeta (--card)
                tc = rgbs(d['ownbg']); bc = (251, 248, 241) if tema == 'dia' else (39, 46, 61)
            op = float(d.get('opacity', 1))
            if op < 1:  # el chevrón tiene opacidad 0,75: el navegador mezcla con el fondo
                tc = tuple(op * a + (1 - op) * b for a, b in zip(tc, bc))
            r_dom = ratio_Y(Y_srgb(tc), Y_srgb(bc))
            size = float(d['size'].replace('px', ''))
            w = int(d['weight'])
            peso = 'negrita' if w >= 700 else ('semi' if w >= 600 else 'regular')
            m.update(id=p['id'] + suf, que=p['que'], tema=tema, img=os.path.basename(IMGS[key]), caja_texto=p['txt'], cajas_fondo=p['bg'], caja_altura=p['cap'],
                     css_color=hx(tc), css_fondo=hx(bc), ratio_css=round(r_dom, 2), css_px=size, css_peso=w,
                     dif_vs_css_pct=round(100 * (m['ratio'] - r_dom) / r_dom, 1),
                     cap_ratio=round(m['cap_px'] / 2 / size, 3) if m['cap_px'] else None,
                     grande=large(size, 'negrita' if w >= 700 else 'regular'),
                     aa_normal=m['ratio'] >= 4.5, aa_grande=m['ratio'] >= 3.0)
            m['pasa_aa'] = m['aa_normal'] or (m['grande'] and m['aa_grande'])
            res['homecoming'].append(m)
            crop_pair(key, raw, p['id'] + suf, p['txt'], p['bg'], p['cap'], '', m)
    # comprobación (tiene que poder fallar): lo medido en Homecoming contra los estilos reales de la copia
    difs = [abs(m['dif_vs_css_pct']) for m in res['homecoming']]
    res['comprobacion'] = dict(max_dif_pct=max(difs), pasa=max(difs) <= 3.0, metodo='MALO (mediana)' if MALO else 'percentil 95')
    caps = [m['cap_ratio'] for m in res['homecoming'] if m['cap_ratio']]
    res['comprobacion']['cap_ratio_min_max'] = [min(caps), max(caps)]
    res['escala_maqueta'] = round(ESCALA_MAQUETA, 3)
    res['agrandada'] = round(AGRANDADA, 3)
    try:
        import subprocess
        lcs = [abs(m['apca_lc']) for m in res['finerd'] + res['homecoming']]
        js = ("import('%s').then(m=>{const L=%s;console.log(JSON.stringify(L.map(l=>m.fontLookupAPCA(l))))})" % (W + '/apca-w3-sinimport.mjs', json.dumps(lcs)))
        tab = json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True, timeout=60).stdout)
        for m, t in zip(res['finerd'] + res['homecoming'], tab):
            # columnas: peso 100..900; 400 = índice 4, 600 = 6, 700 = 7 (px, letra de referencia Barlow)
            m['apca_min_px_400'], m['apca_min_px_600'], m['apca_min_px_700'] = t[4], t[6], t[7]
    except Exception as e:
        res['apca_tabla_error'] = str(e)
    json.dump(res, open(W + ('/contraste-malo.json' if MALO else '/contraste.json'), 'w'), ensure_ascii=False, indent=1)
    print(json.dumps(res['comprobacion'], ensure_ascii=False))
    if not res['comprobacion']['pasa']:
        print('COMPROBACION FALLA: el método no reproduce los colores reales de Homecoming')
        sys.exit(1)

if __name__ == '__main__':
    main()
