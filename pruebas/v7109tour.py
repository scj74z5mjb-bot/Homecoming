"""v7109tour.py · prueba independiente de spec «6be.4» (v7.109): el recorrido del PRO siempre que se prende el PRO.

Regla 12: la escribe un agente que no construyó el código. Se usa de la app solo lo que ya existía para LLEGAR (estado en localStorage, pestañas,
[data-action=pf-pro] y [data-action=pf-toggle] de la hoja del PRO, header [data-action=settings], #restoreFile y #confirmYes, el recorrido
#tour/#tourN/#tourT/#tourNext) y para LEER (S.tourStep, S.proTour, S.pro.on, tab, la hoja abierta). Las claves S.tourStep / S.proTour las nombra
el spec o el código de v7.108. No se lee ninguna marca nueva de v7.109 salvo S.proStep, que solo se anota (info) y no se exige.

  h5       H5  Tu plata a medias en el paso 2 (S.tourStep guardado); «Activar» el PRO: sale el del PRO; terminarlo con «Listo» no borra el paso de
               Tu plata (S.tourStep igual) ni lo cambia a uno del PRO; al recargar, Tu plata sigue en el paso 2 (2 de N)
  h7       H7  «Activar» y, antes de que salga el recorrido (350 ms), se abre una hoja (Ajustes), y en otra pasada una confirmación: el del PRO no
               sale con la hoja o la confirmación abierta; S.proTour sigue en 1; al cerrar, en Tu plata, sale
  respaldo     restaurar un archivo con el PRO prendido en un teléfono con el PRO apagado: en Tu plata sale el del PRO; con el PRO apagado: no sale

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v7109tour.py
  APP=ruta/a/index.html_o_carpeta python v7109tour.py        (otra versión de la app, p. ej. la v7.108, para ver que falla)
  SOLO=h5,h7 python v7109tour.py ; FONTCONFIG_FILE=$PWD/letra-angosta.conf python v7109tour.py
Reloj fijo (28 oct 2026). Sale con assert si algún ok_* es falso. No comprobado en iPhone ni en WebKit.
"""
import asyncio, json, os, shutil, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
_app = os.environ.get('APP')
if _app and os.path.isfile(_app):          # un index.html suelto: se sirve desde una copia de app/ con ese index.html
    _d = tempfile.mkdtemp(prefix='v7109-')
    shutil.copytree(os.path.join(AQUI, '..', 'app'), _d, dirs_exist_ok=True)
    shutil.copyfile(_app, os.path.join(_d, 'index.html'))
    os.environ['APP'] = _d
sys.argv = sys.argv[:1]
sys.path.insert(0, os.path.join(AQUI, 'v7100'))
sys.path.insert(0, os.path.join(AQUI, 'v7105'))
import _v7100  # noqa: E402
from _v7100 import esperar, norm, TX  # noqa: E402
from _v780 import est_base, grp_de, MAQUETA_A  # noqa: E402
from _v790 import ok, resultado, CHROME, async_playwright  # noqa: E402

TITULOS = {norm(TX['es'][k]) for k in ('pro_t1_t', 'pro_t2_t', 'pro_t3_t', 'pro_t4_t')}
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]


def estado(pro_on, tour_tu_plata=None):
    """Tu plata sin ver (no está 'money' ni 'savings' en tips), Hoy visto, con grupos guardados; el PRO como se pida."""
    e = est_base(grp=grp_de(MAQUETA_A), on=pro_on)
    e['tips'] = {'today': True, 'debts': True, 'progress': True}
    e['toured'] = True
    if tour_tu_plata is not None:
        e['tourStep'] = tour_tu_plata
    return e


async def abrir(b, est_):
    return await _v7100.abrir(b, 390, 844, est_, 'light', 'es', mov='reduce')


async def S_(pg):
    return await pg.evaluate("()=>({tab,hoja:document.getElementById('sheet').classList.contains('open'),"
                             "ask:askOpen(),"
                             "on:!!(S.pro&&S.pro.on),proTour:S.proTour===undefined?null:S.proTour,tourStep:S.tourStep===undefined?null:S.tourStep,"
                             "proStep:S.proStep===undefined?null:S.proStep,tips:S.tips||null})")


async def titulos_vistos(pg, seg):
    """Títulos de recorrido que salen en `seg` segundos."""
    vio, t0 = set(), asyncio.get_event_loop().time()
    while asyncio.get_event_loop().time() - t0 < seg:
        x = await _v7100.leer(pg)
        if x:
            vio.add(norm(x['t']))
        await esperar(pg, 150)
    return vio


async def activar_pro(pg, y_luego=''):
    """El camino normal: Tu plata, la fila del PRO, «Activar». `y_luego`: JS que corre en el mismo instante del toque (antes de que pase
    el temporizador del recorrido, 350 ms), para tener algo abierto encima de forma que no dependa de la velocidad de la máquina."""
    await _v7100.ir(pg, 'savings')
    await pg.click('#view [data-action=pf-pro]'); await esperar(pg, 650)
    if y_luego:
        await pg.evaluate("(js)=>{document.querySelector('#sheetBody [data-action=pf-toggle]').click();(new Function(js))()}", y_luego)
    else:
        await pg.click('#sheetBody [data-action=pf-toggle]')


def es_pro(x):
    return bool(x) and norm(x['t']) == norm(TX['es']['pro_t1_t'])


async def h5(b):
    R = {'errores': []}
    ctx, pg, errs = await abrir(b, estado(False))
    try:
        # Tu plata a medias: se abre solo (no está visto), «Siguiente» una vez, y se sale como sale la gente: recargando la app
        await _v7100.ir(pg, 'savings')
        p1 = await _v7100.sale(pg)
        ok(R, 'control_tu_plata_sale_sola', bool(p1) and norm(p1['t']) not in TITULOS and p1['n'].startswith('1 de'), p1 and p1['t'])
        await pg.click('#tourNext'); await esperar(pg, 900)
        p2 = await _v7100.quieto(pg)
        ok(R, 'control_tu_plata_paso_2', bool(p2) and p2['n'].startswith('2 de'), p2 and p2['n'])
        total = int(p2['n'].split(' de ')[1]) if p2 else None
        s0 = await S_(pg)
        ok(R, 'control_paso_guardado', bool(s0['tourStep']) and s0['tourStep'].get('i') == 1, s0)
        paso = s0['tourStep']
        await _v7100.recargar(pg)
        # al volver a Tu plata sale en el paso 2; se cierra con la pestaña de Hoy (otra forma de irse a medias: se guarda el paso, no se da por visto)
        await _v7100.ir(pg, 'savings')
        p2b = await _v7100.sale(pg)
        ok(R, 'control_recarga_vuelve_al_2', bool(p2b) and p2b['n'].startswith('2 de'), p2b and p2b['n'])
        await pg.evaluate("()=>endTour(false)"); await esperar(pg, 600)   # cerrado a medias (no «Saltar» ni «Listo»): como hacen el atrás o una hoja
        s1 = await S_(pg)
        ok(R, 'control_a_medias_guardado', s1['tourStep'] == paso and not (s1['tips'] or {}).get('money') and not (s1['tips'] or {}).get('savings'), s1)
        # activar el PRO el camino normal
        await activar_pro(pg)
        p = await _v7100.sale(pg, 7000)
        s2 = await S_(pg)
        ok(R, 'pro_sale', es_pro(p) and p['n'].startswith('1 de'), {'paso': p and (p['t'], p['n']), 'estado': s2})
        # terminarlo con «Listo»
        pasos = await _v7100.recorrer(pg, p) if p else []
        # v8, spec 6v8.29 (c) (Wil 16 nov 23:08:06Z): el del PRO es un paso, «Tus grupos» con rec_pro_b, y «Listo» (antes tres: pro_t1_t, pro_t2_t, pro_t3_t).
        # Falla con 8b298021 (los tres de antes)
        ok(R, 'pro_un_paso_y_listo', [(norm(x['t']), norm(x['b'])) for x in pasos] == [(norm(TX['es']['pro_t1_t']), norm(TX['es']['rec_pro_b']))],
           [x['t'] for x in pasos])
        await esperar(pg, 1500)
        s3 = await S_(pg)
        R['info_tu_plata_sale_enseguida_tras_el_pro'] = not await _v7100.no_sale(pg, 2500)
        ok(R, 'tu_plata_conserva_su_paso', s3['tourStep'] == paso, {'antes': paso, 'despues': s3['tourStep']})
        ok(R, 'tu_plata_sigue_sin_verse', not (s3['tips'] or {}).get('money') and not (s3['tips'] or {}).get('savings'), s3['tips'])
        ok(R, 'pro_ya_no_pendiente', s3['proTour'] is None, s3['proTour'])
        R['info_proStep_despues'] = s3['proStep']
        # recargar: Tu plata sigue en el paso 2
        await _v7100.recargar(pg)
        s4 = await S_(pg)
        ok(R, 'recarga_conserva_el_paso', s4['tourStep'] == paso, s4)
        await _v7100.ir(pg, 'savings')
        q = await _v7100.sale(pg, 7000)
        ok(R, 'recarga_tu_plata_vuelve_al_paso_2', bool(q) and norm(q['t']) not in TITULOS and q['n'] == f'2 de {total}', q and (q['t'], q['n']))
    finally:
        R['errores'] += errs[:3]
        await ctx.close()
    return R


async def h7_una(b, R, k, abrir_encima, cerrar):
    ctx, pg, errs = await abrir(b, estado(False))
    try:
        await activar_pro(pg, abrir_encima)   # justo después del toque, antes de los 350 ms en que sale el recorrido
        await esperar(pg, 300)
        vio = await titulos_vistos(pg, 3.0)
        s1 = await S_(pg)
        ok(R, f'{k}_encima_abierto', s1['hoja'] if k == 'hoja' else s1['ask'], s1)
        ok(R, f'{k}_no_sale_con_algo_encima', not (vio & TITULOS), sorted(vio))
        ok(R, f'{k}_sigue_pendiente', s1['proTour'] == 1 and s1['on'], s1)
        await cerrar(pg)
        p = await _v7100.sale(pg, 7000)
        s2 = await S_(pg)
        ok(R, f'{k}_al_cerrar_sale', es_pro(p) and s2['tab'] == 'savings', {'paso': p and (p['t'], p['n']), 'estado': s2})
    finally:
        R['errores'] += errs[:3]
        await ctx.close()


async def h7(b):
    R = {'errores': []}

    hoja = 'shEss()'   # «Lo básico»: una hoja de las de siempre (Ajustes es una pantalla, no una hoja)

    async def cerrar_hoja(pg):
        await pg.evaluate("()=>closeSheet()"); await esperar(pg, 700)

    confirmacion = "ask('¿Seguro?','Sí').then(function(){})"

    async def cerrar_conf(pg):
        await pg.click('#confirmNo'); await esperar(pg, 700)

    await h7_una(b, R, 'hoja', hoja, cerrar_hoja)
    await h7_una(b, R, 'confirmacion', confirmacion, cerrar_conf)
    return R


async def restaurar(pg, e_archivo):
    f = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False, encoding='utf-8')
    json.dump(e_archivo, f, ensure_ascii=False); f.close()
    try:
        await pg.click('header [data-action=settings]'); await esperar(pg, 700)
        # el archivo está detrás de «Más ›» en Ajustes si hace falta; #restoreFile existe en la página
        if not await pg.query_selector('#restoreFile'):
            await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=ayuda] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla ayuda (fila 45, 6v8.40)');b.click()})()"); await pg.click('#sheet.open [data-action=more]'); await esperar(pg, 500)
        await pg.set_input_files('#restoreFile', f.name); await esperar(pg, 500)
        await pg.click('#confirmYes'); await esperar(pg, 1200)
    finally:
        os.unlink(f.name)


async def respaldo(b):
    R = {'errores': []}
    for k, pro_archivo in (('prendido', True), ('apagado', False)):
        ctx, pg, errs = await abrir(b, estado(False))
        try:
            s0 = await S_(pg)
            ok(R, f'control_{k}_antes_apagado', not s0['on'] and s0['proTour'] is None, s0)
            arch = estado(pro_archivo)
            await restaurar(pg, arch)
            s1 = await S_(pg)
            ok(R, f'control_{k}_restaurado', s1['on'] == pro_archivo, s1)
            await _v7100.ir(pg, 'savings')
            p = await _v7100.sale(pg, 7000) if pro_archivo else None
            vio = await titulos_vistos(pg, 4.5) if not pro_archivo else set()
            s2 = await S_(pg)
            if pro_archivo:
                ok(R, 'prendido_sale_en_tu_plata', es_pro(p), {'paso': p and (p['t'], p['n']), 'estado': s2})
            else:
                ok(R, 'apagado_no_sale_el_del_pro', not (vio & TITULOS) and s2['proTour'] is None, {'vio': sorted(vio), 'estado': s2})
        finally:
            R['errores'] += errs[:3]
            await ctx.close()
    return R


CASOS = [('h5', h5), ('h7', h7), ('respaldo', respaldo)]


async def main():
    fallan = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for nombre, fn in CASOS:
            if SOLO and nombre not in SOLO:
                continue
            try:
                R = await fn(b)
            except Exception as e:  # noqa: BLE001
                R = {'excepcion': repr(e)[:600], 'errores': []}
            malos = resultado(R)
            print(json.dumps({'caso': nombre, 'app': os.environ.get('APP') or 'app', **R, 'fallan': malos}, ensure_ascii=False)); sys.stdout.flush()
            if malos:
                fallan.append((nombre, malos))
        await b.close()
    assert not fallan, fallan


if __name__ == '__main__':
    asyncio.run(main())
