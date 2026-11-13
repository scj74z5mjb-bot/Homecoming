"""l30 · D7 (spec 6l S), Deudas: «+ Agregar una deuda» después de una compra a cuotas viene como compra a cuotas «en esta sesión»
(regla 10 del constructor de v7.56). Esa memoria es de los datos que estás usando: cuando los datos se reemplazan enteros, la siguiente deuda
nueva viene como siempre (Tarjeta), igual que después de recargar. «Borrar todo» deja la app como nueva (ya borra hasta el borrador de
Armá tu plan); «Datos de ejemplo», restaurar un archivo y conectarse al plan de otro teléfono cambian todas las deudas.
Guion: la sonda pd7.py del adversario de v7.56 (hallazgo H2, cierre de v7.56), con asserts; se agregan restaurar y conectarse.
Falla con d7a4dee (antes del arreglo): después de borrar, del ejemplo, de restaurar y de conectarse viene «Compra a cuotas».
CONTROL: recargar ya pasaba con d7a4dee; las precondiciones comprueban que la memoria sí estaba puesta antes de reemplazar los datos.
«conectar» levanta ../../servidor/local.mjs con node (la misma lógica de la bóveda, en memoria), como iniciotest.py (k3)."""
import os, sys, json, tempfile, subprocess, asyncio
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *
from _comun import _puerto as puerto_libre   # el mismo puerto al azar entre 20000 y 60000 que usa el servidor de la app

TELE = dict(tipo='cuotas', nombre='Tele', minimo=25000, cuotas=6, dia=20)
INICIO = estado([deuda('t', 'Tarjeta', 'card', 300000, 15000, 10)], budget=15000)
OTRO = estado([deuda('p', 'Préstamo del otro', 'loan', 800000, 40000, 5)], budget=40000)


async def confirmar(pg):
    if await pg.locator('#confirmYes').count() and await pg.is_visible('#confirmYes'):
        await pg.click('#confirmYes'); await esperar(pg, 800)


async def memoria_puesta(pg, R, k):
    """En Deudas: la primera deuda nueva viene como Tarjeta; se guarda la compra a cuotas «Tele»; la siguiente viene como compra a cuotas."""
    await nueva_deuda_deudas(pg)
    R[k + '_primera'] = await tipo_elegido(pg, '#dType')
    await guardar_deuda_deudas(pg, TELE)
    await nueva_deuda_deudas(pg)
    R[k + '_despues_de_cuotas'] = await tipo_elegido(pg, '#dType')
    R[f'ok_{k}_precondicion_memoria_puesta'] = R[k + '_primera'] == 'Tarjeta' and R[k + '_despues_de_cuotas'] == 'Compra a cuotas'
    await cerrar_hoja(pg)


async def respaldo_y_codigo(A):
    """Como iniciotest.py: A enciende el respaldo (clave de rescate confirmada) y pide el código para conectar otro teléfono."""
    await A.evaluate("closeSheet(true);shSettings();shSync()"); await esperar(A, 400)
    await A.click('[data-action=sync-on]'); await esperar(A, 400)
    clave = await A.inner_text('#syncKey')
    await A.click('[data-action=sync-saved]'); await esperar(A, 400)
    await A.fill('#syConf', clave[-4:]); await A.click('[data-action=sync-confirm]')
    await A.wait_for_function("!!SY&&SY.ver!=null", timeout=60000); await esperar(A, 300)
    await A.evaluate("closeSheet(true);shSettings();shSync()"); await esperar(A, 400)
    await A.click('[data-action=sync-pair]')
    codigo = (await (await A.wait_for_selector('#syncCode', timeout=60000)).inner_text()).strip()
    await A.evaluate("closeSheet(true)")
    return codigo


async def caso(nueva):
    R = {}
    for k in ('borrar', 'ejemplo', 'restaurar', 'conectar', 'control_recarga'):
        srv = None; ctxs = []
        try:
            init = None
            if k == 'conectar':
                puerto = puerto_libre(); api = f'http://127.0.0.1:{puerto}'; init = f"window.HC_RESPALDO=true;window.HC_API='{api}'"  # v7.62 · U1: respaldo encendido
                srv = subprocess.Popen(['node', os.path.join(AQUI, '..', '..', 'servidor', 'local.mjs'), str(puerto)], stdout=subprocess.PIPE, text=True)
                linea = await asyncio.get_event_loop().run_in_executor(None, srv.stdout.readline)
                R['ok_conectar_servidor_listo'] = 'listo' in linea
            ctx, pg, errs = await nueva(reloj='2026-10-06T10:00:00-06:00', reducir=True, init=init); ctxs.append(ctx)
            await inyectar(pg, INICIO)
            await memoria_puesta(pg, R, k)
            if k == 'borrar':
                await abrir_ajustes(pg); await pg.evaluate("(()=>{if(document.querySelector('#view .aj-grupo')){document.querySelectorAll('#view .aj-cab[aria-expanded=false]').forEach(b=>b.click());return}document.querySelector('#view [data-action=more],#sheet [data-action=more]').click()})()"); await esperar(pg, 450)
                await pg.click('#sheet [data-action=reset], #view [data-action=reset]'); await esperar(pg, 450); await confirmar(pg)
                R['borrar_en_bienvenida'] = await pg.evaluate("()=>onb()")
                await bienvenida(pg, debt='500000', pay='30000', sal='900000')
                R['borrar_deudas_despues'] = await pg.evaluate("()=>S.debts.map(d=>[d.name,d.type])")
                R['ok_borrar_precondicion_datos_nuevos'] = R['borrar_deudas_despues'] == [['Todas mis deudas', 'loan']]
            elif k == 'ejemplo':
                await abrir_ajustes(pg); await pg.evaluate("document.querySelectorAll('#view .aj-cab[aria-expanded=false]').forEach(b=>b.click())"); await pg.click('#view [data-action=more]'); await esperar(pg, 450)
                await pg.click('#sheet [data-action=demo-load][data-k=base]'); await esperar(pg, 450); await confirmar(pg)
                await cerrar_recorrido(pg); await sin_consejos(pg)
                R['ejemplo_deudas'] = await pg.evaluate("()=>S.debts.map(d=>[d.name,d.type])")
                R['ok_ejemplo_precondicion_datos_nuevos'] = not any(n == 'Tele' for n, _ in R['ejemplo_deudas']) and len(R['ejemplo_deudas']) > 0
            elif k == 'restaurar':
                f = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False); json.dump(OTRO, f); f.close()
                await abrir_ajustes(pg)
                await pg.set_input_files('#restoreFile', f.name); await esperar(pg, 500); await confirmar(pg)
                os.unlink(f.name)
                await cerrar_recorrido(pg); await sin_consejos(pg)
                R['restaurar_deudas'] = await pg.evaluate("()=>S.debts.map(d=>[d.name,d.type])")
                R['ok_restaurar_precondicion_datos_nuevos'] = R['restaurar_deudas'] == [['Préstamo del otro', 'loan']]
            elif k == 'conectar':
                ctxA, A, errA = await nueva(reloj='2026-10-06T10:00:00-06:00', reducir=True, init=init); ctxs.append(ctxA)
                await inyectar(A, OTRO)
                codigo = await respaldo_y_codigo(A)
                R['ok_conectar_codigo'] = len(codigo) == 11 and codigo[5] == '-'
                await pg.evaluate("()=>{closeSheet(true);shSettings();shSync()}"); await esperar(pg, 450)
                await pg.click('#sheet [data-action=sync-join]'); await esperar(pg, 450)
                await pg.fill('#syIn', codigo); await pg.click('#sheet [data-action=sync-join-go]')
                for _ in range(120):          # la app pregunta si reemplaza lo tuyo (sy_join_replace) y después baja el plan del otro
                    if await pg.locator('#confirmYes').count() and await pg.is_visible('#confirmYes'):
                        await pg.click('#confirmYes')
                    if await pg.evaluate("()=>!!SY&&SY.ver!=null"):
                        break
                    await esperar(pg, 250)
                await esperar(pg, 600); await cerrar_recorrido(pg); await sin_consejos(pg)
                R['conectar_deudas'] = await pg.evaluate("()=>S.debts.map(d=>[d.name,d.type])")
                R['ok_conectar_precondicion_datos_del_otro'] = R['conectar_deudas'] == [['Préstamo del otro', 'loan']]
                # las líneas «Failed to load resource» de la bóveda las escribe el navegador, no la app (como iniciotest.py k3)
                R['errores_conectar_A'] = [e for e in errA if not ('Failed to load resource' in e and api in e)]
                errs[:] = [e for e in errs if not ('Failed to load resource' in e and api in e)]
            else:
                await pg.reload(); await esperar(pg, 900); await cerrar_recorrido(pg)
            await nueva_deuda_deudas(pg)
            R[k + '_nueva_despues'] = await tipo_elegido(pg, '#dType')
            R[f'ok_{k}_la_siguiente_viene_como_tarjeta'] = R[k + '_nueva_despues'] == 'Tarjeta'
            R[f'errores_{k}'] = list(errs)
        finally:
            for c in ctxs:
                try: await c.close()
                except Exception: pass
            if srv: srv.terminate()
    return R

if __name__ == '__main__':
    correr('l30', caso)
