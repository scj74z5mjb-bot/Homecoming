"""P194 (Wil 23 nov 20:53:12Z, «La del día que sale la beta»; spec 6v8.10, lg_ver): pone la fecha de la política y los términos el día que sale la beta.

Uso (desde la raíz del repo): python3 herramientas/fecha_legal.py AAAA-MM-DD [carpeta de la app, por defecto app]
- app/index.html y su fuente v8/js/51-legal.js: LEGAL_DIA = 'AAAA-MM-DD' (la hoja la escribe con date_long del idioma de la app).
  Las dos a la vez, así `herramientas/armar_v8.py --comprobar` sigue en 0 y un rearmado no borra la fecha (Revisión 3, 1 dic, hallazgo 1).
- privacidad.html y terminos.html: «Versión del 1 de diciembre de 2026»; privacy.html y terms.html: «Version of December 1, 2026».
  Los meses son los de month_names de la app (español con «setiembre»).
- Con la fecha ya puesta (LEGAL_DIA con un día en index.html o en la capa, o un pie de las cuatro páginas con una fecha: quinta vuelta, a) no escribe nada: la fecha de la política no se mueve sola después de la
  subida (cuarta vuelta, a). Solo cambia con un texto nuevo de la política: FECHA_LEGAL_TEXTO_NUEVO=1. Con el mismo día puede correr otra vez.
- Cada uno de los seis archivos tiene que ser él mismo: realpath igual a su ruta y sin enlaces duros (nlink 1); si no, no escribe ninguno (cuarta vuelta, c).
- Revisa los seis archivos antes de escribir: si uno no calza, no escribe ninguno (hallazgo 4).
- La carpeta tiene que llamarse app (se mira con realpath): con una copia o un enlace con otro nombre no escribe nada (segunda vuelta, hallazgo 6).
- v8/ tiene que estar al lado de app sin enlaces (realpath también sobre v8/): si es un enlace a otra carpeta no escribe nada (tercera vuelta, hallazgo 12).
- El día tiene que ser el de hoy en Costa Rica (UTC−6): con otro día no escribe nada (tercera vuelta, hallazgo 10). Las pruebas que usan
  fechas fijas lo piden con FECHA_LEGAL_OTRO_DIA=1; el día de la subida no se usa.
Después, en el orden que imprime al terminar (6v8.10, octava y novena vuelta): DIA_DE_SUBIDA=1 pruebas/v8/subida_fecha.py, pruebas/v8/fechalegal.py,
pruebas/v8/legal.cjs, pruebas/v8/terms-en.cjs y herramientas/armar_v8.py --comprobar; el commit de los seis; el caché (K156) en CACHE_HOY, app/sw.js
y APP_V con u4_contanos y su commit; y al final herramientas/ultimo_paso.py, que mide en un clon de HEAD la fecha y el caché (K339).
"""
import datetime, os, re, sys

ES = 'enero,febrero,marzo,abril,mayo,junio,julio,agosto,setiembre,octubre,noviembre,diciembre'.split(',')
EN = 'January,February,March,April,May,June,July,August,September,October,November,December'.split(',')


MEDIANOCHE = ('Si pasa la medianoche de Costa Rica antes de terminar la lista, la fecha tiene que ser la del día en que sale la beta. Desde la raíz del '
              'repo: FECHA_LEGAL_TEXTO_NUEVO=1 python3 herramientas/fecha_legal.py AAAA-MM-DD, con el día nuevo; sirve con los seis archivos con commit o sin '
              'él y no toca ningún otro archivo. Después: git add app/index.html v8/js/51-legal.js app/privacidad.html app/terminos.html app/privacy.html '
              'app/terms.html y git commit, aunque ya los hubieras agregado: lo que se publica es lo que tiene commit. No uses git checkout: '
              'borra lo que no tiene commit. Después, la lista otra vez desde el primer paso (spec 6v8.10, séptima vuelta).')


def fecha_del_pie(s):
    """Las fechas (AAAA-MM-DD) que ya dicen los pies «Versión del 1 de diciembre de 2026» / «Version of December 1, 2026»; «[fecha]» no cuenta."""
    out = set()
    for d, m, a in re.findall(r'<p class="ver">Versión del (\d{1,2}) de ([a-z]+) de (\d{4})</p>', s):
        if m in ES: out.add(f'{a}-{ES.index(m) + 1:02d}-{int(d):02d}')
    for m, d, a in re.findall(r'<p class="ver">Version of ([A-Za-z]+) (\d{1,2}), (\d{4})</p>', s):
        if m in EN: out.add(f'{a}-{EN.index(m) + 1:02d}-{int(d):02d}')
    return out


def main():
    if len(sys.argv) < 2 or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', sys.argv[1]):
        sys.exit('uso: fecha_legal.py AAAA-MM-DD [carpeta]')
    try:
        d = datetime.date.fromisoformat(sys.argv[1])
    except ValueError:
        sys.exit(f'{sys.argv[1]} no es una fecha que exista (AAAA-MM-DD). No escribí nada.')
    hoy = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-6))).date()
    if d != hoy and os.environ.get('FECHA_LEGAL_OTRO_DIA') != '1':  # Revisión 3, tercera vuelta, hallazgo 10; Wil 23 nov 20:53:12Z: «La del día que sale la beta»
        sys.exit(f'No escribí nada: {d.isoformat()} no es hoy en Costa Rica ({hoy.isoformat()}). La fecha es la del día que sale la beta.')
    app = os.path.realpath(sys.argv[2] if len(sys.argv) > 2 else 'app')
    if os.path.basename(app) != 'app':  # Revisión 3, 1 dic, segunda vuelta, hallazgo 6: con otra carpeta (una copia o un enlace) escribía la capa de la app del repo
        sys.exit(f'No escribí nada: la carpeta de la app tiene que llamarse «app», con v8/ al lado (la del repo o una copia entera); {app} no.')
    es = f'{d.day} de {ES[d.month - 1]} de {d.year}'; en = f'{EN[d.month - 1]} {d.day}, {d.year}'
    v8 = os.path.join(os.path.dirname(app), 'v8')
    if os.path.realpath(v8) != v8:  # Revisión 3, tercera vuelta, hallazgo 12: con v8/ enlazado escribía la capa de otra carpeta
        sys.exit(f'No escribí nada: {v8} es un enlace a {os.path.realpath(v8)}; la capa tiene que estar al lado de la app, sin enlaces.')
    capa = os.path.join(v8, 'js', '51-legal.js')
    tareas = [(os.path.join(app, 'index.html'), r"const LEGAL_DIA = (?:null|'\d{4}-\d{2}-\d{2}');", f"const LEGAL_DIA = '{d.isoformat()}';", 'LEGAL_DIA'),
              (capa, r"const LEGAL_DIA = (?:null|'\d{4}-\d{2}-\d{2}');", f"const LEGAL_DIA = '{d.isoformat()}';", 'LEGAL_DIA')]
    for f, pre, txt in (('privacidad.html', 'Versión del', es), ('terminos.html', 'Versión del', es), ('privacy.html', 'Version of', en), ('terms.html', 'Version of', en)):
        tareas.append((os.path.join(app, f), r'<p class="ver">' + re.escape(pre) + r' [^<]*(?:<span class="ph">[^<]*</span>)?</p>', f'<p class="ver">{pre} {txt}</p>', f'el pie «{pre} …»'))
    listos, malos = [], []
    puestos = set()
    for p, pat, nuevo, que in tareas:
        if not os.path.isfile(p):
            malos.append(f'{p}: no existe'); continue
        if os.path.realpath(p) != p or os.stat(p).st_nlink != 1:  # cuarta vuelta, c (arreglo probado por el revisor de Revisión 3)
            malos.append(f'{p}: es un enlace o tiene enlaces duros (realpath {os.path.realpath(p)}, nlink {os.stat(p).st_nlink})'); continue
        s = open(p, encoding='utf-8').read()
        if que == 'LEGAL_DIA':
            puestos.update(re.findall(r"const LEGAL_DIA = '(\d{4}-\d{2}-\d{2})';", s))
        else:  # quinta vuelta, a: un pie que ya dice una fecha también es fecha puesta (LEGAL_DIA pudo volver a null con una unión de ramas)
            puestos.update(fecha_del_pie(s))
        s2, n = re.subn(pat, lambda m: nuevo, s)
        if n != 1:
            malos.append(f'{p}: {que} aparece {n} veces (tiene que ser 1)'); continue
        listos.append((p, s2))
    if malos:
        sys.exit('No escribí nada:\n  ' + '\n  '.join(malos))
    otros = sorted(puestos - {d.isoformat()})
    if otros and os.environ.get('FECHA_LEGAL_TEXTO_NUEVO') != '1':  # cuarta vuelta, a: la fecha de la subida no se mueve por accidente
        sys.exit(f'No escribí nada: la fecha legal ya está puesta ({", ".join(otros)}) en LEGAL_DIA o en un pie de las páginas. Solo cambia con un texto nuevo '
                 'de la política: FECHA_LEGAL_TEXTO_NUEVO=1.\n' + MEDIANOCHE)
    for p, s2 in listos:
        open(p, 'w', encoding='utf-8').write(s2)
    print(f'fecha {d.isoformat()}: «{es}» / «{en}» en', ', '.join(p for p, _ in listos))
    # octava vuelta (Revisión 3, 2 dic 08:06Z): H1, el commit y al final un clon de HEAD (lo que se publica); H4, el caché en sus tres lugares
    print('Falta, en este orden. Desde pruebas/: DIA_DE_SUBIDA=1 python3 v8/subida_fecha.py; python3 v8/fechalegal.py; node v8/legal.cjs; '
          'node v8/terms-en.cjs. Desde la raíz: python3 herramientas/armar_v8.py --comprobar; git add app/index.html v8/js/51-legal.js '
          'app/privacidad.html app/terminos.html app/privacy.html app/terms.html y git commit. Después, el caché (K156) como lo pide '
          'pruebas/cache_hoy.py: el mismo nombre nuevo en CACHE_HOY de pruebas/cache_hoy.py, en app/sw.js y en APP_V de app/index.html; '
          'desde pruebas/, python3 v7112/u4_contanos.py y las que leen sw.js (pruebas/LEEME.md, «Después de K156»). Desde la raíz: git add '
          'pruebas/cache_hoy.py app/sw.js app/index.html y git commit. Al final, lo que se publica (novena vuelta, K339): python3 '
          f'{os.path.dirname(app)}/herramientas/ultimo_paso.py, desde cualquier carpeta; mide en un clon de HEAD la fecha y el caché. Si no sale 0, no se publica.')
    print(MEDIANOCHE)

main()
