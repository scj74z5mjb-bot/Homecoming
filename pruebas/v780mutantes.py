"""v780mutantes.py · corre los mutantes de la maqueta (pruebas/v780/maqueta/) contra los casos de v780test.py y dice cuál caso falla con cada uno.

La maqueta es una v7.80 de mentira escrita desde 6u para probar la prueba (no es código de la app). Cada mutante cambia UNA cosa; la prueba tiene que
fallar. Sin mutante la maqueta tiene que pasar (control). Uso, desde pruebas/:
    python v780mutantes.py                 # todos los mutantes, cada uno contra los casos que lo deberían ver
    python v780mutantes.py X_menos_O       # uno
    TODOS=1 python v780mutantes.py ...     # contra TODOS los casos (lento)
    CASOS=c02 python v780mutantes.py X_menos_O   # contra los casos que se pidan
    PARALELO=3 python v780mutantes.py      # cuántos a la vez (por defecto 3)
Sale con código 1 si algún mutante NO lo ve ningún caso (o si el control falla).
"""
import os, re, sys, subprocess, json, time
from concurrent.futures import ThreadPoolExecutor

AQUI = os.path.dirname(os.path.abspath(__file__))
MAQ = ','.join(os.path.join('v780', 'maqueta', f) for f in ('decl-var.js', 'cuerpo.js', 'hojas.js'))

# mutante → (qué cambia, casos que lo tienen que ver)
MUTANTES = {
    'X_menos_O': ('X = M − Sg − O (Otros baja también las cajitas)', 'c03,c04'),
    'G_sin_O': ('G sin Otros', 'c03,c04'),
    'G_sin_max': ('G = (Sg − M) + O, sin max(0, …)', 'c03,c04'),
    'G_solo_O': ('G = O (olvida lo que pasa de M)', 'c03,c04'),
    'G_doble': ('G cuenta dos veces lo que pasa de M', 'c03,c04'),
    'r_sin_negativos': ('r_i nunca baja de 0 (no se ve «te pasaste»)', 'c03,c04'),
    'queda_sin_G': ('«Lo que te queda» sin restar G', 'c03,c04'),
    'pordia_sin_G': ('«Por día» sin restar G', 'c03,c04'),
    'pordia_sin_piso': ('«Por día» redondea en vez de bajar al múltiplo de 100', 'c03,c04'),
    'pordia_dias_que_faltan': ('«Por día» entre los días que faltan, no los del período', 'c03,c05'),
    'hoy_sin_G': ('Hoy no resta G', 'c03,c04'),
    'tumes_sin_fila': ('«Tu mes» sin la fila de G', 'c03,c04'),
    'tumes_total_sin_G': ('el total de «Tu mes» sin restar G', 'c03,c04'),
    'barra_sin_tope': ('la barra pasa del 100 %', 'c03,c04'),
    'barra_color_fijo': ('la barra no cambia de color', 'c03'),
    'color_cta': ('un grupo usa el azul de la barra grande (--cta)', 'c01,c03'),
    'periodo_estricto': ('el período empieza un día después del pago', 'c05,c03'),
    'hasta_manana': ('el período cuenta gastos de mañana', 'c05,c03'),
    'desde_el_1': ('el período empieza el día 1 del mes', 'c05,c03'),
    'ess_viejo': ('S.essentials no sigue a la suma de los grupos', 'c06,c04'),
    'no_guarda_ess': ('«Guardar» no escribe S.essentials = Σ', 'c06,c09'),
    'b0_con_cajitas': ('en B0 la tarjeta sigue con cajitas', 'c06,c03'),
    'mig_gus_a_otros': ('la migración manda gus a Otros', 'c07'),
    'ejemplo_conserva_montos': ('cargar un ejemplo deja los montos', 'c07'),
    'activar_sin_hoja': ('prender el PRO sin la hoja de reparto', 'c06'),
    'puerta_a_la_hoja': ('la fila «Anotá lo que gastás» no lleva a la tarjeta', 'c11'),
    'quin_sin_O': ('B9 sin Otros en la quincena de hoy', 'c10'),
    'quin_sin_max': ('B9 sin máx(0, …): lo que sobra en el grupo suma a la quincena', 'c10'),
    'quin_todo': ('B9 resta todo lo anotado, sin descontar lo básico de la quincena', 'c10'),
    'quin_en_b0': ('B9 resta aunque la tarjeta esté en B0', 'c10'),
    'suma_cero_guarda': ('bgSave con la suma en 0 sí guarda', 'c09'),
    'anotar_va_a_otros': ('«Anotar en {grupo}» guarda el gasto en Otros', 'c11'),
    'marcado_se_queda': ('tocar el grupo marcado de un gasto no lo deja en Otros', 'c11'),
    'lista_sin_ordenar': ('la lista de gastos no va del más nuevo al más viejo', 'c11'),
    'lista_con_el_de_antes': ('la lista trae gastos de antes del día de pago', 'c11'),
    'quedan_textos':('«Sin grupo», «Esta semana» y «Por semana» siguen en el diccionario', 'c12'),
    'apagado_resta': ('con el PRO apagado igual se resta G', 'c13'),
    'b1b_resta': ('sin salario igual hay tarjeta y se resta G', 'c13'),
    'parejas_desiguales':('las cajitas de una fila miden distinto', 'c08'),
    'scroll_de_lado': ('la tarjeta se pasa del borde de la pantalla', 'c08'),
    'caja_recortada': ('cajitas de alto fijo con lo de adentro cortado', 'c08'),
    'una_columna': ('las cajitas en una sola columna', 'c08'),
    'caja_sale': ('una cajita se sale de la tarjeta', 'c08'),
    'numero_cortado': ('el número grande de la tarjeta se corta', 'c08'),
    'contraste_noche': ('de noche el texto de las cajitas casi no se lee', 'c08'),
}


def correr(nombre, casos):
    env = dict(os.environ, V780_MAQUETA=MAQ, SOLO=casos)
    if nombre:
        env['V780_MUT'] = nombre
    t = time.time()
    p = subprocess.run([sys.executable, 'v780test.py'], cwd=AQUI, env=env, capture_output=True, text=True, timeout=3000)
    res = re.findall(r'"caso": "([^"]+)".*?"_resultado": "([^"]*)"', p.stdout, re.S)
    caidos = {c: r for c, r in res if r != 'PASA'}
    return {'mutante': nombre or '(control)', 'casos': casos, 'fallan': caidos, 'segundos': round(time.time() - t), 'todos_pasan': not caidos and bool(res), 'corrieron': [c for c, _ in res]}


def main():
    pedidos = [a for a in sys.argv[1:] if a in MUTANTES] or list(MUTANTES)
    todos = os.environ.get('TODOS')
    trabajos = [('', os.environ.get('CONTROL_CASOS', 'c01,c03,c06,c08'))] if not [a for a in sys.argv[1:]] else []
    trabajos += [(m, os.environ.get('CASOS') or ('' if todos else MUTANTES[m][1])) for m in pedidos]
    with ThreadPoolExecutor(int(os.environ.get('PARALELO', '3'))) as ex:
        salidas = list(ex.map(lambda x: correr(*x), trabajos))
    malo = False
    for s in salidas:
        if s['mutante'] == '(control)':
            ok = s['todos_pasan']
        else:
            ok = bool(s['fallan'])
        malo = malo or not ok
        print(('ok   ' if ok else 'MAL  ') + s['mutante'].ljust(24) + ' ' + ('pasa' if s['todos_pasan'] else 'falla ' + ' | '.join(f'{c}: {r[:110]}' for c, r in s['fallan'].items())) + f" ({s['segundos']} s)")
    print(json.dumps({'resumen': 'v780mutantes', 'sin_ver': [s['mutante'] for s in salidas if s['mutante'] != '(control)' and not s['fallan']]}))
    sys.exit(1 if malo else 0)


if __name__ == '__main__':
    main()
