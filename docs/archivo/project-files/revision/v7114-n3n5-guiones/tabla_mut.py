"""tabla_mut.py · arma la tabla de mutantes del informe desde n3mut/*.res, las sondas de campo/pantalla y fable_runs/RESUMEN."""
import os, re
S = '/tmp/claude-0/-home-user/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad'
QUE = {
 'm01_f_sin_tope': 'lo que falta del mes a medias, sin tope de saldo',
 'm02_cerrado_con_fila': '«cerrado» con ⌈c⌉ en vez de c',
 'm03_n_de_antes': 'N = ⌈saldo ÷ cuota⌉ como antes (vuelve N3)',
 'm04_solo_hoy': '«faltan» solo mira el mes de hoy (no el adelanto a medias)',
 'm05_shut_sin_done': '«Sí, era todo» no cierra el mes',
 'm06_termina_sin_r9': '«termina en» sin la regla 9',
 'm07_termina_con_fila': '«termina en» con la ✓ de la fila (vuelve N4)',
 'm08_medias_cuota_entera': 'el mes a medias se avisa por una cuota entera',
 'm09_monto_redondeo': 'monto aparte redondeado al más cercano, no hacia arriba',
 'm10_sin_6bs9': 'sin el aviso aparte de 6bs.9',
 'm11_sin_ultimo_corto': 'sin el último pago más corto aparte',
 'm12_sin_b5': 'avisa el pago de este mes aunque su día ya pasó (6l B5)',
 'm13_6bs9_count': '6bs.9 con un COUNT de más',
 'm14_uid_sin_mes': 'avisos aparte sin el mes en el UID',
 'm15_campo_de_antes': '6bs.4: saldo = cuota × N\' como antes',
 'm16_campo_sin_a': '6bs.4: F + cuota × N\' (sin restar a)',
 'm17_linea_de_antes': '6bs.8: la línea cuenta desde el campo, como antes',
 'm18_ultima_de_antes': 'tarjeta de Hoy con la regla de antes (saldo ≤ cuota)',
 'm19_etiqueta_con_fila': 'etiqueta del campo en Armá tu plan con la ✓ de la fila',
 'm20_no_salta_m1': 'el calendario no se salta el mes siguiente cerrado',
}
BASE = {'archivo_montos': 105, 'spec_N_igual_verdad': 84, 'spec_montos_igual_verdad': 169, 'app_N_igual_verdad': 84, 'app_archivo_igual_verdad': 120}
NOMBRE = {'faltan': 'faltan', 'termina': 'termina', 'linea_igual_termina': 'línea', 'tu_lista_igual_termina': 'Tu lista', 'archivo_meses': 'archivo meses',
          'archivo_montos': 'archivo montos', 'suscripcion_meses': 'suscripción meses', 'suscripcion_avisos': 'suscripción avisos', 'uid_unicos': 'UID',
          'uid_y_dia': 'UID/día', 'ultimo_aviso_igual_termina': 'último aviso', 'hoy_ultima_cuota': 'Hoy', 'cerrado_con_la_tienda': 'cerrado',
          'app_N_igual_verdad': 'N real', 'app_archivo_igual_verdad': 'archivo real', 'suscripcion_sin_monto': 'sin monto'}
res = {}
for l in open(S + '/fable_runs/RESUMEN', encoding='utf-8'):
    m = re.match(r'(m\d+_\w+?)(\.todos)? rc=(\d+) (.*)', l.strip())
    if m:
        res.setdefault(m.group(1), {})['todos' if m.group(2) else 'uno'] = (int(m.group(3)), m.group(4))
def mio(m):
    f = S + '/n3mut/' + m + '.res'
    out = []
    if os.path.exists(f):
        for l in open(f, encoding='utf-8'):
            p = l.split()
            if len(p) == 2 and p[1].isdigit() and p[0] in NOMBRE:
                v = int(p[1])
                if v != BASE.get(p[0], 0):
                    out.append(f'{NOMBRE[p[0]]} {v:,}')
    if out:
        return 'muerto (' + ', '.join(out[:3]) + ')'
    if m in ('m15_campo_de_antes', 'm16_campo_sin_a'):
        t = open(S + f'/n3mut/{m}.campo.out', encoding='utf-8').read()
        return 'el barrido no lo ve; `campo_n3` lo mata (' + ('falla Tele en «Cambiar» y en Armá tu plan' if 'falla: cambiar_tele_6bs4, arma_tele_6bs4' in t else '?') + ')'
    if m == 'm19_etiqueta_con_fila':
        return 'vive en mis chequeos automáticos; se ve solo comparando la salida de `pantallas_n3` (la etiqueta cambia)'
    if m == 'm02_cerrado_con_fila':
        return 'no cambia nada (equivalente: con p entre c y ⌈c⌉ lo que falta ya es 0)'
    return 'vive'
def fable(m):
    r = res.get(m, {})
    if 'uno' not in r:
        return 'no corrido' if m == 'm02_cerrado_con_fila' else '(pendiente)'
    rc, txt = r['uno']
    caso = re.search(r'falla: (\S+)', txt)
    s = f'muerto ({caso.group(1)})' if rc == 1 and caso else ('**vive**' if rc == 0 else f'rc {rc}: {txt[:80]}')
    if 'todos' in r:
        rc2, t2 = r['todos']
        c2 = re.search(r'falla: (.+)', t2)
        s += '; con los 11 casos ES 390: ' + (f'muerto ({c2.group(1)})' if rc2 == 1 and c2 else ('**vive**' if rc2 == 0 else f'rc {rc2}'))
    return s
for m in QUE:
    print(f'| {m} | {QUE[m]} | {mio(m)} | {fable(m)} |')
