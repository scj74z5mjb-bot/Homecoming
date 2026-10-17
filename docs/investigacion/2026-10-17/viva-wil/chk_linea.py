# Comprueba la línea suave (VIVA-17) comparando cada yigüirro con el de antes (la misma carpeta sin la línea suave):
#   de día: mismo tamaño y misma transparencia (solo cambia el color), y la línea se aclara: el brillo del 5 % más oscuro de lo opaco sube 6 o más (de 0 a 255; las piezas chicas de stk/ suben 8 a 16, las de la maqueta 18 a 20);
#   de noche: los píxeles son exactamente los de antes («de noche se ve precioso»).
# Uso: python3 -I chk_linea.py carpeta-nueva carpeta-de-antes [nueva antes ...]. Sale con 1 si algo falla.
# La carpeta de antes sale de git (el commit anterior) o de LINEA=vieja en capas.py. Para verla fallar: pasar la de antes como nueva.
import sys, os
import numpy as np
from PIL import Image
lee = lambda f: np.asarray(Image.open(f).convert('RGBA')).astype(float)
def tinta(a):   # brillo (0-255) del 5 % más oscuro de los píxeles opacos: la línea
    op = a[..., 3] > 200; return np.percentile((a[..., :3] @ [.299, .587, .114])[op], 5)
fallas = 0; vistos = 0
for nueva, antes in zip(sys.argv[1::2], sys.argv[2::2]):
    for f in sorted(os.listdir(nueva)):
        if 'yig-' not in f or not f.endswith('.png') or 'vuelo' in f: continue   # yig-vuelo-*: el vuelo viejo, ya no se muestra
        a, b = lee(os.path.join(nueva, f)), lee(os.path.join(antes, f)); vistos += 1
        if 'noche' in f:
            ok = a.shape == b.shape and (a == b).all(); txt = 'igual que antes' if ok else 'cambió'
        else:
            ok = a.shape == b.shape and (a[..., 3] == b[..., 3]).all() and tinta(a) >= tinta(b) + 6
            txt = f'línea {tinta(b):.0f} → {tinta(a):.0f}' + ('' if a.shape == b.shape and (a[..., 3] == b[..., 3]).all() else ', cambió la forma')
        print(f'{"BIEN " if ok else "FALLA"} {"noche" if "noche" in f else "día  "} {txt}  {f}')
        fallas += not ok
print('piezas:', vistos, 'fallas:', fallas); sys.exit(1 if fallas or not vistos else 0)
