"""Un logro escondido por una hoja o una confirmación vuelve UNA sola vez (spec 6bq.3, último punto «Una sola vez (v7.115…)»; 6br.2; 6at.1; 6bq.1).

Escrita desde el spec, no desde el código. Lo que se mira es el aviso de abajo en el DOM (#toast con la clase «on» y su texto) y si hay algo abierto
(#sheet.open, #confirm.open). Un vigía (MutationObserver) anota cada cambio del aviso en window.__lg: así «no vuelve» quiere decir que en toda la espera
(7 s; el aviso dura 4 s y la fila lo saca ~0,35 s después de cerrar) no hubo NINGÚN momento con el logro a la vista, no solo en los momentos en que se miró.

Estado: el de M-2 y B-1 (Visa vence el 5, noviembre pagado el 5 nov, día de pago 30; el 30 nov se adelanta diciembre desde «¿Ya pagaste?» › «Sí»).
El 1 dic, al abrir, sale «Logro nuevo: Dos meses al día». «Tu deuda, en horas de trabajo» se abre con un toque de verdad; «Anotar un pago extra»
con shExtra(), porque la v8 esconde el botón viejo. Las hojas se cierran tocando afuera; en los casos a 320 px, con shMonth()/shPays() como B-1.
La confirmación se abre con ask() (en Hoy no hay una
confirmación a un toque sin hoja debajo) y se cierra con su botón «Cancelar».

Medido con 7802e846 (el arreglo, función toastAway), 616f3292 (la versión anterior) y un mutante de 7802e846 sin la condición nueva (`&&!e._achV`):
  NO VUELVE (fallan con 616f3292 y con el mutante; pasan con 7802e846 y con 113b0738)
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
  CONTROLES (pasan con todas)
  ctrl_primera_vuelta · abrir y cerrar una hoja una vez: vuelve, y después se va solo.
  ctrl_primera_vuelta_conf · lo mismo con una confirmación.
  ctrl_dos_logros    · dos logros distintos: a cada uno se le abre una hoja la primera vez que sale; cada uno vuelve su vez (2 salidas cada uno).
  ctrl_no_guardo     · 6bq.1 «no cambia»: con el teléfono sin guardar, «No se pudo guardar en este teléfono.» se va al abrir una hoja y vuelve al cerrarla,
                       las tres veces seguidas (no tiene tope de una vez). En inglés dice «Couldn't save on this phone.».
  UNA SALIDA QUE NO SE LLEGÓ A VER NO CUENTA (6bq.3, subpunto del 12 nov; menos de 300 ms a la vista no gasta la vuelta). Medido con 113b0738 (pasan),
  con 7802e846 (fallan en ok_1_vuelve) y con un mutante de 113b0738 sin las dos condiciones `Date.now()-(e._at||0)>=300` (fallan igual):
  tras_aviso_ahorro  · «Primer ahorro» ganado con Progreso › «Agregué» › «Guardar» (toques): sale «Ahorro actualizado» y después el logro. Una hoja lo
                       esconde: vuelve al cerrarla. Otra hoja: 7 s sin salir.
  tras_aviso_ya_pague · lo mismo con «Dos meses al día» ganado el 1 dic en la tarjeta de Hoy: «Ya pagué» › «Anotar el pago» (toques) y su «Pago anotado…».
  hoja_enseguida     · el logro sale y en el mismo instante se abre una hoja (320 × 568): al cerrar sale; una hoja lo esconde y vuelve; otra: ya no.
  VALE TAMBIÉN PARA LA VUELTA (6bq.3, subpunto de la revisión de entrega; 6br.2). Medido con 258d1878 (pasan), con 113b0738 (fallan los tres en
  ok_sale_otra_vez) y con un mutante de 258d1878 que vuelve a `if(e._ach&&!e._achV)` en toastAway (fallan _hoja y _conf; _aviso va por toast(), no por toastAway):
  vuelta_corta_hoja  · el logro (visto) se esconde con una hoja; al cerrarla sale su vuelta y antes de 300 ms (medido: 0 a 10 ms) otra hoja la esconde:
                       sale otra vez. Con esa a la vista 300 ms o más, otra hoja: 7 s sin salir.
  vuelta_corta_conf  · lo mismo con una confirmación.
  vuelta_corta_aviso · lo mismo cuando a la vuelta la tapa un aviso que no es logro.
  En los demás casos lo que se esconde lleva al menos 420 ms a la vista (esconder() espera y lo afirma en ok_N_estuvo_300_ms_o_mas): sin esa espera,
  conf_hoja, conf_conf, tapado_por_aviso y cortado_por_recorrido escondían la vuelta a los 7–59 ms (info_N_ms_a_la_vista_al_llegar) y con la regla nueva volvía.
  EL RECORRIDO CUENTA IGUAL QUE UNA HOJA (6bq.3, subpunto de la segunda Revisión de la v7.115). Medido con 7cd9bfb9 (pasan los 24 casos), con 258d1878
  y con dos mutantes de 7cd9bfb9: A, startTour sin la condición nueva (siempre pone el logro en la espera); B, el final de endTour con toast() directo.
  recorrido_vuelta_vista   · la vuelta estuvo 300 ms o más a la vista y el recorrido la tapa: al terminar no sale. Falla con 258d1878 y con A.
  recorrido_vuelta_corta   · la vuelta estuvo menos de 300 ms (medido: 9) y el recorrido la tapa: al terminar sale otra vez; después de una hoja, ya no.
                             Pasa también con 258d1878 (ahí salía siempre, sin mirar los 300 ms).
  recorrido_primera_corta  · la primera salida estuvo menos de 300 ms y el recorrido la corta: al terminar sale y todavía tiene su vuelta. Falla con 258d1878.
  recorrido_termina_en_hoja · el recorrido empieza con el logro a la vista y termina porque se toca lo iluminado (abre una hoja): en 5 s el logro no sale
                             encima; sale cuando no queda hoja ni recorrido. Falla con 258d1878 y con B.
  recorrido_termina_en_conf · lo mismo cuando lo termina una confirmación (ask()). Falla con 258d1878 y con B.
  EL LOGRO QUE ESPERABA EN LA FILA Y EL RECORRIDO (6bq.3, «El recorrido cuenta igual que una hoja»; 6br.2; tercera Revisión de la v7.115). Los escribió
  un agente que no hizo los arreglos. Medido con 5ddfdd6f (pasan los 6), con c69a799f (fallan los 6) y con 8aa8b104 (pasan los 5 fila_…; falla el último).
  fila_recorrido_pestana · «Ya pagué» gana el logro, que espera en la fila detrás de «Pago anotado…»; la pestaña Deudas con sus consejos sin ver (salen
                           solos); «Saltar»; 0,6 s después «Pagos de este mes» 4,5 s. El logro no sale con la hoja abierta; al cerrarla sale una vez;
                           es la primera vez que se ve, así que una hoja (con 420 ms a la vista) lo esconde y vuelve una vez (ok_v_vuelve); después 7 s
                           sin salir. Con c69a799f no sale nunca más (ok_sale_al_cerrar). Con el mutante mA de la Revisión (endTour marca el logro en
                           achVuelve al mandarlo a la fila) falla en ok_v_vuelve: salía como si ya fuera su vuelta.
  fila_recorrido_saltar  · lo mismo con «¿Cómo funciona esta pantalla?», «Saltar» y «Anotar un pago extra» (toque) a los 0,6 s.
  fila_recorrido_toca    · lo mismo con «¿Cómo funciona esta pantalla?» y un toque en lo iluminado (abre su hoja y termina el recorrido).
  fila_ajustes_recorrido_hoja · el logro a la vista al abrir; Ajustes › «Ayuda» › «Ver el recorrido otra vez» (6v8.40); el recorrido termina con
                           un toque en lo iluminado: con la hoja abierta no sale; al cerrarla sale su vuelta, una vez (dos salidas en toda la prueba).
  fila_ajustes_recorrido_conf · lo mismo cuando lo termina una confirmación (ask()).
  recorrido_vuelta_vista_otra_vez · la vuelta estuvo 300 ms o más a la vista y el recorrido la tapa: no sale (como recorrido_vuelta_vista). Se deshace el
                           pago («Historial de pagos» › «Deshacer el último pago») y se paga otra vez: el logro se gana otra vez en la sesión y sale como
                           primera vez, con su única vuelta (una hoja lo esconde y vuelve; otra: ya no). Falla con 8aa8b104 y con c69a799f en
                           ok_g2_1_vuelve: la vuelta tapada quedaba marcada en achVuelve y la segunda vez salía ya gastada. Se ve en pantalla; achVuelve
                           solo se lee como info_.
  En estos casos «sale una vez» cuenta las salidas que se vieron (300 ms o más, o todavía a la vista; 6bq.3: menos no cuenta). Al cerrar una hoja que
  abrió el recorrido, el recorrido vuelve en el paso siguiente (6l A, F2) unos 50 ms después de que sale el logro: ese destello se anota en
  info_salidas_desde_que_se_cerro (ms a la vista de cada salida) y el logro sale entero al terminar el recorrido. El vigía anota también `rec` (recorrido abierto).
Cada caso exige cero errores de consola. Usa assert (correr_casos). Reloj fijo. SOLO=caso corre uno. La carpeta de la app: primer argumento o APP=carpeta.
Solo Chromium; no comprobado en iPhone.
"""
import asyncio, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v7114', 'p006'))
from _p006 import *  # noqa: F401,F403
from m2_logro_adelanto import para_diciembre, adelantar  # noqa: E402

# K233 (spec 6v8.85 punto 6, capa v8/js/99f-sin-logros.js): con los logros fuera de la beta no sale ningún «Logro nuevo». Esta prueba mide el aviso del logro, así que lo prende
# con un init script antes de cargar la página. Solo esta prueba: el ayudante _p006 no cambia para las demás.
_abrir_p006 = abrir


async def abrir(nueva, e, iso, W=390, H=844, tema=None, hh='10:00', init=()):  # noqa: F811
    return await _abrir_p006(nueva, e, iso, W=W, H=H, tema=tema, hh=hh, init=["window.__v8Logros = true;"] + list(init))

LOGRO_ES = 'Logro nuevo: Dos meses al día'          # el aviso del 1 dic (B-1, M-2)
NO_GUARDO = {'es': 'No se pudo guardar en este teléfono.', 'en': "Couldn't save on this phone."}   # spec 6bq.1, tal cual
NO_GUARDO_L2 = {'es': 'Si cerrás la app ahora, lo que acabás de hacer se pierde.', 'en': "If you close the app now, you'll lose what you just did."}   # spec 6v8.75, tal cual
ESPERA_NO_VUELVE = 7000                             # el aviso dura 4 s; la fila lo saca ~0,35 s después de cerrar

# el vigía: cada cambio del aviso queda en window.__lg como {ms, on, tx, hoja, conf}
VIGIA = """()=>{if(window.__lg)return;window.__lg=[];const e=document.getElementById('toast');let prev=null;
 const ab=id=>{const x=document.getElementById(id);return !!x&&x.classList.contains('open')};
 const f=()=>{const on=e.classList.contains('on'),tx=(e.textContent||'').replace(/\\s+/g,' ').trim();const k=on+'|'+tx;if(k===prev)return;prev=k;
  window.__lg.push({ms:Math.round(performance.now()),on,tx,hoja:ab('sheet'),conf:ab('confirm'),rec:typeof tourI!=='undefined'&&tourI>=0})};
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
    'extra': (None, 'shExtra'),                        # la v8 esconde el botón viejo de «Anotar un pago extra»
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


MIN_A_LA_VISTA = 420                                # ms con el logro a la vista antes de esconderlo en los casos «se vio» (el umbral del spec es 300)


async def a_la_vista_ms(pg, tx):
    """Cuántos ms lleva encendido el aviso `tx` (desde su última salida anotada por el vigía); None si no está encendido."""
    return await pg.evaluate("""(tx)=>{const e=document.getElementById('toast');if(!e.classList.contains('on')||(e.textContent||'').replace(/\\s+/g,' ').trim()!==tx)return null;
      const L=window.__lg;for(let i=L.length-1;i>=0;i--)if(L[i].on&&L[i].tx===tx)return Math.round(performance.now()-L[i].ms);return null}""", tx)


# en cuanto el aviso `tx` se enciende (sin nada abierto), se hace `que` en la misma página: abrir una hoja, una confirmación o poner un aviso que no es logro.
# Devuelve los ms entre que el vigía lo vio encenderse y que se hizo. Se arma ANTES de cerrar lo que lo tenía escondido.
ENSEGUIDA = """([tx,que])=>new Promise(r=>{const e=document.getElementById('toast');const ab=id=>{const x=document.getElementById(id);return !!x&&x.classList.contains('open')};
 const f=()=>{if(!(e.classList.contains('on')&&(e.textContent||'').replace(/\\s+/g,' ').trim()===tx&&!ab('sheet')&&!ab('confirm')))return;o.disconnect();const t0=performance.now();
  if(que==='conf')ask('¿Seguro?',t('save'));else if(que==='tour')startTour('today');else if(que==='aviso')toast(t('undo_done'));else window[que]();r(Math.round((performance.now()-t0)*10)/10)};
 const o=new MutationObserver(f);o.observe(e,{attributes:true,childList:true,characterData:true,subtree:true});f()})"""


async def esconder(pg, R, n, cosa, tx):
    """Con el aviso `tx` a la vista: abre `cosa` (se tiene que ir), la cierra y devuelve la marca de antes de cerrar."""
    v = await a_la_vista_ms(pg, tx)
    R[f'info_{n}_ms_a_la_vista_al_llegar'] = v                    # sin la espera de abajo, conf_hoja y conf_conf lo escondían antes de 300 ms
    if v is not None and v < MIN_A_LA_VISTA:                      # 6bq.3: menos de 300 ms a la vista no cuenta; aquí se esconde lo que sí se vio
        await pg.wait_for_timeout(MIN_A_LA_VISTA - v)
    a0 = await pg.evaluate(AHORA)
    R[f'info_{n}_ms_a_la_vista_al_esconder'] = await a_la_vista_ms(pg, tx)
    R[f'ok_{n}_logro_a_la_vista_antes'] = a0['on'] and a0['tx'] == tx and not a0['hoja'] and not a0['conf']
    R[f'ok_{n}_estuvo_300_ms_o_mas'] = (R[f'info_{n}_ms_a_la_vista_al_esconder'] or 0) >= 300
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
    await pg.locator('[data-action=tour][data-tt]').first.click()        # «¿Cómo funciona esta pantalla?»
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
        # y el logro llega ya tapado: ver tras_aviso_ahorro)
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


GANADOS = ['plan', 'ess', 'pay1', 'ontime1', 'h8', 'h40']       # lo que el estado de diciembre ya tiene ganado: al abrir no sale ningún logro


async def ganar_con_ahorro(pg):
    """Progreso › «Agregué» › ₡50,000 › «Guardar», con toques: sale «Ahorro actualizado» y se gana «Primer ahorro»."""
    await ir(pg, 'progress')
    await pg.locator('#view [data-action=fund]').first.click(); await pg.wait_for_timeout(600)
    await pg.locator('#sheet #fAmt').fill('50000')
    await pg.locator('#sheet [data-action=fund-save]').click(); await pg.wait_for_timeout(300)
    return 'Ahorro actualizado'


async def ganar_con_ya_pague(pg):
    """En la tarjeta de Hoy: «Ya pagué» › «Anotar el pago», con toques (la hoja sin tocar): sale «Pago anotado…» y se gana «Dos meses al día» (el caso de
    6at.1: el aviso del logro sale un instante antes que «Pago anotado…» y este lo tapa)."""
    await pg.locator('#view [data-action=pay]').first.click(); await pg.wait_for_timeout(600)
    c = pg.locator('#sheet [data-action=pay-confirm]')
    if not await c.count():
        return None
    await c.first.click(); await pg.wait_for_timeout(300)
    return 'Pago anotado'


def tras_aviso(ganar, dia):
    """6bq.3 «Una salida que no se llegó a ver no cuenta»: el logro se gana con una acción que trae su aviso; el aviso de la acción lo tapa en el mismo
    instante y el logro sale cuando ese aviso se va (la primera vez que se ve). Una hoja lo esconde: vuelve al cerrarla. Otra hoja: ya no vuelve."""
    async def caso(nueva):
        R = {}
        e = para_diciembre(); e['earned'] = list(GANADOS)
        ctx, pg, errs = await abrir(nueva, e, dia)
        await pg.evaluate(VIGIA)
        m0 = await marca(pg)
        aviso = await ganar(pg)
        R['ok_la_accion_se_anoto'] = bool(aviso)
        await cerrar(pg)
        try:
            await pg.wait_for_function("""(d)=>{const e=document.getElementById('toast');const ab=id=>{const x=document.getElementById(id);return !!x&&x.classList.contains('open')};
              const tx=(e.textContent||'').trim();return e.classList.contains('on')&&/^Logro nuevo:/.test(tx)&&!ab('sheet')&&!ab('confirm')}""", arg=m0, timeout=9000)
        except Exception:
            pass
        a = await pg.evaluate(AHORA)
        tx = a['tx']
        L = await salidas(pg, m0)
        R['info_avisos_antes'] = [[x['ms'], x['tx'], x['hoja']] for x in L]
        R['ok_sale_el_logro'] = a['on'] and tx.startswith('Logro nuevo:')
        R['info_logro'] = tx
        R['ok_antes_salio_el_aviso_de_la_accion'] = bool(aviso) and any(x['tx'].startswith(aviso) for x in L)
        R['ok_es_la_primera_vez_que_se_ve'] = len([x for x in L if x['tx'] == tx]) == 1
        if not R['ok_sale_el_logro']:
            R['errores'] = sin_errores(errs); await ctx.close(); return R
        await pg.wait_for_timeout(450)
        m = await esconder(pg, R, 1, 'mes', tx)
        R['ok_1_vuelve'] = await sale(pg, tx, m)
        m = await esconder(pg, R, 2, 'pagos', tx)
        await no_vuelve(pg, R, 2, tx, m)
        R['errores'] = sin_errores(errs)
        await ctx.close()
        return R
    return caso


async def hoja_enseguida(nueva):
    """6bq.3 «…o se abrió una hoja enseguida»: el logro sale y en el mismo instante (menos de 300 ms) se abre una hoja: esa salida no gasta la vuelta.
    Al cerrar sale (la primera vez que se ve de verdad); una hoja lo esconde y vuelve; otra hoja: ya no vuelve."""
    ctx, pg, errs, R, tx = await preparar(nueva, W=320, H=568)
    if not tx:
        await ctx.close(); return R
    # otra vez desde cero, para abrir la hoja en el mismo tick en que el logro aparece
    await pg.evaluate("(k)=>{const S=JSON.parse(localStorage.getItem(k));S.earned=S.earned.filter(x=>x!=='ontime2');localStorage.setItem(k,JSON.stringify(S))}", KEY_POR_DEFECTO)
    await pg.reload()
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await cerrar_recorrido(pg)
    await pg.evaluate(VIGIA)
    await pg.evaluate("""(tx)=>new Promise(r=>{const e=document.getElementById('toast');const f=()=>{if(e.classList.contains('on')&&(e.textContent||'').trim()===tx){
      window.__t0=performance.now();o.disconnect();shMonth();window.__t1=performance.now();r()}};const o=new MutationObserver(f);o.observe(e,{attributes:true,childList:true,subtree:true});f()})""", tx)
    R['info_ms_entre_el_logro_y_la_hoja'] = await pg.evaluate("()=>window.__t1-window.__t0")
    R['ok_hoja_en_menos_de_300_ms'] = R['info_ms_entre_el_logro_y_la_hoja'] < 300
    await pg.wait_for_timeout(600)
    a = await pg.evaluate(AHORA)
    R['ok_0_abierta'] = a['hoja']; R['ok_0_logro_se_va'] = not a['on']
    m = await marca(pg)
    await cerrar(pg)
    R['ok_0_sale_al_cerrar'] = await sale(pg, tx, m)
    await pg.wait_for_timeout(450)
    m = await esconder(pg, R, 1, 'pagos', tx)
    R['ok_1_vuelve'] = await sale(pg, tx, m)
    m = await esconder(pg, R, 2, 'mes', tx)
    await no_vuelve(pg, R, 2, tx, m)
    return await fin(ctx, pg, errs, R)


def vuelta_corta(que):
    """6bq.3 «Vale también para la vuelta»: el logro (visto más de 300 ms) se esconde con una hoja; al cerrarla sale su vuelta y, antes de 300 ms, la esconde
    `que` (otra hoja 'shPays', una confirmación 'conf' o un aviso que no es logro 'aviso'): sale otra vez, y esa sigue siendo su vuelta. Con esa vuelta
    a la vista 300 ms o más, lo mismo la esconde otra vez: ya no vuelve (7 s)."""
    async def caso(nueva):
        ctx, pg, errs, R, tx = await preparar(nueva)
        if not tx:
            await ctx.close(); return R
        await pg.wait_for_timeout(450)
        v = await a_la_vista_ms(pg, tx)
        R['ok_1_estuvo_300_ms_o_mas'] = (v or 0) >= 300
        a = await abrir_cosa(pg, 'mes')
        R['ok_1_abierta'] = a['hoja']; R['ok_1_logro_se_va'] = not a['on']
        m = await marca(pg)
        tarea = asyncio.ensure_future(pg.evaluate(ENSEGUIDA, [tx, 'shPays' if que == 'hoja' else que]))
        await pg.wait_for_timeout(100)
        await pg.evaluate("()=>{closeSheet(true);return 0}")          # en la página, como B-1 (ruta_informe): tocar afuera cerraría también la hoja nueva
        R['info_ms_entre_la_vuelta_y_esconderla'] = await asyncio.wait_for(tarea, 8)
        L = await salidas(pg, m, tx)
        R['ok_la_vuelta_salio'] = len(L) == 1
        await pg.wait_for_timeout(250)
        a = await pg.evaluate(AHORA)
        R['info_despues_de_esconderla'] = a
        if que == 'aviso':
            R['ok_el_aviso_tapa_la_vuelta'] = a['on'] and a['tx'] != tx
        else:
            R['ok_la_vuelta_escondida'] = not a['on'] and (a['conf'] if que == 'conf' else a['hoja'])
        vista = await pg.evaluate("([d,tx])=>{const L=window.__lg.slice(d);const i=L.findIndex(x=>x.on&&x.tx===tx);return i>=0&&L[i+1]?L[i+1].ms-L[i].ms:null}", [m, tx])
        R['info_ms_que_la_vuelta_estuvo_a_la_vista'] = vista
        R['ok_la_vuelta_estuvo_menos_de_300_ms'] = vista is not None and vista < 300
        m = await marca(pg)
        if que == 'hoja':
            await pg.wait_for_timeout(400); await cerrar(pg)
        elif que == 'conf':
            await pg.wait_for_timeout(400); await cerrar_cosa(pg, 'conf')
        R['ok_sale_otra_vez'] = await sale(pg, tx, m, 9000)
        # ahora sí se ve (300 ms o más) y lo mismo la esconde: ya no vuelve
        v = await a_la_vista_ms(pg, tx)
        if v is not None and v < MIN_A_LA_VISTA:
            await pg.wait_for_timeout(MIN_A_LA_VISTA - v)
        R['info_2_ms_a_la_vista_al_esconder'] = await a_la_vista_ms(pg, tx)
        R['ok_2_estuvo_300_ms_o_mas'] = (R['info_2_ms_a_la_vista_al_esconder'] or 0) >= 300
        m = await marca(pg)
        if que == 'aviso':
            await pg.evaluate("()=>{toast(t('undo_done'));return 0}")
            await pg.wait_for_timeout(ESPERA_NO_VUELVE + 2600)            # el aviso que tapa dura 2,6 s
            R['info_2_avisos'] = await salidas(pg, m)
            R['ok_2_no_vuelve'] = not await salidas(pg, m, tx)
        else:
            c2 = 'pagos' if que == 'hoja' else 'conf'
            a = await abrir_cosa(pg, c2)
            R['ok_2_abierta'] = a['conf'] if c2 == 'conf' else a['hoja']
            R['ok_2_logro_se_va'] = not a['on']
            m = await marca(pg)
            await cerrar_cosa(pg, c2)
            await no_vuelve(pg, R, 2, tx, m)
        return await fin(ctx, pg, errs, R)
    return caso


# ---------------------------------------------------------------- el recorrido cuenta igual que una hoja (6bq.3, segunda Revisión de la v7.115)
async def recorrido_abierto(pg):
    sk = pg.locator('#tourSkip')
    return bool(await sk.count()) and await sk.first.is_visible()


async def saltar(pg):
    if await recorrido_abierto(pg):
        await pg.locator('#tourSkip').first.click()
        return True
    return False


async def vista_ms(pg, desde, tx):
    """Cuántos ms estuvo encendido `tx` en su primera salida después de la marca `desde` (None si no salió o sigue encendido)."""
    return await pg.evaluate("([d,tx])=>{const L=window.__lg.slice(d);const i=L.findIndex(x=>x.on&&x.tx===tx);return i>=0&&L[i+1]?L[i+1].ms-L[i].ms:null}", [desde, tx])


async def recorrido_vuelta_vista(nueva):
    """La vuelta estuvo 300 ms o más a la vista y el recorrido la tapa: al terminar el recorrido no sale otra vez (hallazgo 2)."""
    ctx, pg, errs, R, tx = await preparar(nueva)
    if not tx:
        await ctx.close(); return R
    await pg.wait_for_timeout(450)
    m = await esconder(pg, R, 1, 'extra', tx)
    R['ok_1_vuelve'] = await sale(pg, tx, m)
    v = await a_la_vista_ms(pg, tx)
    if v is not None and v < MIN_A_LA_VISTA:
        await pg.wait_for_timeout(MIN_A_LA_VISTA - v)
    R['info_ms_de_la_vuelta_a_la_vista'] = await a_la_vista_ms(pg, tx)
    R['ok_la_vuelta_estuvo_300_ms_o_mas'] = (R['info_ms_de_la_vuelta_a_la_vista'] or 0) >= 300
    await pg.locator('[data-action=tour][data-tt]').first.click()        # «¿Cómo funciona esta pantalla?»
    await pg.wait_for_timeout(700)
    R['ok_recorrido_a_la_vista'] = await recorrido_abierto(pg)
    R['ok_el_recorrido_la_tapa'] = not (await pg.evaluate(AHORA))['on']
    m = await marca(pg)
    await saltar(pg)
    await no_vuelve(pg, R, 2, tx, m)
    return await fin(ctx, pg, errs, R)


async def recorrido_vuelta_corta(nueva):
    """La vuelta estuvo menos de 300 ms a la vista y el recorrido la tapa: al terminar sale otra vez, y esa es su vuelta (después de una hoja ya no sale)."""
    ctx, pg, errs, R, tx = await preparar(nueva)
    if not tx:
        await ctx.close(); return R
    await pg.wait_for_timeout(450)
    a = await abrir_cosa(pg, 'mes')
    R['ok_1_abierta'] = a['hoja']; R['ok_1_logro_se_va'] = not a['on']
    m = await marca(pg)
    tarea = asyncio.ensure_future(pg.evaluate(ENSEGUIDA, [tx, 'tour']))
    await pg.wait_for_timeout(100)
    await pg.evaluate("()=>{closeSheet(true);return 0}")
    R['info_ms_entre_la_vuelta_y_el_recorrido'] = await asyncio.wait_for(tarea, 8)
    await pg.wait_for_timeout(700)
    R['ok_recorrido_a_la_vista'] = await recorrido_abierto(pg)
    R['info_ms_que_la_vuelta_estuvo_a_la_vista'] = await vista_ms(pg, m, tx)
    R['ok_la_vuelta_estuvo_menos_de_300_ms'] = R['info_ms_que_la_vuelta_estuvo_a_la_vista'] is not None and R['info_ms_que_la_vuelta_estuvo_a_la_vista'] < 300
    m = await marca(pg)
    await saltar(pg)
    R['ok_sale_otra_vez_al_terminar'] = await sale(pg, tx, m, 6000)
    m = await esconder(pg, R, 2, 'mes', tx)
    await no_vuelve(pg, R, 2, tx, m)
    return await fin(ctx, pg, errs, R)


async def recorrido_primera_corta(nueva):
    """La primera salida estuvo menos de 300 ms y el recorrido la corta (hallazgo 4): después del recorrido sale como primera y todavía tiene su vuelta
    (una hoja la esconde y vuelve; otra hoja: ya no)."""
    ctx, pg, errs, R, tx = await preparar(nueva)
    if not tx:
        await ctx.close(); return R
    # otra vez desde cero, para empezar el recorrido en el mismo instante en que el logro aparece
    await pg.evaluate("(k)=>{const S=JSON.parse(localStorage.getItem(k));S.earned=S.earned.filter(x=>x!=='ontime2');localStorage.setItem(k,JSON.stringify(S))}", KEY_POR_DEFECTO)
    await pg.reload()
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await cerrar_recorrido(pg)
    await pg.evaluate(VIGIA)
    m = await marca(pg) - 1
    R['info_ms_entre_el_logro_y_el_recorrido'] = await pg.evaluate(ENSEGUIDA, [tx, 'tour'])
    await pg.wait_for_timeout(700)
    R['ok_recorrido_a_la_vista'] = await recorrido_abierto(pg)
    R['info_ms_que_estuvo_a_la_vista'] = await vista_ms(pg, max(m, 0), tx)
    R['ok_estuvo_menos_de_300_ms'] = R['info_ms_que_estuvo_a_la_vista'] is not None and R['info_ms_que_estuvo_a_la_vista'] < 300
    m = await marca(pg)
    await saltar(pg)
    R['ok_sale_al_terminar'] = await sale(pg, tx, m, 6000)
    m = await esconder(pg, R, 1, 'mes', tx)
    R['ok_1_vuelve'] = await sale(pg, tx, m)
    m = await esconder(pg, R, 2, 'pagos', tx)
    await no_vuelve(pg, R, 2, tx, m)
    return await fin(ctx, pg, errs, R)


def recorrido_termina_en(que):
    """El recorrido empieza con el logro a la vista (el logro espera) y termina porque se abre una hoja (se toca lo iluminado) o una confirmación (ask()):
    el logro no sale encima (hallazgo 3; 5 s mirando); sale cuando no queda nada abierto ni recorrido."""
    async def caso(nueva):
        ctx, pg, errs, R, tx = await preparar(nueva)
        if not tx:
            await ctx.close(); return R
        await pg.wait_for_timeout(450)
        await pg.locator('[data-action=tour][data-tt]').first.click()
        await pg.wait_for_timeout(800)
        R['ok_recorrido_a_la_vista'] = await recorrido_abierto(pg)
        R['ok_el_recorrido_lo_corta'] = not (await pg.evaluate(AHORA))['on']
        m = await marca(pg)
        if que == 'hoja':                                             # tocar lo iluminado (como la sonda de la Revisión): abre su hoja
            p = await pg.evaluate("()=>{const r=tourEl().getBoundingClientRect();return {x:r.left+r.width/2,y:r.top+Math.min(r.height/2,30)}}")
            await pg.mouse.click(p['x'], p['y'])
        else:
            await pg.evaluate("()=>{ask('¿Seguro?',t('save'));return 0}")
        await pg.wait_for_timeout(700)
        a = await pg.evaluate(AHORA)
        R['info_al_abrir'] = a
        R['ok_abierta'] = a['conf'] if que == 'conf' else a['hoja']
        R['ok_el_recorrido_termino'] = not await recorrido_abierto(pg)
        await pg.wait_for_timeout(4500)
        a = await pg.evaluate(AHORA)
        R['ok_sigue_abierta'] = a['conf'] if que == 'conf' else a['hoja']
        S_ = await salidas(pg, m)
        R['info_avisos_con_eso_abierto'] = S_
        R['ok_el_logro_no_sale_encima'] = not S_ and not a['on']
        m = await marca(pg)
        await cerrar_cosa(pg, 'conf' if que == 'conf' else 'mes')
        # al cerrar, el recorrido puede seguir en el paso siguiente (6l A, F2): se salta, y el logro sale cuando no queda nada
        ok = False
        for _ in range(4):
            if await sale(pg, tx, m, 2500) and (await a_la_vista_ms(pg, tx) or 0) >= 0 and not await recorrido_abierto(pg):
                await pg.wait_for_timeout(350)
                if (await pg.evaluate(AHORA))['on'] and not await recorrido_abierto(pg):
                    ok = True; break
            m = await marca(pg)
            await saltar(pg)
        R['ok_sale_cuando_no_queda_nada'] = ok
        L = await pg.evaluate("()=>window.__lg")
        R['info_salidas_del_logro'] = [[x['ms'], x['hoja'], x['conf']] for x in L if x['on'] and x['tx'] == tx]
        R['ok_ninguna_salida_encima'] = not [x for x in L if x['on'] and x['tx'] == tx and (x['hoja'] or x['conf'])]
        return await fin(ctx, pg, errs, R)
    return caso


# ---------------------------------------------------------------- el logro que esperaba en la fila y el recorrido (6bq.3, tercera Revisión de la v7.115)
async def sale_despues_de_cerrar(pg, R, tx, m, vuelta=False):
    """Ya se cerró lo que estaba abierto (marca `m` de antes de cerrar). Si el recorrido sigue (6l A, F2: al cerrar la hoja vuelve en el paso siguiente),
    se salta. El logro tiene que salir sin nada abierto; después 7 s mirando: no sale otra vez. Devuelve cuántas veces se vio desde `m`.
    Con `vuelta`: es la primera vez que se ve, así que todavía tiene su vuelta (6bq.3): con 420 ms o más a la vista, una hoja lo esconde y al cerrarla
    vuelve una vez (pide la Revisión: un mutante que la marca como vuelta en endTour pasaba sin esto)."""
    ok = False
    for _ in range(4):
        if await sale(pg, tx, m, 2500) and not await recorrido_abierto(pg):
            ok = True; break
        await saltar(pg)
    R['ok_sale_al_cerrar'] = ok
    if vuelta and ok:
        R['ok_hasta_aqui_se_vio_una_vez'] = await n_vistas(pg, m, tx) == 1
        mv = await marca(pg)
        await pg.wait_for_timeout(450)
        mh = await esconder(pg, R, 'v', 'pagos', tx)                      # espera hasta 420 ms a la vista y lo afirma (ok_v_estuvo_300_ms_o_mas)
        R['ok_v_vuelve'] = await sale(pg, tx, mh, 4000)
        R['ok_v_una_sola_vuelta'] = None                                # se llena abajo, después de los 7 s
    await pg.wait_for_timeout(ESPERA_NO_VUELVE)
    a = await pg.evaluate(AHORA)
    R['ok_al_final_nada_abierto'] = not a['hoja'] and not a['conf'] and not await recorrido_abierto(pg)
    L = await pg.evaluate("()=>window.__lg")
    R['info_salidas_del_logro'] = [[x['ms'], x['hoja'], x['conf']] for x in L if x['on'] and x['tx'] == tx]
    R['ok_ninguna_salida_encima'] = not [x for x in L if x['on'] and x['tx'] == tx and (x['hoja'] or x['conf'])]
    V = await vistas(pg, m, tx)
    R['info_salidas_desde_que_se_cerro'] = V
    n = len([x for x in V if x is None or x >= 300])
    if vuelta and ok:
        R['info_salidas_desde_la_hoja_de_la_vuelta'] = await vistas(pg, mv, tx)
        R['ok_v_una_sola_vuelta'] = await n_vistas(pg, mv, tx) == 1
        R['ok_sale_una_sola_vez_al_cerrar'] = R['ok_hasta_aqui_se_vio_una_vez'] and n == 2      # la de al cerrar y su vuelta
    else:
        R['ok_sale_una_sola_vez_al_cerrar'] = n == 1
    return n


async def n_vistas(pg, desde, tx):
    """Las salidas de `tx` desde `desde` que se vieron: 300 ms o más a la vista, o todavía a la vista (6bq.3: menos de 300 ms no cuenta)."""
    return len([x for x in await vistas(pg, desde, tx) if x is None or x >= 300])


async def vistas(pg, desde, tx):
    """Cuántos ms estuvo a la vista cada salida de `tx` desde la marca `desde` (None: sigue a la vista)."""
    return await pg.evaluate("""([d,tx])=>{const L=window.__lg.slice(d),R=[];for(let i=0;i<L.length;i++)if(L[i].on&&L[i].tx===tx){const j=L.slice(i+1).find(x=>!(x.on&&x.tx===tx));
      R.push(j?j.ms-L[i].ms:null)}return R}""", [desde, tx])


async def mirar_abierta(pg, R, tx, que, m, ms=4500):
    """Lo que terminó el recorrido (o se abrió después) queda abierto `ms`: en todo ese tiempo el logro no sale (ni encima ni de ninguna forma)."""
    await pg.wait_for_timeout(ms)
    a = await pg.evaluate(AHORA)
    R['ok_sigue_abierta'] = a['conf'] if que == 'conf' else a['hoja']
    R['info_avisos_con_eso_abierto'] = await salidas(pg, m)
    R['ok_el_logro_no_sale_con_eso_abierto'] = not await salidas(pg, m, tx) and not (a['on'] and a['tx'] == tx)


def fila_recorrido(camino):
    """Arreglo 8aa8b104: «Ya pagué» gana «Dos meses al día» y el logro espera en la fila detrás de «Pago anotado…» (achToast: aviso a la vista). Con
    eso, empieza un recorrido y el logro pasa a esperarlo. El recorrido termina y, antes de que salga el logro, se abre una hoja:
      'pestana' · la pestaña Deudas con sus consejos sin ver (salen solos); «Saltar»; 0,6 s después «Pagos de este mes» (shMonth) 4,5 s.
      'saltar'  · «¿Cómo funciona esta pantalla?»; «Saltar»; 0,6 s después «Anotar un pago extra» (toque) 4,5 s.
      'toca'    · «¿Cómo funciona esta pantalla?»; se toca lo iluminado (abre su hoja y termina el recorrido) 4,5 s.
    El logro no sale con la hoja abierta; al cerrarla sale una vez (es la primera vez que se ve). Como es la primera, tiene su vuelta: una hoja lo
    esconde y vuelve una vez; después 7 s sin salir. Con c69a799f no salía nunca más."""
    async def caso(nueva):
        R = {}
        e = para_diciembre(); e['earned'] = list(GANADOS)
        if camino == 'pestana':
            e['tips'] = {k: v for k, v in e.get('tips', {}).items() if k != 'debts'}
        ctx, pg, errs = await abrir(nueva, e, '2026-12-01')
        await pg.evaluate(VIGIA)
        m0 = await marca(pg)
        R['ok_la_accion_se_anoto'] = bool(await ganar_con_ya_pague(pg))
        await cerrar(pg)
        a = await pg.evaluate(AHORA)
        R['info_aviso_tras_pagar'] = a
        R['ok_el_logro_espera_detras_del_aviso'] = a['on'] and a['tx'].startswith('Pago anotado')
        tx = LOGRO_ES
        if camino == 'pestana':
            await pg.click('.tabs [data-tab=debts]')
            try:
                await pg.wait_for_function("()=>{const s=document.getElementById('tourSkip');return !!s&&s.offsetParent!==null}", timeout=3000)
            except Exception:
                pass
            await pg.wait_for_timeout(700)
        else:
            await pg.locator('[data-action=tour][data-tt]').first.click()        # «¿Cómo funciona esta pantalla?»
            await pg.wait_for_timeout(900)
        R['ok_recorrido_a_la_vista'] = await recorrido_abierto(pg)
        R['ok_el_logro_no_salio_antes'] = not await salidas(pg, m0, tx)
        if not R['ok_recorrido_a_la_vista']:
            R['errores'] = sin_errores(errs); await ctx.close(); return R
        m = await marca(pg)
        if camino == 'toca':
            p = await pg.evaluate("()=>{const r=tourEl().getBoundingClientRect();return {x:r.left+r.width/2,y:r.top+Math.min(r.height/2,30)}}")
            await pg.mouse.click(p['x'], p['y'])
            await pg.wait_for_timeout(500)
            R['ok_el_recorrido_termino'] = not await recorrido_abierto(pg)
        else:
            await saltar(pg)
            await pg.wait_for_timeout(600)
            if await recorrido_abierto(pg):                                   # por si quedan consejos encadenados
                await saltar(pg); await pg.wait_for_timeout(300)
            R['ok_el_recorrido_termino'] = not await recorrido_abierto(pg)
            R['ok_el_logro_no_salio_todavia'] = not await salidas(pg, m, tx)
            if camino == 'saltar':
                await pg.evaluate("()=>{shExtra();return 0}")
            else:
                await pg.evaluate("()=>{shMonth();return 0}")
        a = await pg.evaluate(AHORA)
        R['ok_hoja_abierta'] = a['hoja']
        await mirar_abierta(pg, R, tx, 'hoja', m)
        m = await marca(pg)
        await cerrar(pg)
        n = await sale_despues_de_cerrar(pg, R, tx, m, vuelta=True)
        R['ok_en_toda_la_prueba_la_primera_y_su_vuelta'] = n == 2 and await n_vistas(pg, m0, tx) == 2
        R['errores'] = sin_errores(errs)
        await ctx.close()
        return R
    return caso


def ajustes_recorrido(que):
    """Arreglo 8aa8b104, camino d: el logro sale al abrir (1 dic) y está a la vista; Ajustes; «Más» (hoja: el logro se va a la fila); «Ver el recorrido
    otra vez» (cierra la hoja y empieza el recorrido: el logro, que venía de la fila, pasa a esperarlo); el recorrido termina porque se toca lo iluminado
    ('hoja') o por una confirmación ('conf'). Con eso abierto 4,5 s el logro no sale; al cerrar sale su vuelta, una vez, y no vuelve.
    Con c69a799f no salía nunca más."""
    async def caso(nueva):
        ctx, pg, errs, R, tx = await preparar(nueva)
        if not tx:
            await ctx.close(); return R
        await pg.wait_for_timeout(450)
        m0 = 0                                                                    # el vigía empezó antes de que saliera el logro
        await pg.locator('button.icon[data-action=settings]').first.click()      # Ajustes (pantalla, no hoja: el logro sigue a la vista)
        await pg.wait_for_timeout(500)
        R['info_ms_a_la_vista_antes_de_mas'] = await a_la_vista_ms(pg, tx)
        R['ok_estuvo_300_ms_o_mas'] = (R['info_ms_a_la_vista_antes_de_mas'] or 0) >= 300
        await pg.evaluate("()=>{document.getElementById('ajCab-ayuda').click();return 0}")  # Ajustes › «Ayuda» (6v8.40); el aviso tapa el toque
        await pg.locator('#sheet [data-action=tour]').first.wait_for(state='visible', timeout=5000)
        R['ok_ayuda_abierta'] = await pg.locator('#sheet [data-action=tour]').first.is_visible()
        await pg.evaluate("()=>{document.querySelector('#sheet [data-action=tour]').click();return 0}")  # «Ver el recorrido otra vez»
        await pg.wait_for_timeout(900)
        a = await pg.evaluate(AHORA)
        R['ok_el_logro_se_va'] = not a['on']
        R['ok_recorrido_a_la_vista'] = await recorrido_abierto(pg)
        m = await marca(pg)
        if not R['ok_recorrido_a_la_vista']:
            return await fin(ctx, pg, errs, R)
        if que == 'hoja':
            p = await pg.evaluate("()=>{const r=tourEl().getBoundingClientRect();return {x:r.left+r.width/2,y:r.top+Math.min(r.height/2,30)}}")
            await pg.mouse.click(p['x'], p['y'])
        else:
            await pg.evaluate("()=>{ask('¿Seguro?',t('save'));return 0}")
        await pg.wait_for_timeout(500)
        a = await pg.evaluate(AHORA)
        R['ok_abierta'] = a['conf'] if que == 'conf' else a['hoja']
        R['ok_el_recorrido_termino'] = not await recorrido_abierto(pg)
        await mirar_abierta(pg, R, tx, que, m)
        m = await marca(pg)
        await cerrar_cosa(pg, 'conf' if que == 'conf' else 'mes')
        n = await sale_despues_de_cerrar(pg, R, tx, m)
        R['info_salidas_en_toda_la_prueba'] = await vistas(pg, m0, tx)
        R['ok_en_toda_la_prueba_salio_dos_veces'] = n == 1 and await n_vistas(pg, m0, tx) == 2   # la primera, al abrir, y su vuelta
        return await fin(ctx, pg, errs, R)
    return caso


ACH_VUELVE = "(tx)=>{try{return achVuelve.has(tx)}catch(e){return null}}"


async def recorrido_vuelta_vista_otra_vez(nueva):
    """Arreglo 5ddfdd6f: la vuelta estuvo 300 ms o más a la vista y el recorrido la tapa: al terminar no sale (como recorrido_vuelta_vista). Después se
    deshace el pago (el logro deja de estar ganado) y se paga otra vez: el logro se gana otra vez en la misma sesión y sale como primera vez, con su
    vuelta: una hoja lo esconde y vuelve; otra hoja: ya no. Con 8aa8b104 esa vuelta quedaba marcada en achVuelve y la segunda vez salía ya «gastada»:
    la primera hoja lo escondía para siempre (falla ok_g2_1_vuelve). achVuelve se lee solo como info_."""
    R = {}
    e = para_diciembre(); e['earned'] = list(GANADOS)
    ctx, pg, errs = await abrir(nueva, e, '2026-12-01')
    await pg.evaluate(VIGIA)
    tx = LOGRO_ES
    m0 = await marca(pg)
    R['ok_g1_se_anoto'] = bool(await ganar_con_ya_pague(pg))
    await cerrar(pg)
    R['ok_g1_sale_el_logro'] = await sale(pg, tx, m0, 9000)
    if not R['ok_g1_sale_el_logro']:
        R['errores'] = sin_errores(errs); await ctx.close(); return R
    await pg.wait_for_timeout(450)
    m = await esconder(pg, R, 'g1_1', 'mes', tx)
    R['ok_g1_1_vuelve'] = await sale(pg, tx, m)
    v = await a_la_vista_ms(pg, tx)
    if v is not None and v < MIN_A_LA_VISTA:
        await pg.wait_for_timeout(MIN_A_LA_VISTA - v)
    R['info_g1_ms_de_la_vuelta_a_la_vista'] = await a_la_vista_ms(pg, tx)
    R['ok_g1_la_vuelta_estuvo_300_ms_o_mas'] = (R['info_g1_ms_de_la_vuelta_a_la_vista'] or 0) >= 300
    await pg.locator('[data-action=tour][data-tt]').first.click()                # «¿Cómo funciona esta pantalla?»
    await pg.wait_for_timeout(700)
    R['ok_g1_recorrido_a_la_vista'] = await recorrido_abierto(pg)
    R['ok_g1_el_recorrido_la_tapa'] = not (await pg.evaluate(AHORA))['on']
    m = await marca(pg)
    await saltar(pg)
    await no_vuelve(pg, R, 'g1_2', tx, m)
    R['info_achVuelve_tiene_el_logro_tras_el_recorrido'] = await pg.evaluate(ACH_VUELVE, tx)
    # deshacer el pago: el logro deja de estar ganado («Historial de pagos» (shPays, como hoja_hoja_320) › «Deshacer el último pago» › «Deshacer», con toques)
    await pg.evaluate("()=>{shPays();return 0}"); await pg.wait_for_timeout(600)
    await pg.locator('#sheet [data-action=undo-pay]').first.click(); await pg.wait_for_timeout(600)
    await pg.locator('[data-action=confirm-yes]').first.click(); await pg.wait_for_timeout(900)
    g = await estado_guardado(pg)
    R['ok_se_deshizo'] = len(g.get('payments') or []) == len(para_diciembre()['payments'])
    await cerrar(pg)
    g = await estado_guardado(pg)
    R['ok_el_logro_ya_no_esta_ganado'] = 'ontime2' not in (g.get('earned') or [])
    await ir(pg, 'today'); await pg.wait_for_timeout(2800)                     # que se vaya «Último pago deshecho.»
    # pagar otra vez: se gana otra vez
    m1 = await marca(pg)
    R['ok_g2_se_anoto'] = bool(await ganar_con_ya_pague(pg))
    await cerrar(pg)
    R['ok_g2_sale_el_logro'] = await sale(pg, tx, m1, 9000)
    g = await estado_guardado(pg)
    R['ok_g2_ganado_otra_vez'] = 'ontime2' in (g.get('earned') or [])
    if not R['ok_g2_sale_el_logro']:
        R['errores'] = sin_errores(errs); await ctx.close(); return R
    await pg.wait_for_timeout(450)
    m = await esconder(pg, R, 'g2_1', 'mes', tx)
    R['ok_g2_1_vuelve'] = await sale(pg, tx, m)                               # sale como primera vez: todavía tiene su vuelta
    m = await esconder(pg, R, 'g2_2', 'pagos', tx)
    await no_vuelve(pg, R, 'g2_2', tx, m)                                     # y una sola
    R['info_salidas_desde_que_se_gano_otra_vez'] = len(await salidas(pg, m1, tx))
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
        e['earned'] = list(GANADOS)                                       # que no salga ningún logro al abrir
        ctx, pg, errs = await abrir(nueva, e, '2026-12-03')
        await pg.evaluate(VIGIA)
        await pg.evaluate(FALLA_JS)
        await ir(pg, 'debts'); await ir(pg, 'today')                      # la persona ya tocó algo (6bq.1: al arrancar no se avisa)
        await pg.evaluate("()=>{save();return 0}")                        # un guardado cualquiera, que falla
        await pg.wait_for_timeout(450)
        a = await pg.evaluate(AHORA)
        # desde la v8 (6v8.75, Wil 24 nov 17:10:47Z y 18:46:49Z) el aviso es la caja que se queda: save_fail, save_fail_l2, la «×» y
        # «Descargar respaldo». Empieza con la frase de 6bq.1 tal cual y sigue con la segunda línea; lo que se esconde y vuelve es la caja entera.
        L2 = NO_GUARDO_L2[lang]
        tx = a['tx'] if a['tx'].startswith(NO_GUARDO[lang] + L2) else NO_GUARDO[lang]
        R[f'info_{lang}_aviso'] = a
        R[f'ok_{lang}_setItem_fallo'] = await pg.evaluate("()=>window.__tiros") >= 1
        R[f'ok_{lang}_sale_no_se_pudo_guardar'] = a['on'] and a['tx'].startswith(NO_GUARDO[lang] + L2)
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
    ('tras_aviso_ahorro', tras_aviso(ganar_con_ahorro, '2026-12-03')),
    ('tras_aviso_ya_pague', tras_aviso(ganar_con_ya_pague, '2026-12-01')),
    ('hoja_enseguida', hoja_enseguida),
    ('vuelta_corta_hoja', vuelta_corta('hoja')),
    ('vuelta_corta_conf', vuelta_corta('conf')),
    ('vuelta_corta_aviso', vuelta_corta('aviso')),
    ('recorrido_vuelta_vista', recorrido_vuelta_vista),
    ('recorrido_vuelta_corta', recorrido_vuelta_corta),
    ('recorrido_primera_corta', recorrido_primera_corta),
    ('recorrido_termina_en_hoja', recorrido_termina_en('hoja')),
    ('recorrido_termina_en_conf', recorrido_termina_en('conf')),
    ('fila_recorrido_pestana', fila_recorrido('pestana')),
    ('fila_recorrido_saltar', fila_recorrido('saltar')),
    ('fila_recorrido_toca', fila_recorrido('toca')),
    ('fila_ajustes_recorrido_hoja', ajustes_recorrido('hoja')),
    ('fila_ajustes_recorrido_conf', ajustes_recorrido('conf')),
    ('recorrido_vuelta_vista_otra_vez', recorrido_vuelta_vista_otra_vez),
]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'logro_una_vez'))
