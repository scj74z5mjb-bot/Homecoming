"""logros_recorrido.py · Logros y avisos con el recorrido (spec 6bx.5, v7.116): los cuatro arreglos menores (a)–(d) y el destello (e).

Regla 12: lo escribió un agente que no escribió el spec ni el código. Lo esperado sale de 6bx.5 (y de 6bq.3, 6br.2, 6at.1, 6z.9 y 116-Q31 a Q33,
que cita). De la app se usa solo lo que ya existía en la v7.115 para LLEGAR (el estado en localStorage; «¿Cómo funciona esta pantalla?»
#view [data-action=tour]; #tourNext, #tourSkip, tourEl() para tocar lo iluminado; «Anotar un pago extra» #view [data-action=extra]; toast(),
achToast(), checkAchievements(), startTour(), TIPS y S.tourStep desde page.evaluate, que es lo que el spec manda usar; bkDownload() y #restoreFile
para exportar y restaurar) y para LEER (#toast: su clase «on» y su texto, con un vigía MutationObserver puesto antes de que cargue la página;
#sheet.open, #confirm.open; toastLater, que el spec nombra; SH_KEYS; S y localStorage).

Casos (cada uno imprime un JSON; ok_* tienen que ser verdaderos). Los que FALLAN con la v7.115:
  a_aviso_no_sale_encima · (a) «Ahorro actualizado: …» a la vista; empieza el recorrido; en el paso de «Ya pagué» se toca lo iluminado y se abre su
                           hoja; mirando cada 20 ms hasta 3 s: el aviso nunca está a la vista con la hoja abierta. Después (cerrar la hoja, saltar
                           el recorrido) tampoco sale (116-Q31: se descarta).
  b_dos_logros_en_fila   · (b) un logro a la vista al empezar y otro que llega durante el recorrido (achToast); al terminar con «Listo», el primero
                           queda 4 s (±150 ms) antes de que salga el segundo, y el segundo también 4 s (±150 ms). Con la v7.115 el primero ~2,8 s.
  c_recargar_hoja        · (c) con una hoja abierta se gana «Primer pago anotado» y se recarga sin cerrarla: al abrir, «Logro nuevo: Primer pago
                           anotado» sale una vez y queda 300 ms o más; al recargar otra vez, no sale.
  c_recargar_recorrido   · (c) lo mismo con el recorrido abierto: sale al terminarlo (si el recorrido vuelve al abrir, no sale mientras esté).
  d_sin_pasos            · (d) un aviso a la vista, TIPS.today=()=>[] y startTour('today'): el aviso sigue con la clase «on», toastLater queda
                           vacío, y al terminar después un recorrido de verdad ese aviso no sale.
  e_sin_destello         · (e) recorrido de Hoy en «Ya pagué», se toca lo iluminado (abre su hoja), se gana un logro con la hoja abierta (queda en la
                           fila) y se cierra la hoja sin anotar. Un MutationObserver y un registro en cada requestAnimationFrame anotan cada vez que
                           el logro está a la vista: mientras el recorrido no termine, nada; al terminar con «Listo», sale entero (300 ms o más).
CONTROLES (pasan con la v7.115; el mutante que mata cada uno está en el informe):
  ctrl_a_listo_sin_hoja  · (a) el recorrido termina con «Listo» y sin hoja: el aviso común sale como hoy.
  ctrl_b_un_logro        · (b) con un solo logro, sale a los 300 ms (±150) de terminar, como hoy.
  ctrl_c_visto           · (c) un logro que ya se vio entero no sale otra vez al recargar.
  ctrl_c_roto            · (c) achWait roto en lo guardado (texto, null, un id que no existe, uno que no está ganado): abre sin errores y sin aviso.
  ctrl_c_sin_sync        · (c) la clave no viaja a otro teléfono: «achWait» no está en SH_KEYS.
  ctrl_c_exportar        · (c) con un logro esperando (hoja abierta), «Exportar» da un archivo sin achWait.
  ctrl_c_restaurar       · (c) restaurar un archivo con achWait: ["pay1"] y pay1 ganado no saca «Logro nuevo».
  (y el que FALLA) c_restaurar_vacia · (c) lo mismo, y S.achWait queda vacío. El spec lo pone como control que «pasa solo» con la v7.115, pero la
                           v7.115 deja en S la clave que trae el archivo (S.achWait = ["pay1"], medido): esta parte falla con la v7.115.
  ctrl_d_con_pasos       · (d) con pasos, startTour sí guarda el aviso y sale al terminar (6e8 B), como hoy.
  ctrl_e_no_sigue        · (e) igual que e_sin_destello, pero antes de cerrar se borra S.tourStep: el logro sale dentro de 1 s después de cerrar.
Uso: python logros_recorrido.py [carpeta de la app] (o APP=carpeta; sin nada, ../../app). SOLO=caso,… Reloj fijo (14 nov 2026, 10:00 en Costa
Rica), 390 × 844, reducir movimiento. Solo Chromium; no comprobado en iPhone. La clave se llama «achWait» como en el spec (6bx.5 c).
"""
import asyncio, json, os, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v7115'))
from logro_una_vez import (abrir, est, deuda, correr_casos, cerrar, marca, salidas, sale, recorrido_abierto, saltar, AHORA, estado_guardado,  # noqa: E402
                           sin_errores, reloj)

HOY = '2026-11-14'
LOGRO = 'Logro nuevo: Primer pago anotado'          # ach_new + ach_pay1 (los textos de la v7.115, sin cambio: 6bx «Texto nuevo: ninguno»)
LOGRO2 = 'Logro nuevo: Primer ahorro'                # ach_new + ach_fund0
AVISO_PREF = 'Ahorro actualizado'                    # fund_toast_add «Ahorro actualizado: {fund}.»
DURA_LOGRO, DURA_AVISO, TOL = 4000, 2600, 150

# el vigía, puesto ANTES de que cargue la página (sirve también después de recargar): cada cambio del aviso en window.__lg
VIGIA_INIT = r"""(()=>{const go=()=>{const e=document.getElementById('toast');if(!e){setTimeout(go,5);return;}if(window.__lg)return;window.__lg=[];let prev=null;
 const ab=id=>{const x=document.getElementById(id);return !!x&&x.classList.contains('open')};
 const f=()=>{const on=e.classList.contains('on'),tx=(e.textContent||'').replace(/\s+/g,' ').trim();const k=on+'|'+tx;if(k===prev)return;prev=k;
  let rec=false;try{rec=typeof tourI!=='undefined'&&tourI>=0}catch(_){}
  window.__lg.push({ms:Math.round(performance.now()),on,tx,hoja:ab('sheet'),conf:ab('confirm'),rec})};
 new MutationObserver(f).observe(e,{attributes:true,childList:true,characterData:true,subtree:true});f()};
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();})()"""


def deudas():
    return [deuda('v', 'Tarjeta Roja', 'card', 300000, 25000, 20, apr=36), deuda('p', 'Préstamo Azul', 'loan', 900000, 40000, 25, apr=20)]


def estado_base():
    return est(deudas(), [], payday=30, budget=90000)


async def abrir_limpio(nueva, e=None, W=390, H=844):
    """La app con el estado; lo que ya está ganado al abrir se marca ganado y se recarga, para que no salga ningún logro al abrir."""
    ctx, pg, errs = await abrir(nueva, e or estado_base(), HOY, W=W, H=H, init=[VIGIA_INIT])
    await pg.evaluate("()=>{S.earned=Array.from(new Set([...(S.earned||[]),...achievements().filter(a=>a.ok).map(a=>a.id)]));save(true)}")
    await recargar(pg)
    return ctx, pg, errs


async def recargar(pg, espera=1200):
    await pg.reload()
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0&&window.__lg}")
    await pg.wait_for_timeout(espera)


GANAR_PAY1 = """()=>{S.payments.push({id:'t_pay1',debt:'v',date:localISO(),total:25000,interest:9000,ins:0});save(true);checkAchievements();return (S.earned||[]).includes('pay1')}"""


async def apariciones(pg, desde, tx):
    """Cada vez que `tx` se encendió desde la marca: [inicio, ms a la vista] (si sigue a la vista, hasta ahora)."""
    return await pg.evaluate("""([d,tx])=>{const L=window.__lg,out=[];for(let i=d;i<L.length;i++){if(L[i].on&&L[i].tx===tx&&!(i>0&&L[i-1].on&&L[i-1].tx===tx)){
      const j=L.findIndex((x,k)=>k>i&&!(x.on&&x.tx===tx));out.push([L[i].ms,(j>=0?L[j].ms:Math.round(performance.now()))-L[i].ms,L[i].hoja,L[i].rec]);}}return out}""", [desde, tx])


async def empezar_recorrido(pg):
    await pg.evaluate("()=>window.scrollTo(0,0)")
    await pg.locator('#view [data-action=tour]').first.click()       # «¿Cómo funciona esta pantalla?»
    await pg.wait_for_timeout(800)
    return await recorrido_abierto(pg)


async def ir_al_paso_ya_pague(pg):
    """Siguiente hasta que lo iluminado es «Ya pagué» (el botón [data-action=pay] o su tarjeta). Devuelve True si llegó."""
    for _ in range(4):
        es = await pg.evaluate("()=>{const e=tourEl();return !!e&&(e.matches('[data-action=pay]')||!!e.querySelector('[data-action=pay]'))}")
        if es:
            return True
        await pg.locator('#tourNext').click()
        await pg.wait_for_timeout(600)
    return False


async def tocar_iluminado(pg):
    p = await pg.evaluate("()=>{const e=tourEl();const b=e.matches('[data-action=pay]')?e:(e.querySelector('[data-action=pay]')||e);const r=b.getBoundingClientRect();"
                          "return {x:r.left+r.width/2,y:r.top+Math.min(r.height/2,30)}}")
    await pg.mouse.click(p['x'], p['y'])


async def terminar_con_listo(pg):
    """«Siguiente» hasta «Listo» y «Listo». Devuelve performance.now() en el toque de «Listo» (None si no había recorrido)."""
    for _ in range(8):
        if not await recorrido_abierto(pg):
            return None
        txt = (await pg.locator('#tourNext').inner_text()).strip()
        if txt in ('Listo', 'Done'):
            t0 = await pg.evaluate("()=>{const t=performance.now();document.getElementById('tourNext').click();return Math.round(t)}")
            await pg.wait_for_timeout(100)
            return t0
        await pg.locator('#tourNext').click()
        await pg.wait_for_timeout(600)
    return None


def cerrar_caso(R, errs):
    R['errores'] = sin_errores(errs)
    return R


# ---------------------------------------------------------------- (a)
async def _a(nueva, con_hoja):
    R = {}
    ctx, pg, errs = await abrir_limpio(nueva)
    await pg.evaluate("()=>{toast(t('fund_toast_add',{fund:money(50000)}));return 0}")
    await pg.wait_for_timeout(400)
    a = await pg.evaluate(AHORA)
    R['ok_pre_aviso_a_la_vista'] = a['on'] and a['tx'].startswith(AVISO_PREF)
    aviso = a['tx']
    m0 = await marca(pg)
    R['ok_pre_recorrido'] = await empezar_recorrido(pg)
    R['ok_pre_el_recorrido_lo_guarda'] = not (await pg.evaluate(AHORA))['on']
    if con_hoja:
        R['ok_pre_paso_ya_pague'] = await ir_al_paso_ya_pague(pg)
        await tocar_iluminado(pg)
        await pg.wait_for_timeout(60)
        vistos = await pg.evaluate("""(p)=>new Promise(r=>{const out=[];let n=0;const t0=performance.now();const id=setInterval(()=>{n++;const e=document.getElementById('toast'),s=document.getElementById('sheet');
          const on=e.classList.contains('on'),tx=(e.textContent||'').replace(/\\s+/g,' ').trim(),h=!!s&&s.classList.contains('open');
          if(on&&tx.startsWith(p)&&h)out.push(Math.round(performance.now()-t0));if(performance.now()-t0>=3000){clearInterval(id);r({out,n,hoja:h})}},20)})""", AVISO_PREF)
        R['info_muestras'] = vistos['n']
        R['ok_pre_hoja_abierta'] = vistos['hoja']
        R['info_ms_con_el_aviso_sobre_la_hoja'] = vistos['out'][:10]
        R['ok_el_aviso_no_sale_encima_de_la_hoja'] = not vistos['out'] and not [x for x in await salidas(pg, m0, aviso) if x['hoja']]
        m1 = await marca(pg)
        await cerrar(pg)
        await pg.wait_for_timeout(900)
        for _ in range(3):
            if await saltar(pg):
                await pg.wait_for_timeout(500)
        await pg.wait_for_timeout(3500)
        R['info_despues'] = await salidas(pg, m1)
        R['ok_tampoco_sale_despues'] = not await salidas(pg, m1, aviso)
    else:
        t0 = await terminar_con_listo(pg)
        R['ok_pre_listo'] = t0 is not None
        R['ok_sale_al_terminar'] = await sale(pg, aviso, m0, 2000)
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def a_aviso_no_sale_encima(nueva):
    return await _a(nueva, True)


async def ctrl_a_listo_sin_hoja(nueva):
    return await _a(nueva, False)


# ---------------------------------------------------------------- (b)
async def _b(nueva, dos):
    R = {}
    ctx, pg, errs = await abrir_limpio(nueva)
    m0 = await marca(pg)
    await pg.evaluate("(m)=>{achToast(m);return 0}", LOGRO)
    await pg.wait_for_timeout(500)
    a = await pg.evaluate(AHORA)
    R['ok_pre_logro_a_la_vista'] = a['on'] and a['tx'] == LOGRO
    R['ok_pre_recorrido'] = await empezar_recorrido(pg)
    if dos:
        await pg.evaluate("(m)=>{achToast(m);return 0}", LOGRO2)
        await pg.wait_for_timeout(300)
    R['ok_pre_nada_a_la_vista_en_el_recorrido'] = not (await pg.evaluate(AHORA))['on']
    m1 = await marca(pg)
    t0 = await terminar_con_listo(pg)
    R['ok_pre_listo'] = t0 is not None
    await pg.wait_for_timeout(9500 if dos else 5000)
    p1 = await apariciones(pg, m1, LOGRO)
    p2 = await apariciones(pg, m1, LOGRO2)
    R['info_primero'] = [[x[0] - (t0 or 0), x[1]] for x in p1]
    R['info_segundo'] = [[x[0] - (t0 or 0), x[1]] for x in p2]
    R['info_todo'] = (await pg.evaluate("(d)=>window.__lg.slice(d)", m1))[:12]
    if dos:
        R['ok_cada_uno_sale_una_vez'] = len(p1) == 1 and len(p2) == 1
        R['ok_en_el_orden_en_que_llegaron'] = bool(p1 and p2) and p1[0][0] < p2[0][0]
        R['ok_el_primero_4_s_antes_del_segundo'] = bool(p1 and p2) and abs((p2[0][0] - p1[0][0]) - DURA_LOGRO) <= TOL and abs(p1[0][1] - DURA_LOGRO) <= TOL
        R['ok_el_segundo_tambien_4_s'] = bool(p2) and abs(p2[0][1] - DURA_LOGRO) <= TOL
    else:
        R['ok_sale_una_vez'] = len(p1) == 1
        R['ok_sale_a_los_300_ms'] = bool(p1) and abs(p1[0][0] - t0 - 300) <= TOL
        R['ok_dura_4_s'] = bool(p1) and abs(p1[0][1] - DURA_LOGRO) <= TOL
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def b_dos_logros_en_fila(nueva):
    return await _b(nueva, True)


async def ctrl_b_un_logro(nueva):
    return await _b(nueva, False)


# ---------------------------------------------------------------- (c)
async def despues_de_abrir(pg, R, n, espera_logro=True):
    """Recién abierta: si hay hoja o recorrido, se espera 1,5 s mirando que el logro no salga y se cierra/salta; después, cuántas veces sale el logro."""
    m = 0
    tuvo = {'hoja': await pg.evaluate("()=>!!document.querySelector('#sheet.open')"), 'rec': await recorrido_abierto(pg)}
    R[f'info_{n}_al_abrir'] = tuvo
    if tuvo['hoja'] or tuvo['rec']:
        await pg.wait_for_timeout(1500)
        R[f'ok_{n}_no_sale_con_algo_abierto'] = not [x for x in await apariciones(pg, 0, LOGRO) if x[2] or x[3]]
        for _ in range(4):
            if await saltar(pg):
                await pg.wait_for_timeout(500)
            if await pg.evaluate("()=>!!document.querySelector('#sheet.open')"):
                await cerrar(pg)
    await pg.wait_for_timeout(5200 if espera_logro else 5000)
    return await apariciones(pg, m, LOGRO)


async def _c(nueva, como):
    R = {}
    ctx, pg, errs = await abrir_limpio(nueva)
    R['ok_pre_sin_pay1'] = 'pay1' not in ((await estado_guardado(pg)).get('earned') or [])
    if como == 'hoja':
        await pg.locator('#view [data-action=extra]').first.click()
        await pg.wait_for_timeout(600)
        R['ok_pre_hoja_abierta'] = await pg.evaluate("()=>!!document.querySelector('#sheet.open')")
    else:
        R['ok_pre_recorrido'] = await empezar_recorrido(pg)
    R['ok_pre_gana_pay1'] = await pg.evaluate(GANAR_PAY1)
    await pg.wait_for_timeout(700)
    R['ok_pre_el_logro_no_salio'] = not await apariciones(pg, 0, LOGRO)
    R['ok_pre_pay1_guardado'] = 'pay1' in ((await estado_guardado(pg)).get('earned') or [])
    await recargar(pg, 300)
    p = await despues_de_abrir(pg, R, 'r1')
    R['info_r1_apariciones'] = p
    R['ok_al_abrir_sale_una_vez'] = len(p) == 1
    R['ok_queda_300_ms_o_mas'] = bool(p) and p[0][1] >= 300
    R['ok_sale_sin_nada_abierto'] = bool(p) and not p[0][2] and not p[0][3]
    await recargar(pg, 300)
    p2 = await despues_de_abrir(pg, R, 'r2', False)
    R['info_r2_apariciones'] = p2
    R['ok_al_recargar_otra_vez_no_sale'] = not p2
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def c_recargar_hoja(nueva):
    return await _c(nueva, 'hoja')


async def c_recargar_recorrido(nueva):
    return await _c(nueva, 'recorrido')


async def ctrl_c_visto(nueva):
    R = {}
    ctx, pg, errs = await abrir_limpio(nueva)
    R['ok_pre_gana_pay1'] = await pg.evaluate(GANAR_PAY1)
    await pg.wait_for_timeout(5000)
    p = await apariciones(pg, 0, LOGRO)
    R['ok_pre_se_vio_entero'] = len(p) == 1 and p[0][1] >= 3500
    await recargar(pg, 300)
    await pg.wait_for_timeout(5000)
    R['info_al_recargar'] = await apariciones(pg, 0, LOGRO)
    R['ok_no_sale_otra_vez'] = not R['info_al_recargar']
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def ctrl_c_roto(nueva):
    R = {}
    for i, v in enumerate(['texto', None, ['noexiste'], ['pay1'], {'pay1': 1}, [1, 'pay1', None]]):
        ctx, pg, errs = await abrir_limpio(nueva)
        # roto EN LO GUARDADO: se escribe en localStorage (no en S) y se abre otra vez
        await pg.evaluate("([k,v])=>{const o=JSON.parse(localStorage.getItem(k));o.achWait=v;localStorage.setItem(k,JSON.stringify(o));return 0}", ['homecoming.v7.proto', v])
        await recargar(pg, 3000)
        L = await pg.evaluate("()=>window.__lg.filter(x=>x.on&&x.tx.startsWith('Logro'))")
        R[f'info_{i}'] = {'achWait': v, 'logros': L, 'earned': (await estado_guardado(pg)).get('earned')}
        R[f'ok_{i}_sin_aviso_de_logro'] = not L
        R[f'errores_{i}'] = sin_errores(errs)
        await ctx.close()
    return R


async def ctrl_c_sin_sync(nueva):
    R = {}
    ctx, pg, errs = await abrir_limpio(nueva)
    R['info_SH_KEYS'] = await pg.evaluate("()=>SH_KEYS")
    R['ok_achWait_no_esta_en_SH_KEYS'] = await pg.evaluate("()=>Array.isArray(SH_KEYS)&&!SH_KEYS.includes('achWait')")
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def ctrl_c_exportar(nueva):
    R = {}
    ctx, pg, errs = await abrir_limpio(nueva)
    await pg.locator('#view [data-action=extra]').first.click()
    await pg.wait_for_timeout(600)
    R['ok_pre_gana_pay1'] = await pg.evaluate(GANAR_PAY1)
    await pg.wait_for_timeout(400)
    R['ok_pre_hoja_abierta'] = await pg.evaluate("()=>!!document.querySelector('#sheet.open')")
    async with pg.expect_download() as dl:
        await pg.evaluate("()=>{bkDownload();return 0}")
    d = await dl.value
    p = await d.path()
    o = json.load(open(p, encoding='utf-8'))
    R['ok_pre_el_archivo_trae_earned_pay1'] = 'pay1' in (o.get('earned') or [])
    R['ok_el_archivo_no_trae_achWait'] = 'achWait' not in o
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def _restaurar(nueva, limpia):
    R = {}
    ctx, pg, errs = await abrir_limpio(nueva)
    g = await estado_guardado(pg)
    g['payments'] = [{'id': 't_pay1', 'debt': 'v', 'date': HOY, 'total': 25000, 'interest': 9000, 'ins': 0}]
    g['earned'] = list(dict.fromkeys((g.get('earned') or []) + ['pay1']))
    g['achWait'] = ['pay1']
    f = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False, encoding='utf-8')
    json.dump(g, f, ensure_ascii=False)
    f.close()
    m = await marca(pg)
    await pg.set_input_files('#restoreFile', f.name)
    await pg.wait_for_timeout(700)
    for _ in range(3):
        y = pg.locator('#confirmYes')
        if await y.count() and await y.first.is_visible():
            await y.first.click()
            await pg.wait_for_timeout(700)
    os.unlink(f.name)
    st = await pg.evaluate("()=>({aw:S.achWait===undefined?'(sin clave)':S.achWait,earned:S.earned,pagos:S.payments.length})")
    R['info_despues'] = st
    R['ok_pre_se_restauro'] = 'pay1' in (st['earned'] or []) and st['pagos'] == 1
    if limpia:
        R['ok_achWait_vacio'] = st['aw'] == '(sin clave)' or st['aw'] == [] or st['aw'] is None
    await pg.wait_for_timeout(5000)
    R['info_avisos'] = await salidas(pg, m)
    R['ok_no_sale_logro_nuevo'] = not [x for x in R['info_avisos'] if x['tx'].startswith('Logro')]
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def ctrl_c_restaurar(nueva):
    return await _restaurar(nueva, False)


async def c_restaurar_vacia(nueva):
    """6bx.5 c: «Restaurar un archivo que la trae […] la deja vacía». La v7.115 guarda en S lo que trae el archivo, también esta clave: con la v7.115
    S.achWait queda ["pay1"] (medido el 14 nov). Por eso esta parte FALLA con la v7.115, aunque el spec diga que «estos controles pasan solos»."""
    return await _restaurar(nueva, True)


# ---------------------------------------------------------------- (d)
async def _d(nueva, sin_pasos):
    R = {}
    ctx, pg, errs = await abrir_limpio(nueva)
    m0 = await marca(pg)
    await pg.evaluate("()=>{toast(t('fund_toast_add',{fund:money(50000)}));return 0}")
    await pg.wait_for_timeout(300)
    a = await pg.evaluate(AHORA)
    aviso = a['tx']
    R['ok_pre_aviso_a_la_vista'] = a['on'] and aviso.startswith(AVISO_PREF)
    if sin_pasos:
        r = await pg.evaluate("()=>{window.__T=TIPS.today;TIPS.today=()=>[];startTour('today');const e=document.getElementById('toast');"
                              "return {on:e.classList.contains('on'),later:toastLater.length,rec:typeof tourI!=='undefined'&&tourI>=0}}")
        R['info'] = r
        R['ok_pre_no_empezo_recorrido'] = not r['rec']
        R['ok_el_aviso_sigue_on'] = r['on']
        R['ok_toastLater_vacio'] = r['later'] == 0
        await pg.wait_for_timeout(DURA_AVISO + 300)
        ap = await apariciones(pg, m0, aviso)
        R['info_apariciones'] = ap
        R['ok_dura_lo_que_le_quedaba'] = len(ap) == 1 and abs(ap[0][1] - DURA_AVISO) <= 400
        await pg.evaluate("()=>{TIPS.today=window.__T;return 0}")
        m1 = await marca(pg)
        R['ok_pre_recorrido_de_verdad'] = await empezar_recorrido(pg)
        await terminar_con_listo(pg)
        await pg.wait_for_timeout(2500)
        R['ok_ese_aviso_no_sale_al_terminar'] = not await salidas(pg, m1, aviso)
    else:
        R['ok_pre_recorrido'] = await empezar_recorrido(pg)
        R['ok_el_recorrido_lo_guarda'] = not (await pg.evaluate(AHORA))['on']
        await terminar_con_listo(pg)
        R['ok_sale_al_terminar'] = await sale(pg, aviso, m0, 2000)
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def d_sin_pasos(nueva):
    return await _d(nueva, True)


async def ctrl_d_con_pasos(nueva):
    return await _d(nueva, False)


# ---------------------------------------------------------------- (e)
REGISTRO = """(tx)=>{window.__e=[];const e=document.getElementById('toast');const mira=(de)=>{const on=e.classList.contains('on'),t=(e.textContent||'').replace(/\\s+/g,' ').trim();
  if(on&&t===tx)window.__e.push([Math.round(performance.now()*10)/10,de])};
  new MutationObserver(()=>mira('mo')).observe(e,{attributes:true,attributeFilter:['class'],childList:true,characterData:true,subtree:true});
  const raf=()=>{mira('raf');if(window.__e!==null)requestAnimationFrame(raf)};requestAnimationFrame(raf);return 0}"""


async def _e(nueva, sigue):
    R = {}
    ctx, pg, errs = await abrir_limpio(nueva)
    R['ok_pre_recorrido'] = await empezar_recorrido(pg)
    R['ok_pre_paso_ya_pague'] = await ir_al_paso_ya_pague(pg)
    await tocar_iluminado(pg)
    await pg.wait_for_timeout(700)
    R['ok_pre_hoja_abierta'] = await pg.evaluate("()=>!!document.querySelector('#sheet.open')")
    R['ok_pre_gana_pay1'] = await pg.evaluate(GANAR_PAY1)
    await pg.wait_for_timeout(500)
    R['ok_pre_el_logro_espera'] = not await apariciones(pg, 0, LOGRO)
    if not sigue:
        await pg.evaluate("()=>{delete S.tourStep;save(true);return 0}")
    await pg.evaluate(REGISTRO, LOGRO)
    m = await marca(pg)
    t_cierre = await pg.evaluate("()=>Math.round(performance.now())")
    await cerrar(pg)
    await pg.wait_for_timeout(1300)
    R['info_recorrido_sigue'] = await recorrido_abierto(pg)
    if sigue:
        R['ok_pre_el_recorrido_sigue'] = R['info_recorrido_sigue']
        await pg.wait_for_timeout(700)
        t_listo = await terminar_con_listo(pg)
        R['ok_pre_listo'] = t_listo is not None
        antes = await pg.evaluate("(t)=>window.__e.filter(x=>x[0]<t)", t_listo or 10 ** 12)
        R['info_registro_antes_de_terminar'] = antes[:12]
        R['ok_mientras_el_recorrido_sigue_no_se_ve'] = not antes
        await pg.wait_for_timeout(5000)
        ap = await apariciones(pg, m, LOGRO)
        R['info_apariciones'] = [[x[0] - t_cierre, x[1]] for x in ap]
        tras = [x for x in ap if t_listo is not None and x[0] >= t_listo]
        R['ok_al_terminar_sale_entero'] = len(tras) == 1 and tras[0][1] >= 300
    else:
        R['ok_pre_el_recorrido_no_sigue'] = not R['info_recorrido_sigue']
        await pg.wait_for_timeout(4000)
        ap = await apariciones(pg, m, LOGRO)
        R['info_apariciones'] = [[x[0] - t_cierre, x[1]] for x in ap]
        R['ok_sale_dentro_de_1_s'] = len(ap) == 1 and ap[0][0] - t_cierre <= 1000 + 450 and ap[0][1] >= 300   # 450: lo que tarda en cerrarse la hoja
    await pg.evaluate("()=>{window.__e=null;return 0}")
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def e_sin_destello(nueva):
    return await _e(nueva, True)


async def ctrl_e_no_sigue(nueva):
    return await _e(nueva, False)


CASOS = [('a_aviso_no_sale_encima', a_aviso_no_sale_encima), ('b_dos_logros_en_fila', b_dos_logros_en_fila), ('c_recargar_hoja', c_recargar_hoja),
         ('c_recargar_recorrido', c_recargar_recorrido), ('c_restaurar_vacia', c_restaurar_vacia), ('d_sin_pasos', d_sin_pasos), ('e_sin_destello', e_sin_destello),
         ('ctrl_a_listo_sin_hoja', ctrl_a_listo_sin_hoja), ('ctrl_b_un_logro', ctrl_b_un_logro), ('ctrl_c_visto', ctrl_c_visto), ('ctrl_c_roto', ctrl_c_roto),
         ('ctrl_c_sin_sync', ctrl_c_sin_sync), ('ctrl_c_exportar', ctrl_c_exportar), ('ctrl_c_restaurar', ctrl_c_restaurar),
         ('ctrl_d_con_pasos', ctrl_d_con_pasos), ('ctrl_e_no_sigue', ctrl_e_no_sigue)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'logros_recorrido'))
