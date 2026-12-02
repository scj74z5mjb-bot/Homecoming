"""Mutantes de la referencia K287: cada uno cambia una regla del spec 6v8.129 (ff0e3aa8) y tiene que tumbar al menos
un caso fijo. Uso: python3 mutantes_ref.py   (sale con 1 si algún mutante no tumba nada)."""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
SRC = open(os.path.join(AQUI, 'k287_ref.py'), encoding='utf-8').read()

MUTANTES = [
    ('M1 la hoja en céntimos también en colones (6v8.121 punto 10)',
     "est = redondear(exacto, CENT if moneda == 'USD' else D(1), modo)", "est = redondear(exacto, CENT, modo)"),
    ('M2 el capital sin restar la póliza', "- d(p.get('interes', 0)) - d(p.get('poliza', 0)))", "- d(p.get('interes', 0)))"),
    ('M3 sin H2: solo con la fila pagada («Sí»)', "    if not pagos_normales:\n",
     "    pagos_normales = pagos_normales if any(p.get('respuesta') != 'no' for p in pagos_normales) else []\n"
     "    if not pagos_normales:\n"),
    ('M5 sin el umbral de 1', "if pi + pf < 1:", "if pi + pf < 0:"),
    ('M6 sin la guarda del saldo a mano (punto 3)', "        if dia_s > ultimo_pago:\n", "        if False:\n"),
    ('M15 sin H3: el mismo día gana siempre lo escrito', "            if (dia_s, hora_s) > max(p['anot'] for p in de_ese_dia):",
     "            if True:"),
    ('M16 sin 3 a: la hora desempata también otro día', "        if dia_s > ultimo_pago:\n",
     "        if dia_s > ultimo_pago and False:\n"),
    ('M17 sin 3 b: sin hora, se suma (la hora no desempata y gana el pago)',
     "                r['por'] = 'saldo_a_mano_sin_hora'\n                return r\n            if (dia_s, hora_s) > max(p['anot'] for p in de_ese_dia):",
     "                pass\n            elif (dia_s, hora_s) > max(p['anot'] for p in de_ese_dia):"),
    ('M18 sin H8: rehacer encima del saldo escrito', "            if any(f[0] >= mes_siguiente(m) + '-01' for f in a_mano.get(k, [])):",
     "            if False:"),
    ('M19 sin H9: el mismo número cuenta como saldo escrito', "            if d(e['valor']) != saldo[e['deuda']]:", "            if True:"),
    ('M7 F1 sin el capital del mes', "f1 = d(saldo_fin) + cap  # F1", "f1 = d(saldo_fin)  # F1"),
    ('M8 sin «desde» (8 a): se cierra desde enero', "                cerrado_hasta = desde\n",
     "                cerrado_hasta = min(desde, '2026-01')\n"),
    ('M9 la bienvenida también se cierra (8 b)', " and not x.get('bienvenida')", ""),
    ('M10 sin H7: rehacer solo el mes cambiado', "for m in meses_entre(m0, cerrado_hasta):", "for m in [m0]:"),
    ('M11 sin rehacer al deshacer (8 d)',
     "            saldo[p['deuda']] += capital(p)\n            if mes_de(p['fecha']) < mes_de(hoy):\n                rehacer(",
     "            saldo[p['deuda']] += capital(p)\n            if False:\n                rehacer("),
    ('M12 lo cubierto se compara con el interés escrito y no con lo pagado', "k281 = pagado < est - MEDIO_CENT",
     "k281 = anot_int < est - MEDIO_CENT"),
    ('M14 8 d sin los extras de los meses siguientes',
     "D(0)) + \\\n                sum((d(x['total'])", "D(0)) + 0 * \\\n                sum((d(x['total'])"),
    ('M13 b0 no sube (punto 4)', "                    b0[k] += a  # punto 4\n", ""),
]


def main():
    sin_tumbar = []
    for nombre, a, b in MUTANTES:
        assert SRC.count(a) == 1, f'{nombre}: el texto a cambiar no está una sola vez'
        ns = {'__name__': 'mutante'}
        exec(compile(SRC.replace(a, b), 'mutante', 'exec'), ns)
        ok, malos = ns['comprobar_fijos']()
        caidos = [m['caso'] for m in malos]
        print(f'{nombre}: {len(caidos)} de {len(ns["casos_fijos"]())} casos fijos fallan {caidos}')
        if not caidos:
            sin_tumbar.append(nombre)
    print(f'{len(MUTANTES) - len(sin_tumbar)} de {len(MUTANTES)} mutantes tumban al menos un caso')
    sys.exit(1 if sin_tumbar else 0)


if __name__ == '__main__':
    main()
