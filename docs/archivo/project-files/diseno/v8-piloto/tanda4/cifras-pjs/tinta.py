# Mide, en la captura, el espacio vertical entre la tinta de la cifra grande de Hoy y la tinta del rótulo que va debajo.
# cifras.js solo mide desbordes de lado; esto cubre el choque vertical que halló la revisión (la coma de Plus Jakarta Sans baja más).
# Uso: python3 -I tinta.py capturas/despues-hoy-440-dia.png [...]   Sale con 1 si algún espacio es menor que 8 px de pantalla.
import sys, numpy as np
from PIL import Image
mal = 0
for f in sys.argv[1:]:
    im = Image.open(f).convert('RGB'); k = im.size[0] / 440 if '-440-' in f else im.size[0] / int(f.split('-')[-2])
    a = np.asarray(im).astype(int); y0, y1 = int(120 * k), int(300 * k)
    fondo = a[y0, 4]                                           # color de la franja en el borde
    dif = np.abs(a[y0:y1] - fondo).sum(axis=2) > 90            # tinta = lo que se aparta del fondo
    filas = dif.sum(axis=1) > 0
    tramos = []; i = 0
    while i < len(filas):
        if filas[i]:
            j = i
            while j < len(filas) and filas[j]: j += 1
            tramos.append((i, j)); i = j
        else: i += 1
    cifra = max(tramos, key=lambda t: t[1] - t[0]); sig = [t for t in tramos if t[0] >= cifra[1]]
    esp = (sig[0][0] - cifra[1]) / k if sig else -1
    ok = esp >= 8; mal += not ok
    print(f"{'PASA ' if ok else 'FALLA'} {f}: cifra de {((cifra[1]-cifra[0])/k):.1f} px de alto; espacio hasta el rótulo {esp:.1f} px")
sys.exit(1 if mal else 0)
