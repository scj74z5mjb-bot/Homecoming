"""P194 (Wil 23 nov 20:53:12Z, «La del día que sale la beta»; spec 6v8.10, lg_ver): pone la fecha de la política y los términos el día que sale la beta.

Uso (desde la raíz del repo): python3 herramientas/fecha_legal.py AAAA-MM-DD [carpeta de la app, por defecto app]
- app/index.html: LEGAL_DIA = 'AAAA-MM-DD' (la hoja la escribe con date_long del idioma de la app).
- privacidad.html y terminos.html: «Versión del 1 de diciembre de 2026»; privacy.html y terms.html: «Version of December 1, 2026».
  Los meses son los de month_names de la app (español con «setiembre»). Se puede correr otra vez con otra fecha.
Después hay que subir el caché de app/sw.js (regla 3) y correr pruebas/v8/fechalegal.py y pruebas/v8/legal.cjs.
"""
import datetime, os, re, sys

ES = 'enero,febrero,marzo,abril,mayo,junio,julio,agosto,setiembre,octubre,noviembre,diciembre'.split(',')
EN = 'January,February,March,April,May,June,July,August,September,October,November,December'.split(',')


def main():
    if len(sys.argv) < 2 or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', sys.argv[1]):
        sys.exit('uso: fecha_legal.py AAAA-MM-DD [carpeta]')
    d = datetime.date.fromisoformat(sys.argv[1]); app = sys.argv[2] if len(sys.argv) > 2 else 'app'
    es = f'{d.day} de {ES[d.month - 1]} de {d.year}'; en = f'{EN[d.month - 1]} {d.day}, {d.year}'
    cambios = []
    p = os.path.join(app, 'index.html'); s = open(p, encoding='utf-8').read()
    s2, n = re.subn(r"const LEGAL_DIA = (?:null|'\d{4}-\d{2}-\d{2}');", f"const LEGAL_DIA = '{d.isoformat()}';", s)
    if n != 1:
        sys.exit(f'{p}: LEGAL_DIA aparece {n} veces (tiene que ser 1)')
    open(p, 'w', encoding='utf-8').write(s2); cambios.append(p)
    for f, pre, txt in (('privacidad.html', 'Versión del', es), ('terminos.html', 'Versión del', es), ('privacy.html', 'Version of', en), ('terms.html', 'Version of', en)):
        p = os.path.join(app, f); s = open(p, encoding='utf-8').read()
        s2, n = re.subn(r'<p class="ver">' + re.escape(pre) + r' [^<]*(?:<span class="ph">[^<]*</span>)?</p>', f'<p class="ver">{pre} {txt}</p>', s)
        if n != 1:
            sys.exit(f'{p}: el pie «{pre} …» aparece {n} veces (tiene que ser 1)')
        open(p, 'w', encoding='utf-8').write(s2); cambios.append(p)
    print(f'fecha {d.isoformat()}: «{es}» / «{en}» en', ', '.join(cambios))
    print('Falta: subir el caché de app/sw.js y correr pruebas/v8/fechalegal.py y pruebas/v8/legal.cjs')


main()
