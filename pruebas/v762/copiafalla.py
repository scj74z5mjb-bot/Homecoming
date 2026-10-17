"""copiafalla.py · U3 regla 4 y 6 (v7.62): si la descarga del respaldo FALLA, bkAt y nudge.bk no cambian y la tarjeta de copia sigue en Hoy.
Escrita solo desde la regla (regla 12): de la app se usa data-action (bk-save, backup, more, set-close) y el estado S.bkAt / S.nudge en localStorage.

Estado de partida: una deuda, plan hecho, bkAt de hace 40 días, sin nudge; agente de computadora (sin tarjeta de instalar). Reloj fijo: 2 de oct. de 2026.
La descarga se hace fallar con add_init_script: URL.createObjectURL lanza un error.
Casos (todos en la misma corrida):
  A  controles SIN error: tarjeta «Guardar copia» y «Descargar respaldo» de Ajustes (Más): baja el archivo, bkAt y nudge.bk = hoy (en S y en
     localStorage) y la tarjeta se va de Hoy. Así se ve que la prueba puede pasar y que mide algo.
  B  CON error, por la tarjeta y por Ajustes: sale el aviso backup_fail (y no el de «listo»), no baja ningún archivo, bkAt sigue en hace 40 días,
     nudge.bk no existe (en S y en localStorage), la tarjeta sigue en Hoy, y sigue después de recargar.
Uso:  CHROME=... python copiafalla.py [carpeta-de-la-app]      Termina con assert.
"""
import datetime, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lista6l'))
from _comun import KEY_POR_DEFECTO, abrir_ajustes, cerrar_hoja, correr, deuda, esperar, estado, ir, limpio  # noqa: E402
from _comun import BASE, APP, cerrar_recorrido  # noqa: E402

RELOJ = '2026-10-02T10:00:00-06:00'
HOY = '2026-10-02'
VIEJA = (datetime.date(2026, 10, 2) - datetime.timedelta(days=40)).isoformat()
FALLA = "URL.createObjectURL=function(){throw new Error('sin blob (prueba)')};"
CARD = '#view [data-action=bk-save]'


async def poner_estado(pg):
    est = estado([deuda('a', 'Tarjeta', 'card', 300000, 15000, 5, apr=36)], bkAt=VIEJA)
    await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY_POR_DEFECTO, json.dumps(est)])
    await pg.goto(APP); await esperar(pg, 1000)
    await cerrar_recorrido(pg)
    await ir(pg, 'today'); await esperar(pg, 300)


async def tarjeta_visible(pg):
    loc = pg.locator(CARD)
    return await loc.count() > 0 and await loc.first.is_visible()


async def guardado(pg):
    """Lo que hay en localStorage (texto crudo → JSON) y en S, de bkAt y nudge."""
    raw = await pg.evaluate("(k)=>localStorage.getItem(k)", KEY_POR_DEFECTO)
    g = json.loads(raw) if raw else {}
    s = await pg.evaluate("()=>({bkAt:S.bkAt===undefined?null:S.bkAt,nudge:S.nudge===undefined?null:S.nudge})")
    return {'ls_bkAt': g.get('bkAt'), 'ls_nudge': g.get('nudge'), 's_bkAt': s['bkAt'], 's_nudge': s['nudge']}


def nudge_bk(n):
    return n.get('bk') if isinstance(n, dict) else None


async def aviso(pg):
    return limpio(await pg.evaluate("()=>{const e=document.getElementById('toast');return e?e.textContent:''}"))


async def textos(pg):
    return await pg.evaluate("()=>({fail:I18N[S.lang].backup_fail,done:I18N[S.lang].backup_done})")


async def intentar(pg, via):
    """Toca la descarga por `via` ('tarjeta' o 'ajustes'); devuelve (hubo_descarga, texto del aviso un momento después)."""
    bajo = []
    pg.on('download', lambda d: bajo.append(d))
    if via == 'tarjeta':
        await pg.click(CARD)
    else:
        await abrir_ajustes(pg)
        await pg.click('#view [data-action=more], #sheet [data-action=more]'); await esperar(pg, 500)
        await pg.click('#sheet [data-action=backup]')
    await esperar(pg, 500)
    av = await aviso(pg)
    await esperar(pg, 1000)   # que la descarga (si hay) llegue
    if via == 'ajustes':
        await cerrar_hoja(pg)
    await ir(pg, 'today'); await esperar(pg, 400)
    return bool(bajo), av


async def caso(nueva, R, via, falla):
    k = f'{"falla" if falla else "ctrl"}_{via}'
    ctx, pg, errs = await nueva(reloj=RELOJ, init=FALLA if falla else None)
    await poner_estado(pg)
    R[f'ok_control_{k}_antes_sale_la_tarjeta'] = await tarjeta_visible(pg)
    antes = await guardado(pg)
    R[f'ok_control_{k}_antes_bkAt_vieja_sin_nudge'] = antes['ls_bkAt'] == VIEJA and antes['s_bkAt'] == VIEJA and antes['ls_nudge'] is None and antes['s_nudge'] is None
    if falla:   # el error de verdad está puesto en esta página
        R[f'ok_control_{k}_createObjectURL_lanza'] = await pg.evaluate("()=>{try{URL.createObjectURL(new Blob(['x']));return false}catch(e){return true}}")
    bajo, av = await intentar(pg, via)
    T = await textos(pg)
    d = await guardado(pg)
    R[f'info_{k}_aviso'] = av
    R[f'info_{k}_despues'] = d
    if falla:
        R[f'ok_{k}_aviso_backup_fail'] = av == limpio(T['fail'])
        R[f'ok_{k}_no_dice_listo'] = av != limpio(T['done'])
        R[f'ok_{k}_no_baja_archivo'] = not bajo
        R[f'ok_{k}_bkAt_no_cambia'] = d['s_bkAt'] == VIEJA and d['ls_bkAt'] == VIEJA
        R[f'ok_{k}_nudge_bk_no_existe'] = nudge_bk(d['s_nudge']) is None and nudge_bk(d['ls_nudge']) is None
        R[f'ok_{k}_tarjeta_sigue_en_hoy'] = await tarjeta_visible(pg)
        await pg.reload(); await esperar(pg, 1000); await cerrar_recorrido(pg); await ir(pg, 'today'); await esperar(pg, 300)
        d2 = await guardado(pg)
        R[f'ok_{k}_tarjeta_sigue_tras_recargar'] = await tarjeta_visible(pg)
        R[f'ok_{k}_tras_recargar_bkAt_igual'] = d2['s_bkAt'] == VIEJA and d2['ls_bkAt'] == VIEJA and nudge_bk(d2['s_nudge']) is None and nudge_bk(d2['ls_nudge']) is None
    else:
        R[f'ok_{k}_aviso_listo'] = av == limpio(T['done'])
        R[f'ok_{k}_baja_archivo'] = bajo
        R[f'ok_{k}_bkAt_hoy'] = d['s_bkAt'] == HOY and d['ls_bkAt'] == HOY
        R[f'ok_{k}_nudge_bk_hoy'] = nudge_bk(d['s_nudge']) == HOY and nudge_bk(d['ls_nudge']) == HOY
        R[f'ok_{k}_tarjeta_se_va'] = not await tarjeta_visible(pg)
    R[f'errores_{k}'] = [e for e in errs if 'sin blob' not in e]   # el error puesto a propósito no cuenta; cualquier otro sí
    await ctx.close()


async def principal(nueva):
    R = {}
    for falla in (False, True):
        for via in ('tarjeta', 'ajustes'):
            await caso(nueva, R, via, falla)
    return R

correr('copiafalla', principal)
