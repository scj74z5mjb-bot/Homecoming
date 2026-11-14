"""v7100/cache.py · regla 3 y spec 6az.7: «Caché homecoming-v7.100».

  · ok_cache_v7100     app/sw.js nombra la caché «homecoming-v7.100» (y no otra versión: ni v7.99 ni v7.1000)
  · ok_una_sola        en sw.js no queda ningún otro «homecoming-v7.N»
Lee el sw.js de la carpeta de la app (el primer argumento, APP_DIR o APP; sin nada, ../../app). Uso: python v7100/cache.py ../app
"""
import asyncio, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7100 import FUENTE, ok  # noqa: E402


def main():
    R = {}
    if FUENTE.startswith('http'):
        R['excepcion'] = 'cache.py lee sw.js del disco: pasale una carpeta, no una URL'
    else:
        carpeta = os.path.dirname(os.path.abspath(FUENTE)) if FUENTE.endswith('.html') else os.path.abspath(FUENTE)
        s = open(os.path.join(carpeta, 'sw.js'), encoding='utf-8').read()
        todas = sorted(set(re.findall(r'homecoming-v7\.[0-9.]*[0-9]', s)))
        # v7.114 (regla 3: cada versión sube el caché; commit fe399f0f): el caché de hoy es homecoming-v7.114 (antes, homecoming-v7.113)
        # v7.116 (regla 3): el caché de hoy es homecoming-v7.116 (antes, homecoming-v7.115)
        # v7.115 (regla 3; commit ec800975): el caché de hoy es homecoming-v7.115 (antes, homecoming-v7.114)
        ok(R, 'cache_v7100', 'homecoming-v7.116' in todas, todas)
        ok(R, 'una_sola', todas == ['homecoming-v7.116'], todas)
    malos = [k for k, v in R.items() if k.startswith('ok_') and not v] + (['excepcion'] if 'excepcion' in R else [])
    R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos)
    print(json.dumps({'caso': 'cache', 'app': FUENTE, **R}, ensure_ascii=False)); sys.stdout.flush()
    assert not malos, 'v7100/cache falla'


if __name__ == '__main__':
    main()
