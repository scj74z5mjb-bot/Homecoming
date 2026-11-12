"""p16 · P16 (LENGUAJE 2, 18 y 29; spec propuesto 6m.2): la cajita, como pieza.

Qué pide: toda la cajita es un botón, con «›» arriba a la derecha y sin texto de enlace; rótulo arriba y número debajo, sin espacio de más
(12 px, o-gap.py de la maqueta O); van 2 × 2 y en columna debajo de 360 px; blancas en las pestañas y celestes (--accent-soft) en las hojas.
La pieza se usa en Fase 1b (v7.64): aquí se prueba donde ya haya cajitas.

Dónde busca: Hoy, Deudas, Tu plata y Progreso, y las hojas de una deuda (el historial), entradas y salidas, ¿Y si…?, el camino y el gasto del
año (las de 6m.2), a 390, 360, 359 y 320 px de ancho (alto 844), de día, y a 390 también de noche (para el color). Las cajitas se buscan por
su forma, no por su clase (CAJITAS_JS en _v763.py): un grupo de 2 a 4 cajas del mismo ancho, con fondo o borde y radio, cada una con letras y
un número, sin imágenes ni campos, que no se desliza de lado. info_*_encontradas dice cuáles encontró y dónde.
Qué exige de cada cajita encontrada:
  - es un <button> (o [role=button]) entero, o tiene uno que la cubre (95 % o más); adentro no hay otro botón ni enlace, ni un texto «Ver …»;
  - una sola «›», arriba (termina antes de que empiece el número) y a la derecha de todo su texto;
    (v7.64, 6m.2 c: en las hojas las cajitas son datos celestes; ahí se pide «puerta entera con su › o dato sin botón ni ›», nunca a medias);
  - el número debajo del rótulo, de 0 a 14 px entre el final del rótulo y la caja del número (el límite de o-gap.py; «lo de siempre son 12»);
  - 44 px de alto o más, y su texto entero dentro de la cajita; el grupo no se sale de su caja ni de la pantalla;
  - a 390 y 360, de a dos por fila (la segunda a la derecha de la primera, en la misma altura); a 359 y 320, en columna (mismo borde izquierdo,
    una debajo de la otra);
  - en una pestaña, el fondo es el de var(--card); en una hoja, el de var(--accent-soft); de día y de noche. Dentro de una tarjeta (v7.64, 6m.2 b: las dos cajitas del ahorro):
    el del fondo de la página (papel) con el borde de var(--hair).
Control: se encuentran los mismos grupos (en las mismas pantallas) en todos los anchos y temas; si a un ancho no se encuentra uno, eso
también falla (una cajita que se rompe a 360 no se puede saltar). Se encuentra al menos un grupo de cajitas (ok_hay_cajitas). En la v7.62 no hay ninguna: el caso falla por eso, que es lo que busca.
La v7.63 tiene que poner la pieza en algún lugar para que esto pase; si la coordinación decide que la pieza no se ve hasta la v7.64, este
caso espera a P18/P22 (decirlo al correrlo, no quitarle claves).

v7.114 · spec 6bo.9 punto 2: la tarjeta «¿Ya pagaste?» de Hoy trae «una columna de cajitas, una por fila» (nombre y fecha a la izquierda, monto a la
derecha). Son otra pieza, con su regla: no son botones, no llevan «›» y van en columna a cualquier ancho; no son las cajitas de 6m.2. Para medir solo
las de 6m.2, el teléfono de la prueba ya contestó «¿Ya pagaste?» (S.nudge.yp, la marca de 6bo.2 regla 6, más allá del reloj de la prueba), así que esa
tarjeta no sale. Las cajitas de «¿Ya pagaste?» las mide su propia prueba (6bo.13).

Supuestos (el plan no los fija):
  - «Blancas» = el color de las tarjetas (--card), que de día es casi blanco y de noche no: la regla es «como una tarjeta».
  - El rótulo = el texto que está más arriba en la cajita; el número = el texto con dígitos de letra más grande.
  - «2 × 2» con 2 o 3 cajitas = de a dos por fila.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v763 import EST, a_pestana, abrir_hoja, cajitas, cerrar_hoja, color_token, mismo_color, solo_este  # noqa: E402

HOJAS = ('una_deuda', 'entradas_y_salidas', 'y_si', 'el_camino', 'gasto_del_anio')


def en_pares(items):
    for i in range(0, len(items) - 1, 2):
        a, b = items[i]['rect'], items[i + 1]['rect']
        if abs(a[1] - b[1]) > 1 or b[0] < a[2] - 0.5:
            return False
    return True


def en_columna(items):
    return all(abs(x['rect'][0] - items[0]['rect'][0]) <= 1.5 for x in items) and all(items[i + 1]['rect'][1] >= items[i]['rect'][3] - 0.5 for i in range(len(items) - 1))


async def buscar(pg):
    """Todas las cajitas de las pantallas de la lista: [(donde, grupo)]."""
    out = []
    for tab in ('today', 'debts', 'savings', 'progress'):
        await a_pestana(pg, tab)
        out += [(tab, g) for g in await cajitas(pg)]
    for h in HOJAS:
        if await abrir_hoja(pg, h):
            out += [(h, g) for g in await cajitas(pg)]
        await cerrar_hoja(pg)
    return out


async def caso(nueva):
    R = {}
    total = 0
    cuantos = {}
    for W, tema in ((390, 'light'), (390, 'dark'), (360, 'light'), (359, 'light'), (320, 'light')):
        k0 = f'{W}_{tema}'
        ctx, pg, errs = await nueva(W=W, H=844, est=EST(theme=tema, nudge={'yp': '2028-01-30'}), tema=tema)   # v7.114 · spec 6bo.9 punto 2: «¿Ya pagaste?» ya contestada
        card, soft, hair = await color_token(pg, '--card'), await color_token(pg, '--accent-soft'), await color_token(pg, '--hair')
        papel = await pg.evaluate("()=>getComputedStyle(document.body).backgroundColor")   # el papel = el fondo de la página, no un token (si el token cambia, la prueba no lo sigue a ciegas)
        G = await buscar(pg)
        total += len(G)
        R[f'info_{k0}_encontradas'] = [[d, [it['texto'] for it in g['items']]] for d, g in G]
        for j, (donde, g) in enumerate(G):
            k = f'{k0}_{donde}_{j}'
            its = g['items']
            R[f'info_{k}'] = [{x: it[x] for x in ('texto', 'rect', 'gap', 'flecha', 'flechas', 'flecha_arriba', 'flecha_a_la_derecha', 'fondo')} for it in its]
            if g['donde'] == 'hoja':
                # v7.64 (6m.2 c): en las hojas las cajitas (historial de una deuda, «Entradas y salidas», ¿Y si…?) son celestes y muestran un dato: no hay otra pantalla detrás. Una cajita así
                # no puede ser a medias: o es una puerta entera (botón con su «›» arriba a la derecha) o es un dato (ni botón ni «›»); nunca un botón sin flecha ni una flecha sin botón. Sin enlace «Ver …» ni botones adentro
                R[f'ok_{k}_puerta_entera_o_dato_sin_flecha'] = all(it['botones_dentro'] == 0 and not it['enlace'] and (
                    (it['es_boton'] and it['flechas'] == 1 and it['flecha_arriba'] and it['flecha_a_la_derecha']) or (not it['es_boton'] and it['flechas'] == 0)) for it in its)
            else:
                R[f'ok_{k}_boton_entero_sin_enlace'] = all(it['es_boton'] and it['botones_dentro'] == 0 and not it['enlace'] for it in its)
                R[f'ok_{k}_una_flechita_arriba_a_la_derecha'] = all(it['flechas'] == 1 and it['flecha_arriba'] and it['flecha_a_la_derecha'] for it in its)
            R[f'ok_{k}_numero_debajo_del_rotulo_a_12'] = all(it['gap'] is not None and 0 <= it['gap'] <= 14 for it in its)
            R[f'ok_{k}_el_grupo_cabe'] = g['cabe']
            R[f'ok_{k}_44_de_alto_y_texto_dentro'] = all(it['rect'][3] - it['rect'][1] >= 44 and it['texto_dentro'] for it in its)
            R[f'ok_{k}_{"de_a_dos" if W >= 360 else "en_columna"}'] = en_pares(its) if W >= 360 else en_columna(its)
            # v7.64 (6m.2 b; 8e 10 A): las cajitas que van DENTRO de una tarjeta (las dos del ahorro) no son blancas: van en color papel (el del fondo de la página) con borde --hair
            if g['en_tarjeta']:
                R[f'ok_{k}_fondo_papel_con_borde_hair'] = all(mismo_color(it['fondo'], papel) and mismo_color(it['borde'], hair) for it in its)
                continue
            quiero = soft if g['donde'] == 'hoja' else card
            R[f'ok_{k}_fondo_{"celeste" if g["donde"] == "hoja" else "de_tarjeta"}'] = all(mismo_color(it['fondo'], quiero) for it in its)
        cuantos[k0] = [d for d, _ in G]
        R[f'errores_{k0}'] = errs; await ctx.close()
    R['ok_hay_cajitas'] = total > 0
    R['ok_control_los_mismos_grupos_en_cada_ancho'] = all(v == cuantos['390_light'] for v in cuantos.values())
    R['info_grupos_por_ancho'] = cuantos
    R['info_grupos_encontrados_en_total'] = total
    return R


if __name__ == '__main__':
    solo_este('p16', caso)
