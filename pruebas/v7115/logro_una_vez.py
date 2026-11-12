"""Un logro escondido por una hoja o una confirmación vuelve UNA sola vez (spec 6bq.3, último punto «Una sola vez (v7.115…)»; 6br.2; 6at.1; 6bq.1).

Escrita desde el spec, no desde el código. Lo que se mira es el aviso de abajo en el DOM (#toast con la clase «on» y su texto) y si hay algo abierto
(#sheet.open, #confirm.open). Un vigía (MutationObserver) anota cada cambio del aviso en window.__lg: así «no vuelve» quiere decir que en toda la espera
(7 s; el aviso dura 4 s y la fila lo saca ~0,35 s después de cerrar) no hubo NINGÚN momento con el logro a la vista, no solo en los momentos en que se miró.

Estado: el de M-2 y B-1 (Visa vence el 5, noviembre pagado el 5 nov, día de pago 30; el 30 nov se adelanta diciembre desde «¿Ya pagaste?» › «Sí»).
El 1 dic, al abrir, sale «Logro nuevo: Dos meses al día». Las hojas se abren con toques de verdad en Hoy («Anotar un pago extra» y «Tu deuda, en horas
de trabajo») y se cierran tocando afuera; en los casos a 320 px, con shMonth()/shPays() como B-1. La confirmación se abre con ask() (en Hoy no hay una
confirmación a un toque sin hoja debajo) y se cierra con su botón «Cancelar».

Medido con 7802e846 (el arreglo, función toastAway), 616f3292 (la versión anterior) y un mutante de 7802e846 sin la condición nueva (`&&!e._achV`):
  NO VUELVE (fallan con 616f3292 y con el mutante; pasan con 7802e846)
  hoja_hoja          · logro a la vista → hoja (se va) → cerrar (vuelve) → otra hoja (se va) → cerrar: 7 s sin salir. Una tercera hoja: tampoco (6 s).
  hoja_hoja_en       · lo mismo en inglés.
  hoja_hoja_320      · lo mismo a 320 × 568 con «Pagos de este mes» y «Historial de pagos».
  hoja_conf          · la segunda vez lo esconde una confirmación en lugar de una hoja.
  conf_hoja          · la primera vez lo esconde una confirmación (vuelve) y la segunda una hoja (no vuelve).
  conf_conf          · las dos veces una confirmación.
  tapado_por_aviso   · 6at.1: un aviso que no es logro lo tapa; vuelve cuando ese aviso se va (esa es su vuelta); después se abre una hoja: no vuelve.
  cortado_por_recorrido · 6at.1: el recorrido empieza con el logro a la vista; al terminar sale (esa espera cuenta como su vuelta); después una hoja: no vuelve.
  dos_logros_tope    · dos logros en la misma sesión («Dos meses al día» y, después, «Primer ahorro»); cada vez que uno sale se le abre una hoja
                       encima: cada uno sale 2 veces exactas (la primera y su vuelta). De varios logros ganados a la vez la app anuncia uno solo
                       (así era antes): por eso el segundo se gana aparte.
  CONTROLES (pasan con las tres)
  ctrl_primera_vuelta · abrir y cerrar una hoja una vez: vuelve, y después se va solo.
  ctrl_primera_vuelta_conf · lo mismo con una confirmación.
  ctrl_dos_logros    · dos logros distintos: a cada uno se le abre una hoja la primera vez que sale; cada uno vuelve su vez (2 salidas cada uno).
  ctrl_no_guardo     · 6bq.1 «no cambia»: con el teléfono sin guardar, «No se pudo guardar en este teléfono.» se va al abrir una hoja y vuelve al cerrarla,
                       las tres veces seguidas (no tiene tope de una vez). En inglés dice «Couldn't save on this phone.».
  OBSERVACIÓN (no afirma nada del logro; solo informa y exige cero errores de consola)
  obs_logro_tras_aviso · DUDA DEL SPEC. «Primer ahorro» ganado con Progreso › «Agregué» › «Guardar» (toques de verdad): sale «Ahorro actualizado» y, cuando se va,
                       el logro (la primera vez que la persona lo ve). Se le abre una hoja y se cierra. Con 616f3292 vuelve; con 7802e846 NO vuelve: la app
                       lo cuenta como «ya vuelto» por 6at.1 (el aviso de la acción lo tapó en el mismo instante). Es la letra de 6bq.3 («vale igual para un
                       logro que ya había vuelto por 6at.1»), pero la persona lo vio una sola vez y menos de 4 s. Pasa con todo logro que se gana con una
                       acción que trae su aviso («Pago anotado…» con «Ya pagué»). Decide Wilmer; aquí queda medido en info_vuelve_al_cerrar.
Cada caso exige cero errores de consola. Usa assert (correr_casos). Reloj fijo. SOLO=caso corre uno. La carpeta de la app: primer argumento o APP=carpeta.
Solo Chromium; no comprobado en iPhone.
"""
import asyncio, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v7114', 'p006'))
from _p006 import *  # noqa: F401,F403
from m2_logro_adelanto import para_diciembre, adelantar  # noqa: E402

LOGRO_ES = 'Logro nuevo: Dos meses al día'          # el aviso del 1 dic (B-1, M-2)
NO_GUARDO = {'es': 'No se pudo guardar en este teléfono.', 'en': "Couldn't save on this phone."}   # spec 6bq.1, tal cual
ESPERA_NO_VUELVE = 7000                             # el aviso dura 4 s; la fila lo saca ~0,35 s después de cerrar

# el vigía: cada cambio del aviso queda en window.__lg como {ms, on, tx, hoja, conf}
VIGIA = """()=>{if(window.__lg)return;window.__lg=[];const e=document.getElementById('toast');let prev=null;
 const ab=id=>{const x=document.getElementById(id);return !!x&&x.classList.contains('open')};
 const f=()=>{const on=e.classList.contains('on'),tx=(e.textContent||'').replace(/\\s+/g,' ').trim();const k=on+'|'+tx;if(k===prev)return;prev=k;
  window.__lg.push({ms:Math.round(performance.now()),on,tx,hoja:ab('sheet'),conf:ab('confirm')})};
 new MutationObserver(f).observe(e,{attributes:true,childList:true,characterData:true,subtree:true});f()}"""
AHORA = """()=>{const e=document.getElementById('toast');const ab=id=>{const x=document.getElementById(id);return !!x&&x.classList.contains('open')};
 return {on:e.classList.contains('on'),tx:(e.textContent||'').replace(/\\s+/g,' ').trim(),hoja:ab('sheet'),conf:ab('confirm')}}"""


async def marca(pg):
    return await pg.evaluate("()=>window.__lg.length")


async def salidas(pg, desde, tx=None):
    """Las veces que un aviso (el de texto `tx`, o cualquiera) se encendió desde la marca `desde`."""
    L = await pg.evaluate("(d)=>window.__lg.slice(d)", desde)
    return [x for x in L if x['on'] and x['tx'] and (tx is None or x['tx'] == tx)]


async def sale(pg, tx, desde, ms=3500):
    """True si el aviso `tx` se enciende después de la marca `desde`, sin hoja ni confirmación abierta, y sigue encendido, antes de `ms`."""
    try:
        await pg.wait_for_function("""([tx,d])=>{const e=document.getElementById('toast');const ab=id=>{const x=document.getElementById(id);return !!x&&x.classList.contains('open')};
          return window.__lg.slice(d).some(x=>x.on&&x.tx===tx)&&e.classList.contains('on')&&(e.textContent||'').replace(/\\s+/g,' ').trim()===tx&&!ab('sheet')&&!ab('confirm')}""",
                                   arg=[tx, desde], timeout=ms)
        return True
    except Exception:
        return False


async def preparar(nueva, lang='es', W=390, H=844):
    """El 30 nov se adelanta diciembre; el 1 dic se abre la app y sale el logro."""
    ctx, pg, errs = await abrir(nueva, para_diciembre(), '2026-11-30', W=W, H=H)
    R = {}
    if not await adelantar(pg, R):
        return ctx, pg, errs, R, None
    if lang != 'es':
        await poner_estado(pg, 'S.lang=a', lang)
    await pg.clock.set_system_time(reloj('2026-12-01'))
    await pg.reload()
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await cerrar_recorrido(pg)
    await pg.evaluate(VIGIA)
    try:
        await pg.wait_for_function("()=>{const e=document.getElementById('toast');return e.classList.contains('on')&&(e.textContent||'').trim().length>0}", timeout=8000)
    except Exception:
        R['ok_sale_el_logro'] = False
        return ctx, pg, errs, R, None
    a = await pg.evaluate(AHORA)
    tx = a['tx']
    R['info_logro'] = tx
    R['info_idioma'] = await pg.evaluate("()=>S.lang")
    R['ok_sale_el_logro'] = (tx == LOGRO_ES) if lang == 'es' else (R['info_idioma'] == 'en' and 'Logro' not in tx and 'meses' not in tx)
    return ctx, pg, errs, R, tx


# ---------------------------------------------------------------- abrir y cerrar lo que esconde al logro
HOJAS = {  # nombre: (toque de verdad en Hoy | None, función de la app que ya existía)
    'extra': ('#view [data-action=extra]', None),      # «Anotar un pago extra»
    'total': ('#view [data-action=total]', None),      # «Tu deuda, en horas de trabajo» abre «Lo que debés, deuda por deuda»
    'mes': (None, 'shMonth'),                          # «Pagos de este mes»
    'pagos': (None, 'shPays'),                         # «Historial de pagos»
}


async def abrir_cosa(pg, cosa):
    if cosa == 'conf':
        await pg.evaluate("()=>{ask('¿Seguro?',t('save'));return 0}")
    else:
        sel, fn = HOJAS[cosa]
        if sel:
            await pg.locator(sel).first.click()
        else:
            await pg.evaluate("(f)=>{window[f]();return 0}", fn)
    await pg.wait_for_timeout(600)
    return await pg.evaluate(AHORA)


async def cerrar_cosa(pg, cosa):
    if cosa == 'conf':
        await pg.locator('#confirmNo').click()
        await pg.wait_for_timeout(300)
    else:
        await cerrar(pg)


async def esconder(pg, R, n, cosa, tx):
    """Con el aviso `tx` a la vista: abre `cosa` (se tiene que ir), la cierra y devuelve la marca de antes de cerrar."""
    a0 = await pg.evaluate(AHORA)
    R[f'ok_{n}_logro_a_la_vista_antes'] = a0['on'] and a0['tx'] == tx and not a0['hoja'] and not a0['conf']
    a = await abrir_cosa(pg, cosa)
    R[f'info_{n}_con_{cosa}'] = a
    R[f'ok_{n}_abierta'] = a['conf'] if cosa == 'conf' else a['hoja']
    R[f'ok_{n}_logro_se_va'] = not a['on']
    m = await marca(pg)
    await cerrar_cosa(pg, cosa)
    return m


async def no_vuelve(pg, R, n, tx, m, ms=ESPERA_NO_VUELVE):
    await pg.wait_for_timeout(ms)
    S_ = await salidas(pg, m)
    a = await pg.evaluate(AHORA)
    R[f'info_{n}_avisos_en_{ms}_ms'] = S_
    R[f'ok_{n}_nada_abierto'] = not a['hoja'] and not a['conf']
    R[f'ok_{n}_no_vuelve'] = not [x for x in S_ if x['tx'] == tx]
    R[f'ok_{n}_ningun_aviso'] = not S_


async def fin(ctx, pg, errs, R, logro='ontime2'):
    g = await estado_guardado(pg)
    R['ok_el_logro_sigue_ganado'] = logro in (g.get('earned') or [])
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


def secuencia(primera, segunda, tercera=None, lang='es', W=390, H=844):
    async def caso(nueva):
        ctx, pg, errs, R, tx = await preparar(nueva, lang, W, H)
        if not tx:
            await ctx.close(); return R
        await pg.wait_for_timeout(450)
        m = await esconder(pg, R, 1, primera, tx)
        R['ok_1_vuelve'] = await sale(pg, tx, m)
        m = await esconder(pg, R, 2, segunda, tx)
        await no_vuelve(pg, R, 2, tx, m)
        if tercera:
            a = await abrir_cosa(pg, tercera)
            R['ok_3_abierta'] = a['conf'] if tercera == 'conf' else a['hoja']
            m = await marca(pg)
            await cerrar_cosa(pg, tercera)
            await no_vuelve(pg, R, 3, tx, m, 6000)
        return await fin(ctx, pg, errs, R)
    return caso


def ctrl_primera(cosa):
    async def caso(nueva):
        ctx, pg, errs, R, tx = await preparar(nueva)
        if not tx:
            await ctx.close(); return R
        await pg.wait_for_timeout(450)
        m = await esconder(pg, R, 1, cosa, tx)
        R['ok_1_vuelve'] = await sale(pg, tx, m)
        m2 = await marca(pg)
        await pg.wait_for_timeout(6000)                      # nadie lo toca: dura sus 4 s y se va solo
        a = await pg.evaluate(AHORA)
        R['ok_se_va_solo'] = not a['on']
        R['ok_una_sola_vuelta'] = len(await salidas(pg, m, tx)) == 1 and not await salidas(pg, m2)
        return await fin(ctx, pg, errs, R)
    return caso


async def tapado_por_aviso(nueva):
    """6at.1: un aviso que no es de logro llega con el logro a la vista; el logro vuelve cuando el otro se va (su vuelta). Después, una hoja: no vuelve."""
    ctx, pg, errs, R, tx = await preparar(nueva)
    if not tx:
        await ctx.close(); return R
    await pg.wait_for_timeout(450)
    m = await marca(pg)
    await pg.evaluate("()=>{toast(t('undo_done'));return 0}")
    await pg.wait_for_timeout(200)
    a = await pg.evaluate(AHORA)
    R['info_aviso_que_tapa'] = a
    R['ok_otro_aviso_lo_tapa'] = a['on'] and bool(a['tx']) and a['tx'] != tx
    R['ok_vuelve_cuando_el_otro_se_va'] = await sale(pg, tx, m, 9000)
    m = await esconder(pg, R, 2, 'extra', tx)
    await no_vuelve(pg, R, 2, tx, m)
    return await fin(ctx, pg, errs, R)


async def cortado_por_recorrido(nueva):
    """6at.1: «Si el recorrido lo cortó a la vista, esa espera cuenta como su vuelta». Después, una hoja: no vuelve."""
    ctx, pg, errs, R, tx = await preparar(nueva)
    if not tx:
        await ctx.close(); return R
    await pg.wait_for_timeout(450)
    a0 = await pg.evaluate(AHORA)
    R['ok_logro_a_la_vista_antes'] = a0['on'] and a0['tx'] == tx
    m = await marca(pg)
    await pg.locator('#view [data-action=tour]').first.click()        # «¿Cómo funciona esta pantalla?»
    await pg.wait_for_timeout(700)
    sk = pg.locator('#tourSkip')
    R['ok_recorrido_a_la_vista'] = bool(await sk.count()) and await sk.first.is_visible()
    a = await pg.evaluate(AHORA)
    R['ok_el_recorrido_lo_corta'] = not a['on']
    if not R['ok_recorrido_a_la_vista']:
        return await fin(ctx, pg, errs, R)
    await sk.first.click()
    R['ok_sale_al_terminar_el_recorrido'] = await sale(pg, tx, m, 6000)
    await pg.evaluate("()=>window.scrollTo(0,0)")
    m = await esconder(pg, R, 2, 'extra', tx)
    await no_vuelve(pg, R, 2, tx, m)
    return await fin(ctx, pg, errs, R)


def dos_logros(siempre):
    """Dos logros en la misma sesión: «Dos meses al día» al abrir el 1 dic y, cuando ese ya terminó, «Primer ahorro» (₡50,000 puestos en el ahorro desde
    la página, sin el aviso «Ahorro actualizado»). Cada vez que sale un logro:
    `siempre`=False · se le abre una hoja solo la primera vez que sale (control: cada uno vuelve su vez);
    `siempre`=True  · se le abre una hoja todas las veces: con «una sola vez» cada uno sale 2 veces exactas."""
    async def caso(nueva):
        ctx, pg, errs, R, tx = await preparar(nueva)
        if not tx:
            await ctx.close(); return R
        pref = tx.split(':')[0] + ':'                             # «Logro nuevo:»; los demás avisos («Guardado»…) no cuentan
        veces, orden, est_ = {}, [], {'cur': 0, 'n': 0}

        async def ronda():
            while est_['n'] < 12:                                 # tope: si un logro vuelve sin fin, el caso falla y no se cuelga
                try:
                    await pg.wait_for_function("([d,p])=>{const e=document.getElementById('toast');return window.__lg.slice(d).some(x=>x.on&&x.tx.startsWith(p))&&e.classList.contains('on')}",
                                               arg=[est_['cur'], pref], timeout=8000)
                except Exception:
                    return
                L = await pg.evaluate("()=>window.__lg")
                i = next(j for j in range(est_['cur'], len(L)) if L[j]['on'] and L[j]['tx'].startswith(pref))
                t_ = L[i]['tx']; est_['cur'] = i + 1; est_['n'] += 1; n = est_['n']
                veces[t_] = veces.get(t_, 0) + 1; orden.append(t_)
                if siempre or veces[t_] == 1:
                    await pg.wait_for_timeout(450)
                    a0 = await pg.evaluate(AHORA)
                    if not (a0['on'] and a0['tx'] == t_):
                        R.setdefault('info_no_estaba_a_la_vista', []).append(t_); continue
                    a = await abrir_cosa(pg, 'mes')
                    R[f'ok_salida_{n}_hoja_abierta_y_logro_fuera'] = a['hoja'] and not a['on']
                    est_['cur'] = await marca(pg)
                    await cerrar(pg)

        await ronda()
        R['info_veces_del_primero'] = dict(veces)
        # el segundo logro: el primer ahorro, sin aviso propio (S, save() y checkAchievements() ya existían; con «Agregué» sale antes «Ahorro actualizado»
        # y el logro llega ya tapado: ver obs_logro_tras_aviso)
        m2 = await marca(pg)
        await pg.evaluate("()=>{S.fund.balance=50000;save(true);checkAchievements();return 0}")
        await ronda()
        R['info_avisos_desde_el_ahorro'] = [[x['ms'], x['on'], x['tx'], x['hoja']] for x in await pg.evaluate('(d)=>window.__lg.slice(d)', m2)]
        R['info_orden'] = orden
        R['info_veces'] = veces
        R['ok_son_dos_logros'] = len(veces) == 2 and tx in veces
        R['ok_cada_uno_sale_2_veces'] = bool(veces) and all(v == 2 for v in veces.values())
        a = await pg.evaluate(AHORA)
        R['ok_nada_abierto'] = not a['hoja'] and not a['conf']
        g = await estado_guardado(pg)
        R['ok_el_del_ahorro_ganado'] = 'fund0' in (g.get('earned') or [])
        return await fin(ctx, pg, errs, R)
    return caso


async def obs_logro_tras_aviso(nueva):
    """Solo informa (ver la cabecera): un logro que sale después del aviso de su propia acción, ¿vuelve si una hoja lo esconde la primera vez que se ve?"""
    R = {}
    e = para_diciembre(); e['earned'] = ['plan', 'ess', 'pay1', 'ontime1', 'h8', 'h40']
    ctx, pg, errs = await abrir(nueva, e, '2026-12-03')
    await pg.evaluate(VIGIA)
    await ir(pg, 'progress')
    await pg.locator('#view [data-action=fund]').first.click(); await pg.wait_for_timeout(600)
    await pg.locator('#sheet #fAmt').fill('50000')
    await pg.locator('#sheet [data-action=fund-save]').click(); await pg.wait_for_timeout(300)
    await cerrar(pg)
    tx = 'Logro nuevo: Primer ahorro'
    R['info_sale_el_logro'] = await sale(pg, tx, 0, 8000)
    await pg.wait_for_timeout(450)
    a = await abrir_cosa(pg, 'mes')
    R['info_con_hoja'] = a
    m = await marca(pg)
    await cerrar(pg)
    R['info_vuelve_al_cerrar'] = await sale(pg, tx, m)
    R['info_avisos'] = [[x['ms'], x['on'], x['tx'], x['hoja']] for x in await pg.evaluate("()=>window.__lg")]
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


FALLA_JS = """()=>{const o=Storage.prototype.setItem;window.__FALLA=true;window.__tiros=0;
 Storage.prototype.setItem=function(k,v){if(window.__FALLA){window.__tiros++;throw new DOMException('The quota has been exceeded.','QuotaExceededError')}return o.call(this,k,v)}}"""


async def ctrl_no_guardo(nueva):
    """6bq.1 y 6bq.3: el aviso de «no se pudo guardar» se va al abrir una hoja y vuelve al cerrarla; «una sola vez» es solo para logros («El aviso de
    6bq.1 no cambia»): vuelve las tres veces. El teléfono deja de guardar (setItem tira QuotaExceededError); la persona cambia de pestaña y se llama save()."""
    R = {}
    for lang in ('es', 'en'):
        e = para_diciembre(); e['lang'] = lang
        e['earned'] = ['plan', 'ess', 'pay1', 'ontime1', 'h8', 'h40']      # los que este estado ya tiene ganados: que no salga ningún logro al abrir
        ctx, pg, errs = await abrir(nueva, e, '2026-12-03')
        await pg.evaluate(VIGIA)
        await pg.evaluate(FALLA_JS)
        await ir(pg, 'debts'); await ir(pg, 'today')                      # la persona ya tocó algo (6bq.1: al arrancar no se avisa)
        await pg.evaluate("()=>{save();return 0}")                        # un guardado cualquiera, que falla
        await pg.wait_for_timeout(450)
        a = await pg.evaluate(AHORA)
        tx = NO_GUARDO[lang]
        R[f'info_{lang}_aviso'] = a
        R[f'ok_{lang}_setItem_fallo'] = await pg.evaluate("()=>window.__tiros") >= 1
        R[f'ok_{lang}_sale_no_se_pudo_guardar'] = a['on'] and a['tx'] == tx
        for n, cosa in enumerate(('extra', 'total', 'conf') if lang == 'es' else ('total',), 1):
            Q = {}
            m = await esconder(pg, Q, n, cosa, tx)
            Q[f'ok_{n}_vuelve'] = await sale(pg, tx, m)
            R.update({k.replace('ok_', f'ok_{lang}_').replace('info_', f'info_{lang}_').replace('_logro_', '_aviso_'): v for k, v in Q.items()})
            await pg.wait_for_timeout(450)
        R[f'errores_{lang}'] = sin_errores(errs)
        await ctx.close()
    return R


CASOS = [
    ('hoja_hoja', secuencia('extra', 'total', 'extra')),
    ('hoja_hoja_en', secuencia('extra', 'total', lang='en')),
    ('hoja_hoja_320', secuencia('mes', 'pagos', W=320, H=568)),
    ('hoja_conf', secuencia('extra', 'conf')),
    ('conf_hoja', secuencia('conf', 'extra')),
    ('conf_conf', secuencia('conf', 'conf')),
    ('tapado_por_aviso', tapado_por_aviso),
    ('cortado_por_recorrido', cortado_por_recorrido),
    ('dos_logros_tope', dos_logros(True)),
    ('ctrl_primera_vuelta', ctrl_primera('extra')),
    ('ctrl_primera_vuelta_conf', ctrl_primera('conf')),
    ('ctrl_dos_logros', dos_logros(False)),
    ('ctrl_no_guardo', ctrl_no_guardo),
    ('obs_logro_tras_aviso', obs_logro_tras_aviso),
]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'logro_una_vez'))
