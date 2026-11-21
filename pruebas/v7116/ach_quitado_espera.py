"""ach_quitado_espera.py · v7.116, spec 116-Q51 g (6bx.5 c con 6bu.20): un sticker de horas que 6bu.20 quita (corregir el salario 7 días o
menos después del guardado que lo dio) no sale como «Logro nuevo» al abrir otra vez la app, aunque estuviera esperando en S.achWait sin verse.
La regla de 116-Q51 g: «Un sticker que 6bu.20 quita sale también de `S.achWait` y de la fila del arranque: no sale "Logro nuevo" de un sticker
quitado al abrir la app otra vez». Usa assert.

Regla 12: la escribió un agente que no escribió el spec ni el código, desde 116-Q51 g, 6bx.5 c y 6bu.20. De la app se usa lo que ya existía para
LLEGAR (S, save, shIng, wizOpen, wizDraft, achievements, los data-action ing-save y home) y para LEER (S.achWait y S.earned guardados, que el spec
nombra: «ese nombre exacto: las pruebas lo leen», 116-Q39; `achBoot`, «la fila del arranque», que nombra 116-Q51 g; el aviso #toast).

Estado (el ejemplo de 6bu.20): salario ₡1,000,000, 173 h al mes y ₡430,000 de capital pagado → h8 y h40 ganados. Error: «10,000» en «Lo que te
llega al mes» → entran h173, h346, h519, h1038 y h2076 en ese guardado, y el primero queda en S.achWait (6bx.5 c). La hoja sigue abierta (las
cajitas), así que el «Logro nuevo» espera y no se ve.

Casos (SOLO=caso):
 Lo nuevo (pasa con c0cdea3b; con el mutante «achForget no filtra S.achWait ni achBoot» fallan las partes de S.achWait y de achBoot):
  q1_hoja_cerrada   el error y la corrección («1,000,000») en la misma hoja, sin cerrarla; la app se cierra (recarga) antes de que el logro se vea.
                    Después de corregir, S.achWait guardado no tiene ninguno de los quitados. Al abrir otra vez, y otra más: ningún «Logro nuevo».
  q2_arma_tu_plan   el error con la hoja abierta y la app se cierra en Armá tu plan (borrador guardado). Al abrir, el logro espera en la fila del
                    arranque (achBoot) porque está en Armá tu plan. Ahí se corrige el salario (shIng): achBoot y S.achWait ya no tienen los
                    quitados. Al salir de Armá tu plan (la marca, «home»), y al abrir otra vez: ningún «Logro nuevo».
 Controles (pasan con c0cdea3b y con el mutante): muestran que el camino de espera funciona, así q1 y q2 no pasan porque nada sale nunca
 (con la v7.115, que no guarda S.achWait, fallan: medido):
  ctrl_q1_no_quitado  igual que q1, pero se «corrige» a «20,000»: la hora sigue valiendo poco y los cinco se siguen cumpliendo, no se quita
                    ninguno (6bu.20: sale solo lo que «ya no se cumple»). Al abrir, el «Logro nuevo» del que esperaba sale UNA vez, 300 ms o
                    más; al abrir otra vez, ya no.
  ctrl_q2_no_quitado  igual que q2 con «20,000»: sale una vez al salir de Armá tu plan (no en Armá tu plan, 6bx.5 c), y no al abrir otra vez.
 Con la v7.115 no hay 6bu.20 ni S.achWait: fallan las precondiciones (ok_pre_*: no quita nada, no hay S.achWait ni achBoot) y los controles.

Lo que se mide y por qué: la conducta «no sale Logro nuevo al abrir» la cuidan también otras dos guardas de c0cdea3b (toast() y achFlush no
anuncian un logro que no está en S.earned, 6at.1 y 6bu.20). Por eso con el mutante esa parte sigue sin aviso (medido): lo que el mutante rompe
es la regla escrita de 116-Q51 g, que el quitado sale de S.achWait y de achBoot, y eso se lee directo.

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v7116/ach_quitado_espera.py [carpeta de la app]
(APPDIR=carpeta; sin nada, ../../app). Reloj fijo: 13 nov 2026, 10:00 en Costa Rica (corre desde ahí). 390 × 844, reducir movimiento.
Solo Chromium; no comprobado en iPhone.
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa: E402
import _campos as K  # noqa: E402

CINCO = ['h173', 'h346', 'h519', 'h1038', 'h2076']
RELOJ = '2026-11-13T10:00:00-06:00'

# cada cambio del aviso, con performance.now(); puesto antes de cargar, vale también después de recargar
VIGIA = r"""(()=>{const go=()=>{const e=document.getElementById('toast');if(!e){setTimeout(go,5);return;}if(window.__lg)return;window.__lg=[];let prev=null;
 const f=()=>{const on=e.classList.contains('on'),tx=(e.textContent||'').replace(/\s+/g,' ').trim();const k=on+'|'+tx;if(k===prev)return;prev=k;
  let wz=false;try{wz=!!wiz}catch(_){}window.__lg.push({ms:Math.round(performance.now()),on,tx,wz})};
 new MutationObserver(f).observe(e,{attributes:true,childList:true,characterData:true,subtree:true});f()};
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();})()"""

LOGROS = """()=>{const L=window.__lg||[],out=[];for(let i=0;i<L.length;i++){const x=L[i];if(!x.on||!/^Logro nuevo/.test(x.tx))continue;
  if(i>0&&L[i-1].on&&L[i-1].tx===x.tx)continue;const j=L.findIndex((y,k)=>k>i&&!(y.on&&y.tx===x.tx));
  out.push({tx:x.tx,ms:(j>=0?L[j].ms:Math.round(performance.now()))-x.ms,wz:x.wz});}return out}"""


def est():
    pays = [C.pago('p1', 'a', '2026-11-02', 430000)]
    return C.estado([C.deuda('a', 'Tarjeta Roja', 'card', 2000000 - 430000, 60000, 5, apr=0), C.deuda('o', 'Préstamo Grande', 'loan', 3000000, 90000, 20, apr=24)],
                    pays, budget=300000, salary=1000000, essentials=400000)


async def guardado(pg):
    return json.loads(await pg.evaluate(f"()=>localStorage.getItem('{C.KEY}')"))


async def recargar(pg, ms=5500):
    await pg.reload()
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0&&window.__lg}")
    await C.esperar(pg, ms)


async def abrir_limpio(b):
    """La app con el estado; lo que ya se cumple queda ganado y visto (sin S.achWait), y se recarga: al abrir no sale ningún logro."""
    ctx, pg, errs = await C.abrir(b, est(), reloj=RELOJ, init=[VIGIA])
    await pg.evaluate("()=>{S.earned=Array.from(new Set([...(S.earned||[]),...achievements().filter(a=>a.ok).map(a=>a.id)]));delete S.achWait;save(true)}")
    await recargar(pg, 800)
    return ctx, pg, errs


async def salario_en_la_hoja(pg, v):
    """Los campos de «Lo que te llega al mes» (shIng(true)), el monto y «Guardar». La hoja sigue abierta después (vuelve a las cajitas)."""
    await K.ev(pg, "()=>shIng(true)", 550)
    await pg.fill('#sSal', v)
    await K.clic(pg, '#sheet [data-action=ing-save]', 700)


async def el_error(pg, R):
    """Guardar «10,000» con la hoja abierta. Devuelve el id que quedó esperando (S.achWait guardado)."""
    await salario_en_la_hoja(pg, '10,000')
    g = await guardado(pg)
    w = g.get('achWait') if isinstance(g.get('achWait'), list) else []
    C.ok(R, 'pre_el_error_da_los_cinco', all(x in (g.get('earned') or []) for x in CINCO), g.get('earned'))
    C.ok(R, 'pre_uno_de_los_cinco_espera_en_achWait', len(w) == 1 and w[0] in CINCO, g.get('achWait', '(sin clave)'))
    C.ok(R, 'pre_la_hoja_sigue_abierta', await pg.evaluate("()=>!!document.querySelector('#sheet.open')"))
    C.ok(R, 'pre_el_logro_no_se_vio', not await pg.evaluate(LOGROS), await pg.evaluate(LOGROS))
    return w[0] if w else None


async def nombre_del_logro(pg, id_):
    return await pg.evaluate("(i)=>t('ach_new',{name:t('ach_'+i)})", id_) if id_ else None


def sin_quitados(lista, quitados):
    return isinstance(lista, list) and not (set(lista) & set(quitados))


# ---------------------------------------------------------------- q1: en la misma hoja, y la app se cierra
async def _q1(b, nuevo):
    R = {}
    ctx, pg, errs = await abrir_limpio(b)
    espera = await el_error(pg, R)
    msg = await nombre_del_logro(pg, espera)
    R['info_espera'] = [espera, msg]
    await salario_en_la_hoja(pg, nuevo)
    g = await guardado(pg)
    quitados = [x for x in CINCO if x not in (g.get('earned') or [])]
    R['info_quitados'] = quitados; R['info_achWait_despues_de_corregir'] = g.get('achWait', '(sin clave)')
    if nuevo == '1,000,000':
        C.ok(R, 'pre_al_corregir_salen_los_cinco', quitados == CINCO, g.get('earned'))
        C.ok(R, 'achWait_sin_los_quitados_al_corregir', sin_quitados(g.get('achWait'), quitados) or g.get('achWait') is None, g.get('achWait'))
    else:
        C.ok(R, 'control_pre_20000_no_quita_ninguno', not quitados, g.get('earned'))
        C.ok(R, 'control_achWait_sigue_con_el_que_esperaba', g.get('achWait') == [espera], g.get('achWait'))
    C.ok(R, 'pre_con_la_hoja_abierta_no_se_vio', not await pg.evaluate(LOGROS), await pg.evaluate(LOGROS))
    await recargar(pg)          # la app se cierra con la hoja abierta, antes de que el logro se vea
    a1 = await pg.evaluate(LOGROS)
    await recargar(pg)
    a2 = await pg.evaluate(LOGROS)
    R['info_al_abrir'] = a1; R['info_al_abrir_otra_vez'] = a2
    g = await guardado(pg)
    if nuevo == '1,000,000':
        C.ok(R, 'al_abrir_ningun_logro_nuevo', not a1, a1)
        C.ok(R, 'al_abrir_otra_vez_ningun_logro_nuevo', not a2, a2)
        C.ok(R, 'achWait_guardado_sin_los_quitados_al_final', sin_quitados(g.get('achWait', []), quitados), g.get('achWait'))
    else:
        C.ok(R, 'control_al_abrir_sale_una_vez', len(a1) == 1 and a1[0]['tx'] == msg, [a1, msg])
        C.ok(R, 'control_queda_300_ms_o_mas', bool(a1) and a1[0]['ms'] >= 300, a1)
        C.ok(R, 'control_al_abrir_otra_vez_no_sale', not a2, a2)
    R['errores'] = errs; await ctx.close()
    return R


async def c_q1(b):
    return await _q1(b, '1,000,000')


async def ctrl_q1(b):
    return await _q1(b, '20,000')


# ---------------------------------------------------------------- q2: la app se abre en Armá tu plan y ahí se corrige
async def _q2(b, nuevo):
    R = {}
    ctx, pg, errs = await abrir_limpio(b)
    espera = await el_error(pg, R)
    msg = await nombre_del_logro(pg, espera)
    R['info_espera'] = [espera, msg]
    # la persona va a Armá tu plan con la hoja abierta y la app se cierra ahí: el borrador queda guardado y se abre en Armá tu plan
    await pg.evaluate("()=>{wizOpen();wizDraft()}")
    C.ok(R, 'pre_hay_borrador_de_arma_tu_plan', await pg.evaluate(f"()=>!!localStorage.getItem('{C.KEY}.wiz')"))
    C.ok(R, 'pre_no_se_vio_antes_de_cerrar', not await pg.evaluate(LOGROS), await pg.evaluate(LOGROS))
    await recargar(pg, 1500)
    C.ok(R, 'pre_abre_en_arma_tu_plan', await pg.evaluate("()=>!!wiz"))
    boot0 = await pg.evaluate("()=>typeof achBoot==='undefined'?'(no existe)':achBoot")
    R['info_achBoot_al_abrir'] = boot0
    C.ok(R, 'pre_espera_en_la_fila_del_arranque', isinstance(boot0, list) and espera in boot0, boot0)
    C.ok(R, 'pre_en_arma_tu_plan_no_sale', not await pg.evaluate(LOGROS), await pg.evaluate(LOGROS))
    await salario_en_la_hoja(pg, nuevo)
    g = await guardado(pg)
    quitados = [x for x in CINCO if x not in (g.get('earned') or [])]
    boot1 = await pg.evaluate("()=>typeof achBoot==='undefined'?'(no existe)':achBoot")
    R['info_quitados'] = quitados; R['info_achBoot_despues_de_corregir'] = boot1; R['info_achWait_despues_de_corregir'] = g.get('achWait', '(sin clave)')
    if nuevo == '1,000,000':
        C.ok(R, 'pre_al_corregir_salen_los_cinco', quitados == CINCO, g.get('earned'))
        C.ok(R, 'achBoot_sin_los_quitados_al_corregir', boot1 is None or sin_quitados(boot1, quitados), boot1)
        C.ok(R, 'achWait_sin_los_quitados_al_corregir', g.get('achWait') is None or sin_quitados(g.get('achWait'), quitados), g.get('achWait'))
    else:
        C.ok(R, 'control_pre_20000_no_quita_ninguno', not quitados, g.get('earned'))
        C.ok(R, 'control_achBoot_sigue_con_el_que_esperaba', isinstance(boot1, list) and espera in boot1, boot1)
    await K.ev(pg, "()=>{try{closeSheet(true)}catch(e){}}", 600)
    C.ok(R, 'pre_sigue_en_arma_tu_plan', await pg.evaluate("()=>!!wiz"))
    await pg.locator('[data-action=home]').first.click()      # la marca: sale de Armá tu plan (wizPause) a Hoy
    await C.esperar(pg, 5500)
    C.ok(R, 'pre_salio_de_arma_tu_plan', await pg.evaluate("()=>!wiz"))
    a1 = await pg.evaluate(LOGROS)
    await recargar(pg)
    a2 = await pg.evaluate(LOGROS)
    R['info_al_salir'] = a1; R['info_al_abrir_otra_vez'] = a2
    g = await guardado(pg)
    if nuevo == '1,000,000':
        C.ok(R, 'al_salir_ningun_logro_nuevo', not a1, a1)
        C.ok(R, 'al_abrir_otra_vez_ningun_logro_nuevo', not a2, a2)
        C.ok(R, 'achWait_guardado_sin_los_quitados_al_final', sin_quitados(g.get('achWait', []), quitados), g.get('achWait'))
    else:
        C.ok(R, 'control_al_salir_sale_una_vez', len(a1) == 1 and a1[0]['tx'] == msg and not a1[0]['wz'], [a1, msg])
        C.ok(R, 'control_queda_300_ms_o_mas', bool(a1) and a1[0]['ms'] >= 300, a1)
        C.ok(R, 'control_al_abrir_otra_vez_no_sale', not a2, a2)
    R['errores'] = errs; await ctx.close()
    return R


async def c_q2(b):
    return await _q2(b, '1,000,000')


async def ctrl_q2(b):
    return await _q2(b, '20,000')


CASOS = [('q1_hoja_cerrada', c_q1), ('q2_arma_tu_plan', c_q2), ('ctrl_q1_no_quitado', ctrl_q1), ('ctrl_q2_no_quitado', ctrl_q2)]

if __name__ == '__main__':
    C.correr(CASOS, 'v7116/ach_quitado_espera.py (spec 116-Q51 g)')
