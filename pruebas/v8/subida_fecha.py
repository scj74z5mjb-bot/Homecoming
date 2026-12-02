"""P194, control del día de la subida (Revisión 3, 1 dic, hallazgo 3): que la beta no salga con «[fecha]».
Se corre ese día con DIA_DE_SUBIDA=1, después de herramientas/fecha_legal.py AAAA-MM-DD y antes de subir el caché (K156), junto a P137. Hasta ese día FALLA a propósito.
Mide, sobre la carpeta de la app (APPDIR, por defecto app/ de la rama):
  dia      `const LEGAL_DIA = 'AAAA-MM-DD';` una vez en index.html y la misma en v8/js/51-legal.js (la fuente de la capa)
  capa     herramientas/armar_v8.py --comprobar sale con 0
  paginas  privacidad.html, terminos.html, privacy.html y terms.html, abiertas en Chromium: ningún «[fecha]» ni «[date]» a la vista y el pie es la
           fecha de LEGAL_DIA escrita según el idioma («Versión del 4 de diciembre de 2026» / «Version of December 4, 2026»)
  hoja     la hoja «Privacidad y términos» en español y en inglés dice esa fecha, sin «[fecha]»
  hoy      (Revisión 3, tercera vuelta, hallazgo 10; Wil: «La del día que sale la beta») con DIA_DE_SUBIDA=1, LEGAL_DIA es el día de hoy en
           Costa Rica (UTC−6). Sin esa perilla (cuarta vuelta, b: los días después de la subida), LEGAL_DIA es un día que no pasa de hoy: así la
           prueba no falla desde el día siguiente ni invita a correr la herramienta otra vez. HOY=AAAA-MM-DD cambia «hoy» solo para probar esta
           prueba; la salida lo dice. Sin fecha, los mensajes dicen «sin fecha» (hallazgo 14).
No se engaña con un rearmado: si la capa borra LEGAL_DIA, falla «dia» (la cuenta tiene que ser 1, no 0). Usa assert; solo Chromium.
Uso (desde pruebas/): CHROME=… python3 v8/subida_fecha.py
"""
import asyncio, datetime, os, re, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v7116'))
import _c116 as C  # noqa: E402

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
APP = os.environ.get('APPDIR') or os.path.join(RAIZ, 'app')
ES = 'enero,febrero,marzo,abril,mayo,junio,julio,agosto,setiembre,octubre,noviembre,diciembre'.split(',')
EN = 'January,February,March,April,May,June,July,August,September,October,November,December'.split(',')
PAT = r"const LEGAL_DIA = '(\d{4})-(\d{2})-(\d{2})';"


def leer(p):
    return open(p, encoding='utf-8').read() if os.path.isfile(p) else ''


async def main():
    fallas = []; n = 0
    def ok(c, m):
        nonlocal n; n += 1
        if not c: fallas.append(m)
    idx = leer(os.path.join(APP, 'index.html')); capa = leer(os.path.join(os.path.dirname(APP), 'v8', 'js', '51-legal.js'))
    mi, mc = re.findall(PAT, idx), re.findall(PAT, capa)
    ok(len(mi) == 1, f'dia: LEGAL_DIA con fecha aparece {len(mi)} veces en index.html (tiene que ser 1)')
    ok(len(mc) == 1 and mc == mi, f'dia: en v8/js/51-legal.js {mc}, en index.html {mi}')
    r = subprocess.run([sys.executable, os.path.join(os.path.dirname(APP), 'herramientas', 'armar_v8.py'), '--comprobar'], capture_output=True, text=True)
    ok(r.returncode == 0, f'capa: armar_v8.py --comprobar salió con {r.returncode}: {(r.stdout + r.stderr).strip()[-150:]}')
    hoy = os.environ.get('HOY') or datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-6))).date().isoformat()
    dia = '-'.join(mi[0]) if mi else None
    if os.environ.get('DIA_DE_SUBIDA') == '1':
        ok(dia == hoy, f'hoy: LEGAL_DIA es {dia or "sin fecha"} y hoy en Costa Rica es {hoy} (DIA_DE_SUBIDA=1)')
    else:
        ok(dia is not None and dia <= hoy, f'hoy: LEGAL_DIA es {dia or "sin fecha"}; tiene que ser un día que no pasa de hoy en Costa Rica ({hoy})')
    if mi:
        y, m, d = mi[0]; f_es, f_en = f'{int(d)} de {ES[int(m) - 1]} de {y}', f'{EN[int(m) - 1]} {int(d)}, {y}'
    else:
        f_es = f_en = 'sin fecha'
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        for f, pre, fe in (('privacidad.html', 'Versión del', f_es), ('terminos.html', 'Versión del', f_es), ('privacy.html', 'Version of', f_en), ('terms.html', 'Version of', f_en)):
            ctx = await b.new_context(); pg = await ctx.new_page(); await pg.goto('file://' + os.path.join(APP, f))
            txt = await pg.evaluate('()=>document.body.innerText'); ver = await pg.evaluate("()=>{const e=document.querySelector('p.ver');return e?e.innerText.trim():null}")
            ok('[fecha]' not in txt and '[date]' not in txt, f'paginas: {f} todavía muestra «[fecha]» o «[date]»')
            ok(ver == f'{pre} {fe}', f'paginas: el pie de {f} es «{ver}», quiero «{pre} {fe}»'); await ctx.close()
        for lang, pre, fe in (('es', 'Versión del', f_es), ('en', 'Version of', f_en)):
            ctx, pg, errs = await C.abrir(b, dict(C.estado([], []), lang=lang), lang=lang, carpeta=APP)
            await pg.evaluate("()=>{const x=document.createElement('button');x.dataset.action='lg-legal';document.body.appendChild(x);x.click();x.remove()}")
            await C.esperar(pg, 500)
            t = await pg.evaluate("()=>{const e=document.querySelector('.lg-ver');return e?e.textContent.trim():null}")
            ok(t == f'{pre} {fe}', f'hoja {lang}: «{t}», quiero «{pre} {fe}»'); ok(not errs, f'hoja {lang}: errores de consola {errs[:2]}'); await ctx.close()
        await b.close()
    print(f'subida_fecha: {n - len(fallas)} de {n}' + (' (DIA_DE_SUBIDA=1)' if os.environ.get('DIA_DE_SUBIDA') == '1' else '') + (f' (HOY={hoy} a mano)' if os.environ.get('HOY') else ''))
    for x in fallas: print('FALLA', x)
    assert not fallas, 'no se sube con la fecha sin poner'


asyncio.run(main())
