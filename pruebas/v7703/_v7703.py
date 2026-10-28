"""_v7703.py · lo que comparten las pruebas de la v7.70.3, spec 6t.6 («Ya lo pagué» otra vez: la app pregunta). No es una prueba.

Regla 12: la escribió alguien que NO construye la v7.70.3, solo desde el texto de 6t.6 (y 6t.2 b / 6t.5 punto 5 para yrCubre, yrNextYear y
la gracia de 2 meses), sin ver el código ni la prueba de quien construye. De la app se usa solo lo que ya existía en la v7.70.2 para LLEGAR y
para LEER: la tarjeta «Gastos del año» de Tu plata y sus filas (data-action=yearly-view), la hoja del gasto (#sheet, #sheetBody, los botones
data-action=yearly-paid / yearly-unpaid), #shade, #toast, y el diccionario I18N para textos que 6t.6 dice que ya existen (yv_paid_toast,
yv_row_paid, yv_eb, yv_monthly). La pregunta nueva se busca POR SU TEXTO (el de 6t.6), no por clases ni ids: quien construye las elige.
Los ayudantes de pruebas/v7702/_v7702.py (estado de base, modelo de «Tu mes», lectura) se reusan tal cual.
"""
import copy, datetime, importlib.util, json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v7702'))
from _v7702 import (base, modelo_mes, leer_todo, textos, revisar_mes, fecha, money, jsround, anual_estado, abrir_gasto,  # noqa: E402,F401
                    hoja_apartar, cerrar_hoja, un_toque_al_fondo, hoja_abierta, tx_app, ir, guardado_js, guardado_todo_js, boton_de_hoja,
                    pregunta, tocar_texto_hoja, correr_casos, solo_este, esperar, anual)

_s = importlib.util.spec_from_file_location('t03_v7702', os.path.join(AQUI, '..', 'v7702', 't03-anio.py'))
t03 = importlib.util.module_from_spec(_s); _s.loader.exec_module(t03)

# ---------------------------------------------------------------- el ejemplo de 6t.6
MARCHAMO = {'id': 'y1', 'name': 'Marchamo', 'amount': 210000, 'month': 12}         # sin pagar: ₡17,500 al mes, siempre
RITEVE = {'id': 'rv', 'name': 'Riteve', 'amount': 14500, 'month': 9}              # round(14,500 ÷ 12) = ₡1,208
RIT_PASO = dict(RITEVE, paid='2026-10-28')            # marcado el 28 oct 2026 con «El que pasó» (no guarda next): cubre 2026
RIT_PROX = dict(RITEVE, paid='2026-10-28', next=1)    # con «El próximo»: cubre 2027
LINEA_ES = 'Ya anotaste el de set. 2026 el 28 de octubre de 2026. ¿Es otro pago?'
SI_ES, NO_ES = 'Sí, es otro', 'No, es el mismo'
LINEA_EN = 'You already logged the Sep 2026 one on October 28, 2026. Is this another payment?'
SI_EN, NO_EN = "Yes, it's another one", "No, it's the same one"


def reloj(d):
    return d + 'T10:00:00-06:00'


def est_con(*ys, **k):
    """base() de v7702 (salario ₡900,000, lo básico ₡400,000, tres deudas, ₡100,000 al mes, ahorro ₡20,000 al mes, día de pago 30) con
    Marchamo y los gastos del año que se den."""
    return base(yearly=[dict(MARCHAMO)] + [copy.deepcopy(y) for y in ys], **k)


def cubre(y):
    """6t.5 punto 5, escrito aquí (no se llama a yrCubre): k = (mes(f) − M + 12) % 12; ciclo(f) = año(f) + (mes(f) > M ? 1 : 0);
    cubre = ciclo(f) − (1 ≤ k ≤ 2 y sin next ? 1 : 0)."""
    if not y.get('paid'):
        return None
    f = datetime.date.fromisoformat(y['paid'][:10]); M = int(y['month'])
    k = (f.month - M + 12) % 12
    return f.year + (1 if f.month > M else 0) - (1 if 1 <= k <= 2 and not y.get('next') else 0)


def anio_siguiente(y, hoy):
    """yrNextYear (6t.5 punto 5): el año del próximo mes de cobro, este año si mes(hoy) ≤ M."""
    return hoy.year if hoy.month <= int(y['month']) else hoy.year + 1


def en_gracia(y, hoy):
    return 1 <= (hoy.month - int(y['month']) + 12) % 12 <= 2


def modelo_pregunta(y, hoy):
    """6t.6 «Cuándo»: un gasto de cada año, no «Pagado ✓» (anual_estado None), fuera de la gracia y con cubre = Y − 1."""
    return (not y.get('once') and anual_estado(y, hoy) is None and not en_gracia(y, hoy) and cubre(y) is not None
            and cubre(y) == anio_siguiente(y, hoy) - 1)


# ---------------------------------------------------------------- leer la hoja
NORM = r"""const N=s=>String(s||'').replace(/[  ]/g,' ').replace(/[‘’]/g,"'").replace(/\s+/g,' ').trim();"""

HOJA_JS = r"""()=>{""" + NORM + r"""const sh=document.getElementById('sheet'),B=document.getElementById('sheetBody');
  if(!sh||!sh.classList.contains('open')||!B)return null;
  const vis=e=>{const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'&&+q.opacity>0};
  const css=e=>{const q=getComputedStyle(e);return {bg:q.backgroundColor,color:q.color,border:q.borderTopColor}};
  return {texto:N(B.textContent),visible:N(B.innerText),
    botones:[...B.querySelectorAll('button,[role=button]')].filter(vis).map(b=>({texto:N(b.textContent),action:b.getAttribute('data-action'),css:css(b)})),
    imgs:[...B.querySelectorAll('img')].filter(vis).map(i=>i.getAttribute('src')||''),
    ya_lo_pague:!!B.querySelector('[data-action=yearly-paid]'),todavia_no:!!B.querySelector('[data-action=yearly-unpaid]')}}"""


async def hoja(pg):
    return await pg.evaluate(HOJA_JS)


def norm(s):
    return re.sub(r'\s+', ' ', (s or '').replace(' ', ' ').replace(' ', ' ').replace('’', "'").replace('‘', "'")).strip()


def es_otra(h, linea=LINEA_ES, si=SI_ES, no=NO_ES):
    """¿La hoja abierta es la pregunta de 6t.6? Su línea (exacta, dentro del texto de la hoja) y los dos botones (texto exacto)."""
    if not h:
        return False
    bt = [b['texto'] for b in h['botones']]
    return linea in h['texto'] and si in bt and no in bt


def algo_de_otra(h):
    """¿Hay algo de la pregunta de 6t.6 en la hoja (en cualquiera de los dos idiomas)? Para los casos en que NO debe salir."""
    if not h:
        return False
    t = h['texto']
    return any(x in t for x in ('Ya anotaste', '¿Es otro pago?', 'already logged', 'Is this another payment', SI_ES, NO_ES, SI_EN, NO_EN))


def es_cual(h):
    """La hoja «¿De cuál {mes} es este pago?» de 6t.2 b (la de la gracia)."""
    return bool(h) and '¿De cuál' in h['texto'] and 'es este pago?' in h['texto']


async def guardado(pg):
    return await pg.evaluate(guardado_todo_js())


async def vaciar_aviso(pg):
    await pg.evaluate("()=>{const e=document.getElementById('toast');if(e){e.textContent='';e.classList.remove('on')}}")


async def aviso(pg):
    return await pg.evaluate("()=>{const e=document.getElementById('toast');return e?String(e.textContent).replace(/\\s+/g,' ').trim():null}")


async def tocar_ya_lo_pague(pg, yid):
    """Con la hoja del gasto abierta, toca «Ya lo pagué» (data-action=yearly-paid). False si la hoja no lo ofrece."""
    b = pg.locator(f'#sheet [data-action=yearly-paid][data-id="{yid}"]')
    if not await b.count():
        return False
    await b.click(); await esperar(pg, 500)
    return True


async def tocar_boton(pg, texto):
    """Toca el botón de la hoja cuyo texto (normalizado) es exactamente `texto`. True si lo encontró."""
    ok = await pg.evaluate("""(T)=>{""" + NORM + """const B=document.getElementById('sheetBody');if(!B)return false;
      const c=[...B.querySelectorAll('button,[role=button]')].filter(b=>N(b.textContent)===T&&b.getBoundingClientRect().width>0);
      if(!c.length)return false;c[0].setAttribute('data-v7703','1');return true}""", texto)
    if ok:
        await pg.click('[data-v7703="1"]')
        await pg.evaluate("()=>document.querySelectorAll('[data-v7703]').forEach(e=>e.removeAttribute('data-v7703'))")
        await esperar(pg, 500)
    return ok


async def fondo_suave(pg):
    """El fondo de un botón «suave» de hoy (class="btn wide soft", el de «Todavía no lo pagué»), medido con un botón de prueba puesto un
    momento en la hoja abierta y quitado enseguida."""
    return await pg.evaluate("""()=>{const B=document.getElementById('sheetBody');if(!B)return null;const b=document.createElement('button');
      b.className='btn wide soft';b.textContent='x';B.appendChild(b);const c=getComputedStyle(b).backgroundColor;b.remove();return c}""")


async def revisar_cuenta(R, k, pg, est, hoy, TX):
    """Lo que dice la cuenta con el estado `est` (el modelo de v7702, desde 6t.2 y 6t.5 punto 5): «Tu mes», lo que te queda, arriba, Hoy,
    la cajita «Gastos del año» y la lista. Termina en Tu plata sin hoja abierta."""
    await cerrar_hoja(pg)
    t03.HOY = hoy
    L = await leer_todo(pg)
    M = modelo_mes(est, hoy)
    revisar_mes(R, k, L, M, TX)
    await t03.revisar_filas_anio(R, k, pg, L, est, TX)
    R[f'info_{k}_cajita_gastos_del_anio'] = (L.get('anual') or {}).get('caj')
    return M, L


async def un_toque(pg):
    """UN toque al fondo (un_toque_al_fondo de v7702), solo si hay una hoja abierta: sin hoja, el fondo no se puede tocar y no hace falta."""
    if await hoja_abierta(pg):
        await un_toque_al_fondo(pg)
