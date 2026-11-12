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
El mes de «Termina en …» de la línea al cambiar la cuota no se afirma (6bs.4 no lo dice): va como `info_`.

Cómo se ve fallar (medido el 12 nov, 40 casos; `python v7115/b2_cuota_sube.py /carpeta/de/la/app`):
  · v7.114 (/tmp/claude-0/w7114int, 7cb5675d): fallan los 20 que cambian la cuota (sube, sube_solo_cuota, baja_cierra, baja_medias, dos_medias_sube); pasan los 20 controles.
  · mutante sobre la v7.115 (`cuoBal` cuenta F y a con la cuota guardada): los mismos 20.
  · v7.115 (d1b8dafe): pasan 32 y FALLAN 8, los del ejemplo del spec (`sube_*` y `sube_solo_cuota_*`): «Guardar» en «Cambiar» da ₡105,000 y «faltan 5»,
    pero la línea antes de guardar dice ₡125,000 (en «Cambiar» y en Armá tu plan) y Armá tu plan guarda ₡125,000 y «faltan 6». Pasa cuando la fila de
    noviembre ya cuenta como pagada con la cuota guardada: el arreglo queda a medias (punto 4). No se tocó la app; va en el informe.
Usa assert (correr_casos). SOLO=caso corre uno. Reloj fijo. Solo Chromium; no comprobado en iPhone.
"""
import asyncio, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v7114', 'p006')); sys.path.insert(0, os.path.join(AQUI, '..', 'v7114'))
from _p006 import *  # noqa: F401,F403
import n3n5 as N  # noqa: E402
import ref_6bs as M  # noqa: E402

HOY = '2026-11-11'
TAM = {390: (390, 844), 320: (320, 568)}

# estado: (saldo, cuota, día, pagado en noviembre, adelantado a diciembre)
ESTADOS = {'PAGADA': (100000, 20000, 5, 20000, 0), 'DIC_MEDIAS': (80000, 20000, 5, 20000, 15000),
           'NOV_MEDIAS': (80000, 20000, 20, 15000, 0), 'DOS': (75000, 20000, 20, 15000, 10000)}
# variante: (estado, cuota del campo o None, N' o None, saldo del spec, es control)
VARIANTES = {'sube': ('PAGADA', 25000, 5, 105000, False), 'sube_solo_cuota': ('PAGADA', 25000, None, 105000, False),
             'baja_cierra': ('NOV_MEDIAS', 15000, 5, 75000, False), 'baja_medias': ('NOV_MEDIAS', 18000, 5, 75000, False),
             'dos_medias_sube': ('DOS', 25000, 5, 100000, False),
             'igual_sin_tocar': ('DIC_MEDIAS', None, None, 80000, True), 'igual_5_a_6': ('DIC_MEDIAS', None, 6, 105000, True),
             'igual_cerrado_5_a_6': ('PAGADA', None, 6, 120000, True), 'dos_medias_igual': ('DOS', None, 6, 95000, True),
             'dos_medias_n1': ('DOS', None, 1, 20000, True)}
CAMPO_TRAE = 5          # en los cuatro estados el campo dice 5 (6bs.4 punto 1)
FALTAN_DESPUES = {}     # variante → «faltan N» después de guardar, con la cuenta de 6bs.1 sobre el saldo nuevo y la cuota nueva


def _cuadrar():
    """Los saldos escritos a mano arriba contra la cuenta del spec (ref_6bs) con la cuota del campo."""
    for v, (e, q, n, esp, _c) in VARIANTES.items():
        saldo, c0, _due, p0, p1 = ESTADOS[e]
        assert M.Compra(c0, saldo, p0, p1).N == CAMPO_TRAE, (v, 'el campo')
        cq, nn = q or c0, n if n is not None else CAMPO_TRAE
        k = M.Compra(cq, saldo, p0, p1)          # F y a: los pagos guardados con la cuota del campo
        if q is not None or n is not None:
            assert M.saldo_al_editar(k.F / 100, k.a, cq, nn) == esp, (v, M.saldo_al_editar(k.F / 100, k.a, cq, nn), esp)
        else:
            assert esp == saldo
        FALTAN_DESPUES[v] = M.Compra(cq, esp, p0, p1).N
        if v != 'dos_medias_n1':
            assert FALTAN_DESPUES[v] == nn, (v, FALTAN_DESPUES[v], nn)          # «el N que se escribe es el que la app dice después de guardar»
    assert FALTAN_DESPUES['sube'] == 5 and FALTAN_DESPUES['dos_medias_n1'] == 3


_cuadrar()


def estado_de(nombre, lang):
    saldo, c, due, p0, p1 = ESTADOS[nombre]
    pagos = ([pago_mes('n1', 't', '2026-11-05' if p0 >= c else '2026-11-03', p0)] if p0 else []) + ([pago_mes('a1', 't', HOY, p1, mes='2026-12')] if p1 else [])
    return N.base(lang, N.tele(saldo, c, due), pagos)


async def faltan_en_deudas(pg, id='t'):
    """«faltan N» de la fila de la compra en Deudas (o en «Tus cuotas»)."""
    fila, _ = await N.abrir_fila(pg, id)
    txt = N.K.limpio_txt(await fila.locator('small').inner_text())
    m = re.search(r' · (?:faltan (\d+)|falta (1)|(\d+) left)(?: · |$)', txt or '')
    await cerrar_hoja(pg)
    return (int(next(g for g in m.groups() if g)) if m else None), txt


def ver_linea(R, o, esp, q):
    """La línea «Te faltan {amount}…» antes de guardar: el monto es el saldo del spec."""
    R['info_formulario_al_abrir'] = o['antes']; R['info_formulario_con_lo_escrito'] = o['despues']
    R['ok_el_campo_traia_5'] = N.entero(o['antes']['campo']) == CAMPO_TRAE
    R['ok_la_linea_dice_el_saldo_antes_de_guardar'] = o['despues']['linea'] is not None and monto(o['despues']['linea']) == esp
    R['info_linea'] = {'dice': o['despues']['linea'], 'spec': money(esp)}


def caso_cambiar(v, lang, W):
    e, q, n, esp, _c = VARIANTES[v]

    async def f(nueva):
        R, o = {}, {}
        ctx, pg, errs = await abrir(nueva, estado_de(e, lang), HOY, W=W, H=TAM[W][1])
        try:
            await N.abrir_cambiar(pg, 't')
            o['antes'] = await pg.evaluate(N.FORM, N.F_CAMBIAR)
            if q is not None:
                await pg.fill('#sheet #dMin', str(q)); await esperar(pg, 400)
            if n is not None:
                await pg.fill('#sheet #dLeft', str(n)); await esperar(pg, 400)
            o['despues'] = await pg.evaluate(N.FORM, N.F_CAMBIAR)
            ver_linea(R, o, esp, q)
            await pg.locator('#sheet [data-action=debt-save]').first.click(); await esperar(pg, 900)
            R['ok_guarda_sin_preguntar'] = not await pg.evaluate("()=>{const c=document.getElementById('confirm');return !!c&&c.classList.contains('open')}")
            d = next(x for x in (await estado_app(pg))['debts'] if x['id'] == 't')
            g = next(x for x in (await estado_guardado(pg))['debts'] if x['id'] == 't')
            R['info_saldo'] = {'app': d['balance'], 'guardado': g['balance'], 'cuota': g['min'], 'spec': esp}
            R['ok_saldo_al_guardar'] = abs(d['balance'] - esp) < 0.005 and abs(g['balance'] - esp) < 0.005
            R['ok_cuota_guardada'] = abs(g['min'] - (q or ESTADOS[e][1])) < 0.005
            fal, txt = await faltan_en_deudas(pg)
            R['info_fila_de_Deudas'] = txt
            R['ok_Deudas_dice_faltan_N'] = fal == FALTAN_DESPUES[v]
            await N.abrir_cambiar(pg, 't')
            otra = await pg.evaluate(N.FORM, N.F_CAMBIAR)
            R['info_Cambiar_otra_vez'] = otra
            R['ok_el_campo_dice_N_despues'] = N.entero(otra['campo']) == FALTAN_DESPUES[v]
            R['ok_la_linea_despues_dice_el_saldo'] = otra['linea'] is not None and monto(otra['linea']) == esp
            R['info_mes_de_la_linea'] = {'antes_de_guardar': o['despues']['linea'], 'despues_de_guardar': otra['linea']}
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
    e, q, n, esp, _c = VARIANTES[v]

    async def f(nueva):
        R, o = {}, {}
        ctx, pg, errs = await abrir(nueva, estado_de(e, lang), HOY, W=W, H=TAM[W][1])
        try:
            R['ok_abre_la_compra_en_Arma_tu_plan'] = await N.abrir_arma(pg, 'Tele')
            if not R['ok_abre_la_compra_en_Arma_tu_plan']:
                return R
            o['antes'] = await pg.evaluate(N.FORM, N.F_ARMA)
            if q is not None:
                await pg.fill('#view #wMin', str(q)); await esperar(pg, 400)
            if n is not None:
                await pg.fill('#view #wLeft', str(n)); await esperar(pg, 400)
            o['despues'] = await pg.evaluate(N.FORM, N.F_ARMA)
            ver_linea(R, o, esp, q)
            await pg.locator('#view [data-action=wiz-add]').first.click(); await esperar(pg, 700)
            ent = pg.locator('#view [data-action=wiz-edit]').filter(has_text='Tele')
            lista = N.K.limpio_txt(await ent.first.inner_text()) if await ent.count() else None
            R['info_lista_del_paso_1'] = lista
            R['ok_la_lista_dice_el_saldo'] = lista is not None and monto(lista) == esp
            R['ok_termina_Arma_tu_plan'] = await terminar_arma(pg)
            g = next(x for x in (await estado_guardado(pg))['debts'] if x['name'] == 'Tele')
            R['info_saldo'] = {'guardado': g['balance'], 'cuota': g['min'], 'spec': esp}
            R['ok_saldo_al_terminar'] = abs(g['balance'] - esp) < 0.005
            R['ok_cuota_guardada'] = abs(g['min'] - (q or ESTADOS[e][1])) < 0.005
            fal, txt = await faltan_en_deudas(pg, g['id'])
            R['info_fila_de_Deudas'] = txt
            R['ok_Deudas_dice_faltan_N'] = fal == FALTAN_DESPUES[v]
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
