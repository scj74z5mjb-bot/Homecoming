# La ventana de «Pagos de este mes», de noche (spec 6r.18, v7.66.8): integra en el mapa WEBP de la app la imagen de noche que Wilmer eligió el
# 27 oct (hilo de Diseño, tarjeta 21:24:55Z, «Sí, la nueva»; docs/DECISIONES.md de la rama de Diseño, fila CALENDAR-NOCHE).
# Solo cambia WEBP.calendar.night. No convierte a noche: el PNG ya es la de noche. WEBP calidad 80, method 6, exact (guarda el color bajo lo
# transparente; según la revisión no cambia nada visible: el PNG ya viene sin halo). Comprueba el md5 del PNG y que nada más del mapa cambie.
# Uso (desde la raíz del repo): python herramientas/calendar_noche_v7668.py. Se puede correr otra vez. No imprime el mapa.
import base64, hashlib, io, json, os
from PIL import Image

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
PNG = os.path.join(RAIZ, 'arte', 'aprobadas', 'calendar-noche-v7668', 'calendar-noche-nueva.png')
MD5 = '8c244fe2825ea6750ca56d5bb5eec3ed'
APP = os.path.join(RAIZ, 'app', 'index.html')
PREFIJO = 'const WEBP='


def main():
    assert hashlib.md5(open(PNG, 'rb').read()).hexdigest() == MD5, 'el PNG no es el aprobado'
    im = Image.open(PNG)
    assert im.size == (1200, 900) and im.mode == 'RGBA', (im.size, im.mode)
    buf = io.BytesIO()
    im.save(buf, 'WEBP', quality=80, method=6, exact=True)
    uri = 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode('ascii')
    lineas = open(APP, encoding='utf-8').read().split('\n')
    idx = [i for i, l in enumerate(lineas) if l.startswith(PREFIJO)]
    assert len(idx) == 1 and lineas[idx[0]].endswith(';'), 'tiene que haber una sola línea del mapa WEBP, terminada en «;»'
    cuerpo = lineas[idx[0]][len(PREFIJO):-1]
    mapa = json.loads(cuerpo)
    assert json.dumps(mapa, separators=(',', ':'), ensure_ascii=False) == cuerpo, 'el mapa no se reescribe idéntico'
    antes = json.loads(cuerpo)
    mapa['calendar']['night'] = uri
    for k, v in antes.items():
        for h, d in v.items():
            if (k, h) != ('calendar', 'night'):
                assert mapa[k][h] == d, f'cambió {k}.{h}'
    lineas[idx[0]] = PREFIJO + json.dumps(mapa, separators=(',', ':'), ensure_ascii=False) + ';'
    open(APP, 'w', encoding='utf-8').write('\n'.join(lineas))
    print(f'✓ calendar.night ← calendar-noche-nueva.png: {len(buf.getvalue()) / 1024:.1f} KB; nada más cambió')


if __name__ == '__main__':
    main()
