"""B2 (Revisión de la v7.115) · al cambiar la cuota de una compra a cuotas, F y a se cuentan con la cuota del campo (spec 6bs.4 puntos 3 y 4, b993cd89).

Regla 12: lo escribió un agente que NO hizo el arreglo, desde el texto de 6bs.4. Los saldos esperados están escritos a mano aquí, con la cuenta al lado, y
al cargar se comparan con v7114/ref_6bs.py (la cuenta escrita desde 6bs.0 a 6bs.4) usando la cuota DEL CAMPO: si no cuadran, la prueba no arranca.
De la app se usa lo que ya existía para LLEGAR y LEER (las ayudas de v7114/n3n5.py y p006/_p006.py).

El texto: «Si lo cambia a N' (o cambia la cuota), el saldo es F + cuota × (N' − a) […] F y a se cuentan con los pagos de la compra guardada y con la cuota
del campo: un mes que con la cuota nueva queda a medias cuenta como a medias, y así el N que se escribe es el que la app dice después de guardar.» Y el
punto 4: «Vale igual en la línea «Te faltan {amount}» antes de guardar, en «Cambiar» y en Armá tu plan.»

Estados (Tele, hoy 11 nov 2026; con Refri y Visa al lado):
  PAGADA      cuota ₡20,000 el 5, saldo ₡100,000, noviembre pagado con ₡20,000 (el campo dice 5)
  DIC_MEDIAS  cuota ₡20,000 el 5, saldo ₡80,000, noviembre pagado y ₡15,000 adelantados a diciembre (el ejemplo de 6bs.4 punto 5; el campo dice 5)
  NOV_MEDIAS  cuota ₡20,000 el 20, saldo ₡80,000, noviembre con ₡15,000 (faltan ₡5,000; el campo dice 5)
  DOS         cuota ₡20,000 el 20, saldo ₡75,000, noviembre con ₡15,000 y ₡10,000 adelantados a diciembre (dos meses a medias; el campo dice 5)
Variantes (estado, cuota que se escribe, N' que se escribe → saldo, y «faltan» después de guardar):
  sube              PAGADA, ₡25,000, 5      EL EJEMPLO DEL SPEC: noviembre queda a medias (faltan ₡5,000): 5,000 + 25,000 × 4 = ₡105,000, «faltan 5»
                                            (v7.114: ₡125,000 y «faltan 6»)
  sube_solo_cuota   PAGADA, ₡25,000, —      «(o cambia la cuota)»: el campo sigue en 5: ₡105,000, «faltan 5»
  baja_cierra       NOV_MEDIAS, ₡15,000, 5  con ₡15,000 de cuota, noviembre (₡15,000 pagados) ya no está a medias: a = 0, 15,000 × 5 = ₡75,000, «faltan 5»
                                            (v7.114: 5,000 + 15,000 × 4 = ₡65,000)
  baja_medias       NOV_MEDIAS, ₡18,000, 5  a noviembre le faltan ₡3,000: 3,000 + 18,000 × 4 = ₡75,000, «faltan 5» (v7.114: ₡77,000 y «faltan 6»)
  dos_medias_sube   DOS, ₡25,000, 5         noviembre ₡10,000 y diciembre ₡15,000: 25,000 + 25,000 × 3 = ₡100,000, «faltan 5» (v7.114: ₡90,000)
 CONTROLES, sin cambiar la cuota («Si la cuota no cambia, es lo mismo de antes»): tienen que pasar también con la v7.114
  igual_sin_tocar       DIC_MEDIAS, —, —    6bs.4 punto 2: el saldo no se toca: ₡80,000
  igual_5_a_6           DIC_MEDIAS, —, 6    6bs.4 punto 5: 5,000 + 20,000 × 5 = ₡105,000, «faltan 6»
  igual_cerrado_5_a_6   PAGADA, —, 6        sin mes a medias: 20,000 × 6 = ₡120,000, «faltan 6»
  dos_medias_igual      DOS, —, 6           15,000 + 20,000 × 4 = ₡95,000, «faltan 6»
  dos_medias_n1         DOS, —, 1           N' menor que a: 20,000 × 1 = ₡20,000 (después dice «faltan 3»: 5,000, 10,000 y 5,000)

Cada variante se mide en los tres lugares, en ES a 390 y en EN a 320, todo con toques y con lo que se ve:
  <variante>_cambiar_<l>_<w>  Deudas › la compra › «Cambiar»: se escribe en `dMin` y `dLeft`;
        · la línea «Te faltan {amount}…» (`dCuoR`) dice el saldo ANTES de guardar (punto 4);
        · «Guardar»: el saldo de la app y el guardado en el teléfono;
        · después: «faltan N» en la fila de Deudas y N en el campo al abrir «Cambiar» otra vez («el N que se escribe es el que la app dice»).
  <variante>_arma_<l>_<w>     Armá tu plan › la compra: se escribe en `wMin` y `wLeft`;
        · la línea (`wCuoR`) antes de guardar;
        · «Guardar cambios»: lo que dice la lista del paso 1 («Tele · ₡…»);
        · se termina Armá tu plan: el saldo guardado y «faltan N» en Deudas.

EL MES Y LA ETIQUETA (spec 6bs.8, último punto, f9d14925; Revisión de la v7.115, hallazgo 1). «Si cambia la cuota […] la línea y la etiqueta del campo
[…] se calculan con la compra como va a quedar al guardar: la cuota del campo y el saldo de la línea, con la fila del mes también con esa cuota. El mes
de la línea es el «termina en» de esa compra (6bs.1 punto 4, regla 9), o sea el que Deudas va a decir después de guardar.» En cada caso, además:
  · el mes de la línea antes de guardar = el del modelo = el de «La próxima termina en» de Deudas después de guardar = el de la línea al abrir «Cambiar»
    otra vez (también después de terminar Armá tu plan);
  · la etiqueta del campo (6bs.2: `wz_cuo_left_l` si el mes de hoy queda cerrado con la tienda, `wz_cuo_left_now_l` si no) con la cuota del campo: al
    abrir (cuota guardada), con lo escrito y después de guardar.
El mes esperado está escrito a mano en VARIANTES y al cargar se compara con un modelo propio de aquí (`pagos_que_faltan`: los pagos mes por mes, con la
regla 9) y con la fórmula de ref_6bs. «La próxima termina en» es de Tele porque Refri termina después (se comprueba al cargar). Deudas no pone el año
cuando es el de hoy.
Estados nuevos:
  ENTERO       cuota ₡20,000 el 20, saldo ₡80,000, noviembre pagado y diciembre adelantado entero (el campo dice 4; termina en abril)
  DIC6         HOY ES 6 DIC 2026: cuota ₡20,000 el 20, saldo ₡100,000, diciembre pagado con ₡20,000 (el campo dice 5; termina en mayo)
  DIC6_MEDIAS  hoy 6 dic: saldo ₡80,000, diciembre con ₡15,000 (el campo dice 5)
Meses (variante → la línea antes de guardar y Deudas después; etiqueta):
  sube, sube_solo_cuota   EL EJEMPLO DE 6bs.8: ₡5,000 de noviembre y 4 × ₡25,000 → marzo de 2027, «…contando la de este mes?» (antes: abril y «¿Cuántas cuotas faltan?»)
  baja_cierra             noviembre queda cerrado: 5 cuotas de diciembre a abril → abril de 2027, «¿Cuántas cuotas faltan?» (antes: marzo y «…contando…»)
  baja_medias, dos_medias_sube   marzo de 2027, «…contando…»: noviembre ya estaba a medias y sigue; dan lo mismo antes del arreglo (no lo cazan)
  entero_sube             ENTERO, ₡25,000, 4: noviembre y diciembre quedan a medias (₡5,000 cada uno): 10,000 + 25,000 × 2 = ₡60,000; regla 9: ₡80,000 =
                          5,000 de noviembre y 3 × 25,000 → febrero de 2027, «…contando…» (antes: abril)
  centimos                PAGADA, ₡20,000.50, 6: a noviembre le faltan ₡0.50: 0.50 + 20,000.50 × 5 = ₡100,003 → abril de 2027, «…contando…» (antes: mayo)
  anio_sube               DIC6, ₡25,000, 5: ₡5,000 de diciembre y 4 × ₡25,000 = ₡105,000 → abril de 2027, «…contando…» (antes: mayo)
  anio_sube_n1            DIC6, ₡25,000, 1: solo los ₡5,000 de diciembre → diciembre de 2026 (Deudas: «diciembre», sin año), «…contando…» (antes: enero de 2027)
  anio_baja_cierra_n1     DIC6_MEDIAS, ₡15,000, 1: diciembre queda cerrado, ₡15,000 en enero → enero de 2027, «¿Cuántas cuotas faltan?» (antes: diciembre de 2026)
 CONTROLES (la cuota no cambia: «la regla de arriba sigue igual», mes de «termina en» + (N' − N)); dan lo mismo antes del arreglo:
  igual_sin_tocar abril · igual_5_a_6 mayo · igual_cerrado_5_a_6 mayo · dos_medias_igual abril · entero_igual_4_a_5 (ENTERO, 5: ₡100,000) mayo ·
  anio_igual_5_a_6 (DIC6, 6: ₡120,000) junio de 2027
  dos_medias_n1   DUDA DEL SPEC: la regla da marzo + (1 − 5) = noviembre de 2026 y la app dice eso; después de guardar (₡20,000: 5,000, 10,000 y 5,000)
                  Deudas dice enero de 2027. Con N' menor que `a` la regla de 6bs.8 y Deudas no cuadran. Aquí la línea se compara con la regla y el
                  cuadre con Deudas va como `info_` (SIN_CUADRE). No es de este arreglo: pasa igual antes y después.

Cómo se ve fallar (medido el 12 nov, 68 casos; `python v7115/b2_cuota_sube.py /carpeta/de/la/app`):
  · con el arreglo (328fd8ed): 68 de 68, con la letra del contenedor y con letra-angosta.conf; sin errores de consola.
  · antes del arreglo (f9d14925): pasan 36 y FALLAN 32, los de sube, sube_solo_cuota, baja_cierra, entero_sube, centimos, anio_sube, anio_sube_n1 y
    anio_baja_cierra_n1, cada uno con `ok_la_linea_dice_el_mes_de_6bs8`, `ok_etiqueta_con_la_cuota_del_campo` y
    `ok_la_linea_antes_de_guardar_dice_el_mes_de_Deudas_despues` (el ejemplo: la línea dice abril y «¿Cuántas cuotas faltan?»; Deudas, marzo). Pasan
    los 28 controles y los 8 de baja_medias y dos_medias_sube (la cuota cambia pero el mes de hoy no pasa de cerrado a medias ni al revés).
  · mutante sobre el arreglo (`cuoAs` nunca devuelve la compra «como va a quedar»): los mismos 32, con las mismas tres comprobaciones.
  · historia: con la v7.114 (7cb5675d) fallaban por el saldo los 20 que cambiaban la cuota; con d1b8dafe, 8 (la línea decía ₡125,000).
Usa assert (correr_casos). SOLO=caso corre uno. Reloj fijo. Solo Chromium; no comprobado en iPhone.
"""
import asyncio, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v7114', 'p006')); sys.path.insert(0, os.path.join(AQUI, '..', 'v7114'))
from _p006 import *  # noqa: F401,F403
import n3n5 as N  # noqa: E402
import ref_6bs as M  # noqa: E402

HOY = '2026-11-11'
DIC6 = '2026-12-06'
TAM = {390: (390, 844), 320: (320, 568)}

# estado: (hoy, saldo, cuota, día, pagado en el mes de hoy, adelantado al mes siguiente, lo que trae el campo)
ESTADOS = {'PAGADA': (HOY, 100000, 20000, 5, 20000, 0, 5), 'DIC_MEDIAS': (HOY, 80000, 20000, 5, 20000, 15000, 5),
           'NOV_MEDIAS': (HOY, 80000, 20000, 20, 15000, 0, 5), 'DOS': (HOY, 75000, 20000, 20, 15000, 10000, 5),
           'ENTERO': (HOY, 80000, 20000, 20, 20000, 20000, 4),
           'DIC6': (DIC6, 100000, 20000, 20, 20000, 0, 5), 'DIC6_MEDIAS': (DIC6, 80000, 20000, 20, 15000, 0, 5)}
# variante: (estado, cuota del campo o None, N' o None, saldo del spec, es control, mes de «termina en» después de guardar, la etiqueta es la de mes cerrado)
VARIANTES = {'sube': ('PAGADA', 25000, 5, 105000, False, '2027-03', False), 'sube_solo_cuota': ('PAGADA', 25000, None, 105000, False, '2027-03', False),
             'baja_cierra': ('NOV_MEDIAS', 15000, 5, 75000, False, '2027-04', True), 'baja_medias': ('NOV_MEDIAS', 18000, 5, 75000, False, '2027-03', False),
             'dos_medias_sube': ('DOS', 25000, 5, 100000, False, '2027-03', False),
             'entero_sube': ('ENTERO', 25000, 4, 60000, False, '2027-02', False),
             'centimos': ('PAGADA', 20000.50, 6, 100003, False, '2027-04', False),
             'anio_sube': ('DIC6', 25000, 5, 105000, False, '2027-04', False), 'anio_sube_n1': ('DIC6', 25000, 1, 5000, False, '2026-12', False),
             'anio_baja_cierra_n1': ('DIC6_MEDIAS', 15000, 1, 15000, False, '2027-01', True),
             'igual_sin_tocar': ('DIC_MEDIAS', None, None, 80000, True, '2027-04', True), 'igual_5_a_6': ('DIC_MEDIAS', None, 6, 105000, True, '2027-05', True),
             'igual_cerrado_5_a_6': ('PAGADA', None, 6, 120000, True, '2027-05', True), 'dos_medias_igual': ('DOS', None, 6, 95000, True, '2027-04', False),
             'dos_medias_n1': ('DOS', None, 1, 20000, True, '2027-01', False),
             'entero_igual_4_a_5': ('ENTERO', None, 5, 100000, True, '2027-05', True), 'anio_igual_5_a_6': ('DIC6', None, 6, 120000, True, '2027-06', True)}
FALTAN_DESPUES = {}     # variante → «faltan N» después de guardar, con la cuenta de 6bs.1 sobre el saldo nuevo y la cuota nueva
MES_LINEA = {}          # variante → 'AAAA-MM' que la línea tiene que decir ANTES de guardar (6bs.8)
MES_DESPUES = {}        # variante → 'AAAA-MM' de «termina en» de la compra guardada (6bs.1 punto 4, regla 9)
# 6bs.8, sin cambiar la cuota: «mes de «termina en» + (N' − N)». Con dos meses a medias y N' = 1 (6bs.4 punto 3: «si N' es menor que a, cuota × N'») esa
# regla y el «termina en» de después de guardar NO dan el mismo mes (noviembre de 2026 y enero de 2027): duda del spec, va en el informe. Ahí la línea se
# compara con la regla, y que no cuadre con Deudas va como `info_`. La cuota no cambia: es un control y da lo mismo antes y después del arreglo.
SIN_CUADRE = {'dos_medias_n1'}


def cts(x):
    return int(round(float(x) * 100 + 1e-7))


def pagos_que_faltan(c, saldo, p0, p1, regla9=False):
    """Modelo propio (6bs.0, 6bs.1), mes por mes: [(k, céntimos)], k = meses desde el de hoy. Un mes cerrado con la tienda (p ≥ c) se salta; uno a medias
    paga lo que le falta; los demás una cuota; el último, lo que quede. Con `regla9` (6bs.1 punto 4): el saldo de hoy más lo adelantado, y solo se mira el
    mes de hoy. En estos estados ninguna fila está «cubierta» sin estar completa (nadie dijo «Sí, era todo»): cerrado es p ≥ c."""
    c, s, p = cts(c), cts(saldo), [cts(p0), cts(p1)]
    if regla9:
        s, p[1] = s + p[1], 0
    out, k = [], 0
    while s >= 1:
        pk = p[k] if k < 2 else 0
        if pk < c:
            x = min(c - pk, s)
            if x >= 1:
                out.append((k, x)); s -= x
        k += 1
        assert k < 10000
    return out


def _cuadrar():
    """Los saldos y los meses escritos a mano arriba contra la cuenta del spec: ref_6bs (otra pluma) y el modelo mes por mes de aquí, con la cuota DEL CAMPO."""
    for v, (e, q, n, esp, ctl, mes, cerr) in VARIANTES.items():
        hoy, saldo, c0, _due, p0, p1, trae = ESTADOS[e]
        assert (q is None) == ctl, v
        vieja = M.Compra(c0, saldo, p0, p1)
        assert vieja.N == trae == len(pagos_que_faltan(c0, saldo, p0, p1)), (v, 'el campo')
        cq, nn = q or c0, n if n is not None else trae
        k = M.Compra(cq, saldo, p0, p1)          # F y a: los pagos guardados con la cuota del campo
        if q is not None or n is not None:
            assert M.saldo_al_editar(k.F / 100, k.a, cq, nn) == esp, (v, M.saldo_al_editar(k.F / 100, k.a, cq, nn), esp)
        else:
            assert esp == saldo
        nueva = M.Compra(cq, esp, p0, p1)          # la compra como va a quedar al guardar
        mios, mios9 = pagos_que_faltan(cq, esp, p0, p1), pagos_que_faltan(cq, esp, p0, p1, True)
        assert sum(x for _k, x in mios) == cts(esp) and len(mios) == nueva.N, (v, mios)
        FALTAN_DESPUES[v] = len(mios)
        if v != 'dos_medias_n1':
            assert FALTAN_DESPUES[v] == nn, (v, FALTAN_DESPUES[v], nn)          # «el N que se escribe es el que la app dice después de guardar»
        # «termina en» después de guardar: el último mes de los pagos con la regla 9; = la fórmula de 6bs.1 punto 4 (ref_6bs)
        fin = mios9[-1][0]
        assert fin == nueva.fin and M.ym_mas(hoy[:7], fin) == mes, (v, fin, nueva.fin, mes)
        MES_DESPUES[v] = mes
        # la línea antes de guardar (6bs.8): con cuota nueva, el «termina en» de la compra como va a quedar; sin cambiarla, el de la guardada + (N' − N)
        regla = fin if q is not None else pagos_que_faltan(c0, saldo, p0, p1, True)[-1][0] + nn - trae
        MES_LINEA[v] = M.ym_mas(hoy[:7], regla)
        assert (MES_LINEA[v] != MES_DESPUES[v]) == (v in SIN_CUADRE), (v, MES_LINEA[v], MES_DESPUES[v])
        # 6bs.2: la etiqueta, con la cuota del campo: mes de hoy cerrado con la tienda o no
        assert cerr == (cts(p0) >= cts(cq)) == nueva.cerrado0, (v, 'etiqueta')
        assert fin < 8, v          # Tele termina antes que Refri (8 cuotas desde el mes que viene): «La próxima termina en» habla de Tele
    assert FALTAN_DESPUES['sube'] == 5 and FALTAN_DESPUES['dos_medias_n1'] == 3
    assert MES_DESPUES['sube'] == MES_LINEA['sube'] == '2027-03' and not VARIANTES['sube'][6]          # el ejemplo de 6bs.8


_cuadrar()


def mes_de(txt, lang, hoy):
    """«… Termina en marzo de 2027.» / «La próxima termina en marzo de 2027» / «… ends in March 2027» → '2027-03' (None si no lo dice).
    Deudas no pone el año cuando es el de hoy («La próxima termina en diciembre», visto en pantalla): sin año, es el año de `hoy`."""
    m = re.search(r'[Tt]ermina en ([^\s.]+)(?: de (\d{4}))?' if lang == 'es' else r'ends in ([^\s.]+)(?: (\d{4}))?', txt or '')
    L = MESES_ES if lang == 'es' else MESES_EN
    return f'{m.group(2) or hoy[:4]}-{L.index(m.group(1)) + 1:02d}' if m and m.group(1) in L else None


ETIQ_ES = ('¿Cuántas cuotas faltan?', 'contando la de este mes?')          # 6bs.8: mes cerrado; mes sin cerrar («…contando la de este mes?»)


async def etiquetas(pg, lang):
    """(la de mes cerrado, la de mes sin cerrar) en el idioma de la app: `wz_cuo_left_l` y `wz_cuo_left_now_l` (6bs.2)."""
    a, b = await textos_app(pg, 'wz_cuo_left_l', 'wz_cuo_left_now_l')
    assert a and b and a != b
    if lang == 'es':
        assert a == ETIQ_ES[0] and b.endswith(ETIQ_ES[1]), (a, b)
    return a, b


def estado_de(nombre, lang):
    hoy, saldo, c, due, p0, p1, _trae = ESTADOS[nombre]
    ym = hoy[:7]
    pagos = ([pago_mes('n1', 't', ym + ('-05' if p0 >= c else '-03'), p0)] if p0 else []) + ([pago_mes('a1', 't', hoy, p1, mes=M.ym_mas(ym, 1))] if p1 else [])
    return N.base(lang, N.tele(saldo, c, due), pagos, refri_pagada=('2026-11-05',) if hoy == HOY else ('2026-11-05', '2026-12-05'))


async def faltan_en_deudas(pg, id='t'):
    """«faltan N» de la fila de la compra en Deudas (o en «Tus cuotas»), el texto de la fila y «La próxima termina en …»."""
    fila, prox = await N.abrir_fila(pg, id)
    txt = N.K.limpio_txt(await fila.locator('small').inner_text())
    m = re.search(r' · (?:faltan (\d+)|falta (1)|(\d+) left)(?: · |$)', txt or '')
    await cerrar_hoja(pg)
    return (int(next(g for g in m.groups() if g)) if m else None), txt, prox


def igual_monto(txt, esp):
    """El monto que se ve es el saldo del spec, como lo escribe la app (colones enteros)."""
    return txt is not None and monto(txt) == monto(money(esp))


def ver_linea(R, o, v, lang, E):
    """Antes de guardar: el monto de la línea «Te faltan {amount}…» es el saldo del spec (6bs.4), su mes el de 6bs.8, y la etiqueta la de 6bs.2 con la cuota del campo."""
    e, _q, _n, esp, _c, _mes, cerr = VARIANTES[v]
    R['info_formulario_al_abrir'] = o['antes']; R['info_formulario_con_lo_escrito'] = o['despues']
    R['ok_el_campo_traia_N'] = N.entero(o['antes']['campo']) == ESTADOS[e][6]
    R['ok_la_linea_dice_el_saldo_antes_de_guardar'] = igual_monto(o['despues']['linea'], esp)
    R['info_linea'] = {'dice': o['despues']['linea'], 'spec': money(esp), 'mes_spec': MES_LINEA[v]}
    R['ok_la_linea_dice_el_mes_de_6bs8'] = mes_de(o['despues']['linea'], lang, ESTADOS[e][0]) == MES_LINEA[v]
    c0, p0 = ESTADOS[e][2], ESTADOS[e][4]
    R['ok_etiqueta_al_abrir'] = o['antes']['etiqueta'] == E[0 if cts(p0) >= cts(c0) else 1]          # con la cuota guardada
    R['ok_etiqueta_con_la_cuota_del_campo'] = o['despues']['etiqueta'] == E[0 if cerr else 1]
    R['info_etiqueta'] = {'dice': o['despues']['etiqueta'], 'spec': E[0 if cerr else 1]}


async def ver_despues(R, pg, o, v, lang, E, id='t'):
    """Después de guardar: «faltan N» y «La próxima termina en» de Deudas, y «Cambiar» otra vez: el mismo N, el mismo saldo, el mismo mes y la etiqueta."""
    esp, cerr = VARIANTES[v][3], VARIANTES[v][6]
    fal, txt, prox = await faltan_en_deudas(pg, id)
    R['info_fila_de_Deudas'] = txt; R['info_Deudas_la_proxima'] = prox
    R['ok_Deudas_dice_faltan_N'] = fal == FALTAN_DESPUES[v]
    hoy = ESTADOS[VARIANTES[v][0]][0]
    en_deudas, en_linea = mes_de(prox, lang, hoy), mes_de(o['despues']['linea'], lang, hoy)
    R['ok_Deudas_termina_en_el_mes_del_modelo'] = en_deudas == MES_DESPUES[v]
    R['info_mes'] = {'linea_antes_de_guardar': en_linea, 'Deudas_despues': en_deudas, 'modelo_linea': MES_LINEA[v], 'modelo_despues': MES_DESPUES[v]}
    R[('info_' if v in SIN_CUADRE else 'ok_') + 'la_linea_antes_de_guardar_dice_el_mes_de_Deudas_despues'] = en_linea is not None and en_linea == en_deudas
    await N.abrir_cambiar(pg, id)
    otra = await pg.evaluate(N.FORM, N.F_CAMBIAR)
    R['info_Cambiar_otra_vez'] = otra
    R['ok_el_campo_dice_N_despues'] = N.entero(otra['campo']) == FALTAN_DESPUES[v]
    R['ok_la_linea_despues_dice_el_saldo'] = igual_monto(otra['linea'], esp)
    en_otra = mes_de(otra['linea'], lang, hoy)
    R['ok_Cambiar_otra_vez_dice_el_mes_de_Deudas'] = en_otra is not None and en_otra == en_deudas
    R['ok_etiqueta_despues_de_guardar'] = otra['etiqueta'] == E[0 if cerr else 1]


def caso_cambiar(v, lang, W):
    e, q, n, esp = VARIANTES[v][:4]

    async def f(nueva):
        R, o = {}, {}
        ctx, pg, errs = await abrir(nueva, estado_de(e, lang), ESTADOS[e][0], W=W, H=TAM[W][1])
        try:
            E = await etiquetas(pg, lang)
            await N.abrir_cambiar(pg, 't')
            o['antes'] = await pg.evaluate(N.FORM, N.F_CAMBIAR)
            if q is not None:
                await pg.fill('#sheet #dMin', str(q)); await esperar(pg, 400)
            if n is not None:
                await pg.fill('#sheet #dLeft', str(n)); await esperar(pg, 400)
            o['despues'] = await pg.evaluate(N.FORM, N.F_CAMBIAR)
            ver_linea(R, o, v, lang, E)
            await pg.locator('#sheet [data-action=debt-save]').first.click(); await esperar(pg, 900)
            R['ok_guarda_sin_preguntar'] = not await pg.evaluate("()=>{const c=document.getElementById('confirm');return !!c&&c.classList.contains('open')}")
            d = next(x for x in (await estado_app(pg))['debts'] if x['id'] == 't')
            g = next(x for x in (await estado_guardado(pg))['debts'] if x['id'] == 't')
            R['info_saldo'] = {'app': d['balance'], 'guardado': g['balance'], 'cuota': g['min'], 'spec': esp}
            R['ok_saldo_al_guardar'] = abs(d['balance'] - esp) < 0.005 and abs(g['balance'] - esp) < 0.005
            R['ok_cuota_guardada'] = abs(g['min'] - (q or ESTADOS[e][2])) < 0.005
            await ver_despues(R, pg, o, v, lang, E)
            R['ok_sin_desborde'] = not await pg.evaluate("()=>document.documentElement.scrollWidth>innerWidth+1")
            R['errores'] = sin_errores(errs)
        finally:
            await ctx.close()
        return R
    return f


async def terminar_arma(pg):
    """«Ya anoté todas» › «Siguiente» … › «Empezar mi plan». True si Armá tu plan se cerró."""
    for _ in range(8):
        fin = pg.locator('#view [data-action=wiz-finish]')
        if await fin.count():
            await fin.first.click(); await esperar(pg, 1200)
            break
        nx = pg.locator('#view [data-action=wiz-next]')
        if not await nx.count():
            return False
        await nx.first.click(); await esperar(pg, 700)
    await cerrar_recorrido(pg)
    return not await pg.locator('#view [data-action=wiz-finish], #view [data-action=wiz-next]').count()


def caso_arma(v, lang, W):
    e, q, n, esp = VARIANTES[v][:4]

    async def f(nueva):
        R, o = {}, {}
        ctx, pg, errs = await abrir(nueva, estado_de(e, lang), ESTADOS[e][0], W=W, H=TAM[W][1])
        try:
            E = await etiquetas(pg, lang)
            R['ok_abre_la_compra_en_Arma_tu_plan'] = await N.abrir_arma(pg, 'Tele')
            if not R['ok_abre_la_compra_en_Arma_tu_plan']:
                return R
            o['antes'] = await pg.evaluate(N.FORM, N.F_ARMA)
            if q is not None:
                await pg.fill('#view #wMin', str(q)); await esperar(pg, 400)
            if n is not None:
                await pg.fill('#view #wLeft', str(n)); await esperar(pg, 400)
            o['despues'] = await pg.evaluate(N.FORM, N.F_ARMA)
            ver_linea(R, o, v, lang, E)
            await pg.locator('#view [data-action=wiz-add]').first.click(); await esperar(pg, 700)
            ent = pg.locator('#view [data-action=wiz-edit]').filter(has_text='Tele')
            lista = N.K.limpio_txt(await ent.first.inner_text()) if await ent.count() else None
            R['info_lista_del_paso_1'] = lista
            R['ok_la_lista_dice_el_saldo'] = igual_monto(lista, esp)
            R['ok_termina_Arma_tu_plan'] = await terminar_arma(pg)
            g = next(x for x in (await estado_guardado(pg))['debts'] if x['name'] == 'Tele')
            R['info_saldo'] = {'guardado': g['balance'], 'cuota': g['min'], 'spec': esp}
            R['ok_saldo_al_terminar'] = abs(g['balance'] - esp) < 0.005
            R['ok_cuota_guardada'] = abs(g['min'] - (q or ESTADOS[e][2])) < 0.005
            await ver_despues(R, pg, o, v, lang, E, g['id'])
            R['ok_sin_desborde'] = not await pg.evaluate("()=>document.documentElement.scrollWidth>innerWidth+1")
            R['errores'] = sin_errores(errs)
        finally:
            await ctx.close()
        return R
    return f


CASOS = []
for _v in VARIANTES:
    for _l, _w in (('es', 390), ('en', 320)):
        CASOS += [(f'{_v}_cambiar_{_l}_{_w}', caso_cambiar(_v, _l, _w)), (f'{_v}_arma_{_l}_{_w}', caso_arma(_v, _l, _w))]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'b2_cuota_sube'))
