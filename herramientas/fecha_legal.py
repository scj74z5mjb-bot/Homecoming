"""P194 (Wil 23 nov 20:53:12Z, «La del día que sale la beta»; spec 6v8.10, lg_ver): pone la fecha de la política y los términos el día que sale la beta.

Uso (desde la raíz del repo): python3 herramientas/fecha_legal.py AAAA-MM-DD [carpeta de la app, por defecto app]
- app/index.html y su fuente v8/js/51-legal.js: LEGAL_DIA = 'AAAA-MM-DD' (la hoja la escribe con date_long del idioma de la app).
  Las dos a la vez, así `herramientas/armar_v8.py --comprobar` sigue en 0 y un rearmado no borra la fecha (Revisión 3, 1 dic, hallazgo 1).
- privacidad.html y terminos.html: «Versión del 1 de diciembre de 2026»; privacy.html y terms.html: «Version of December 1, 2026».
  Los meses son los de month_names de la app (español con «setiembre»). Se puede correr otra vez con otra fecha.
- Revisa los seis archivos antes de escribir: si uno no calza, no escribe ninguno (hallazgo 4).
- La carpeta tiene que llamarse app (se mira con realpath): con una copia o un enlace con otro nombre no escribe nada (segunda vuelta, hallazgo 6).
Después hay que subir el caché de app/sw.js (regla 3) y correr pruebas/v8/fechalegal.py y pruebas/v8/legal.cjs.
"""
import datetime, os, re, sys

ES = 'enero,febrero,marzo,abril,mayo,junio,julio,agosto,setiembre,octubre,noviembre,diciembre'.split(',')
EN = 'January,February,March,April,May,June,July,August,September,October,November,December'.split(',')


def main():
    if len(sys.argv) < 2 or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', sys.argv[1]):
        sys.exit('uso: fecha_legal.py AAAA-MM-DD [carpeta]')
    try:
        d = datetime.date.fromisoformat(sys.argv[1])
    except ValueError:
        sys.exit(f'{sys.argv[1]} no es una fecha que exista (AAAA-MM-DD). No escribí nada.')
    app = os.path.realpath(sys.argv[2] if len(sys.argv) > 2 else 'app')
    if os.path.basename(app) != 'app':  # Revisión 3, 1 dic, segunda vuelta, hallazgo 6: con otra carpeta (una copia o un enlace) escribía la capa de la app del repo
        sys.exit(f'No escribí nada: la carpeta de la app tiene que llamarse «app», con v8/ al lado (la del repo o una copia entera); {app} no.')
    es = f'{d.day} de {ES[d.month - 1]} de {d.year}'; en = f'{EN[d.month - 1]} {d.day}, {d.year}'
    capa = os.path.join(os.path.dirname(os.path.abspath(app)), 'v8', 'js', '51-legal.js')
    tareas = [(os.path.join(app, 'index.html'), r"const LEGAL_DIA = (?:null|'\d{4}-\d{2}-\d{2}');", f"const LEGAL_DIA = '{d.isoformat()}';", 'LEGAL_DIA'),
              (capa, r"const LEGAL_DIA = (?:null|'\d{4}-\d{2}-\d{2}');", f"const LEGAL_DIA = '{d.isoformat()}';", 'LEGAL_DIA')]
    for f, pre, txt in (('privacidad.html', 'Versión del', es), ('terminos.html', 'Versión del', es), ('privacy.html', 'Version of', en), ('terms.html', 'Version of', en)):
        tareas.append((os.path.join(app, f), r'<p class="ver">' + re.escape(pre) + r' [^<]*(?:<span class="ph">[^<]*</span>)?</p>', f'<p class="ver">{pre} {txt}</p>', f'el pie «{pre} …»'))
    listos, malos = [], []
    for p, pat, nuevo, que in tareas:
        if not os.path.isfile(p):
            malos.append(f'{p}: no existe'); continue
        s = open(p, encoding='utf-8').read()
        s2, n = re.subn(pat, lambda m: nuevo, s)
        if n != 1:
            malos.append(f'{p}: {que} aparece {n} veces (tiene que ser 1)'); continue
        listos.append((p, s2))
    if malos:
        sys.exit('No escribí nada:\n  ' + '\n  '.join(malos))
    for p, s2 in listos:
        open(p, 'w', encoding='utf-8').write(s2)
    print(f'fecha {d.isoformat()}: «{es}» / «{en}» en', ', '.join(p for p, _ in listos))
    print('Falta: subir el caché de app/sw.js y correr pruebas/v8/fechalegal.py, pruebas/v8/legal.cjs y herramientas/armar_v8.py --comprobar')

main()
