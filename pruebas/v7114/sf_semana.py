"""sf_semana · v7.114 · spec 6bq.1 (adversario, M-1): si el teléfono no guardó, NO sale «¡Ya tenés una semana de lo básico guardada!».

La falla: lo básico ₡400,000 (una semana = 400,000 × 12 ÷ 52 = ₡92,308), ahorro ₡50,000 y localStorage.setItem tirando QuotaExceededError.
Progreso › «Agregué» › 60,000 › «Guardar»: la app decía enseguida «No se pudo guardar en este teléfono.» y a los 2,8 s el aviso de éxito
de la semana (fund_week_toast). 6bq.1: con la falla no sale el aviso de éxito de esa acción, para todo lo que se anota.

Casos, cada uno a 440×956 y a 320×568, en español y en inglés (SOLO=a_440_es corre uno; SOLO=a_440_es,b_320_en varios):
  a_*  · setItem falla: sale el aviso de 6bq.1 y en los 4 s siguientes al toque en «Guardar» el aviso de la semana no se ve en ningún momento
         (se mira #toast cada 100 ms desde la prueba y, además, un MutationObserver anota cada cambio). Falla con la app de ba19d6f7.
  b_*  · control, mismo recorrido con setItem funcionando: el aviso de la semana SÍ sale, entre 2,3 y 3,8 s, y lo anotado quedó en el teléfono.
         Sin este control el caso a no probaría nada (la prueba tiene que poder ver el aviso).
  c_*  · setItem falla en el primer «Guardar» (4 s sin aviso de la semana); después el teléfono vuelve a guardar y se anota otro «Agregué» de 1,000:
         sale el aviso de siempre del ahorro, no el de error, y el aviso de la semana viejo no aparece en los 4 s siguientes.

Todo con toques reales (pestaña, «Agregué», el campo, «Guardar»). Los textos se copian aquí del spec y del diccionario, no se leen de la app.
Reloj fijo de arranque (2026-11-11 10:00, Costa Rica); después el tiempo corre.
No comprobado aquí: iPhone/Safari (solo Chromium); un segundo guardado que funcione ANTES de los 2,8 s del primero (ver el informe del commit).
Usa assert; imprime un JSON por caso. App: primer argumento (carpeta o index.html) o APP=. Chromium: CHROME=.
"""
import asyncio, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v766'))
sys.path.insert(0, os.path.join(AQUI, '..', 'lista6l'))
from _v766 import esperar, estado, deuda, poner, reloj_de, fecha  # noqa: E402,F401
from _v764 import correr_casos  # noqa: E402,F401
from _comun import pago  # noqa: E402,F401

RELOJ = reloj_de(fecha('2026-11-11'))
ERR = {'es': 'No se pudo guardar en este teléfono.', 'en': "Couldn't save on this phone."}
SEMANA = {'es': '¡Ya tenés una semana de lo básico guardada! Siguiente paso: un mes.', 'en': 'You have one week of essentials saved! Next step: one month.'}
FONDO_OK = {'es': 'Ahorro actualizado', 'en': 'Savings updated'}
BASICO, AHORRO, AGREGA = 400000, 50000, 60000
SEM = BASICO * 12 / 52   # 92,307.69: una semana de lo básico
assert AHORRO < SEM <= AHORRO + AGREGA, 'el caso tiene que cruzar la semana'

# setItem tira el error de un teléfono lleno mientras window.__FALLA sea verdadero; y cada cambio de #toast queda en window.__log como [ms, ¿se ve?, texto].
# K233 (spec 6v8.75, P205): el aviso de error es una caja (.cg-caja) con dos líneas, «×» y «Descargar respaldo», y se queda. Lo que se compara es la PRIMERA línea
# (el primer texto de .cg-t, que es save_fail); sin caja es todo el texto. window.__l1 lo lee igual en el observador y en la mirada.
GUION = """()=>{const o=Storage.prototype.setItem;window.__FALLA=false;window.__tiros=0;
 window.__l1=(t)=>{const c=t.classList.contains('cg-caja')&&t.querySelector('.cg-t');return c?[...c.childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent).join('').replace(/\\s+/g,' ').trim():t.textContent.replace(/\\s+/g,' ').trim()};
 Storage.prototype.setItem=function(k,v){if(window.__FALLA){window.__tiros++;throw new DOMException('The quota has been exceeded.','QuotaExceededError')}return o.call(this,k,v)};
 window.__log=[];const t=document.getElementById('toast');
 const f=()=>window.__log.push([Math.round(performance.now()),t.classList.contains('on'),window.__l1(t)]);
 new MutationObserver(f).observe(t,{childList:true,characterData:true,subtree:true,attributes:true});}"""
MIRA = "()=>{const t=document.getElementById('toast');return [Math.round(performance.now()),t.classList.contains('on'),window.__l1(t)]}"
GUARDADO = "()=>{try{return JSON.parse(localStorage.getItem('homecoming.v7.proto')).fund.balance}catch(e){return null}}"


def el_estado(lang):
    """El estado del guion F1 del adversario: tres deudas, dos pagos viejos, ahorro de 50,000 con su entrada, lo básico 400,000."""
    return estado([deuda('a', 'Tarjeta BAC', 'card', 310000, 15000, 5, apr=36), deuda('b', 'Préstamo', 'loan', 900000, 40000, 15, apr=20),
                   deuda('c', 'Visa', 'card', 150000, 8000, 25, apr=40)],
                  [pago('p1', 'a', '2026-10-05', 15000, 5000), pago('p0', 'b', '2026-10-15', 45000, 15000)],
                  essentials=BASICO, fund={'balance': AHORRO, 'monthly': 20000, 'log': [{'id': 'f1', 'date': '2026-10-10', 'amount': AHORRO}]},
                  yearly=[{'id': 'y1', 'name': 'Marchamo', 'amount': 210000, 'month': 12}], name='Ana', nameAsked=True, diaOk=True, lang=lang,
                  tips={'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}, toured=True)


async def agregue(pg, monto, falla, ms=4000):
    """Progreso › «Agregué» › monto › «Guardar», con toques. Devuelve lo que #toast mostró en los `ms` siguientes al toque en «Guardar»:
    (muestras cada 100 ms como [ms desde el toque, texto], cambios del observador como [ms desde el toque, texto])."""
    await pg.click('.tabs [data-tab=progress]'); await esperar(pg, 600)
    await pg.click('#view [data-action=fund][data-k=add]'); await esperar(pg, 700)
    await pg.click('#fAmt'); await pg.keyboard.type(str(monto)); await esperar(pg, 150)
    await pg.evaluate("(f)=>{window.__FALLA=f;window.__log.length=0}", falla)
    t0 = await pg.evaluate("()=>Math.round(performance.now())")
    await pg.click('#sheet [data-action=fund-save]')
    muestras = []
    while True:
        m = await pg.evaluate(MIRA)
        if m[0] - t0 > ms:
            break
        if m[1]:
            muestras.append([m[0] - t0, m[2]])
        await pg.wait_for_timeout(100)
    log = await pg.evaluate("()=>window.__log")
    cambios = [[x[0] - t0, x[2]] for x in log if x[1]]
    return muestras, cambios


def resumen(muestras, cambios):
    """Los textos vistos, en orden y sin repetir, con el primer ms de cada uno (de las muestras y del observador)."""
    vistos = {}
    for ms, tx in sorted(muestras + cambios):
        vistos.setdefault(tx, ms)
    return vistos


async def abrir(nueva, W, H, lang):
    ctx, pg, errs = await nueva(W, H, reloj=RELOJ)
    await poner(pg, el_estado(lang), espera=500)
    await pg.evaluate(GUION)
    return ctx, pg, errs


def caso_a(W, H, L):
    async def caso(nueva):
        R = {}
        ctx, pg, errs = await abrir(nueva, W, H, L)
        mu, ca = await agregue(pg, AGREGA, True)
        v = resumen(mu, ca); R['info_avisos_vistos_ms'] = v; R['info_muestras'] = len(mu)
        R['info_veces_que_fallo_setItem'] = await pg.evaluate("()=>window.__tiros")
        R['ok_setItem_fallo_de_verdad'] = R['info_veces_que_fallo_setItem'] >= 1
        R['ok_lo_guardado_sigue_en_50000'] = await pg.evaluate(GUARDADO) == AHORRO
        R['ok_sale_el_aviso_de_que_no_guardo'] = ERR[L] in v
        R['ok_no_sale_el_aviso_de_la_semana'] = SEMANA[L] not in v and not any('semana' in x or 'week' in x for x in v)
        R['errores'] = errs; await ctx.close()
        return R
    return caso


def caso_b(W, H, L):
    async def caso(nueva):
        R = {}
        ctx, pg, errs = await abrir(nueva, W, H, L)
        mu, ca = await agregue(pg, AGREGA, False)
        v = resumen(mu, ca); R['info_avisos_vistos_ms'] = v
        R['ok_control_sale_el_aviso_de_la_semana'] = SEMANA[L] in v
        R['ok_control_sale_cerca_de_2800_ms'] = SEMANA[L] in v and 2300 <= v[SEMANA[L]] <= 3800
        R['ok_control_la_prueba_lo_ve_en_las_muestras'] = any(tx == SEMANA[L] for _, tx in mu)
        R['ok_control_no_sale_el_de_error'] = ERR[L] not in v
        R['ok_control_quedo_guardado'] = await pg.evaluate(GUARDADO) == AHORRO + AGREGA
        R['errores'] = errs; await ctx.close()
        return R
    return caso


def caso_c(W, H, L):
    async def caso(nueva):
        R = {}
        ctx, pg, errs = await abrir(nueva, W, H, L)
        mu, ca = await agregue(pg, AGREGA, True)
        v1 = resumen(mu, ca); R['info_primer_guardado_ms'] = v1
        R['ok_1_sale_el_aviso_de_que_no_guardo'] = ERR[L] in v1
        R['ok_1_no_sale_el_aviso_de_la_semana'] = SEMANA[L] not in v1
        await pg.evaluate("()=>{const s=document.getElementById('sheet');if(s&&s.classList.contains('open'))closeSheet()}"); await esperar(pg, 500)
        # la caja de 6v8.75 se queda hasta la «×» (o hasta que el teléfono vuelve a guardar): se cierra con la «×», como lo haría la persona
        if await pg.evaluate("()=>!!document.querySelector('#toast.cg-caja.on .cg-x')"):
            await pg.click('#toast .cg-x'); await esperar(pg, 400)
        for _ in range(40):   # que no quede aviso a la vista (el de 6bq.1 vuelve al cerrar la hoja)
            if not (await pg.evaluate(MIRA))[1]:
                break
            await esperar(pg, 250)
        mu, ca = await agregue(pg, 1000, False)
        v2 = resumen(mu, ca); R['info_segundo_guardado_ms'] = v2
        R['ok_2_sale_el_aviso_de_siempre'] = any(x.startswith(FONDO_OK[L]) for x in v2)   # «Ahorro actualizado: ₡111,000.»
        R['ok_2_no_sale_el_de_error'] = ERR[L] not in v2
        R['ok_2_no_aparece_el_aviso_de_la_semana_viejo'] = SEMANA[L] not in v2 and not any('semana' in x or 'week' in x for x in v2)
        g = await pg.evaluate(GUARDADO); R['info_guardado_al_final'] = g
        R['ok_2_el_segundo_si_quedo_guardado'] = g is not None and g >= AHORRO + 1000
        R['errores'] = errs; await ctx.close()
        return R
    return caso


CASOS = []
for letra, f in (('a', caso_a), ('b', caso_b), ('c', caso_c)):
    for W, H in ((440, 956), (320, 568)):
        for L in ('es', 'en'):
            CASOS.append((f'{letra}_{W}_{L}', f(W, H, L)))

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'sf_semana v7.114'))
