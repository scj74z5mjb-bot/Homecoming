"""ref_6bs.py · la cuenta de las compras a cuotas con el mes pagado a medias, escrita desde el spec «6bs, v7.114» (N3, N4 y N5). No es una prueba.

Regla 12: lo escribió un agente que NO hizo el código, desde el texto de 6bs.0 a 6bs.4 (y de 6bh.6 para «hacia arriba»). No copia nada de la app.
Todo se cuenta en céntimos enteros: «p ≥ c − 0.005» es `p >= c` y «más de medio céntimo» es `>= 1`.
La usan v7114/n3n5.py (los ejemplos de 6bs.5) y v7114/permitido7114.py (qué estados pueden verse distintos de una versión anterior).

  Compra(c, saldo, p0, p1, fila_pagada)   c: lo que cobra la tienda al mes; p0 y p1: lo pagado (pagos normales, sin «extra») que cuenta en el mes de hoy
                                          (M0) y en el siguiente (M1); fila_pagada: la fila de M0 ya cuenta como pagada (`monthDone`, que 6bs no cambia).
  .N        «faltan N» (6bs.1): a + ⌈(saldo − F) ÷ c⌉
  .N9       la misma cuenta con la regla 9 de 6bo.7: el saldo de hoy más lo adelantado, y solo se mira M0 (6bs.1 punto 4)
  .fin      meses desde M0 en que cae «termina en»: (1 si M0 está cerrado) + N9 − 1
  .pagos()  los pagos que faltan, mes por mes: [(k, céntimos, a_medias)], k = meses desde M0 (6bs.6: «un modelo propio que arma los pagos mes por mes»)
  .avisos(dia_pasado)   los que el calendario avisa (6bs.1 punto 5)
  .archivo(dia_pasado)  lo que el archivo .ics tiene que decir de cada mes: [(k, colones, aparte)] (6bs.3)
  .clases() en qué puede verse distinta de una versión anterior: 'medias', 'exacto', 'corto'
  saldo_al_editar(...)  6bs.4
  avisos_ics(ics, id) y revisar_archivo(...)   leer los avisos de una compra en un .ics y compararlos con .archivo()
`python ref_6bs.py` corre los ejemplos de 6bs.5 contra esta cuenta (assert).
"""
import calendar, re


def cent(x):
    """Colones → céntimos enteros (medio céntimo sube)."""
    return int(round(float(x) * 100 + 1e-7))


def arriba(cts):
    """Céntimos → colones enteros hacia arriba (6bh.6: ceil(x − 0.005)); ₡33,333.33 → 33,334; ₡5,000 → 5,000."""
    return -(-int(cts) // 100)


def techo(a, b):
    return -(-a // b)


class Compra:
    def __init__(self, c, saldo, p0=0, p1=0, fila_pagada=False):
        self.c, self.saldo, self.p0, self.p1 = cent(c), cent(saldo), cent(p0), cent(p1)
        assert self.c > 0
        # 6bs.0 · mes cerrado con la tienda: p(M) ≥ c − 0.005; el de hoy también si la fila ya cuenta como pagada
        self.fila_pagada = bool(fila_pagada)
        self.cerrado0 = self.p0 >= self.c or bool(fila_pagada)
        self.cerrado1 = self.p1 >= self.c
        # 6bs.0 · lo que falta de cada mes a medias: primero M0 y después M1; a M1 le toca como máximo lo que queda del saldo después de lo que debe M0:
        # f(M0), o mín(c, saldo) si M0 no tiene pagos y no está cerrado (Revisión del 12 nov, B1)
        self.f = [0, 0]
        if self.p0 > 0 and not self.cerrado0:
            x = min(self.c - self.p0, self.saldo)
            self.f[0] = x if x >= 1 else 0
        debe0 = self.f[0] if self.p0 > 0 or self.cerrado0 else min(self.c, self.saldo)
        if self.p1 > 0 and not self.cerrado1:
            x = min(self.c - self.p1, self.saldo - debe0)
            self.f[1] = x if x >= 1 else 0
        self.a = sum(1 for x in self.f if x)
        self.F = sum(self.f)
        self.N = self._n(self.saldo, self.f)
        # 6bs.1 punto 4 · N9: el saldo de hoy más lo adelantado y solo M0; los pagos adelantados a M1 no cuentan
        s9 = self.saldo + self.p1
        f9 = min(self.c - self.p0, s9) if (self.p0 > 0 and not self.cerrado0) else 0
        self.N9 = self._n(s9, [f9 if f9 >= 1 else 0, 0])
        self.fin = (1 if self.cerrado0 else 0) + self.N9 - 1

    def _n(self, saldo, f):
        a, F = sum(1 for x in f if x), sum(f)
        return a + (techo(saldo - F, self.c) if saldo - F >= 1 else 0)

    def pagos(self):
        """Los pagos que faltan, un mes cada uno: un mes cerrado se salta, uno a medias lleva lo que le falta, los demás una cuota y el último lo que quede."""
        out, enteras, k = [], self.saldo - self.F, 0
        while True:
            medias = self.f[k] if k < 2 else 0
            cerrado = (self.cerrado0, self.cerrado1)[k] if k < 2 else False
            if medias:
                out.append((k, medias, True))
            elif not cerrado and enteras >= 1:
                x = min(self.c, enteras); enteras -= x
                out.append((k, x, False))
            k += 1
            if k >= 2 and enteras < 1:
                break
            assert k < 100000
        assert len(out) == self.N, (out, self.N)          # la fórmula y la lista mes por mes cuentan lo mismo
        assert sum(x for _k, x, _m in out) == self.saldo
        return out

    def avisos(self, dia_pasado=False):
        """6bs.1 punto 5 · si el día de este mes ya pasó y M0 no está cerrado, ese pago no se avisa (6l B5)."""
        P = self.pagos()
        if dia_pasado and not self.cerrado0 and P and P[0][0] == 0:
            P = P[1:]
        return P

    def archivo(self, dia_pasado=False):
        """6bs.3 · por cada pago avisado: (k, el monto que dice en colones hacia arriba, si TIENE que ir en un aviso aparte).
        Aparte: cada mes a medias (punto 1) y el último pago si dice otro monto que la cuota (punto 5). Los demás dicen la cuota hacia arriba."""
        A, cuota = self.avisos(dia_pasado), arriba(self.c)
        out = []
        for i, (k, x, medias) in enumerate(A):
            monto = arriba(x)
            out.append((k, monto, bool(medias or monto != cuota)))
        return out

    def ultima_este_mes(self):
        """6bs.1 punto 6 (sin contar `clears`, que es del plan del mes): con saldo, sale si M0 no está cerrado y falta un solo pago."""
        return self.saldo >= 1 and not self.cerrado0 and self.N == 1

    def clases(self):
        """En qué puede verse distinta de una versión anterior (y en nada más): 'medias' (6bs.1: un mes a medias), 'exacto' (6bs.2: M0 cerrado con la tienda
        sin que la fila cuente como pagada) y 'corto' (6bs.3 punto 5: el último pago dice otro monto que la cuota, solo en el archivo)."""
        out = set()
        if self.a:
            out.add('medias')
        if self.saldo >= 1 and self.p0 >= self.c and not self.fila_pagada:
            out.add('exacto')
        enteras = self.saldo - self.F          # el último pago: lo que queda después de los meses a medias y de las cuotas enteras de antes
        if enteras >= 1 and arriba(enteras - self.c * (techo(enteras, self.c) - 1)) != arriba(self.c):
            out.add('corto')
        return out


def saldo_al_editar(F, a, cuota, n_nuevo):
    """6bs.4 punto 3 · F + cuota × (N' − a); sin mes a medias, o con N' menor que a, cuota × N'. En colones (céntimos enteros por dentro)."""
    F, q = cent(F), cent(cuota)
    return (F + q * (n_nuevo - a) if a and n_nuevo >= a else q * n_nuevo) / 100


def avisos_ics(ics, id='t'):
    """Todos los avisos de la deuda `id` en un .ics, en el orden del archivo (6bs.3: además del aviso de siempre `homecoming-<id>@`, puede traer avisos
    aparte de un solo mes `homecoming-<id>-<AAAAMM>@`, sin RRULE). De cada uno: uid, dtstart, ym, día, count (None sin COUNT), rrule, los meses que
    avisa, DESCRIPTION y SUMMARY sin los escapes del .ics, cuántas alarmas y su lugar entre los avisos del archivo."""
    plano = re.sub(r'\r\n[ \t]', '', ics or '')
    quita = lambda t: re.sub(r'\\([,;\\])', r'\1', (t or '').replace('\\n', '\n').replace('\\N', '\n'))
    out = []
    for pos, ev in enumerate(plano.split('BEGIN:VEVENT')[1:]):
        u = re.search(r'UID:(homecoming-' + re.escape(id) + r'(?:-(\d{6}))?@homecoming\.app)\r?\n', ev)
        if not u:
            continue
        ds = re.search(r'DTSTART:(\d{4})(\d{2})(\d{2})', ev)
        rr = re.search(r'RRULE:([^\r\n]*)', ev)
        cn = re.search(r'COUNT=(\d+)', rr.group(1)) if rr else None
        y, m = int(ds.group(1)), int(ds.group(2))
        n = int(cn.group(1)) if cn else None
        cuerpo = ev.split('BEGIN:VALARM')[0]
        de = re.search(r'DESCRIPTION:([^\r\n]*)', cuerpo); su = re.search(r'SUMMARY:([^\r\n]*)', cuerpo)
        out.append({'uid': u.group(1), 'mes_uid': u.group(2), 'dtstart': ''.join(ds.groups()), 'ym': f'{y}-{m:02d}', 'dia': int(ds.group(3)), 'count': n,
                    'rrule': rr.group(1) if rr else None, 'meses': [ym_mas(f'{y}-{m:02d}', i) for i in range(n if rr else 1)] if (n or not rr) else [],
                    'desc': quita(de.group(1)) if de else None, 'titulo': quita(su.group(1)) if su else None, 'alarmas': ev.count('BEGIN:VALARM'), 'pos': pos})
    return out


def revisar_archivo(A, esp, ym0, id, desc_de, due):
    """Los avisos `A` de una compra en el ARCHIVO (avisos_ics) contra lo que 6bs.3 pide (`esp` = Compra.archivo(): [(k, colones, aparte)]).
    `desc_de(colones)` da la DESCRIPTION esperada. Devuelve la lista de lo que está mal (vacía: bien)."""
    mal, meses = [], [ym_mas(ym0, k) for k, _x, _a in esp]
    por_mes = {}
    for a in A:
        for m in a['meses']:
            por_mes.setdefault(m, []).append(a)
    if sorted(por_mes) != meses or any(len(v) != 1 for v in por_mes.values()) or any(not a['meses'] for a in A):
        return [{'archivo_meses': sorted((m, len(v)) for m, v in por_mes.items()), 'spec': meses, '6bs': '6bs.1 punto 5'}]
    for k, x, ap in esp:
        a = por_mes[ym_mas(ym0, k)][0]
        if a['desc'] != desc_de(x):
            mal.append({'archivo_monto_de': ym_mas(ym0, k), 'dice': a['desc'], 'spec': desc_de(x), '6bs': '6bs.3'})
        if ap and a['rrule'] is not None:
            mal.append({'archivo_sin_aviso_aparte': ym_mas(ym0, k), '6bs': '6bs.3 puntos 1 y 5'})
    for a in A:
        y, m = int(a['ym'][:4]), int(a['ym'][5:])
        if a['uid'] != (f'homecoming-{id}@homecoming.app' if a['rrule'] else f"homecoming-{id}-{a['ym'].replace('-', '')}@homecoming.app"):
            mal.append({'archivo_uid': a['uid'], '6bs': '6bs.3 puntos 1 y 2'})
        if a['dia'] != min(due, calendar.monthrange(y, m)[1]):
            mal.append({'archivo_dia': a['dtstart']})
        if a['alarmas'] != 2:
            mal.append({'archivo_alarmas': a['alarmas']})
    con = [a for a in A if a['rrule']]
    if len(con) > 1 or any(not a['count'] for a in con):
        mal.append({'archivo_RRULE': [a['rrule'] for a in con], '6bs': '6bs.3 punto 2'})
    if con and not all((a['pos'] < con[0]['pos']) == (a['ym'] < con[0]['ym']) for a in A if not a['rrule']):
        mal.append({'archivo_orden': [a['dtstart'] for a in A], '6bs': '6bs.3 punto 4'})
    return mal


def ym_mas(ym, k):
    y, m = int(ym[:4]), int(ym[5:7])
    t = y * 12 + m - 1 + k
    return f'{t // 12}-{t % 12 + 1:02d}'


def _selftest():
    # N3 · Tele, cuota 20,000; debía 95,000 con noviembre pagado; el 11 nov adelanta 15,000 de diciembre
    t = Compra(20000, 80000, p0=20000, p1=15000)
    assert (t.N, t.a, t.F, t.N9, t.fin) == (5, 1, 500000, 5, 5), vars(t)          # nov + 1 + 4 = abril
    assert t.archivo() == [(1, 5000, True), (2, 20000, False), (3, 20000, False), (4, 20000, False), (5, 15000, True)]
    d = Compra(20000, 80000, p0=15000)          # el 1 dic: diciembre a medias
    assert (d.N, d.N9, d.fin) == (5, 5, 4) and d.archivo() == [(0, 5000, True), (1, 20000, False), (2, 20000, False), (3, 20000, False), (4, 15000, True)]
    assert Compra(20000, 75000, p0=20000).N == 4 and Compra(20000, 75000, p0=20000).fin == 4          # al completar diciembre: enero a abril, no rebota
    # N3 sin adelanto: noviembre con 15,000 de 20,000, saldo 80,000 → 5, marzo
    s = Compra(20000, 80000, p0=15000)
    assert (s.N, s.fin) == (5, 4)
    # N5 control: debía 100,000 y adelanta 10,000 de diciembre → 5, abril; 5 dic aparte 10,000 y COUNT 4 de 20,000
    n = Compra(20000, 90000, p0=20000, p1=10000)
    assert (n.N, n.fin) == (5, 5) and n.archivo() == [(1, 10000, True)] + [(k, 20000, False) for k in (2, 3, 4, 5)]
    # N4 · cuota 33,333.33 pagada exacta (saldo 133,333.32): 4, abril, 20 ene COUNT 4, un solo aviso de 33,334
    e = Compra(33333.33, 133333.32, p0=33333.33)
    assert (e.N, e.cerrado0, e.fin) == (4, True, 4) and e.archivo() == [(k, 33334, False) for k in (1, 2, 3, 4)] and e.clases() == {'exacto'}
    # Hoy: debía 35,000 y pagó 15,000 (saldo 20,000): N = 2, no sale; debía 66,666.66 y pagó 33,333.33 exactos: cerrado, no sale
    assert Compra(20000, 20000, p0=15000).N == 2 and not Compra(20000, 20000, p0=15000).ultima_este_mes()
    assert not Compra(33333.33, 33333.33, p0=33333.33).ultima_este_mes() and Compra(20000, 20000).ultima_este_mes()
    # sin mes a medias, la cuenta de antes
    assert Compra(20000, 100000).N == 5 and Compra(20000, 95000).N == 5 and Compra(20000, 95000).clases() == {'corto'} and Compra(20000, 100000).clases() == set()
    assert Compra(20000, 80000, 20000, 15000, True).clases() == {'medias', 'corto'} and Compra(20000, 90000, 20000, 10000, True).clases() == {'medias'} and Compra(33333.33, 133333.32, p0=33333.33, fila_pagada=False).clases() == {'exacto'}
    assert Compra(33333.33, 133333.32, p0=33334, fila_pagada=True).clases() == set() and Compra(20, 10 ** 12).clases() == set()
    # 6bs.0, Revisión B1: debía 35,000 (nov 20,000 y dic 15,000, la última), noviembre sin pagar y 15,000 anotados a diciembre: falta 1 pago, el de noviembre
    b = Compra(20000, 20000, p0=0, p1=15000)
    assert (b.N, b.a, b.fin) == (1, 0, 1) and b.pagos() == [(0, 2000000, False)] and b.ultima_este_mes() and b.archivo() == [(0, 20000, False)]
    b5 = Compra(20000, 30000, p0=0, p1=5000)          # con 5,000 a diciembre: noviembre 20,000 y diciembre 10,000 (no 15,000)
    assert b5.N == 2 and b5.archivo() == [(0, 20000, False), (1, 10000, True)]
    # el mes a medias no pide más que el saldo: la última era de 15,000 y pagó 5,000 (saldo 10,000)
    assert Compra(20000, 10000, p0=5000).archivo() == [(0, 10000, True)] and Compra(20000, 10000, p0=5000).N == 1
    # «Sí, era todo»: 15,000 de 20,000 y la fila cuenta como pagada: el mes está cerrado
    w = Compra(20000, 85000, p0=15000, fila_pagada=True)
    assert (w.N, w.a, w.cerrado0, w.fin) == (5, 0, True, 5) and [k for k, _x, _a in w.archivo()] == [1, 2, 3, 4, 5]
    # 6bs.4 punto 5
    assert saldo_al_editar(5000, 1, 20000, 6) == 105000 and saldo_al_editar(0, 0, 20000, 6) == 120000 and saldo_al_editar(5000, 1, 20000, 3) == 45000
    print('ref_6bs: los ejemplos de 6bs.5 cuadran')


if __name__ == '__main__':
    _selftest()
