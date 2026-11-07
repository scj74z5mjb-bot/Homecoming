"""k002.py · v7.82.1, spec 6y.2 (K002 A): un pago que deja la deuda con menos de ₡1 (o $1) la deja en ₡0 y guarda los céntimos en `cero`. Usa assert.

Escrita por un agente que NO construye (regla 12), desde el texto de 6y.2 y la Revisión del 30 oct
(/mnt/project-files/revision/k002-k003-revision-2026-10-30.md, K002, columna A). No se leyó app/index.html para decidir lo esperado; de la app
solo se usan las funciones expuestas que ya usaba la sonda de Revisión (S, monthPayments, monthParts, simulate, planEndQ, ACH) y lo que ya existía
para llegar a cada pantalla. Datos inventados.

Reloj fijo: 2 oct 2026, 10:00 (Costa Rica); «el mes siguiente» es el 2 nov 2026 con el estado que la app guardó. Los pagos se anotan como una
persona: Hoy › «Ya pagué» (el monto que propone o uno escrito, el interés que propone, «Anotar el pago») o Hoy › «Anotar un pago extra» (la hoja
de «Me cayó plata extra», extraConfirm). «Deshacer» es Progreso › «Deshacer el último pago» › confirmar.

«Igual que con la deuda en ₡0» se mide con un GEMELO: el mismo estado con el saldo sin céntimos (₡10,000 o $1,000), pagado con los mismos toques.
El gemelo es el control: tiene que dar los stickers, no ir al calendario, etc. (claves control_*); si no, la prueba está mal, no la app.

Casos (SOLO=k2_040 corre uno; varios con comas):
  k2_040           Tarjeta A ₡10,000.40 (36 %, vence el 5), sola; «Ya pagué» con ₡10,300 escrito (6y.2: «₡10,000.40 pagando ₡10,300 con ₡300 de
                   interés»; el interés, el que propone, ₡300): saldo 0, el pago guarda `cero` = 0.40 (0 < cero < 1) y su capital y su interés son los que se escribieron (sus horas, las de la v7.82: mismo aviso); salen
                   los stickers debt1 y debtall; «Terminás» (Deudas y planEndQ), el calendario (.ics), «Tu mes» (±₡1) igual que el gemelo; Hoy sin «₡1»;
                   el 2 nov: «Pagos de este mes», «Tu mes», Hoy, «Terminás» y el calendario iguales al gemelo y sin fila ni pago de «₡1»;
                   «Deshacer» devuelve ₡10,000.40 exacto y quita los dos stickers.
                   v7.109 · spec 6bh.3 (K064, «Una deuda que termina este mes: su parte nunca baja de lo que falta para terminarla, redondeado
                   hacia arriba al colón»): la hoja ya no trae ₡10,300 sino ⌈10,000.40 + 300.01⌉ = ₡10,301 (se comprueba: propone_10301_6bh3), y
                   pagar eso deja ₡0.60 de más, que 6bh.3 b guarda como `red`, no como `cero`. Por eso el monto se escribe, como dice 6y.2.
  k2_060           ₡10,000.60 pagando ₡10,300 escrito (quedarían ₡0.60): lo mismo.
  k2_060_con_b     lo mismo con Préstamo B ₡50,000 (20 %, el 15) vivo: B sigue en el calendario; el 2 nov Hoy no pone «₡1 · Tarjeta A» y «Tu mes» dice
                   «Por pagar −₡50,834» (la Revisión decía ₡50,833; v7.109 · spec 6bh.3: B termina en noviembre con 50,000 + 833.33 = ₡50,833.33
                   y su parte «nunca baja de lo que falta para terminarla, redondeado hacia arriba al colón»; no hay otra que dé el colón, «el total
                   sube»); el sticker debtall NO sale (queda B) y debt1 sí.
  k2_dolares       Card A $1,000.60 pagando $1,030 escrito (quedarían $0.62): lo mismo, en dólares (menos de $1).
  k2_extra         «Anotar un pago extra» de ₡10,000 a Tarjeta A ₡10,000.40 (sola): saldo 0, `cero` 0.40, stickers; «Deshacer» exacto y los quita.
  k2_respaldo_malo un respaldo (el archivo de «Respaldo» de la app, con un pago) al que se le pone `cero` 0, −0.4, 1, 1.5, 2 o "0.4" no se restaura
                   (los datos de antes siguen); el mismo archivo con `cero` 0.4 o sin `cero` sí se restaura (controles).
  k2_guardado      (con F1 de la Revisión: ₡0.004 queda en 0 sin `cero` y el respaldo es válido; ₡0.40 con solo un «extra» queda en 0 con `cero`) un estado guardado con Tarjeta A en ₡0.40 y un pago normal del 2 oct queda en 0 al abrir, su último pago guarda `cero` 0.40 (el de
                   septiembre no) y sigue así al volver a abrir (una vez: no se duplica); lo mismo en dólares ($0.62); «Deshacer» ese pago devuelve
                   ₡10,000.40. Control: una deuda en ₡0.40 SIN pagos no cambia.

Dudas (el spec no lo dice; se eligió lo más razonable):
  1. «Me cayó plata extra»: en la app de hoy el botón de Hoy dice «Anotar un pago extra» (data-action=extra, extra-confirm); se supone que es la
     misma hoja que la Revisión llama así (extraConfirm).
  2. Los stickers se leen en ACH[].done() y en S.earned (como la sonda de Revisión), no en el álbum.
  3. «No va al calendario»: se descarga el .ics de los recordatorios y se leen sus SUMMARY; ninguno nombra la deuda. Si la app no descarga nada
     (sin deudas con saldo), cuenta como «no va», y tiene que pasar lo mismo con el gemelo.
  4. «Tu mes» el mes del pago se compara con el gemelo con ±₡1 por fila: la parte de la fila con céntimos puede redondear distinto (₡10,300.41).
  5. «Sus horas no cambian»: el aviso «Pago anotado. N horas a casa.» y el pago guardado (total, interés, pólizas, deuda, fecha) son iguales a los
     de la copia congelada de la v7.82 con los mismos toques (BASE_DIR).
  6. Respaldo: solo el archivo (Ajustes › restaurar, #restoreFile). Lo que llega de otro teléfono (okShared) no se prueba aquí. `null` no se
     prueba como malo (no está claro si cuenta como «sin cero»).
  7. Datos guardados: «algún pago normal» = un pago de «Ya pagué» (no `pre` ni extra). Que «Deshacer» devuelva ₡10,000.40 después del arreglo al
     abrir no lo dice 6y.2 en esas palabras; sale de «Deshacer devuelve el saldo con el capital más cero». Los stickers al abrir solo se informan.
  8. El estado del 2 nov se abre con el reloj nuevo; la app puede arreglar lo guardado al abrir (6y.2), y con el arreglo en la fuente no hay nada
     que arreglar.

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome MOTORES=chromium MOTOR=chromium
  APP_DIR=/ruta/a/app python v7821/k002.py      (sin APP_DIR: ../app; BASE_DIR: la copia congelada, por omisión /tmp/claude-0/s7821-base/app)
"""
import asyncio, copy, json, os, re, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _k as K  # noqa: E402
from _k import deuda, estado, pago  # noqa: E402

UNO = re.compile(r'[₡$]1(?![\d,.])')   # «₡1» o «$1» solo (no ₡10,300)
TMP = tempfile.mkdtemp(prefix='k002-')


def SOLA(bal):
    return estado([deuda('a', 'Tarjeta A', 'card', bal, 5000, 5, apr=36)])


def CON_B(bal):
    return estado([deuda('a', 'Tarjeta A', 'card', bal, 5000, 5, apr=36), deuda('b', 'Préstamo B', 'loan', 50000, 5000, 15, apr=20)])


def DOL(bal):
    return estado([deuda('a', 'Card A', 'card', bal, 50, 5, apr=36)], cur='$', budget=200, salary=2000, essentials=800)


# (estado con céntimos, saldo con céntimos, gemelo, nombre, monto escrito o None, otra deuda viva)
CASOS = {
    'k2_040': (SOLA(10000.40), 10000.40, SOLA(10000), 'Tarjeta A', 10300, None),   # v7.109 · 6bh.3: lo que propone es ₡10,301 (antes None)
    'k2_060': (SOLA(10000.60), 10000.60, SOLA(10000), 'Tarjeta A', 10300, None),
    'k2_060_con_b': (CON_B(10000.60), 10000.60, CON_B(10000), 'Tarjeta A', 10300, 'Préstamo B'),
    'k2_dolares': (DOL(1000.60), 1000.60, DOL(1000), 'Card A', 1030, None),
}


async def guardado(pg):
    return await pg.evaluate("(k)=>JSON.parse(localStorage.getItem(k))", K.KEY)


async def leer_mes(pg):
    """Lo que se mide en un mes: «Tu mes», Hoy, Deudas, el motor, el calendario, los stickers, la lista del mes."""
    o = {}
    tm = await K.tu_mes(pg); h = await K.hoy(pg)
    o['tu_mes'] = tm['deudas']; o['tu_mes_total'] = tm['total']; o['hoy_hasta'] = h['hasta']; o['hoy_foco'] = h['foco']
    o['deudas'] = await K.plan_deudas(pg)
    f = await pg.evaluate(K.FIRMA_JS)
    o['mp'] = [{k: x[k] for k in ('id', 'amount', 'paid', 'plan')} for x in f['mp']]; o['sim'] = f['sim']; o['fin'] = f['fin']
    o['calendario'] = await K.calendario(pg)
    o['stickers'] = await K.stickers(pg)
    o['lista'] = await K.lista_del_mes(pg)
    return o


def montos(filas):
    return [(re.sub(r'[−-]?\s*[₡$][\d,.]+', '', f).strip(), abs(K.dinero(f) or 0)) for f in filas]


def casi_iguales(a, b, tol=1):
    A, B = montos(a), montos(b)
    return len(A) == len(B) and all(x[0] == y[0] and abs(x[1] - y[1]) <= tol for x, y in zip(A, B))


def sin_nombre(cal, nombre):
    return cal is None or not any(nombre in s for s in cal)


async def una_corrida(b, est, nombre, monto, url=K.URL_APP, extra=None):
    """Paga en octubre, lee, guarda el estado, deshace y lee; después abre el estado guardado el 2 nov y lee."""
    o = {}
    ctx, pg, errs = await K.nueva(b, copy.deepcopy(est), url=url)
    if extra is None:
        o['pago_ui'] = await K.pagar_ui(pg, nombre, monto)
    else:
        o['pago_ui'] = await K.extra_ui(pg, extra, 'a')
    o['aviso'] = await pg.evaluate("()=>{const t=document.getElementById('toast');return t?t.innerText.replace(/\\s+/g,' ').trim():''}")
    S = await guardado(pg)
    o['saldo'] = [d['balance'] for d in S['debts'] if d['id'] == 'a'][0]
    pa = [p for p in S['payments'] if p['debt'] == 'a']
    o['pago'] = pa[-1] if pa else None
    o['oct'] = await leer_mes(pg)
    S = await guardado(pg)
    o['deshacer'] = await K.deshacer_ui(pg)
    o['tras_deshacer'] = {'saldo': [d['balance'] for d in (await guardado(pg))['debts'] if d['id'] == 'a'][0], 'stickers': await K.stickers(pg)}
    await ctx.close()
    ctx, pg, errs2 = await K.nueva(b, S, url=url, reloj=K.NOV2)
    o['nov'] = await leer_mes(pg)
    await ctx.close()
    o['errores'] = errs + errs2
    return o


def caso_pago(k):
    est, bal, gem, nombre, monto, otra = CASOS[k]

    async def fn(b):
        A = await una_corrida(b, est, nombre, monto)
        G = await una_corrida(b, gem, nombre, monto)
        o = {'app': {x: A[x] for x in A if x != 'errores'}, 'gemelo': {x: G[x] for x in G if x != 'errores'}, 'errores': A['errores'] + G['errores']}
        p = A['pago'] or {}
        resto = round(bal - (p.get('total', 0) - p.get('interest', 0) - p.get('ins', 0)), 4)
        o['info_resto_esperado'] = resto
        cero = p.get('cero')
        st_esp = {'debt1': True, 'debtall': otra is None}
        oks = {
            'saldo_0': A['saldo'] == 0,
            'cero_en_el_pago': isinstance(cero, (int, float)) and 0 < cero < 1 and abs(cero - resto) < 0.005,
            'stickers': {s: A['oct']['stickers'][s]['hecho'] for s in st_esp} == st_esp,
            'termina_igual_al_gemelo': A['oct']['deudas'] == G['oct']['deudas'] and A['oct']['fin'] == G['oct']['fin'] and A['oct']['sim'] == G['oct']['sim'],
            'calendario_sin_la_deuda': sin_nombre(A['oct']['calendario'], nombre) and A['oct']['calendario'] == G['oct']['calendario'],
            'tu_mes_como_el_gemelo': casi_iguales(A['oct']['tu_mes'], G['oct']['tu_mes']),
            'hoy_sin_1': not UNO.search(A['oct']['hoy_foco'] or ''),
            'nov_lista_igual': A['nov']['mp'] == G['nov']['mp'] and not any(x['id'] == 'a' for x in A['nov']['mp']),
            'nov_tu_mes_igual': A['nov']['tu_mes'] == G['nov']['tu_mes'] and A['nov']['tu_mes_total'] == G['nov']['tu_mes_total'],
            'nov_hoy_igual_sin_1': A['nov']['hoy_foco'] == G['nov']['hoy_foco'] and A['nov']['hoy_hasta'] == G['nov']['hoy_hasta'] and not UNO.search(A['nov']['hoy_foco'] or ''),
            'nov_termina_igual': A['nov']['deudas'] == G['nov']['deudas'] and A['nov']['fin'] == G['nov']['fin'],
            'nov_calendario_sin_la_deuda': sin_nombre(A['nov']['calendario'], nombre) and A['nov']['calendario'] == G['nov']['calendario'],
            'deshacer_exacto': A['deshacer'].get('confirmado') and abs(A['tras_deshacer']['saldo'] - bal) < 1e-6,
            'deshacer_quita_stickers': not any(v['hecho'] or v['ganado'] for v in A['tras_deshacer']['stickers'].values()),
        }
        if otra:
            oks['otra_sigue_en_el_calendario'] = bool(A['oct']['calendario']) and any(otra in s for s in A['oct']['calendario'])
        if k == 'k2_060_con_b':
            oks['nov_tu_mes_50834'] = A['nov']['tu_mes'] == ['Por pagar −₡50,834']   # v7.109 · 6bh.3 (antes 50,833, de la Revisión del 30 oct)
        if k == 'k2_040':   # v7.109 · 6bh.3: la que termina pide lo que falta hacia arriba: ⌈10,000.40 + 10,000.40 × 36 ÷ 1200 (300.01)⌉ = ₡10,301
            oks['propone_10301_6bh3'] = A['pago_ui'].get('propone') == '10,301'
        # controles: el gemelo hace lo que 6y.2 pide de «la deuda en ₡0»
        oks['control_gemelo_stickers'] = {s: G['oct']['stickers'][s]['hecho'] for s in st_esp} == st_esp
        oks['control_gemelo_calendario'] = sin_nombre(G['oct']['calendario'], nombre) and sin_nombre(G['nov']['calendario'], nombre)
        oks['control_gemelo_saldo_0'] = G['saldo'] == 0
        oks['control_preparado'] = A['pago_ui'].get('hoja_es_de_la_deuda') and G['pago_ui'].get('hoja_es_de_la_deuda')
        # el capital y las horas no cambian: el mismo pago y el mismo aviso que la v7.82 con los mismos toques
        if K.URL_BASE:
            ctx, pg, errs = await K.nueva(b, copy.deepcopy(est), url=K.URL_BASE)
            await K.pagar_ui(pg, nombre, monto)
            aviso_v = await pg.evaluate("()=>{const t=document.getElementById('toast');return t?t.innerText.replace(/\\s+/g,' ').trim():''}")
            pv = [x for x in (await guardado(pg))['payments'] if x['debt'] == 'a'][-1]
            await ctx.close()
            camp = ('debt', 'date', 'total', 'interest', 'ins')
            o['info_v782'] = {'aviso': aviso_v, 'pago': {c: pv.get(c) for c in camp}}
            oks['capital_y_horas_como_v782'] = {c: p.get(c) for c in camp} == {c: pv.get(c) for c in camp} and A['aviso'] == aviso_v
        else:
            oks['capital_y_horas_como_v782'] = False
        o['oks'] = oks
        o['ok'] = all(bool(v) for v in oks.values())
        return o
    return fn


async def k2_extra(b):
    A = await una_corrida(b, SOLA(10000.40), 'Tarjeta A', None, extra=10000)
    G = await una_corrida(b, SOLA(10000), 'Tarjeta A', None, extra=10000)
    o = {'app': {x: A[x] for x in A if x not in ('errores', 'nov')}, 'gemelo_stickers': G['oct']['stickers'], 'errores': A['errores'] + G['errores']}
    cero = (A['pago'] or {}).get('cero')
    o['oks'] = {
        'saldo_0': A['saldo'] == 0,
        'cero_en_el_pago': isinstance(cero, (int, float)) and abs(cero - 0.40) < 0.005,
        'stickers': all(A['oct']['stickers'][s]['hecho'] for s in ('debt1', 'debtall')),
        'calendario_sin_la_deuda': sin_nombre(A['oct']['calendario'], 'Tarjeta A'),
        'termina_igual_al_gemelo': A['oct']['deudas'] == G['oct']['deudas'] and A['oct']['fin'] == G['oct']['fin'],
        'nov_sin_fila': not any(x['id'] == 'a' for x in A['nov']['mp']) and not UNO.search(A['nov']['hoy_foco'] or ''),
        'deshacer_exacto': A['deshacer'].get('confirmado') and abs(A['tras_deshacer']['saldo'] - 10000.40) < 1e-6,
        'deshacer_quita_stickers': not any(v['hecho'] or v['ganado'] for v in A['tras_deshacer']['stickers'].values()),
        'control_gemelo_stickers': all(G['oct']['stickers'][s]['hecho'] for s in ('debt1', 'debtall')) and G['saldo'] == 0,
    }
    o['ok'] = all(bool(v) for v in o['oks'].values())
    return o


async def k2_respaldo_malo(b):
    o = {'intentos': {}}
    errs_all = []
    # el archivo: el respaldo que hace la app con Tarjeta A en 0 y su pago de octubre
    ctx, pg, errs = await K.nueva(b, estado([deuda('a', 'Tarjeta A', 'card', 0, 5000, 5, apr=36)], [pago('p1', 'a', '2026-10-02', 10300, 300)]))
    bk = await K.respaldo(pg)
    errs_all += errs
    await ctx.close()
    pk = [i for i, p in enumerate(bk.get('payments', [])) if p.get('id') == 'p1']
    o['info_respaldo_tiene_el_pago'] = bool(pk)
    antes = estado([deuda('z', 'Otra', 'card', 50000, 5000, 5)])
    valores = [('cero_0', 0), ('cero_negativo', -0.4), ('cero_1', 1), ('cero_1_5', 1.5), ('cero_2', 2), ('cero_texto', '0.4'),
               ('control_cero_bueno', 0.4), ('control_sin_cero', None)]
    oks = {}
    for nm, v in valores:
        d = copy.deepcopy(bk)
        if v is not None and pk:
            d['payments'][pk[0]]['cero'] = v
        f = os.path.join(TMP, nm + '.json')
        json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False)
        ctx, pg, errs = await K.nueva(b, copy.deepcopy(antes))
        await K.ir(pg, 'today')
        r = await K.restaurar(pg, f)
        S = await guardado(pg)
        vivo = await pg.evaluate("()=>({deudas:S.debts.map(d=>d.name),ceros:S.payments.filter(p=>'cero' in p).map(p=>p.cero)})")
        await ctx.close()
        errs_all += errs
        restauro = 'Tarjeta A' in vivo['deudas'] or 'Tarjeta A' in [x['name'] for x in S['debts']]
        o['intentos'][nm] = {'cero': v, 'restauro': restauro, 'deudas': vivo['deudas'], 'ceros': vivo['ceros'], **r}
        if nm.startswith('control'):
            oks[nm + '_se_restaura'] = restauro and 'Otra' not in vivo['deudas']
        else:
            oks[nm + '_no_se_restaura'] = not restauro and vivo['deudas'] == ['Otra'] and not vivo['ceros']
    oks['control_respaldo_tiene_el_pago'] = bool(pk)
    o['oks'] = oks
    o['errores'] = errs_all
    o['ok'] = all(oks.values())
    return o


async def k2_guardado(b):
    o = {}
    oks = {}
    errs_all = []
    sub = {
        'colones': (estado([deuda('a', 'Tarjeta A', 'card', 0.40, 5000, 5, apr=36)],
                           [pago('p0', 'a', '2026-09-05', 5000, 1000), pago('p1', 'a', '2026-10-02', 10300, 300)]), 0.40, 10000.40),
        'dolares': (estado([deuda('a', 'Card A', 'card', 0.62, 50, 5, apr=36)], [pago('p1', 'a', '2026-10-02', 1030, 30.02)],
                           cur='$', budget=200, salary=2000, essentials=800), 0.62, 1000.60),
    }
    for nm, (est, resto, original) in sub.items():
        ctx, pg, errs = await K.nueva(b, copy.deepcopy(est))
        vivo = await pg.evaluate("()=>({saldo:S.debts[0].balance,pagos:S.payments.map(p=>({id:p.id,cero:p.cero}))})")
        await K.esperar(pg, 300)
        await pg.reload(); await K.esperar(pg, 1000); await K.cerrar_avisos(pg)
        G = await guardado(pg)
        otra_vez = {'saldo': G['debts'][0]['balance'], 'pagos': [{'id': p['id'], 'cero': p.get('cero')} for p in G['payments']]}
        o[nm] = {'al_abrir': vivo, 'guardado_tras_volver_a_abrir': otra_vez, 'info_stickers': await K.stickers(pg)}
        ceros = {p['id']: p.get('cero') for p in vivo['pagos']}
        ultimo = est['payments'][-1]['id']
        oks[nm + '_saldo_0_al_abrir'] = vivo['saldo'] == 0
        oks[nm + '_ultimo_pago_guarda_cero'] = isinstance(ceros.get(ultimo), (int, float)) and abs(ceros[ultimo] - resto) < 0.005 and \
            all(v is None for k, v in ceros.items() if k != ultimo)
        oks[nm + '_sigue_igual_al_volver_a_abrir'] = otra_vez['saldo'] == 0 and \
            [p['cero'] for p in otra_vez['pagos']] == [p['cero'] for p in vivo['pagos']]
        if nm == 'colones':
            o[nm]['deshacer'] = await K.deshacer_ui(pg)
            s = (await guardado(pg))['debts'][0]['balance']
            o[nm]['saldo_tras_deshacer'] = s
            oks[nm + '_deshacer_exacto'] = abs(s - original) < 1e-6
        errs_all += errs
        await ctx.close()
    # F1 de la Revisión de la v7.82.1 (30 oct): ₡0.004 (los céntimos redondean a 0) queda en 0 sin `cero`, y el respaldo sigue siendo válido;
    # ₡0.40 con solo un pago «extra» también queda en 0 y ese pago guarda `cero` 0.40 (spec 6y.2: «con algún pago (normal o extra)»)
    for nm, est, want in (('milesima', estado([deuda('a', 'Tarjeta A', 'card', 0.004, 5000, 5, apr=36)], [pago('p1', 'a', '2026-10-02', 10300, 300)]), None),
                          ('solo_extra', estado([deuda('a', 'Tarjeta A', 'card', 0.40, 5000, 5, apr=36)], [dict(pago('p1', 'a', '2026-10-02', 10000), extra=True)]), 0.40)):
        ctx, pg, errs = await K.nueva(b, copy.deepcopy(est))
        v = await pg.evaluate("()=>({saldo:S.debts[0].balance,ceros:S.payments.map(p=>p.cero===undefined?null:p.cero),okShared:okShared(JSON.parse(JSON.stringify(S))),okFile:okFile(JSON.parse(JSON.stringify(S)))})")
        o[nm] = v
        oks[nm + '_saldo_0_al_abrir'] = v['saldo'] == 0
        oks[nm + '_cero_como_dice_6y2'] = (v['ceros'] == [None]) if want is None else (len(v['ceros']) == 1 and isinstance(v['ceros'][0], (int, float)) and abs(v['ceros'][0] - want) < 0.005)
        oks[nm + '_respaldo_valido'] = bool(v['okShared']) and bool(v['okFile'])
        errs_all += errs
        await ctx.close()
    # control: en ₡0.40 sin pagos no cambia
    ctx, pg, errs = await K.nueva(b, estado([deuda('a', 'Tarjeta A', 'card', 0.40, 5000, 5, apr=36)]))
    s = await pg.evaluate("()=>S.debts[0].balance")
    o['control_sin_pagos'] = s
    oks['control_sin_pagos_no_cambia'] = abs(s - 0.40) < 1e-9
    errs_all += errs
    await ctx.close()
    o['oks'] = oks
    o['errores'] = errs_all
    o['ok'] = all(oks.values())
    return o


def todos():
    return [(k, caso_pago(k)) for k in CASOS] + [('k2_extra', k2_extra), ('k2_respaldo_malo', k2_respaldo_malo), ('k2_guardado', k2_guardado)]


if __name__ == '__main__':
    asyncio.run(K.correr(todos(), 'k002'))
