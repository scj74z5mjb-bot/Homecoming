"""igual_color · v7.114 · spec 6bp.3 punto 8 y 6bp.1 regla 10: «Ninguna cifra cambia». Compara la app con la de antes del color (2cad764c).

Regla 12: la escribió quien no construyó el color. Usa lo de v7113/igual7112.py (los mismos estados fijos y al azar, las mismas lecturas de números,
las 22 hojas, el CSV, el .ics, localStorage y lo guardado después de «Ya pagué» y de un pago extra) con otra referencia: 2cad764c SIN parches (la de
igual7112 llevaba reglas de 6bl; aquí no hay ninguna). Las dos páginas, en el mismo navegador, con el mismo estado, el mismo reloj y el mismo Math.random.

Lo único que puede ser distinto, y se comprueba exacto:
  · en lo guardado (localStorage al cargar, después de abrir hojas, después de tocar): el campo `color` de cada deuda, entero de 0 a 5 en la nueva (si hay
    deudas) y ausente en la vieja; sin él, el JSON es idéntico;
  · en el texto de la hoja de cada deuda (shHist): la fila «Color» con el nombre del color y «›», una sola vez, y en ninguna otra hoja ni pantalla;
  · en el diccionario: 8 claves nuevas por idioma (dcol_row, dcol_t, dcol_0 a dcol_5) y ninguna quitada ni cambiada.
  · app/: solo cambia index.html (sw.js idéntico, nada más).
Todo lo demás se compara letra por letra (números de plan(), simulate(), monthParts(), monthPayments(), freeCash(), etc.; Hoy, Deudas, Tu plata, Progreso
y Ajustes enteros; hojas; CSV; .ics). Cualquier otra diferencia, aunque sea ₡1, hace fallar la prueba.

Uso (desde pruebas/):  export CHROME=...;  IGUAL_N=60 python v7114/igual_color.py   (APP=carpeta-o-index.html para otra app; REF=otro commit)
Solo Chromium; no comprobado en iPhone ni en WebKit.
"""
import asyncio, json, os, random, re, shutil, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v7113'))
import igual7112 as I  # noqa: E402  (su main está protegido; solo se usan sus piezas)
from playwright.async_api import async_playwright  # noqa: E402

I.REF = os.environ.get('REF', '2cad764c')
APP_V = re.search(r"APP_V='([0-9.]+)'", open(I.HTML, encoding='utf-8').read()).group(1)
I.APP_V = I.APP_V_REF = APP_V
N = int(os.environ.get('IGUAL_N', '60'))
NUEVAS = ['dcol_0', 'dcol_1', 'dcol_2', 'dcol_3', 'dcol_4', 'dcol_5', 'dcol_row', 'dcol_t']
FILA = re.compile(r'\nColor\n(?:Azul|Naranja|Turquesa|Morado|Mostaza|Fucsia|Blue|Orange|Teal|Purple|Mustard|Fuchsia)\n›')
Q = r'\\"'   # una comilla escapada dentro de un texto guardado: barra y comilla
COLOR_JSON = re.compile('[,]' + '(?:' + Q + '|")color(?:' + Q + '|")' + r':([^,}\\\]"]*)|(?:' + Q + '|")color(?:' + Q + '|")' + r':([^,}\\\]"]*),')


def sin_color(s, cuenta):
    """Quita el campo `color` de cualquier JSON que la página muestre o guarde (plano o escapado dentro de otro texto) y cuenta cuántos valores eran enteros 0-5 y cuántos raros."""
    def f(m):
        v = m.group(1) if m.group(1) is not None else m.group(2)
        cuenta['bien' if re.fullmatch(r'[0-5]', v) else 'raro'] += 1
        return ''
    return COLOR_JSON.sub(f, s)


def normaliza(a, cuenta):
    """La lectura de la página nueva sin lo permitido: el campo color de lo guardado y la fila «Color» de la hoja de cada deuda."""
    for k, v in list(a.items()):
        if isinstance(v, str):
            a[k] = sin_color(v, cuenta)
    for g in ('tabs', 'hojas', 'wiz'):
        for k, v in list(a[g].items()):
            if isinstance(v, str):
                a[g][k] = sin_color(v, cuenta)
    for k, v in list(a['hojas'].items()):
        if isinstance(v, str) and FILA.search(v):
            if not k.startswith('shHist_') or len(FILA.findall(v)) != 1:
                cuenta['fila_en_otro_lado'].append(k)
            else:
                cuenta['filas_color'] += 1
            a['hojas'][k] = FILA.sub('', v)
    return a


def normaliza_acciones(A, cuenta):
    return [sin_color(x, cuenta) if isinstance(x, str) else x for x in A]


async def main():
    nuevo = open(I.HTML, 'rb').read()
    viejo = I.git('show', I.REF + ':app/index.html')
    rng = random.Random(I.SEMILLA)
    F = I.fijos(); nf = len(F)
    casos = list(F)
    for i in range(N):
        dia = I.DIAS[i % len(I.DIAS)]; con = (i % 4) != 3
        casos.append((f'azar{i}', I.azar(rng, dia, con), dia, con, False))
    F0 = F[0][1]
    cuenta = {'bien': 0, 'raro': 0, 'filas_color': 0, 'fila_en_otro_lado': []}
    R = {'resumen': 'igual_color', 'html': I.HTML, 'ref': I.REF, 'appv': APP_V, 'casos': 0, 'acciones': 0, 'hojas_leidas': 0, 'fallan': [],
         'vieja_con_color': 0, 'nueva_sin_color_en_estado_con_deudas': []}
    pantalla = None
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=I.CHROME)
        pgs = [await I.abrir(br, nuevo, False, 'nueva', F0), await I.abrir(br, viejo, True, 'vieja', F0)]
        dic = [json.loads(await pg.evaluate("()=>JSON.stringify({es:I18N.es,en:I18N.en})")) for pg in pgs]
        R['diccionario'] = I.revisar_diccionario(*dic)
        R['ok_diccionario'] = all(R['diccionario'].get(lg) == {'nuevas': NUEVAS, 'quitadas': [], 'cambiadas': []} for lg in ('es', 'en'))
        nv = I.git('show', 'HEAD:app/sw.js') if I.HTML == os.path.join(I.REPO, 'app', 'index.html') else open(os.path.join(os.path.dirname(I.HTML), 'sw.js'), 'rb').read()
        R['ok_sw_identico'] = nv == I.git('show', I.REF + ':app/sw.js')
        v, n = I.arbol(I.REF, 'app'), I.arbol('HEAD', 'app')
        R['app_cambia'] = sorted(k for k in set(v) | set(n) if v.get(k) != n.get(k))
        R['ok_solo_index'] = R['app_cambia'] == ['index.html'] if I.HTML == os.path.join(I.REPO, 'app', 'index.html') else True
        for k, (nom, st, dia, con, enorme) in enumerate(casos):
            R['casos'] += 1
            wiAmt = [300000, 150000.5 if con else 150000, 1000][k % 3]
            xAmt = [(k * 37 % 100) / 100, ([0, .5, .3, .7, .01] if con else [0, 1, 2, 7, 13])[k % 5]]
            a = await I.cargar_leer(pgs[0], st, dia, wiAmt, xAmt, F0, nom)
            b = await I.cargar_leer(pgs[1], st, dia, wiAmt, xAmt, F0, nom)
            R['hojas_leidas'] += len(a['hojas'])
            if ('\\"color\\"') in b['ls0']:
                R['vieja_con_color'] += 1
            tiene = await pgs[0].evaluate("()=>S.debts.length")
            normaliza(a, cuenta)
            dif, pant = I.comparar(a, b)
            if a['respaldo'] != {'bandera': 'undefined', 'SY': False} or b['respaldo'] != {'bandera': 'undefined', 'SY': False}:
                dif['respaldo_prendido'] = {'nueva': a['respaldo'], 'vieja': b['respaldo']}
            if a['appv'] != b['appv']:
                dif['appv'] = [a['appv'], b['appv']]
            if k < nf or k % I.ACC == 0:
                R['acciones'] += 1
                A = []
                ch = [k % 2, (k * 53 % 100) / 100, ([0, .5, .3, .7, .01] if con else [0, 1, 3])[k % (5 if con else 3)]]
                for pg in pgs:
                    await pg.evaluate(I.SEMBRAR)
                    A.append(await I.acciones(pg, ch))
                A[0] = normaliza_acciones(A[0], cuenta)
                if A[0] != A[1]:
                    dif['despues_de_tocar'] = I.primera_dif(A[0], A[1])
            if dif:
                R['fallan'].append({'caso': nom, 'dia': dia, 'que': dif})
                if pantalla is None and pant:
                    pantalla = {'caso': nom, **pant}
        await br.close()
    for d in I.TMP:
        shutil.rmtree(d, True)
    R['colores_enteros_0_a_5_vistos'] = cuenta['bien']; R['colores_raros'] = cuenta['raro']
    R['filas_color_vistas'] = cuenta['filas_color']; R['fila_en_otro_lado'] = cuenta['fila_en_otro_lado'][:5]
    R['errores_consola'] = I.ERRS[:10]
    R['ok_controles'] = cuenta['bien'] > 0 and cuenta['raro'] == 0 and cuenta['filas_color'] > 0 and not cuenta['fila_en_otro_lado'] and R['vieja_con_color'] == 0
    R['fallan_n'] = len(R['fallan']); R['fallan'] = R['fallan'][:8]; R['pantalla_del_primero'] = pantalla
    R['pasa'] = not R['fallan_n'] and not I.ERRS and R['ok_diccionario'] and R['ok_sw_identico'] and R['ok_solo_index'] and R['ok_controles']
    print(json.dumps(R, ensure_ascii=False, indent=1))
    assert R['pasa'], 'igual_color falla: %d estados distintos (el primero: %s); diccionario %s; controles %s; errores %d' % (
        R['fallan_n'], R['fallan'][0]['caso'] if R['fallan'] else '-', R['ok_diccionario'], R['ok_controles'], len(I.ERRS))


if __name__ == '__main__':
    asyncio.run(main())
