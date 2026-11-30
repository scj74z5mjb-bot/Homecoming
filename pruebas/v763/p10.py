"""p10 · P10 (LENGUAJE 15; L32 5c; spec propuesto 6m.10): «Ya pagué» en toda la app, «Ya lo pagué» (gasto del año) y «Anotar el pago» van en
albaricoque: fondo --apricot y letra --on-apricot. Los demás botones principales siguen azules (--cta). El token no cambia.

Qué mide, de día y de noche (S.theme 'light' y 'dark', con el color_scheme igual), a 390×844, en español:
  - cada botón cuyo texto es exactamente el de paid_btn («Ya pagué») en Hoy, en Deudas, en la hoja de una deuda y en «Pagos de este mes»
    (uno solo desde la v7.64, P23; en la v7.63, tres, uno por deuda), el de yv_paid_btn («Ya lo pagué») en la hoja del gasto del año y el de confirm_pay («Anotar el pago») en la hoja que
    abre «Ya pagué»: fondo calculado = el color de var(--apricot), letra = el de var(--on-apricot), y contraste WCAG ≥ 4,5:1 medido con esos
    colores calculados (no con los tokens escritos);
  - «Anotar el pago extra» (confirm_extra) sigue en var(--cta);
  - desde la v8, 6v8.103 (K173; fila 22 de 6v8.1, Wil 13 nov 03:29:09Z, «un solo botón albaricoque: el que guarda»): «Guardar» de «Cuánto pago al mes»
    (data-action=budget-save) y «Guardar» de lo básico (data-action=ess-save) van en albaricoque, fondo var(--apricot) y letra var(--on-apricot)
    (antes, regla 6m.10, seguían en --cta; Revisión 2, 30 nov). La hoja de lo básico se abre con shEss(): en la v8 «Lo básico» de Tu plata abre
    la hoja de 6v8.61, que no tiene ese botón (como en v7116/k173_guardar.py);
  - el token: var(--apricot) calculado sigue siendo #F1B38C y var(--on-apricot) #252B3A, de día y de noche (CLAUDE.md, «Diseño»).
Control: en Hoy hay un «Ya pagué», en «Pagos de este mes» uno (tres filas, un solo botón), en el gasto del año un «Ya lo pagué» y en la hoja de pagar un «Anotar el pago»
(si no se encuentran, el caso falla por eso y no por el color).

Supuestos (el plan no los fija):
  - «Botón» = <button> o [role=button] que se ve; se compara su texto completo (sin espacios de más) con el del diccionario. Un «Ya pagué» que
    no está en ninguno de esos lugares no se busca (en la v7.64 P19 agrega el de deslizar una fila: lo mide su propia prueba).
  - Hoy en Deudas y en la hoja de una deuda no hay «Ya pagué»; si aparece, se exige igual (info_*_cuantos lo cuenta).
  - Contraste: se mide el fondo del botón contra su letra; si alguno de los dos tiene transparencia, no se puede calcular y no pasa.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v763 import (EST, N_JS, RAIZ_JS, VIS_JS, a_pestana, abrir_hoja, cerrar_hoja, color_token, contraste, esperar, mismo_color, solo_este, tocar)  # noqa: E402

BOTONES_JS = "(k)=>{" + N_JS + VIS_JS + RAIZ_JS + """const L=(S&&S.lang)||'es';const t=I18N[L][k];if(typeof t!=='string')return null;
 return [...raiz().querySelectorAll('button,[role=button]')].filter(b=>vis(b)&&n(b.textContent)===n(t)).map(b=>{const c=getComputedStyle(b);return {fondo:c.backgroundColor,letra:c.color}})}"""
BOTON_ACCION_JS = "(a)=>{" + VIS_JS + RAIZ_JS + """return [...raiz().querySelectorAll('[data-action=\"'+a+'\"]')].filter(vis).map(b=>{const c=getComputedStyle(b);return {fondo:c.backgroundColor,letra:c.color}})}"""

APRICOT = 'rgb(241, 179, 140)'      # #F1B38C
ON_APRICOT = 'rgb(37, 43, 58)'       # #252B3A


async def caso(nueva):
    R = {}
    for tema in ('light', 'dark'):
        ctx, pg, errs = await nueva(W=390, H=844, est=EST(theme=tema), tema=tema)
        apr, onapr, cta = await color_token(pg, '--apricot'), await color_token(pg, '--on-apricot'), await color_token(pg, '--cta')
        R[f'info_{tema}_tokens'] = {'apricot': apr, 'on_apricot': onapr, 'cta': cta}
        R[f'ok_{tema}_token_apricot_sin_cambiar'] = mismo_color(apr, APRICOT, 0) and mismo_color(onapr, ON_APRICOT, 0)

        def mirar(nombre, L, minimo, exacto=None):
            R[f'info_{tema}_{nombre}'] = L
            R[f'info_{tema}_{nombre}_cuantos'] = len(L or [])
            if minimo:
                R[f'ok_control_{tema}_{nombre}_esta'] = bool(L) and len(L) >= minimo and (exacto is None or len(L) == exacto)
            if L:
                R[f'ok_{tema}_{nombre}_fondo_albaricoque'] = all(mismo_color(b['fondo'], apr) for b in L)
                R[f'ok_{tema}_{nombre}_letra_on_apricot'] = all(mismo_color(b['letra'], onapr) for b in L)
                cs = [contraste(b['fondo'], b['letra']) for b in L]
                R[f'info_{tema}_{nombre}_contraste'] = cs
                R[f'ok_{tema}_{nombre}_contraste_4_5'] = all(c is not None and c >= 4.5 for c in cs)

        await a_pestana(pg, 'today')
        mirar('hoy_ya_pague', await pg.evaluate(BOTONES_JS, 'paid_btn'), 1)
        await a_pestana(pg, 'debts')
        mirar('deudas_ya_pague', await pg.evaluate(BOTONES_JS, 'paid_btn'), 0)
        if await abrir_hoja(pg, 'una_deuda'):
            mirar('hoja_deuda_ya_pague', await pg.evaluate(BOTONES_JS, 'paid_btn'), 0)
        await cerrar_hoja(pg)
        # v7.64 (6m.4 e, 6m.10): en la lista de Deudas, la fila de una deuda con pago pendiente lleva escondido su «Ya pagué» (se ve al deslizar), también en albaricoque
        # v7.114 · spec 6bq.5b 1 (M1): «Tus deudas» ya está en lista al abrir la pestaña (no hay «Ver todas en lista», #dmTog); el control es que la lista esté y el carrusel no
        await a_pestana(pg, 'debts')
        R[f'ok_control_{tema}_deudas_pasa_a_lista'] = await pg.evaluate("()=>!!document.querySelector('#view #dList')&&!document.querySelector('#view #dcar')")
        # v7.70.1 (spec 6s.6): la pista vieja ya no desliza sola una fila (era lo que dejaba ver el botón aquí sin deslizar). Ahora se desliza de verdad
        # la primera fila con «Ya pagué» escondido, con el mouse (pointerdown, pointermove, pointerup), 150 px a la izquierda
        caja = await pg.evaluate("()=>{const r=document.querySelector('#view #dList .sw-row');if(!r)return null;r.scrollIntoView({block:'center'});const b=r.getBoundingClientRect();return {x:b.left+b.width*0.6,y:b.top+b.height/2}}")
        R[f'ok_control_{tema}_deudas_lista_hay_fila_para_deslizar'] = bool(caja)
        if caja:
            await pg.mouse.move(caja['x'], caja['y']); await pg.mouse.down()
            for i in range(1, 11):
                await pg.mouse.move(caja['x'] - 15 * i, caja['y'])
            await pg.mouse.up(); await esperar(pg, 500)
        mirar('deudas_lista_ya_pague_al_deslizar', await pg.evaluate(BOTONES_JS, 'paid_btn'), 1)
        await pg.evaluate("()=>document.querySelectorAll('#view .sw-row.open').forEach(r=>r.classList.remove('open'))")
        # v7.114 · spec 6bq.5b 1 (M1): ya no se vuelve al carrusel (no existe); antes aquí se tocaba #dmTog (6m.4 d)
        R[f'ok_control_{tema}_pagos_del_mes_abre'] = await abrir_hoja(pg, 'pagos_del_mes')
        R[f'ok_control_{tema}_pagos_del_mes_tres_filas'] = await pg.evaluate("()=>document.querySelectorAll('#payList .mp-row').length") == 3
        # v7.64 (P23, L32 5c-b; 6m.10): «Pagos de este mes» tiene UN solo «Ya pagué», en albaricoque, que anota la fila elegida (antes uno por deuda, tres). Si volviera a haber uno por fila, el control falla
        mirar('pagos_del_mes_ya_pague', await pg.evaluate(BOTONES_JS, 'paid_btn'), 1, 1)
        await cerrar_hoja(pg)
        R[f'ok_control_{tema}_gasto_del_anio_abre'] = await abrir_hoja(pg, 'gasto_del_anio')
        mirar('gasto_del_anio_ya_lo_pague', await pg.evaluate(BOTONES_JS, 'yv_paid_btn'), 1)
        await cerrar_hoja(pg)
        R[f'ok_control_{tema}_hoja_ya_pague_abre'] = await abrir_hoja(pg, 'ya_pague')
        mirar('hoja_ya_pague_anotar_el_pago', await pg.evaluate(BOTONES_JS, 'confirm_pay'), 1)
        await cerrar_hoja(pg)
        # «Anotar el pago extra» sigue azul; «Guardar» de «Cuánto pago al mes» y de lo básico, albaricoque (6v8.103)
        azules = {}
        if await abrir_hoja(pg, 'plata_extra'):
            azules['anotar_el_pago_extra'] = await pg.evaluate(BOTONES_JS, 'confirm_extra')
        await cerrar_hoja(pg)
        if await abrir_hoja(pg, 'pago_al_mes'):
            azules['guardar_pago_al_mes'] = await pg.evaluate(BOTON_ACCION_JS, 'budget-save')
        await cerrar_hoja(pg)
        await pg.evaluate("()=>{closeSheet(true);shEss()}"); await pg.wait_for_timeout(700)
        azules['guardar_lo_basico'] = await pg.evaluate(BOTON_ACCION_JS, 'ess-save')
        await cerrar_hoja(pg)
        GUARDAN = ('guardar_pago_al_mes', 'guardar_lo_basico')   # 6v8.103 punto 1
        for k, L in azules.items():
            R[f'info_{tema}_{k}'] = L
            R[f'ok_control_{tema}_{k}_esta'] = bool(L)
            if k in GUARDAN:
                R[f'ok_{tema}_{k}_albaricoque'] = bool(L) and all(mismo_color(b['fondo'], apr) and mismo_color(b['letra'], onapr) for b in L)
            else:
                R[f'ok_{tema}_{k}_sigue_azul'] = bool(L) and all(mismo_color(b['fondo'], cta) for b in L)
        R[f'ok_control_{tema}_los_tres_azules_medidos'] = len(azules) == 3
        R[f'errores_{tema}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('p10', caso)
