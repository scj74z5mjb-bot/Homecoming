"""igual_color · v7.114 · spec 6bp.3 punto 8 y 6bp.1 regla 10: «Ninguna cifra cambia». Compara la app con la de antes del color (2cad764c).

Regla 12: la escribió quien no construyó el color. Usa lo de v7113/igual7112.py (los mismos estados fijos y al azar, las mismas lecturas de números,
las 22 hojas, el CSV, el .ics, localStorage y lo guardado después de «Ya pagué» y de un pago extra) con otra referencia: 2cad764c SIN parches (la de
igual7112 llevaba reglas de 6bl; aquí no hay ninguna). Las dos páginas, en el mismo navegador, con el mismo estado, el mismo reloj y el mismo Math.random.

Lo único que puede ser distinto por el color, y se comprueba exacto (lo demás de la v7.114 está más abajo):
  · en lo guardado (localStorage al cargar, después de abrir hojas, después de tocar): el campo `color` de cada deuda, entero de 0 a 11 en la nueva (si hay
    deudas) y ausente en la vieja; sin él, el JSON es idéntico;
  · en el texto de la hoja de cada deuda (shHist): la fila «Color» con el nombre del color y «›», una sola vez, y en ninguna otra hoja ni pantalla;
  · en el diccionario: 14 claves nuevas por idioma (dcol_row, dcol_t, dcol_0 a dcol_11; spec 6bp.4, I2: 12 colores) y ninguna quitada ni cambiada.
  · control de la I2: en los estados fijos y al azar tiene que verse al menos un color de 6 a 11 guardado (si no, la comparación no pasó por los colores nuevos).
  · app/: cambia index.html (y sw.js solo en el nombre del caché desde que la v7.114 lo subió; ver abajo).
v7.114 entera (puesta al día el 11 nov, con la integración): después de 2cad764c la app recibió además lo aprobado en 6bq, 6bo, 6bn.8 b, 6bn.9 (rótulo) y
6n.8 c. Cada permiso está en v7114/permitido7114.py con su sección del spec, y se comprueba exacto:
  · la referencia (2cad764c) lleva los parches de spec 6bq.5b 1 (M1: «Tus deudas» solo en lista), spec 6bq.5b 2 (M2: Hoy con 2 cajitas), spec 6bq.2 (L: sin deudas
    no hay «Tu próximo pago») y spec 6bn.8 b (el paso del aguinaldo después de los urgentes, y Hoy con el urgente arriba y el aguinaldo debajo; el JS es el de
    v7113/igual7113.py, escrito desde el spec; 2cad764c traía 6bn.8, «va primero»).
  · de la página nueva se leen aparte y se quitan «¿Te pagan el 30?» (spec 6bo.8 b) y la tarjeta «¿Ya pagaste?» (spec 6bo.1, 6bo.2, 6bo.4 regla 1, 6bo.9).
  · `dh_zero` con el espacio que no parte (spec 6n.8 c) y el día de pago en el borrador de la bienvenida (spec 6bo.8 a punto 5).
  · el diccionario: solo las claves de permitido7114.TEXTOS con el texto del spec (dcol_* 6bp.2 y 6bp.4; yp_* y pd30_q 6bo; ing_sug_left 6bn.9, que aquí
    cambia de «Lo que sobra»; dh_zero 6n.8 c). `save_fail` en inglés NO se permite (spec 6bq.1: «el inglés va con foto para su sí»).
  · app/: cambian index.html y sw.js, y en sw.js solo el nombre del caché (homecoming-v7.114, regla 3 de CLAUDE.md).
  · control: contra la referencia SIN los parches de 6bq (uno de cada IGUAL_CTRL6BQ estados), Deudas y Hoy tienen que dar distinto.
v7.115 (puesta al día el 12 nov): la app dice APP_V 7.115 y el caché es homecoming-v7.115 (regla 3 de CLAUDE.md). Lo que la v7.115 puede tener distinto:
  · spec 6bt.1 (V-1, Wilmer eligió R2 el 12 nov 17:12:16Z; el inglés, 18:56:09Z): la clave nueva `paid_on_m`, «pagado el {day} {month}» / «paid on {month} {day}»,
    letra por letra en los dos idiomas (entra en P.TEXTOS solo para esta prueba). En pantalla, una fila pagada con un pago de otro mes dice el mes
    («pagado el 15 nov.»); la referencia dice «pagado el 15». Aquí NO se permite esa diferencia de pantalla: si un estado la muestra, la prueba falla y lo nombra
    (los estados fijos y al azar de hoy no la muestran; la mide su propia prueba, spec 6bt.3).
  · spec 6bs.4 punto 3 y 6bs.8 (B2): solo cambian el saldo, la línea «Termina en» y la etiqueta del campo cuando se CAMBIA la cuota en el formulario; esta
    prueba abre «Cambiar» sin tocar la cuota («Si la cuota no cambia, es lo mismo de antes»), así que no se permite nada.
  · spec 6br.1, 6br.2 y 6bq.3 (los logros y el aviso de abajo con una hoja abierta; «Al día» al deshacer un adelanto): no cambian ninguna cifra ni texto de
    los que aquí se leen; no se permite nada.
v7.116 (puesta al día el 14 nov): APP_V 7.116 y caché homecoming-v7.116 (regla 3 de CLAUDE.md, commit 09759673). Lo que la v7.116 puede tener distinto
  está en v7116/permitido7116.py, cada permiso con su sección del spec: los parches de la referencia de 6bx.2 (nombres de los ejemplos), 6bz.2 («pagado el …»
  en las filas), 6bu.8 (la fila con dueMin), 6bw.4 («Pagadas ✓»), 6bu.9 (wz_budget_all en el paso 2), 6bu.17 (menos de ₡1 no se anota), 6bu.21 a 6bu.23 (¿Y si…?), 6bv.2 («Lo de más va a» con more0) y 6bx.4 (Ajustes no abre en
  la bienvenida); `achWait` en lo guardado (6bx.5 c); y las claves nuevas o cambiadas del diccionario (6bu.11, 6cc.3, 6bw.4) con el texto del spec.
  IGUAL116_SIN=parche deja uno fuera (la prueba tiene que fallar).
  spec 6bu.9 con 116-Q56, Q57 y Q58 (16 nov, permitido7116 F): el aviso del paso 2 se comprueba como en igual7112 (en la pantalla de la nueva, y la nueva
  sin aviso se compara con la referencia sin el parche 6bu9_todo).
  Cualquier otra versión (APP_V fuera de VERSIONES) hace fallar la prueba. FALLAS=archivo guarda TODOS los estados distintos (la salida trae solo 8).
Todo lo demás se compara letra por letra (números de plan(), simulate(), monthParts(), monthPayments(), freeCash(), etc.; Hoy, Deudas, Tu plata, Progreso
y Ajustes enteros; hojas; CSV; .ics). Cualquier otra diferencia, aunque sea ₡1, hace fallar la prueba.

Uso (desde pruebas/):  export CHROME=...;  IGUAL_N=60 python v7114/igual_color.py   (APP=carpeta-o-index.html para otra app; REF=otro commit)
Solo Chromium; no comprobado en iPhone ni en WebKit.
"""
import asyncio, json, os, random, re, shutil, sys
import copy

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v7113'))
import igual7112 as I  # noqa: E402  (su main está protegido; solo se usan sus piezas)
import igual7113 as I13  # noqa: E402  (el parche de spec 6bn.8 b, escrito desde el spec)
import permitido7114 as P  # noqa: E402  (lo aprobado en 6bq, 6bp, 6bo y 6n.8 c, con su sección del spec)
sys.path.insert(0, os.path.join(AQUI, '..', 'v7116'))
import permitido7116 as Q  # noqa: E402  (lo aprobado en la v7.116, con su sección del spec)
from playwright.async_api import async_playwright  # noqa: E402

I.REF = os.environ.get('REF', '2cad764c')
APP_V = re.search(r"APP_V='([0-9.]+)'", open(I.HTML, encoding='utf-8').read()).group(1)
APP_V_REF = re.search(r"APP_V='([0-9.]+)'", I.git('show', I.REF + ':app/index.html').decode('utf-8')).group(1)   # 2cad764c dice 7.113; la app, 7.114 (regla 3)
I.APP_V, I.APP_V_REF = APP_V, APP_V_REF
CTRL6BQ = int(os.environ.get('IGUAL_CTRL6BQ', '8'))
# spec 6bn.8 b sobre 2cad764c (que traía 6bn.8, «va primero»: L.unshift): el paso del aguinaldo va después de los urgentes; Hoy pinta el urgente y el aguinaldo
S_VIEJO_68 = "L.unshift({k:'agui',"
N = int(os.environ.get('IGUAL_N', '60'))
VERSIONES = ('7.113', '7.114', '7.115', '7.116')   # 7.115 y 7.116: regla 3 de CLAUDE.md (cada versión sube el caché y APP_V)
# spec 6bt.1 (v7.115, V-1): la única clave nueva del diccionario después de la v7.114, con el texto del spec en español y en inglés
P.TEXTOS = dict(P.TEXTOS, paid_on_m=('pagado el {day} {month}', 'paid on {month} {day}', '6bt.1'))
P.TEXTOS = dict(P.TEXTOS, **Q.TEXTOS)   # v7.116 · spec 6bu.11, 6cc.3 (116-Q53) y 6bw.4: las claves nuevas o cambiadas, con el texto del spec
NUEVAS = sorted(['dcol_%d' % i for i in range(12)] + ['dcol_row', 'dcol_t'])   # spec 6bp.4 regla 1: 12 colores
# la fila «Color», el campo `color` y lo demás permitido se quitan y se cuentan en v7114/permitido7114.py (normaliza)


def muchas():
    """I2 (spec 6bp.4): estados fijos con 7, 8, 13 y 25 deudas, para que la comparación pase por los colores 6 a 11 y por el anillo con «Otras».
    Los estados de igual7112 tienen 4 deudas o menos: sin estos, ningún color de los nuevos entra en la comparación."""
    out = []
    for n, lang in ((7, 'es'), (8, 'es'), (8, 'en'), (13, 'es'), (25, 'en')):
        tipo = lambda i: 'cuotas' if i % 3 == 2 and i % 5 else ('loan' if i % 3 == 1 else 'card')
        ds = [I.deuda(f'm{i}', f'Deuda {i + 1}', tipo(i), 150000 + 37000.5 * ((i * 7) % n), 9000 + 500 * (i % 4), 1 + (i * 3) % 28, (18, 30, 42)[i % 3],
                      **({'n': 6 + i} if tipo(i) == 'cuotas' else {})) for i in range(n)]
        ps = [I.pago(f'k{i}', f'm{i}', '2026-10-%02d' % (2 + i % 20), 9000 + 500 * (i % 4), interest=(0 if tipo(i) == 'cuotas' else 1200.25)) for i in range(0, n, 2)]
        out.append((f'muchas_{n}_{lang}', I.base(ds, ps, sum(d['min'] for d in ds) + 25000, lang=lang), '2026-10-28', True, False))
    return out


async def main():
    nuevo = open(I.HTML, 'rb').read()
    vs = I.git('show', I.REF + ':app/index.html').decode('utf-8')
    assert vs.count(S_VIEJO_68) == 1 and vs.count(I13.H_VIEJO) == 1, 'la referencia no tiene el paso del aguinaldo como se esperaba'
    v68 = vs.replace(S_VIEJO_68, I13.S_SPEC).replace(I13.H_VIEJO, I13.H_SPEC)   # spec 6bn.8 b
    v68_sin6bu9 = Q.parchear(v68, sin=Q.sin_env() | {'6bu9_todo'})   # v7.116 · spec 6bu.9 (116-Q56, Q57, Q58): lo que se ve sin el aviso (permitido7116, F)
    v68 = Q.parchear(v68)   # v7.116 · spec 6bx.2, 6bz.2, 6bu.8, 6bw.4, 6bu.9, 6bu.17, 6bu.21 a 6bu.23, 6bv.2 y 6bx.4 (v7116/permitido7116.py)
    viejo = P.parchear_ref(v68).encode('utf-8')   # spec 6bq.5b 1 y 2, 6bq.2
    viejo_sin6bq = v68.encode('utf-8')   # el control: sin los parches de 6bq
    rng = random.Random(I.SEMILLA)
    F = I.fijos() + muchas(); nf = len(F)
    casos = list(F)
    for i in range(N):
        dia = I.DIAS[i % len(I.DIAS)]; con = (i % 4) != 3
        casos.append((f'azar{i}', I.azar(rng, dia, con), dia, con, False))
    F0 = F[0][1]
    if os.environ.get('SOLO'):   # depurar: solo los casos cuyo nombre empieza así (los controles pueden fallar)
        casos = [c for c in casos if c[0].startswith(tuple(os.environ['SOLO'].split(',')))]; nf = len([c for c in casos if not c[0].startswith('azar')])
    cuenta = P.cuenta_nueva()
    CQ = Q.cuenta_nueva()   # v7.116 · spec 6bx.5 c: achWait
    CP = Q.cuenta_p2()   # v7.116 · spec 6bu.9 con 116-Q56, Q57 y Q58: el aviso del paso 2 (I.LEER ya lo lee, permitido7116 F)
    R = {'resumen': 'igual_color', 'html': I.HTML, 'ref': I.REF, 'appv': APP_V, 'casos': 0, 'acciones': 0, 'hojas_leidas': 0, 'fallan': [],
         'vieja_con_color': 0, 'nueva_sin_color_en_estado_con_deudas': [],
         'control_6bq_n': 0, 'control_6bq_deudas': 0, 'control_6bq_hoy': 0, 'control_6bq2': 0}
    pantalla = None
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=I.CHROME)
        pgs = [await I.abrir(br, nuevo, False, 'nueva', F0), await I.abrir(br, viejo, True, 'vieja', F0)]
        pg_sin6bq = await I.abrir(br, viejo_sin6bq, True, 'vieja sin 6bq', F0)
        pg_sin6bu9 = await I.abrir(br, P.parchear_ref(v68_sin6bu9).encode('utf-8'), True, 'vieja sin 6bu9_todo', F0)   # permitido7116, F
        pg_medir = await I.abrir(br, nuevo, False, 'nueva (medir el aviso del paso 2)', F0)   # permitido7116, F
        dic = [json.loads(await pg.evaluate("()=>JSON.stringify({es:I18N.es,en:I18N.en})")) for pg in pgs]
        R['diccionario'] = I.revisar_diccionario(*dic)   # lo que cambió (para leerlo)
        # v7.114: solo las claves de permitido7114.TEXTOS con el texto del spec en los dos idiomas (entre ellas las 14 dcol_* de 6bp.2 y 6bp.4); save_fail en inglés no
        R['diccionario_malo'] = P.revisar_diccionario(*dic)
        R['ok_diccionario'] = R['diccionario_malo'] == {} and all(k in dic[0][lg] and k not in dic[1][lg] for lg in ('es', 'en') for k in NUEVAS)
        nv = I.git('show', 'HEAD:app/sw.js') if I.HTML == os.path.join(I.REPO, 'app', 'index.html') else open(os.path.join(os.path.dirname(I.HTML), 'sw.js'), 'rb').read()
        vj = I.git('show', I.REF + ':app/sw.js')
        # regla 3 de CLAUDE.md: la v7.114 y la v7.115 suben el caché; en sw.js cambia solo esa palabra (homecoming-v + APP_V)
        R['ok_sw_identico'] = APP_V in VERSIONES and (nv == vj or (vj.count(b'homecoming-v' + APP_V_REF.encode()) == 1 and nv == vj.replace(b'homecoming-v' + APP_V_REF.encode(), b'homecoming-v' + APP_V.encode())))
        v, n = I.arbol(I.REF, 'app'), I.arbol('HEAD', 'app')
        R['app_cambia'] = sorted(k for k in set(v) | set(n) if v.get(k) != n.get(k))
        R['ok_solo_index'] = R['app_cambia'] in (['index.html'], ['index.html', 'sw.js']) if I.HTML == os.path.join(I.REPO, 'app', 'index.html') else True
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
            Q.normaliza(a, CQ)   # v7.116 · spec 6bx.5 c: achWait se quita de lo guardado de la nueva y se revisa
            P.normaliza(a, cuenta); P.normaliza_ref(b)   # v7.114 · lo permitido (permitido7114, C): se quita de la nueva y se cuenta
            a6, b6 = copy.deepcopy(a), copy.deepcopy(b)
            c9 = P.normaliza_ref(await I.cargar_leer(pg_sin6bu9, st, dia, wiAmt, xAmt, F0, nom)) if Q.p2_ref_si_nueva_no(a, b) else None
            Q.quitar_aviso_p2(a6, b6, c9, CP)   # v7.116 · spec 6bu.9 (116-Q56, Q57, Q58): el renglón wz_budget_all se revisa aparte, abajo
            m6 = P.permitir_6bs(a6, b6, cuenta)   # v7.114 · spec 6bs (N3, N4 y N5): las compras a cuotas de las tres clases se comprueban contra el spec y se tapan en copias
            dif, pant = I.comparar(a6, b6)
            if m6: dif['cuotas_6bs'] = m6
            mn = P.revisar_nuevo(a, cuenta)   # v7.114 · spec 6bo.8 b y 6bo.9: las tarjetas que se quitaron, contra el spec
            if mn: dif['tarjetas_6bo'] = mn
            if k % CTRL6BQ == 0 or nom == 'sin_deudas_ni_pagos':   # el control de 6bq: sin los parches tiene que dar distinto
                R['control_6bq_n'] += 1
                c = P.normaliza_ref(await I.cargar_leer(pg_sin6bq, st, dia, wiAmt, xAmt, F0, nom))
                dc, _ = I.comparar(a, c)
                if 'tab_debts' in dc: R['control_6bq_deudas'] += 1
                if 'tab_today' in dc: R['control_6bq_hoy'] += 1
                if nom == 'sin_deudas_ni_pagos' and 'tab_today' in dc and 'Tu próximo pago' in dc['tab_today']['v7112']: R['control_6bq2'] += 1
            if a['respaldo'] != {'bandera': 'undefined', 'SY': False} or b['respaldo'] != {'bandera': 'undefined', 'SY': False}:
                dif['respaldo_prendido'] = {'nueva': a['respaldo'], 'vieja': b['respaldo']}
            if a['appv'] != APP_V or b['appv'] != APP_V_REF or APP_V not in VERSIONES:
                dif['appv'] = [a['appv'], b['appv']]
            if k < nf or k % I.ACC == 0:
                R['acciones'] += 1
                A = []
                ch = [k % 2, (k * 53 % 100) / 100, ([0, .5, .3, .7, .01] if con else [0, 1, 3])[k % (5 if con else 3)]]
                for pg in pgs:
                    await pg.evaluate(I.SEMBRAR)
                    A.append(await I.acciones(pg, ch))
                A[0] = P.normaliza_acciones(Q.normaliza_acciones(A[0], CQ), cuenta); A[1] = P.normaliza_acciones_ref(A[1])   # v7.116 · 6bx.5 c (achWait)
                m6a = P.permitir_6bs_acciones(A[0], A[1], cuenta)   # v7.114 · spec 6bs.1 punto 6: la tarjeta de Hoy después de tocar
                if m6a: dif['cuotas_6bs_despues_de_tocar'] = m6a
                if A[0] != A[1]:
                    dif['despues_de_tocar'] = I.primera_dif(A[0], A[1])
            # v7.116 · spec 6bu.9 con 116-Q56, 116-Q57 y 116-Q58 (permitido7116, F): el aviso del paso 2 contra la regla, medida en la pantalla de la nueva
            await I.cargar(pg_medir, st, dia, F0)
            if nom in I.POST: await pg_medir.evaluate("(v)=>{S.debts[0].balance=v;}", I.POST[nom])
            mp2 = Q.revisar_p2(a, b, await Q.medir_p2(pg_medir, a), CP, nom)
            if mp2: dif['aviso_p2_6bu9'] = mp2
            if dif:
                R['fallan'].append({'caso': nom, 'dia': dia, 'que': dif})
                if pantalla is None and pant:
                    pantalla = {'caso': nom, **pant}
        await br.close()
    for d in I.TMP:
        shutil.rmtree(d, True)
    R['colores_enteros_0_a_11_vistos'] = cuenta['color_bien']; R['colores_de_6_a_11_vistos'] = cuenta['color_6_a_11']; R['colores_raros'] = cuenta['color_raro']
    R['permitido_v7114'] = {k: (v[:5] if isinstance(v, list) else v) for k, v in cuenta.items()}
    R['permitido_v7116'] = {'achWait': {k: (v[:5] if isinstance(v, list) else v) for k, v in CQ.items()}, 'parches_fuera': sorted(Q.sin_env())}
    R['filas_color_vistas'] = cuenta['filas_color']; R['fila_en_otro_lado'] = cuenta['fila_en_otro_lado'][:5]
    R['errores_consola'] = I.ERRS[:10]
    R['ok_controles'] = (cuenta['color_bien'] > 0 and cuenta['color_6_a_11'] > 0 and cuenta['color_raro'] == 0 and cuenta['filas_color'] > 0 and not cuenta['fila_en_otro_lado']
                         and R['vieja_con_color'] == 0 and cuenta['pd30'] > 0 and cuenta['yp'] > 0 and cuenta['yp_filas_mes'] > 0 and cuenta['cero_nbsp'] > 0
                         and R['control_6bq_deudas'] > 0 and R['control_6bq_hoy'] > 0 and R['control_6bq2'] > 0
                         and Q.ok_cuenta(CQ) and Q.ok_p2(CP))   # v7.116 · 6bu.9: el aviso del paso 2 nunca contra la regla, y visto saliendo y no saliendo
    R['aviso_p2'] = {k: (v if not isinstance(v, list) else len(v)) for k, v in CP.items()}   # v7.116 · spec 6bu.9 (116-Q56, Q57, Q58); antes: achWait visto con algo adentro y nunca raro
    if os.environ.get('FALLAS'):   # todos los estados distintos, para leerlos uno por uno (la salida trae solo los 8 primeros)
        json.dump({'fallan': R['fallan'], 'errores': I.ERRS}, open(os.environ['FALLAS'], 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=str)
    R['fallan_n'] = len(R['fallan']); R['fallan'] = R['fallan'][:8]; R['pantalla_del_primero'] = pantalla
    R['pasa'] = not R['fallan_n'] and not I.ERRS and R['ok_diccionario'] and R['ok_sw_identico'] and R['ok_solo_index'] and R['ok_controles']
    print(json.dumps(R, ensure_ascii=False, indent=1))
    assert R['pasa'], 'igual_color falla: %d estados distintos (el primero: %s); diccionario %s; controles %s; errores %d' % (
        R['fallan_n'], R['fallan'][0]['caso'] if R['fallan'] else '-', 'bien' if R['ok_diccionario'] else 'MAL: ' + json.dumps(R['diccionario_malo'], ensure_ascii=False), R['ok_controles'], len(I.ERRS))


if __name__ == '__main__':
    asyncio.run(main())
