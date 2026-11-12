"""sonda.py · revisor-entrega v7.70.4: ¿cerrar sin elegir es idéntico a «No» (historial, foco, hoja, aviso, payPend)? ¿Recargar, llegada del
otro teléfono, inert, payPend viejo? Corre desde pruebas/: python ../../rev7704/sonda.py <app>  (usa solo_este de v7702)."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
PR = os.environ['PRUEBAS']
sys.path.insert(0, os.path.join(PR, 'v7704'))
from _v7704 import (abrir_pregunta, boton_pregunta, arrastrar, esperar, guardado, registros, saldo, estado_pantalla, ESC, NO, solo_este,
                    quitar_desde_otro_telefono)

MIRA_JS = r"""()=>{const a=document.activeElement;const d=e=>e?{tag:e.tagName,id:e.id||null,act:(e.dataset&&e.dataset.action)||null,txt:(e.textContent||'').trim().slice(0,40)}:null;
 const sh=document.getElementById('sheet');
 return {h_len:history.length,h_state:history.state,foco:d(a),hoja:sh.classList.contains('open'),fondo:document.getElementById('shade').classList.contains('open'),
   titulo:(sh.querySelector('h3')||{}).textContent||null,cuerpo_len:document.getElementById('sheetBody').innerHTML.length,
   app_inert:!!document.querySelector('.app').inert,tabs_inert:!!document.querySelector('.tabs').inert,
   payPend:typeof payPend==='undefined'?'(no existe)':payPend,SH:typeof SH==='undefined'?null:SH.length,SHCUR:typeof SHCUR==='undefined'?null:(SHCUR?SHCUR.k||'(sin k)':null),
   aviso:document.getElementById('toast').textContent,body:document.body.className,tab:typeof tab==='undefined'?null:tab,setScr:typeof setScr==='undefined'?null:!!setScr,tourI:typeof tourI==='undefined'?null:tourI}}"""


async def mira(pg):
    return await pg.evaluate(MIRA_JS)


async def accion(pg, forma):
    if forma == 'no':
        assert await boton_pregunta(pg, NO)
        await pg.click('[data-v7704="1"]')
    elif forma == 'afuera':
        await pg.click('#shade', position={'x': 100, 'y': 8})
    elif forma == 'escape':
        await pg.keyboard.press('Escape')
    elif forma == 'atras':
        await pg.evaluate("()=>{history.back()}")
    elif forma == 'arrastrar':
        await arrastrar(pg, dy=260, espera=0)
    await esperar(pg, 1300)


async def caso(nueva):
    R = {}
    # 1) idéntico a «No»: historial, foco, hoja, aviso, payPend, SH
    for esc in ('tarjeta', 'pagos'):
        for forma in ('no', 'afuera', 'escape', 'atras', 'arrastrar'):
            k = f'{esc}_{forma}'
            ctx, pg, errs, est = await abrir_pregunta(R, k, nueva, esc)
            antes = await mira(pg)
            await accion(pg, forma)
            desp = await mira(pg)
            g = await guardado(pg)
            R[f'info_{k}'] = {'antes': {x: antes[x] for x in ('h_len', 'h_state', 'foco', 'SH', 'SHCUR', 'payPend', 'app_inert')},
                              'despues': desp, 'pagos': registros(g), 'saldo': saldo(g, ESC[esc]['did'])}
            R[f'errores_{k}'] = errs
            await ctx.close()
        ref = R[f'info_{esc}_no']['despues']
        for forma in ('afuera', 'escape', 'atras', 'arrastrar'):
            d = R[f'info_{esc}_{forma}']['despues']
            dif = {x: (ref[x], d[x]) for x in ref if ref[x] != d[x]}
            R[f'ok_{esc}_{forma}_igual_que_no'] = not dif
            R[f'info_{esc}_{forma}_diferencias_con_no'] = dif
            R[f'ok_{esc}_{forma}_pagos_igual_que_no'] = R[f'info_{esc}_{forma}']['pagos'] == R[f'info_{esc}_no']['pagos']

    # 2) recargar con la pregunta abierta (6t.8 punto 5): nada guardado, payPend vacío, ninguna hoja
    ctx, pg, errs, est = await abrir_pregunta(R, 'recarga', nueva, 'pagos')
    await pg.reload(); await esperar(pg, 1500)
    m = await mira(pg); g = await guardado(pg)
    R['info_recarga'] = {'despues': m, 'pagos': registros(g)}
    R['ok_recarga_nada_guardado'] = registros(g) == []
    R['ok_recarga_payPend_vacio'] = m['payPend'] is None
    R['ok_recarga_sin_hoja'] = not m['hoja']
    R['errores_recarga'] = errs
    await ctx.close()

    # 3) llega del otro teléfono (la deuda sigue, con otro saldo) con la pregunta abierta; después afuera: UN pago, con el saldo nuevo
    ctx, pg, errs, est = await abrir_pregunta(R, 'llegada', nueva, 'pagos')
    ok = await pg.evaluate("""(id)=>{const o=shared();const d=o.debts.find(x=>x.id===id);d.balance=d.balance-10000;const ok=okShared(o);if(ok){applyShared(o);save(true);render(true);}return ok}""", 'y')
    await esperar(pg, 500)
    m1 = await mira(pg)
    R['ok_control_llegada_aplicada'] = bool(ok)
    R['info_llegada_pregunta_sigue'] = m1['hoja'] and '¿Pagaste' in (m1['titulo'] or '')
    await accion(pg, 'afuera')
    m2 = await mira(pg); g = await guardado(pg)
    R['info_llegada'] = {'al_llegar': m1, 'despues': m2, 'pagos': registros(g), 'saldo': saldo(g, 'y')}
    R['ok_llegada_un_pago'] = len(registros(g)) == 1
    R['ok_llegada_saldo_nuevo_menos_pago'] = saldo(g, 'y') == 200000 - 10000 - 20000
    R['ok_llegada_payPend_vacio'] = m2['payPend'] is None
    R['errores_llegada'] = errs
    await ctx.close()

    # 4) con la pregunta abierta: logo, Ajustes y pestañas son inertes (no se puede tocar); un clic de Playwright con tiempo corto falla
    ctx, pg, errs, est = await abrir_pregunta(R, 'inert', nueva, 'tarjeta')
    m = await mira(pg)
    R['ok_inert_app'] = m['app_inert']; R['ok_inert_tabs'] = m['tabs_inert']
    res = {}
    for sel in ('.app [data-action=home]', '.app [data-action=settings]', '.tabs [data-action=tab]'):
        try:
            await pg.click(sel, timeout=1500); res[sel] = 'CLIC LLEGÓ'
        except Exception as ex:
            res[sel] = type(ex).__name__
    R['info_inert_clics'] = res
    R['ok_inert_ningun_clic_llega'] = all(v != 'CLIC LLEGÓ' for v in res.values())
    m = await mira(pg); g = await guardado(pg)
    R['info_inert_despues'] = {'hoja': m['hoja'], 'titulo': m['titulo'], 'payPend': m['payPend'], 'pagos': registros(g)}
    R['errores_inert'] = errs
    await ctx.close()

    # 5) payPend viejo: otra hoja abre encima de la pregunta (por código, no hay camino para la persona); cerrar no guarda; payPend queda
    ctx, pg, errs, est = await abrir_pregunta(R, 'viejo', nueva, 'tarjeta')
    await pg.evaluate("()=>openSheet('<h3>Otra hoja</h3>')"); await esperar(pg, 400)
    m1 = await mira(pg)
    await accion(pg, 'afuera')
    m2 = await mira(pg); g = await guardado(pg)
    R['info_viejo'] = {'encima': m1, 'despues': m2, 'pagos': registros(g)}
    R['info_viejo_payPend_queda'] = m2['payPend'] is not None
    R['info_viejo_nada_guardado'] = registros(g) == []
    # ¿y después un pago entero (sin pregunta) con ese payPend viejo? → no debe guardar dos
    from _v7704 import pagar
    q = await pagar(pg, 't', 100000)
    await esperar(pg, 800)
    g = await guardado(pg); m3 = await mira(pg)
    R['info_viejo_luego_pago_entero'] = {'q': q, 'pagos': registros(g), 'payPend': m3['payPend'], 'hoja': m3['hoja']}
    R['ok_viejo_luego_un_solo_pago'] = len(registros(g)) == 1
    R['errores_viejo'] = errs
    await ctx.close()

    # 6) Escape con la confirmación de «Deshacer» encima NO toca la pregunta (askOpen) — no aplica aquí; se deja constancia
    return R


if __name__ == '__main__':
    solo_este('sonda-rev7704', caso)
