"""ref6bh.py · referencia aparte de la cuenta del mes con la regla de 6bh (spec 6bh, 6bg.4, 6ak.1, 6t.1, 6l R, 6y.1, 8e, §3 y C1–C7/F1).

La escribí solo desde el texto del spec, sin leer el código de la app. No llama a la app: recibe el estado guardado (el JSON de
localStorage) y la fecha de hoy, y dice qué tendría que mostrar cada pantalla.

Qué calcula, deuda por deuda:
  · B, la base del mes (F1): el saldo de hoy más el capital de los pagos normales con fecha en el mes de hoy. Con 6bh.2 también
    cuentan los de este mes con fecha después de hoy. El capital de un pago es total − interés − póliza, nunca menos de 0.
  · I, el interés del mes 1 (8e.5): el mayor entre B × tasa ÷ 1200 (en céntimos) y el interés ya anotado en sus pagos normales del mes.
    Una deuda con B en 0 no lleva interés.
  · c, lo que cobra el banco este mes (6bh.3, C4): la póliza más lo menor entre lo que debe (B + I) y el mínimo menos la póliza.
  · lo de más (§3, C2, C5, 8e.9): lo que sobra del pago del mes (al colón) después de todas las c, a una sola deuda por vez, en el
    orden del método; si queda en cero, lo que sobra pasa a la siguiente. Las compras a cuotas nunca reciben lo de más.
  · la parte que se muestra (6bh.3): sin bajar de c hacia arriba al colón; el total, el de hoy.
  · la fila de «Pagos de este mes»: pagada (✓) o pendiente con «Faltan» (6bh.3), y cuánto cuenta en T (6ak.1).
  · T, «Pagaste», «Por pagar» de la hoja (6ba.3 1), y las filas de «Tus deudas» en Tu mes (6bg.4 y 6bh.1).
  · «Lo que te queda» (6l R): te llega − lo básico − T − el ahorro al mes (sin gastos del año: la prueba no los usa).

Dudas del spec y cómo las leí (la lectura más literal):
  R1 · «el pago del mes al colón» (6bh.3): el total de las partes es redondear (₡0.50 hacia arriba) la suma exacta de las partes.
       El pago del mes que se reparte es el pago al mes redondeado al colón, menos lo pagado a deudas quitadas (redondeado).
  R2 · La parte de hoy (antes de 6bh) es la de 6bg/A1: cada parte hacia abajo y los colones que faltan para el total, de a uno, a
       las de fracción más grande (en empate, la primera de la lista). Encima va 6bh.3 (con la corrección de 8d6e0ab8): el piso de
       cada parte es c hacia arriba, y el de una deuda que el plan deja en cero este mes (su parte exacta llega a lo que debe:
       base + interés + póliza) es además su parte exacta hacia arriba. Cada parte bajo su piso sube a él, y cada colón sale de otra
       que recibe lo de más y no termina este mes, «la de más lo de más primero», sin bajarla de su piso. (Otra lectura: poner
       primero los pisos y repartir después. Casi siempre dan lo mismo; solo difieren con dos o más deudas que reciben lo de más.)
  R3 · El orden de lo de más en el mes 1 (8e.9, H8): se decide con la base F1 más el capital de la plata extra del mes, después de
       sumar el interés y pagar el mínimo; el monto que recibe cada una sale de la base F1. Bola de nieve: el saldo menor; avalancha:
       la tasa mayor y, con la misma tasa, el saldo menor; en empate, la primera de la lista. La deuda de la bienvenida va al final.
  R4 · «Faltan» (6bh.3, texto final de 588077e1): máx(0, parte − lo pagado al colón, c − lo pagado hacia arriba, y si la deuda
       termina este mes lo que falta para terminarla hacia arriba: lo que debe − lo pagado). Ya no se descuenta u: pagar lo exacto
       del banco (₡67,089.25 en una fila de ₡67,090) deja «Faltan ₡1».
  R5 · Cuándo una fila sale ✓: cuando «Faltan» de R4 da 0. Las filas con «Sí, era todo» y las deudas que quedaron en ₡0 con pagos
       del mes (DEUDA_EN_CERO = ₡1) salen ✓ con lo que se pagó: el punto 1 no se les aplica (la persona dijo que era todo, o ya no
       se debe nada).
  R6 · Cuánto cuenta cada fila en T: pendiente, lo pagado redondeado más «Faltan» (6bh.3); pagada, lo pagado redondeado. Con la
       regla de antes eso era máx(su parte, lo pagado) (6ak.1), porque una fila pagada siempre tenía lo pagado redondeado ≥ su parte;
       con R5 una fila se cierra con ₡1 menos que su parte (el banco cobraba ₡67,089.25), y «"Pagaste" y "Por pagar" siguen sumando
       T» (6bh.3) pide contar lo pagado. Con «Sí, era todo» o terminada con menos, lo pagado (6t.5, 6t.7); deuda quitada, lo pagado.
  R7 · Tu mes (6bg.4, 6t.1, 6bh.1): todas las filas ✓ → una fila «Pagadas este mes ✓» con T; si lo pagado del mes (pagos
       normales del mes, también con fecha futura de este mes, también de deudas quitadas; redondeado una vez) está entre ₡1 y
       T − 1 y la hoja dice «Pagaste» entre ₡1 y T − 1 → dos filas («Pagado ✓» = «Pagaste», «Por pagar» = T − eso); si no, una
       fila con T.
  R8 · «lo que el motor reparte» (6bh.4 punto 4) es la parte exacta al céntimo (c + lo de más). La diferencia con lo que la app
       pide es de menos de ₡1 en cada deuda que no recibe lo de más; la que recibe lo de más carga los colones de las demás, así
       que se le pide menos de ₡1 por cada deuda del mes (lectura: «menos de ₡1 por deuda» en total del mes).
  R10 · Si nadie puede dar el colón (6bh.3, corrección de 8d6e0ab8: solo compras a cuotas con céntimos, o todas terminan este
       mes), cada parte queda en su piso y el total sube (`sin_colon` dice cuántos colones; como mucho ₡1 por deuda). T sube lo mismo.
  R12 y R13 · (de 8d6e0ab8 y daf0c08b, ya no rigen: eran efectos de descontar u.)
  R14 · 6bh.3 b (7abce4bf y 588077e1): lo que pasa del saldo con menos de ₡1 (la última cuota con céntimos, y también tarjetas y
       préstamos) va en `red` y no baja la deuda (principal() lo resta). Lo pagado (R11) sigue siendo el total. En lo que se ve
       (historial, camino, horas, P111, CSV) va como capital.
  R15 · Modo corto (6bh.3, 588077e1): con el pago del mes, menos lo que va a deudas quitadas o a la bienvenida sin deuda, bajo los
       mínimos, cada fila pide su mínimo hacia arriba y «Faltan» usa c y lo que falta para terminar. La referencia no reparte ese
       modo (modelo = False); `cobro()` da c y lo que debe de cada deuda, que no dependen del reparto.
  R11 · Lo pagado este mes a una deuda (para «Faltan» y para el punto 1) es la suma del total de sus pagos normales del mes, con
       los de fecha futura de este mes (6bh.2); los de «Me cayó plata extra» no cuentan.
  R9 · Fuera de este modelo (la referencia lo dice con `modelo` = False y la prueba no compara números contra ella): pagos de la
       bienvenida de este mes (modo «cubierto» de 6l S D1 y «¿A qué deuda fue?»), deudas de la bienvenida, y un pago al mes que
       no cubre los mínimos al colón (no hay plan).
"""
import math

DEUDA_EN_CERO = 1.0


def r0(x):
    """Redondeo como money(): ₡0.50 hacia arriba."""
    return int(math.floor(x + 0.5 + 1e-9))


def up(x):
    """Hacia arriba al colón (con tolerancia de binario)."""
    return int(math.ceil(x - 1e-9))


def cents(x):
    s = -1 if x < 0 else 1
    return s * math.floor(abs(x) * 100 + 0.5 + 1e-7) / 100


def principal(p):
    """Lo que bajó la deuda con ese pago: total − interés − póliza − redondeo (6bh.3 b: `red`, lo que pasa del saldo de la última
    cuota, menos de ₡1, no baja la deuda; para el saldo, la base del mes, Deshacer y las horas cuenta solo lo que bajó)."""
    return max(0.0, (p.get('total') or 0) - (p.get('interest') or 0) - (p.get('ins') or 0) - (p.get('red') or 0))


def mes_de(hoy):
    return hoy[:7]


def pagos_normales(S, did, ym):
    """Pagos normales (no «Me cayó plata extra») con fecha en el mes ym, también después de hoy (6bh.2)."""
    return [p for p in S.get('payments', []) if p.get('debt') == did and not p.get('extra') and str(p.get('date', '')).startswith(ym)]


def cobro(S, d, ym):
    """c (lo que cobra el banco este mes, al céntimo) y lo que debe este mes (base + interés + póliza), sin el reparto (C4, 8e.5, F1)."""
    reg = pagos_normales(S, d['id'], ym)
    B = cents(d['balance'] + sum(principal(p) for p in reg))
    apr = 0 if d.get('type') == 'cuotas' else (d.get('apr') or 0)
    logged = cents(sum(p.get('interest') or 0 for p in reg))
    I = cents(max(cents(B * apr / 1200), logged)) if B > 0.005 else 0.0
    ins = (d.get('ins') or 0) if B > 0.005 else 0.0
    mn = max(0.0, (d.get('min') or 0) - (d.get('ins') or 0))
    c = cents(ins + min(cents(B + I), mn)) if B > 0.005 else 0.0
    return {'B': B, 'I': I, 'c': c, 'debe': cents(B + I + ins)}


def reparto(S, hoy):
    """El reparto del mes 1 desde la base, con la regla de 6bh.3. Devuelve una lista por deuda (en el orden de S.debts)."""
    ym = mes_de(hoy)
    debts = S.get('debts', [])
    out = {'modelo': True, 'motivo': '', 'filas': [], 'gone': []}
    if any(d.get('onb') for d in debts):
        out['modelo'] = False; out['motivo'] = 'deuda de la bienvenida'
    if any(p.get('pre') and str(p.get('date', '')).startswith(ym) for p in S.get('payments', [])):
        out['modelo'] = False; out['motivo'] = 'pago de la bienvenida este mes'
    ids = {d['id'] for d in debts}
    gone = {}
    for p in S.get('payments', []):
        if not p.get('extra') and str(p.get('date', '')).startswith(ym) and p.get('debt') not in ids and not p.get('pre'):
            gone.setdefault(p['debt'], []).append(p)
    gone_rows = [{'id': k, 'paid': sum(p['total'] for p in L), 'paidR': r0(sum(p['total'] for p in L))} for k, L in gone.items()]
    out['gone'] = gone_rows
    rows = []
    for d in debts:
        reg = pagos_normales(S, d['id'], ym)
        B = cents(d['balance'] + sum(principal(p) for p in reg))
        apr = 0 if d.get('type') == 'cuotas' else (d.get('apr') or 0)
        logged = cents(sum(p.get('interest') or 0 for p in reg))
        I = cents(max(cents(B * apr / 1200), logged)) if B > 0.005 else 0.0
        ins = (d.get('ins') or 0) if B > 0.005 else 0.0
        mn = max(0.0, (d.get('min') or 0) - (d.get('ins') or 0))
        c = cents(ins + min(cents(B + I), mn)) if B > 0.005 else 0.0
        xc = cents(sum(principal(p) for p in S.get('payments', []) if p.get('debt') == d['id'] and p.get('extra') and str(p.get('date', '')).startswith(ym)))
        Bo = cents(B + xc)
        Io = cents(max(cents(Bo * apr / 1200), logged)) if Bo > 0.005 else 0.0
        rest_o = cents(cents(Bo + Io) - min(cents(Bo + Io), mn))
        rows.append({'id': d['id'], 'name': d.get('name'), 'type': d.get('type'), 'apr': apr, 'B': B, 'I': I, 'c': c, 'debe': cents(B + I + ins),
                     'resto': cents(cents(B + I) - min(cents(B + I), mn)), 'orden': rest_o, 'x': 0.0, 'reg': reg,
                     'p': cents(sum(p['total'] for p in reg)), 'bal': d['balance'], 'all': any(p.get('all') == 1 for p in reg),
                     'onb': bool(d.get('onb'))})
    pago = r0(S.get('budget') or 0) - sum(g['paidR'] for g in gone_rows)
    pot = cents(pago - sum(x['c'] for x in rows))
    if pot < -0.005:
        out['modelo'] = False; out['motivo'] = 'no cubre los mínimos'
        pot = 0.0
    out['pago'] = pago
    # lo de más, una deuda por vez (R3)
    met = S.get('method', 'snowball')
    cand = [i for i, x in enumerate(rows) if x['type'] != 'cuotas' and x['resto'] > 0.005]
    def key(i):
        x = rows[i]
        k = (1 if x['onb'] else 0,)
        if met == 'avalanche':
            return k + (-x['apr'], x['orden'], i)
        return k + (x['orden'], i)
    for i in sorted(cand, key=key):
        if pot <= 0.005:
            break
        g = cents(min(pot, rows[i]['resto']))
        rows[i]['x'] = g; pot = cents(pot - g)
    for x in rows:
        x['a'] = cents(x['c'] + x['x'])
    # la parte que se muestra (R1, R2)
    act = [x for x in rows if x['a'] > 0.005]
    total = r0(sum(x['a'] for x in act))
    for x in rows:
        x['r'] = int(math.floor(x['a'] + 1e-9)) if x['a'] > 0.005 else 0
    left = total - sum(x['r'] for x in act)
    for k, x in sorted(enumerate(act), key=lambda kx: (-(round((kx[1]['a'] - kx[1]['r']) * 100)), kx[0])):
        if left > 0:
            x['r'] += 1; left -= 1
    falta = 0
    for x in rows:
        x['limpia'] = x['B'] > 0.005 and x['a'] >= x['debe'] - 0.005
        x['piso'] = max(up(x['c']), up(x['a']) if x['limpia'] else 0) if x['a'] > 0.005 else 0
    for x in act:
        if x['r'] < x['piso']:
            falta += x['piso'] - x['r']; x['r'] = x['piso']
    for x in sorted([y for y in act if y['x'] > 0.005 and not y['limpia']], key=lambda y: -y['x']):
        while falta > 0 and x['r'] > x['piso']:
            x['r'] -= 1; falta -= 1
    out['sin_colon'] = falta   # colones que no se pudieron sacar de nadie (no debería pasar)
    out['total_partes'] = total
    # filas de «Pagos de este mes»
    filas = []
    for x in rows:
        paidR = r0(x['p'])
        tiene = len(x['reg']) > 0
        f = {'id': x['id'], 'name': x['name'], 'c': x['c'], 'a': x['a'], 'r': x['r'], 'p': x['p'], 'paidR': paidR, 'x': x['x'], 'B': x['B'],
             'debe': x['debe'], 'limpia': x['limpia']}
        if not (x['r'] > 0 or tiene):
            continue
        if tiene and x['bal'] < DEUDA_EN_CERO:
            f.update(estado='fin', ok=True, muestra=paidR, cuenta=paidR if x['r'] - paidR >= 1 else max(x['r'], paidR))
        elif tiene and x['all']:
            f.update(estado='todo', ok=True, muestra=paidR, cuenta=paidR if x['r'] > paidR else max(x['r'], paidR))
        else:
            # R4 (texto final, 588077e1): sin descontar u; la que termina pide por lo menos lo que falta para terminar
            fal = max(0, x['r'] - paidR, up(x['c'] - x['p']), up(x['debe'] - x['p']) if x['limpia'] else 0)
            if fal <= 0:
                f.update(estado='pagada', ok=True, muestra=paidR, cuenta=paidR)
            else:
                f.update(estado='pendiente', ok=False, muestra=fal, cuenta=paidR + fal)
        filas.append(f)
    for g in gone_rows:
        filas.append({'id': g['id'], 'name': None, 'c': 0, 'a': 0, 'r': 0, 'p': g['paid'], 'paidR': g['paidR'], 'x': 0, 'B': 0,
                      'estado': 'quitada', 'ok': True, 'muestra': g['paidR'], 'cuenta': g['paidR']})
    out['filas'] = filas
    T = sum(f['cuenta'] for f in filas)
    pagaste = sum(f['paidR'] for f in filas)
    por_pagar = sum(f['muestra'] for f in filas if not f['ok'])
    out.update(T=T, pagaste=pagaste, por_pagar=por_pagar)
    return out


def tu_mes(S, hoy, R=None):
    """Las filas de «Tus deudas» en Tu mes (R7) y «Lo que te queda» (6l R)."""
    R = R or reparto(S, hoy)
    ym = mes_de(hoy)
    T = R['T']
    pm = r0(sum(p['total'] for p in S.get('payments', []) if not p.get('extra') and str(p.get('date', '')).startswith(ym)))
    live = any(d['balance'] > 0.005 for d in S.get('debts', []))
    filas = R['filas']
    if not live:
        deudas = None
    elif filas and all(f['ok'] for f in filas):
        deudas = [('pagadas', T)]
    elif 1 <= min(pm, T) and min(pm, T) < T and 1 <= R['pagaste'] < T:
        deudas = [('pagado', R['pagaste']), ('por_pagar', T - R['pagaste'])]
    else:
        deudas = [('una', T)] if T > 0 else []
    if live:
        dpart = T
    else:
        # sin deudas con saldo (6l R, R6 a; 6bh.2): lo pagado sin «extra» desde el último día de pago, también con fecha de este mes después de hoy
        since = ultimo_dia_de_pago(S.get('payday') or 30, hoy)
        dpart = r0(sum(p['total'] for p in S.get('payments', []) if not p.get('extra') and p['date'] >= since and (p['date'] <= hoy or p['date'][:7] == ym)))
    queda = r0(S.get('salary') or 0) - r0(S.get('essentials') or 0) - dpart - r0((S.get('fund') or {}).get('monthly') or 0)
    return {'deudas': deudas, 'queda': queda, 'pm': pm}


def ultimo_dia_de_pago(payday, hoy):
    """El último día de pago, hoy incluido (6l R): un día que el mes no tiene pasa al último del mes."""
    import calendar
    y, m, d = int(hoy[:4]), int(hoy[5:7]), int(hoy[8:10])
    dd = min(payday, calendar.monthrange(y, m)[1])
    if d >= dd:
        return f'{y}-{m:02d}-{dd:02d}'
    y, m = (y, m - 1) if m > 1 else (y - 1, 12)
    return f'{y}-{m:02d}-{min(payday, calendar.monthrange(y, m)[1]):02d}'


def saldo_tras_pago(bal, p):
    """Cómo baja el saldo un pago anotado (F1 «capital de un pago»; 6y.2: lo que deja menos de ₡1 deja la deuda en ₡0)."""
    k = min(principal(p), bal)
    nb = cents(max(0.0, bal - k))
    return 0.0 if nb < DEUDA_EN_CERO else nb


def interes_sugerido(S, d, total, hoy):
    """Lo que «Ya pagué» trae en «Intereses incluidos» (8e.6, 8e.4): el interés de la base F1 redondeado al colón menos el ya
    anotado en los pagos normales del mes, sin bajar de 0, y sin pasar de lo que queda del total después de la póliza que falta.
    La base suma los pagos desde el mes del pago hasta el mes de hoy (6l U2, 6bh.2 daf0c08b); aquí el pago es de hoy, así que son
    los de este mes. Solo para informar (la prueba usa los pagos tal como quedaron guardados)."""
    ym = mes_de(hoy)
    reg = pagos_normales(S, d['id'], ym)
    B = cents(d['balance'] + sum(principal(p) for p in reg))
    apr = 0 if d.get('type') == 'cuotas' else (d.get('apr') or 0)
    # la póliza que falta (8e.4), menos lo que un pago de la bienvenida de este mes le pasó a la deuda (6bh.2, e3a4633a)
    att = sum(p.get('total') or 0 for p in S.get('payments', []) if p.get('pre') and p.get('to') == d['id'] and str(p.get('date', '')).startswith(ym))
    pol = max(0.0, cents((d.get('ins') or 0) - sum(p.get('ins') or 0 for p in reg) - att)) if d.get('type') == 'loan' else 0.0
    i = max(0, r0(B * apr / 1200) - sum(p.get('interest') or 0 for p in reg))
    return max(0.0, min(i, total - pol)), pol
