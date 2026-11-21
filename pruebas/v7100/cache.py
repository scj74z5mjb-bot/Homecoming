"""v7100/cache.py · regla 3 y spec 6az.7: «Caché homecoming-v7.100».

  · ok_cache_v7100     app/sw.js nombra la caché «homecoming-v7.100» (y no otra versión: ni v7.99 ni v7.1000)
  · ok_una_sola        en sw.js no queda ningún otro «homecoming-v7.N»
Lee el sw.js de la carpeta de la app (el primer argumento, APP_DIR o APP; sin nada, ../../app). Uso: python v7100/cache.py ../app
"""
import asyncio, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7100 import FUENTE, ok  # noqa: E402
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from cache_hoy import CACHE_HOY  # noqa: E402


def main():
    R = {}
    if FUENTE.startswith('http'):
        R['excepcion'] = 'cache.py lee sw.js del disco: pasale una carpeta, no una URL'
    else:
        carpeta = os.path.dirname(os.path.abspath(FUENTE)) if FUENTE.endswith('.html') else os.path.abspath(FUENTE)
        s = open(os.path.join(carpeta, 'sw.js'), encoding='utf-8').read()
        todas = sorted(set(re.findall(r'homecoming-v[0-9][0-9a-z.-]*[0-9a-z]', s)))  # 6v8.9: vista previa 1 de la v8 (Wil 13 nov 21:30:26Z), caché homecoming-v8.0-vista1; antes v7.114
        # v7.114 (regla 3: cada versión sube el caché; commit fe399f0f): el caché de hoy es homecoming-v7.114 (antes, homecoming-v7.113)
        appv = re.search(r"const APP_V='([^']+)'", open(os.path.join(carpeta, 'index.html'), encoding='utf-8').read()).group(1)
        esperada = 'homecoming-v' + appv
        ok(R, 'cache_v7100', esperada in todas, todas)
        ok(R, 'una_sola', todas == [esperada], todas)
        ok(R, 'nombre_fijo', esperada == CACHE_HOY, [esperada, CACHE_HOY])  # cache_hoy.py: si nadie sube el caché ni APP_V, esto lo ve
    malos = [k for k, v in R.items() if k.startswith('ok_') and not v] + (['excepcion'] if 'excepcion' in R else [])
    R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos)
    print(json.dumps({'caso': 'cache', 'app': FUENTE, **R}, ensure_ascii=False)); sys.stdout.flush()
    assert not malos, 'v7100/cache falla'


if __name__ == '__main__':
    main()
