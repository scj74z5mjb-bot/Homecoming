"""K340 (2 dic) · v7109test.py punto 5 (spec 6bh.4), azar18 el 15 oct: las cuatro pantallas que la v8 cambió con regla escrita
(Hoy, Deudas, Tu plata y la hoja «Pagos de este mes»), contra la v7.108.

La comparación de texto de antes fallaba siempre en esas cuatro (la v8 las cambió: 6v8.1 filas 1, 26, 31, 35 y 38; 6bq.5b; 6bo.1; 6bz.2;
6v8.36; 6v8.45; 6v8.76; 6v8.86), así que ya no veía un cambio de cifra ahí. La Revisión de matemática lo midió con dos mutantes que daban
el mismo veredicto (revision/2026-12-02-k315/INFORME.md). Esto la reemplaza, con la medición de su `guiones/cifras_p5.py` (md5 5a3dc9e9):
las reglas y las listas de abajo son las de ese archivo, copiadas tal cual; la lógica es la misma, dentro de una función.
  A. Los montos en colones de cada pantalla, nueva contra base, con los cuatro números del punto 5 tapados: lo que sobra o falta tiene que
     estar en ESPERADO_MONTOS, con su regla.
  B. Cada renglón distinto (pegando cada «›» al renglón de antes; sin los que solo cambian de mayúscula o solo ganan o pierden el «›»)
     tiene que estar en ESPERADO_RENGLONES, con su regla.
  C. Las cifras nuevas que la base no tiene, calculadas aparte desde lo guardado: el porcentaje de Tu plata (6v8.1 fila 35 (3)), que Tu mes
     cuadre con la franja, y en Deudas cada fila (mínimo dueMin, tasa, día, saldo), «Debés en total» y el aviso de «Tu plan».
Las listas están escritas para azar18: en otro estado darían marcas que no son errores. Compara renglones y montos como conjuntos (no ve un
cambio de orden). Lee la mayúscula de innerText con text-transform, como Chromium. La tasa en la línea de Deudas con un plan que no cubre los
mínimos queda como la muestra la app: ningún voto nombra ese caso (cruce de Tablero, docs/tablero/2026-12-02-k315-tasa-cruce.md).
"""
import math, re
from collections import Counter
from decimal import Decimal, ROUND_HALF_UP

# ---- reglas (citas del spec en d645c6f2) ----
R_ROT = 'rótulo en mayúscula por CSS (6v8.1 fila 1, que remite a v8/maqueta/SISTEMA.md; ahí, línea 35: «rótulo: la única voz en mayúscula»; el diccionario no cambia)'
R_AYUDA = '6v8.2 y 6v8.6: «¿Cómo funciona esta pantalla? ›» pasa al «?» de la barra (6v8.1 fila 6)'
R_ANOTAR = '6v8.6 y 6v8.1 fila 26: «Anotar un pago extra» de Hoy y «Anotar a mano ›» de Tu plata salen de la vista; se llega por «Anotar» de la barra'
R_F35_BG = '6v8.1 fila 35 (1): el bloque «Lo básico hasta tu día de pago» (#bgCard) sale de la pantalla, escondido'
R_F35_TOT = '6v8.1 fila 35 (1): la última fila de «Tu mes», «Lo que te queda» (#mnTot), sale; el número ya está en la franja'
R_F35_ROT = '6v8.1 fila 35 (4 a): rótulo nuevo `tp_rot` «% de lo que te llega» (en mayúscula por CSS)'
R_F35_PCT = '6v8.1 fila 35 (3): porcentaje de cada fila de «Tu mes» (cifra nueva; se calcula aparte, parte C)'
R_SINPRO = '6v8.45 punto 3: sale la fila «Presupuesto PRO · Activo ›»'
R_DIA = '6v8.36: `day_sub` pasa de «del mes, parejo» a «repartido en todo el mes»'
R_TOCABA_HOY = '6v8.1 fila 38 punto 2 (Wil 16 nov 21:33:54Z, 3:33 p. m. de Costa Rica): `focus_body_late` «Tocaba pagar el {date}.» con el día ya pasado'
R_TOCABA = '6v8.86 punto 2 (T1, K151; Wil 25 nov 14:34:08Z, 8:34 a. m. de Costa Rica): `due_past` «tocaba pagar el {day}» con el día ya pasado'
R_CAJITAS = '6bq.5b 2 (M2): Hoy sin las cajitas «Ahorro de emergencia» y «Cuánto del camino llevás» (la prueba ya las aparta; siguen en Progreso)'
R_YAPAGASTE = '6bo.1: la tarjeta «¿Ya pagaste?» (la prueba ya la aparta y compara sus montos con las filas sin pagar)'
R_M1 = '6bq.5b 1 (M1): Deudas sin «% pagado» ni «Ver todas en lista» (la prueba ya lo pide)'
R_F31 = '6v8.1 fila 31: sale «Tus deudas» y su título; «Tu plan» arriba; «+ Agregar una deuda» al final, en el bloque de las acciones'
R_F31_FILA = ('la línea de la lista de 6bq.5b 1, «mínimo · tasa · día»: el mínimo es dueMin (116-Q16), el día sigue 6v8.86 («tocaba») y 6bz.2 '
              '(«pagado el»). La tasa: dos reglas escritas no coinciden. 6bz.2 y 116-Q16 dicen que el resto de la fila, con la tasa, no cambia; '
              'la fila 31 dice que la tasa sale de la lista. Con el plan que no cubre los mínimos no hay fila de «Cuánto va a cada deuda este mes» '
              'y el código (v8/js/18-camino.js:52–57) deja la línea como está. Cifras en la parte C')
R_F31_DIA = 'el día de cada deuda pasa a la línea chica de la fila (fila 31 y 6bq.5b 1); su texto se compara en la parte C'
R_AVISO = '6v8.76 punto 3 (Wil 24 nov 19:00:47Z, 1:00 p. m. de Costa Rica): `plan_budget_short` sin el monto de arriba y con «quien te prestó»'

ESPERADO_RENGLONES = {
    'savings': {
        '-': {'del mes, parejo ›': R_DIA, 'Lo básico hasta tu día de pago': R_F35_BG, '₡400,001': R_F35_BG, 'te quedan de ₡400,001': R_F35_BG,
              'Repartí lo básico en grupos ›': R_F35_BG, 'Lo que te queda': R_F35_TOT, '₡396,876': R_F35_TOT, 'Anotar a mano ›': R_ANOTAR,
              'Presupuesto PRO': R_SINPRO, 'Activo ›': R_SINPRO, '¿Cómo funciona esta pantalla? ›': R_AYUDA},
        '+': {'repartido en todo el mes ›': R_DIA, '% DE LO QUE TE LLEGA': R_F35_ROT},
    },
    'today': {
        '-': {'Toca pagar el 10 de octubre.': R_TOCABA_HOY, 'Anotar un pago extra ›': R_ANOTAR, 'Ahorro de emergencia': R_CAJITAS,
              '₡1,300,000': R_CAJITAS, '3.2 meses de lo básico ›': R_CAJITAS, 'Cuánto del camino llevás': R_CAJITAS, '41% ›': R_CAJITAS,
              '¿Cómo funciona esta pantalla? ›': R_AYUDA},
        '+': {'Tocaba pagar el 10 de octubre.': R_TOCABA_HOY, '¿Ya pagaste?': R_YAPAGASTE, 'DEUDA 1': R_YAPAGASTE, '10 de octubre': R_YAPAGASTE,
              '₡1,371': R_YAPAGASTE, 'DEUDA 3': R_YAPAGASTE, '15 de octubre': R_YAPAGASTE, '₡4,028': R_YAPAGASTE, 'Sí': R_YAPAGASTE,
              'Recordame': R_YAPAGASTE},
    },
    'debts': {
        '-': {'Tus deudas': R_F31, '0% pagado': R_M1, '35% pagado': R_M1, '2% pagado': R_M1, 'Ver todas en lista ›': R_M1,
              'toca pagar el 10': R_F31_DIA, 'toca pagar el 11': R_F31_DIA, 'toca pagar el 15': R_F31_DIA,
              'Pagás ₡5,869 al mes, pero tus pagos suman ₡5,870. Faltan ₡1 para cubrirlos. Tocá «Cambiar mi pago», o hablá con el banco antes de atrasarte.': R_AVISO,
              '¿Cómo funciona esta pantalla? ›': R_AYUDA},
        '+': {'Tus pagos suman ₡5,870. Faltan ₡1 para cubrirlos. Tocá «Cambiar mi pago», o hablá con quien te prestó antes de atrasarte.': R_AVISO,
              'mínimo ₡1,377 · 51.51% · tocaba pagar el 10': R_F31_FILA, 'mínimo ₡285 · 18% · pagado el 6': R_F31_FILA,
              'mínimo ₡4,028 · 30% · toca pagar el 15': R_F31_FILA, 'mínimo ₡180 · 30% · pagado el 23': R_F31_FILA},
    },
    'month': {'-': {'toca pagar el 10': R_TOCABA}, '+': {'tocaba pagar el 10': R_TOCABA}},
}
PCT_RE = re.compile(r'^(?:\d+|<1) %$')

# montos en colones: lo que la base trae de más (-) o la nueva trae de más (+), con su regla
ESPERADO_MONTOS = {
    'savings': {'-': {'₡400,001': (2, R_F35_BG), '₡396,876': (1, R_F35_TOT)}, '+': {}},
    'today': {'-': {'₡1,300,000': (1, R_CAJITAS)}, '+': {'₡1,371': (1, R_YAPAGASTE), '₡4,028': (1, R_YAPAGASTE)}},
    'debts': {'-': {'₡5,869': (1, R_AVISO)},
              '+': {'₡1,377': (1, R_F31_FILA), '₡285': (1, R_F31_FILA), '₡4,028': (1, R_F31_FILA), '₡180': (1, R_F31_FILA)}},
    'month': {'-': {}, '+': {}},
}


PANT = {'today': 'tabs', 'debts': 'tabs', 'savings': 'tabs', 'month': 'texts'}
NOMBRE = {'today': 'Hoy', 'debts': 'Deudas', 'savings': 'Tu plata', 'month': 'hoja «Pagos de este mes»'}
MONTO = re.compile(r'[₡$](?:\[x\]|[\d,]+(?:\.\d+)?)')


def renglones(s):
    L = [x.strip() for x in (s or '').split('\n') if x.strip()]
    out = []
    for x in L:
        if x == '›' and out: out[-1] += ' ›'
        else: out.append(x)
    return out


def colones(x):           # money(): al colón, la mitad hacia arriba
    return int(Decimal(str(x)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))


def fmt(x): return f'₡{colones(x):,}'


def medir(nueva, base, nums, S, hoy, pagado, por_pagar):
    """nueva y base: {'tabs': {...}, 'texts': {...}} de LEER. nums: los cuatro números del punto 5. S: lo guardado de la app nueva.
    hoy: el día del mes (15). pagado, por_pagar: «Pagado» y «Por pagar» de Tu mes (nueva). Devuelve (malos, informe)."""
    def tapar(s):
        for n in nums:
            s = s.replace(f'₡{n:,.0f}', '₡[x]')
        return s
    malos, informe = [], {'A_montos': {}, 'B_renglones': {}, 'C_cifras_nuevas': {}}
    for k, g in PANT.items():
        b, n = tapar((base.get(g) or {}).get(k) or ''), tapar((nueva.get(g) or {}).get(k) or '')
        if not b or not n: malos.append(f'{NOMBRE[k]}: sin texto (nueva {len(n)}, base {len(b)})'); continue
        # A · montos
        mb, mn = Counter(MONTO.findall(b.replace('−', ''))), Counter(MONTO.findall(n.replace('−', '')))
        sobra_b, sobra_n = mb - mn, mn - mb
        A = {'iguales': sum((mb & mn).values()), 'base': sum(mb.values()), 'nueva': sum(mn.values()), 'solo_base': [], 'solo_nueva': []}
        for lado, sob, esp in (('-', sobra_b, 'solo_base'), ('+', sobra_n, 'solo_nueva')):
            for m, q in sorted(sob.items()):
                e = ESPERADO_MONTOS[k][lado].get(m)
                ok = bool(e) and e[0] == q
                A[esp].append({'monto': m, 'veces': q, 'regla': e[1] if e else None, 'ok': ok})
                if not ok: malos.append(f'{NOMBRE[k]}: monto {m} ×{q} {"solo en la base" if lado == "-" else "solo en la nueva"}, SIN EXPLICAR')
            for m, (q, r) in ESPERADO_MONTOS[k][lado].items():
                if sob.get(m, 0) != q and not any(x['monto'] == m for x in A[esp]):
                    malos.append(f'{NOMBRE[k]}: se esperaba {m} ×{q} {"solo en la base" if lado == "-" else "solo en la nueva"} y no está')
        informe['A_montos'][k] = A
        # B · renglones
        Lb, Ln = renglones(b), renglones(n)
        cb, cn = Counter(Lb), Counter(Ln)
        sb, sn = cb - cn, cn - cb          # lo que solo está en un lado (lo que cambió de lugar se cancela solo)
        B = {'renglones_base': len(Lb), 'renglones_nueva': len(Ln), 'iguales': sum((cb & cn).values()), 'mayuscula': [], 'explicados': [], 'sin_explicar': []}
        for x in list(sb.elements()):
            y = next((z for z in sn if sn[z] > 0 and z.lower() == x.lower() and z != x), None)
            if y:
                B['mayuscula'].append([x, y]); sb[x] -= 1; sn[y] -= 1
        B['solo_flecha'] = []
        sinf = lambda z: z[:-2] if z.endswith(' ›') else z
        for x in list(sb.elements()):
            if sb[x] <= 0: continue
            y = next((z for z in sn if sn[z] > 0 and sinf(z) == sinf(x) and z != x), None)
            if y:
                B['solo_flecha'].append([x, y]); sb[x] -= 1; sn[y] -= 1
        for lado, sob in (('-', sb), ('+', sn)):
            for x in sob.elements():
                r = ESPERADO_RENGLONES[k][lado].get(x)
                if r is None and lado == '+' and k == 'savings' and PCT_RE.match(x): r = R_F35_PCT
                if r: B['explicados'].append({'lado': lado, 'renglon': x, 'regla': r})
                else:
                    B['sin_explicar'].append({'lado': lado, 'renglon': x})
                    malos.append(f'{NOMBRE[k]}: renglón {"quitado" if lado == "-" else "nuevo"} «{x}» SIN EXPLICAR')
        informe['B_renglones'][k] = B
    # C · cifras nuevas, calculadas desde lo guardado
    C = {}
    Ln = renglones((nueva.get('tabs') or {}).get('savings'))
    inc = colones(S['salary'])
    filas = []
    for i, x in enumerate(Ln):
        if PCT_RE.match(x):
            prev = Ln[i - 1]
            m = re.search(r'[₡$]([\d,]+)', prev)
            filas.append((Ln[i - 2] if i >= 2 else '', prev, x, int(m.group(1).replace(',', '')) if m else None))
    out = []
    for nom, amt_txt, pct_txt, amt in filas:
        if amt is None: out.append({'fila': nom, 'muestra': pct_txt, 'ok': False}); malos.append(f'Tu plata: porcentaje sin monto en «{nom}»'); continue
        q = (200 * amt + inc) // (2 * inc)
        esp = '<1 %' if amt > 0 and q == 0 else f'{q} %'
        ok = esp == pct_txt
        out.append({'fila': nom, 'monto': amt, 'muestra': pct_txt, 'calculo': esp, 'ok': ok})
        if not ok: malos.append(f'Tu plata: «{nom}» muestra {pct_txt}; la fórmula de la fila 35 da {esp}')
    C['tu_plata_pct'] = out
    if len(filas) != 5: malos.append(f'Tu plata: {len(filas)} porcentajes, se esperaban 5 (Te llega, Lo básico, Pagado, Por pagar, Por apartar)')
    fr = re.search(r'LO QUE TE QUEDA\n₡([\d,]+)', (nueva.get('tabs') or {}).get('savings') or '')
    partes = [colones(S['essentials']), pagado or 0, por_pagar or 0, colones(S['fund']['monthly'])]
    C['tu_plata_cuenta'] = {'te_llega': inc, 'filas': partes, 'resta': inc - sum(partes), 'franja': int(fr.group(1).replace(',', '')) if fr else None}
    if not fr or inc - sum(partes) != C['tu_plata_cuenta']['franja']: malos.append('Tu plata: lo que te llega menos las filas no da la franja')
    dt = (nueva.get('tabs') or {}).get('debts') or ''
    mes = (nueva.get('texts') or {}).get('month') or ''
    filas_d = []
    for D in S['debts']:
        if not D['balance'] > .005: continue
        dm = math.ceil(min(D['min'], D['balance']) - .005)   # dueMin sin i1 (116-Q16); aquí cada mínimo es menor que el saldo
        m_pag = re.search(re.escape(D['name']) + r'\n›\npagado el (\d+)', mes)
        dia = f'pagado el {m_pag.group(1)}' if m_pag else (f'tocaba pagar el {D["due"]}' if D['due'] < hoy else f'toca pagar el {D["due"]}')
        apr = (f'{D["apr"]:.2f}'.rstrip('0').rstrip('.'))
        linea = f'mínimo {fmt(dm)} · {apr}% · {dia}'
        bloque = f'{D["name"]}\n{linea}\n{fmt(D["balance"])}\n›'
        ok = bloque in dt
        filas_d.append({'deuda': D['name'], 'esperado': linea, 'saldo': fmt(D['balance']), 'ok': ok, 'dueMin': dm, 'min_guardado': D['min']})
        if not ok: malos.append(f'Deudas: la fila de {D["name"]} no dice «{linea}» con {fmt(D["balance"])}')
    C['deudas_filas'] = filas_d
    if not filas_d: malos.append('Deudas: ninguna deuda con saldo en lo guardado')
    tot = sum(D['balance'] for D in S['debts'])
    C['deudas_total'] = {'calculo': fmt(tot), 'ok': f'DEBÉS EN TOTAL\n{fmt(tot)}' in dt}
    if not C['deudas_total']['ok']: malos.append('Deudas: «Debés en total» no da la suma de los saldos')
    sm = sum(x['dueMin'] for x in filas_d)
    gap = sm - S['budget']
    aviso = f'TU PLAN\n{fmt(S["budget"])}\nal mes, a tus deudas\nTus pagos suman {fmt(sm)}. Faltan {fmt(gap)} para cubrirlos.'
    C['deudas_aviso'] = {'pago_al_mes': S['budget'], 'suma_dueMin': sm, 'faltan': round(gap, 2), 'texto_esperado': aviso, 'ok': aviso in dt}
    if not C['deudas_aviso']['ok']: malos.append('Deudas: «Tu plan» y el aviso no dicen lo calculado')
    informe['C_cifras_nuevas'] = C
    return malos, informe
