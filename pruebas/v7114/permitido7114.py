"""v7114/permitido7114.py · lo que la v7.114 puede mostrar o guardar distinto de una versión anterior, y nada más. Lo usan las pruebas «de igualdad»
(v7113/igual7113.py, v7113/igual7112.py, v7114/igual_color.py). Cada permiso cita la sección de docs/HOMECOMING-v7-SPEC.md que lo aprueba y se comprueba
exacto; lo que no está aquí sigue haciendo fallar la prueba, aunque sea ₡1 o una letra.

Regla 12: lo escribió un agente que no construyó la v7.114, desde el texto del spec. Los parches de la referencia son JS escrito desde lo que dice el spec
(como los de 6bl y 6bn en igual7112 e igual7113), no copiado del código nuevo.

A. Parches de la referencia (parchear_ref), para que muestre lo aprobado y después se exija igualdad total:
   · spec 6bq.5b 1 (M1, Wilmer 11 nov 04:47:55Z): «Tus deudas» muestra solo la lista (la vista de «Ver todas en lista»); se quitan el carrusel, su barrita con
     «% pagado» y el botón «Ver todas en lista» / «Ver de a una». El punto del color no tiene texto.
   · spec 6bq.5b 2 (M2): Hoy con 2 cajitas: se quitan «Ahorro de emergencia» y «Se va primero» (o «Tu camino»). Quedan las otras dos.
   · spec 6bq.2 (L): con S.debts vacío, la tarjeta «Tu próximo pago» no sale en Hoy.
   · spec 6bq.5b 3, 4, 5 y 6 (M3, M4, M5): el sol, la caja del consejo y los dibujos no son texto: no hace falta parche; el texto tiene que seguir igual.
B. Lo nuevo de la página nueva que la referencia no tiene: se lee aparte, se quita antes de comparar y se revisa contra el spec (revisar_nuevo):
   · spec 6bo.8 b: «¿Te pagan el 30?» con «Sí» y «Cambiar», en Hoy y en Tu plata, solo con el PRO, a quien tiene el 30 y no contestó (S.diaOk !== true).
   · spec 6bo.1, 6bo.2, 6bo.3, 6bo.4 regla 1, 6bo.9: la tarjeta «¿Ya pagaste?» en Hoy: título, una cajita por fila (nombre, fecha, monto) y «Sí» / «Recordame».
     Nunca con «¿Te pagan el 30?» a la vista (6bo.8 b 3), ni con datos de ejemplo (6bo.2 regla 3 e), ni sin deudas con ₡1 o más (6bo.2 regla 5). El monto de
     una fila del mes de hoy es el de «Pagos de este mes» (6bo.4 regla 1: «La tarjeta no tiene cuenta propia»). Cuándo TIENE que salir y los montos del mes
     siguiente los mide v7114/p006test.py; aquí solo se cuentan.
C. Lo que cambia en el texto y en lo guardado (normaliza):
   · spec 6bp.1 reglas 1 y 5, 6bp.4 punto 1: el campo `color` de cada deuda, entero de 0 a 11; sin él, lo guardado y los números son idénticos.
   · spec 6bp.1 regla 6: en la hoja de la deuda, la fila «Color» con el nombre del color y «›», una sola vez; en ninguna otra hoja.
   · spec 6n.8 c (Wilmer «b», 11 nov 15:58:54Z): en `dh_zero`, el espacio entre «en» y «cero.» (y entre «at» y «zero.») es U+00A0. Las palabras no cambian.
   · spec 6bo.8 a punto 5: el borrador de la bienvenida guarda el día de pago (`day`).
D. El diccionario (revisar_diccionario): solo las claves de TEXTOS (nuevas o cambiadas), con el texto del spec letra por letra en español y en inglés.
   `save_fail` NO se permite: el spec 6bq.1 aprueba el español y dice del inglés «va con foto para su sí».
F. Compras a cuotas con el mes pagado a medias (spec 6bs, N3, N4 y N5; permitir_6bs). Solo en TRES clases de compra, y nada más. La clase sale de
   v7114/ref_6bs.py (la cuenta del spec) con lo guardado y con una sola respuesta de la REFERENCIA: si la fila de este mes ya cuenta como pagada.
   · 'medias' (spec 6bs.1): un mes con algo pagado que no llega a la cuota. Cambian «faltan N» (fila de Deudas y de «Tus cuotas», «Cuotas que faltan»),
     «La próxima termina en», el orden de «Tus cuotas», la línea «Termina en» de «Cambiar», la tarjeta de Hoy de la última cuota (también la que se lee
     después de tocar «Ya pagué» y un pago extra, con lo que quedó guardado: permitir_6bs_acciones) y el .ics.
   · 'exacto' (spec 6bs.2): el mes de hoy pagado exacto al céntimo (cerrado con la tienda) sin que la fila cuente como pagada. Cambian «termina en», el
     orden de «Tus cuotas», la línea y la etiqueta del campo de «Cambiar», la tarjeta de Hoy y el .ics.
   · 'corto' (spec 6bs.3 punto 5): el último pago, en colones hacia arriba, dice otro monto que la cuota. Cambia SOLO el archivo .ics.
   Cómo se permite: en la página nueva cada uno de esos números se comprueba contra la cuenta del spec (N, el mes de «termina en», la etiqueta, la tarjeta,
   y en el .ics un aviso por pago con el monto de su mes); después esos trozos, y solo esos, se tapan en las dos páginas y se exige igualdad total. Sin
   ninguna compra en esas clases no se tapa nada; con solo 'corto', nada de pantalla. Los avisos del .ics de las demás deudas se comparan byte por byte.
E. La versión y el caché: APP_V '7.114' y homecoming-v7.114 (regla 3 de CLAUDE.md); lo revisa cada prueba con su propia cuenta.
"""
import calendar, json, re
import ref_6bs as B6  # la cuenta de spec 6bs, escrita desde el spec (v7114/ref_6bs.py)

# ---------------------------------------------------------------- A. parches de la referencia (desde el spec)
# spec 6bq.5b 1 (M1): siempre la lista, sin el botón de cambiar de vista
M1_VIEJO_A = "function debtsBlock(){"
M1_SPEC_A = "function debtsBlock(){dList=true; /* permitido7114: 6bq.5b 1, solo la lista */"
M1_VIEJO_B = "${S.debts.length>1?`<div class=\"dmode\">${door('dmode',t(dList?'f2_one':'f2_list'),'',' id=\"dmTog\"')}</div>`:''}"
M1_SPEC_B = "${'' /* permitido7114: 6bq.5b 1, sin «Ver todas en lista» */}"
# spec 6bq.5b 2 (M2): sin las cajitas «Ahorro de emergencia» y «Se va primero» / «Tu camino»
M2_VIEJO = ("${cajita('fundMini','tab',' data-tab=\"progress\" data-scroll=\"fundProg\"',t('eb_fund'),money(f),f>0&&e>0?t('sav_months',{months:monthsText(f/e)}):'')}"
            "${hoyFirst() /* v7.82 · spec 6w.7 */}")
M2_SPEC = "${'' /* permitido7114: 6bq.5b 2, Hoy con 2 cajitas */}"
# spec 6bq.2 (L): sin ninguna deuda no hay tarjeta «Tu próximo pago»
L_VIEJO = "  const focus=next?`<div class=\"pila\""
L_SPEC = "  const focus=!S.debts.length?'' /* permitido7114: 6bq.2 */:next?`<div class=\"pila\""
PARCHES = [('6bq.5b 1 (lista)', M1_VIEJO_A, M1_SPEC_A), ('6bq.5b 1 (botón)', M1_VIEJO_B, M1_SPEC_B), ('6bq.5b 2', M2_VIEJO, M2_SPEC), ('6bq.2', L_VIEJO, L_SPEC)]


def parchear_ref(vs, sin=()):
    """La referencia con lo aprobado en 6bq.2 y 6bq.5b. `sin`: nombres de parches que NO se ponen (para el control: sin el parche tiene que dar distinto)."""
    for nom, viejo, nuevo in PARCHES:
        assert vs.count(viejo) == 1, 'la referencia no tiene una sola vez lo que parchea ' + nom
        if nom not in sin:
            vs = vs.replace(viejo, nuevo)
    return vs


# ---------------------------------------------------------------- B. lo nuevo de 6bo en la página nueva
# JS que va dentro de LEER: PERM(v, donde) lee y quita de la pantalla las dos tarjetas de 6bo; PCTX() es el estado con que se revisan
JS_PERM = r"""const PR={};const PERM=(v,donde)=>{if(!v)return;const n=s=>(s||'').replace(/[ \t]+/g,' ').replace(/\n+/g,'\n').trim();
  v.querySelectorAll('#pd30Card').forEach(e=>{(PR[donde]=PR[donde]||{}).pd30=(PR[donde].pd30||[]).concat([n(e.innerText)]);e.remove();});
  v.querySelectorAll('#ypCard').forEach(e=>{(PR[donde]=PR[donde]||{}).yp=(PR[donde].yp||[]).concat([{txt:n(e.innerText),
    filas:[...e.querySelectorAll('[data-yp-row]')].map(r=>({id:r.getAttribute('data-yp-row'),mes:r.getAttribute('data-mes'),
      nombre:n((r.querySelector('[data-yp-n]')||{}).innerText),fecha:n((r.querySelector('[data-yp-d]')||{}).innerText),monto:n((r.querySelector('[data-yp-a]')||{}).innerText)})),
    botones:[...e.querySelectorAll('button')].map(b=>n(b.innerText))}]);e.remove();});};
 const PCTX=()=>{const h=today();return {pro:!!(S.pro&&S.pro.on),payday:S.payday,diaOk:S.diaOk===true,demo:!!S.demo,onb:!S.onboarded,lang:S.lang,
   ym:h.getFullYear()+'-'+String(h.getMonth()+1).padStart(2,'0'),vivas:S.debts.filter(d=>d.balance>=1).length,
   nombres:S.debts.map(d=>[d.id,d.name]),mp:monthPayments().map(x=>({id:x.d.id,paid:!!x.paid,monto:n2(money(x.amount))})),
   /* spec 6bs (permitir_6bs): las compras a cuotas como están guardadas, si su fila de este mes ya cuenta como pagada, los pagos y la frase del recordatorio */
   dia:h.getDate(),cur:S.cur,rem:(I18N[S.lang]||{}).rem_desc,
   cuo:(()=>{try{const mp=monthPayments();return S.debts.map((d,i)=>({i,id:d.id,name:d.name,tipo:debtType(d),saldo:+d.balance||0,min:+d.min||0,due:d.due,md:!!monthDone(d,mp)})).filter(x=>x.tipo==='cuotas')}catch(e){return null}})(),
   pagos:S.payments.map(p=>({debt:p.debt,date:String(p.date||''),mes:p.mes||'',total:+p.total||0,extra:!!p.extra}))};};
 const n2=s=>(s||'').replace(/[ \t]+/g,' ').trim();"""
# spec 6bs · el mismo contexto de las compras a cuotas, para leerlo DESPUÉS de tocar (acciones): lo que quedó guardado y la fila del mes
JS_CTX6 = """()=>{const h=today(),mp=monthPayments();return {lang:S.lang,ym:h.getFullYear()+'-'+String(h.getMonth()+1).padStart(2,'0'),dia:h.getDate(),cur:S.cur,
  cuo:S.debts.map((d,i)=>({i,id:d.id,name:d.name,tipo:debtType(d),saldo:+d.balance||0,min:+d.min||0,due:d.due,md:!!monthDone(d,mp)})).filter(x=>x.tipo==='cuotas'),
  pagos:S.payments.map(p=>({debt:p.debt,date:String(p.date||''),mes:p.mes||'',total:+p.total||0,extra:!!p.extra}))}}"""
# para las lecturas sueltas de #view después de tocar (acciones): quita las dos tarjetas sin leerlas
JS_QUITAR = "document.querySelectorAll('#view #pd30Card,#view #ypCard').forEach(e=>e.remove());"

LEER_TABS_VIEJO = "const v=document.getElementById('view');out.tabs[tb]=N(v?v.innerText:'');}"
LEER_TABS_NUEVO = "const v=document.getElementById('view');PERM(v,tb);out.tabs[tb]=N(v?v.innerText:'');}"
LEER_FIN_VIEJO = " return out;}"
LEER_FIN_NUEVO = " out.perm=PR;out.pctx=CTX0;\n return out;}"


def enganchar(leer):
    """LEER (de igual7112 o igual7113) con la lectura aparte de las tarjetas de 6bo. El estado (PCTX) se toma al empezar, antes de abrir nada."""
    assert leer.count(LEER_TABS_VIEJO) == 1 and leer.count(LEER_FIN_VIEJO) == 1 and leer.count('=>{\n') >= 1
    i = leer.index('=>{\n') + 4
    leer = leer[:i] + JS_PERM + '\n const CTX0=PCTX();\n' + leer[i:]
    return leer.replace(LEER_TABS_VIEJO, LEER_TABS_NUEVO).replace(LEER_FIN_VIEJO, LEER_FIN_NUEVO)


# los textos de 6bo (spec 6bo, «Respuestas de Wilmer (11 nov)»: título Q y textos 2, 3 y 7) y «Cambiar» / «Change» (r_change, «ya existe», 6bo.8 b 2)
PD30 = {'es': '¿Te pagan el 30?\nSí\nCambiar', 'en': 'Is your payday the 30th?\nYes\nChange'}
YP_T = {'es': '¿Ya pagaste?', 'en': 'Did you pay?'}
YP_B = {'es': ['Sí', 'Recordame'], 'en': ['Yes', 'Remind me']}


def revisar_nuevo(a, cuenta):
    """Las tarjetas de 6bo que se quitaron de la página nueva, contra el spec. Devuelve la lista de lo que está mal (vacía: bien)."""
    pr, c = a.get('perm') or {}, a.get('pctx') or {}
    mal = []
    lg = c.get('lang') if c.get('lang') in PD30 else 'es'
    # 6bo.8 b 1 y 2: solo con el PRO, con el 30 y sin contestar; en Hoy y en Tu plata. (En la bienvenida y con datos de ejemplo no hay tarjetas: 6bo.2 regla 3 e)
    toca30 = bool(c.get('pro')) and round(float(c.get('payday') or 0)) == 30 and not c.get('diaOk') and not c.get('onb') and not c.get('demo')
    for tb in ('today', 'debts', 'savings', 'progress'):
        got = (pr.get(tb) or {}).get('pd30') or []
        esp = [PD30[lg]] if toca30 and tb in ('today', 'savings') else []
        if got != esp:
            mal.append({'pd30_en_' + tb: got, 'esperado': esp, 'spec': '6bo.8 b'})
        if tb != 'today' and (pr.get(tb) or {}).get('yp'):
            mal.append({'ya_pagaste_fuera_de_hoy': tb, 'spec': '6bo.9 punto 1'})
    if toca30:
        cuenta['pd30'] += 1
    yp = (pr.get('today') or {}).get('yp') or []
    if len(yp) > 1:
        mal.append({'ya_pagaste_repetida': len(yp)})
    if yp:
        y = yp[0]; cuenta['yp'] += 1
        if toca30: mal.append({'ya_pagaste_con_te_pagan_el_30': y['txt'], 'spec': '6bo.8 b 3'})
        if c.get('demo'): mal.append({'ya_pagaste_con_datos_de_ejemplo': y['txt'], 'spec': '6bo.2 regla 3 e'})
        if c.get('onb'): mal.append({'ya_pagaste_en_la_bienvenida': y['txt'], 'spec': '6bo.2 regla 3 e'})
        if not c.get('vivas'): mal.append({'ya_pagaste_sin_deudas_con_saldo': y['txt'], 'spec': '6bo.2 regla 5'})
        if not y['filas']: mal.append({'ya_pagaste_sin_filas': y['txt'], 'spec': '6bo.2 regla 3 c'})
        if y['botones'] != YP_B[lg]: mal.append({'ya_pagaste_botones': y['botones'], 'esperado': YP_B[lg], 'spec': '6bo.1 punto 3'})
        esp_txt = '\n'.join([YP_T[lg]] + [x for f in y['filas'] for x in (f['nombre'], f['fecha'], f['monto'])] + YP_B[lg])
        if y['txt'] != esp_txt: mal.append({'ya_pagaste_texto': y['txt'], 'esperado': esp_txt, 'spec': '6bo.9 punto 2'})
        nombres = {i: (n or '').strip() for i, n in c.get('nombres') or []}
        sin_pagar = {}
        for x in c.get('mp') or []:
            if not x['paid']: sin_pagar.setdefault(x['id'], []).append(x['monto'])
        for f in y['filas']:
            if re.sub(r'\s+', ' ', nombres.get(f['id'], '\0')).strip() != f['nombre']:
                mal.append({'ya_pagaste_nombre': f, 'spec': '6bo.9 punto 2'})
            if f['mes'] == c.get('ym'):
                cuenta['yp_filas_mes'] += 1
                if f['monto'] not in sin_pagar.get(f['id'], []):   # 6bo.4 regla 1: x.amount de monthPayments(), el número de «Pagos de este mes»
                    mal.append({'ya_pagaste_monto_del_mes': f, 'pagos_de_este_mes': sin_pagar.get(f['id']), 'spec': '6bo.4 regla 1'})
            else:
                cuenta['yp_filas_mes_siguiente'] += 1   # 6bo.4 regla 2: lo mide v7114/p006test.py
    return mal


# ---------------------------------------------------------------- C. el texto y lo guardado
NOMBRES_COLOR = ('Azul|Naranja|Turquesa|Morado|Mostaza|Fucsia|Verde|Rojo|Celeste|Café|Lila|Agua|'
                 'Blue|Orange|Teal|Purple|Mustard|Fuchsia|Green|Red|Sky blue|Brown|Lilac|Aqua')   # spec 6bp.2 y 6bp.4 (tabla del punto 1)
FILA = re.compile(r'\nColor\n(?:' + NOMBRES_COLOR + r')\n›')   # spec 6bp.1 regla 6: la fila «Color ›» de la hoja de la deuda
_Q = r'(?:\\{1,3}"|")'   # una comilla, plana o escapada dentro de otro texto guardado
COLOR_JSON = re.compile(',' + _Q + 'color' + _Q + r':([^,}\\\]"]*)|' + _Q + 'color' + _Q + r':([^,}\\\]"]*),')
CERO = (('Esta deuda ya está en cero.', 'Esta deuda ya está en cero.'), ('This debt is already at zero.', 'This debt is already at zero.'))   # spec 6n.8 c
DAY_BORRADOR = re.compile(',' + _Q + 'day' + _Q + ':' + _Q + r'[0-9]{0,2}' + _Q + r'(?=\})')   # spec 6bo.8 a punto 5: el día en el borrador de la bienvenida


def cuenta_nueva():
    return {'color_bien': 0, 'color_raro': 0, 'color_6_a_11': 0, 'filas_color': 0, 'fila_en_otro_lado': [], 'cero_nbsp': 0, 'day_borrador': 0,
            'pd30': 0, 'yp': 0, 'yp_filas_mes': 0, 'yp_filas_mes_siguiente': 0,
            '6bs_estados_medias': 0, '6bs_estados_exacto': 0, '6bs_estados_corto': 0, '6bs_avisos_revisados': 0, '6bs_numeros_revisados': 0, '6bs_despues_de_tocar': 0}


def sin_color(s, cuenta):
    """Quita el campo `color` de cualquier JSON que la página muestre o guarde y cuenta los valores: enteros de 0 a 11 (spec 6bp.4 punto 1) o raros."""
    def f(m):
        v = m.group(1) if m.group(1) is not None else m.group(2)
        cuenta['color_bien' if re.fullmatch(r'[0-9]|1[01]', v) else 'color_raro'] += 1
        if re.fullmatch(r'[6-9]|1[01]', v): cuenta['color_6_a_11'] += 1
        return ''
    return COLOR_JSON.sub(f, s)


def _texto(s, cuenta, hoja=None):
    s = sin_color(s, cuenta)
    for con, sin_ in CERO:
        if con in s:
            cuenta['cero_nbsp'] += s.count(con); s = s.replace(con, sin_)
    if hoja is not None and FILA.search(s):
        if not hoja.startswith('shHist_') or len(FILA.findall(s)) != 1: cuenta['fila_en_otro_lado'].append(hoja)
        else: cuenta['filas_color'] += 1
        s = FILA.sub('', s)
    return s


def _guardado(s, cuenta):
    s = _texto(s, cuenta)
    n = len(DAY_BORRADOR.findall(s))
    if n:
        cuenta['day_borrador'] += n; s = DAY_BORRADOR.sub('', s)
    return s


GUARDADO = ('ls0', 'lsHojas')


def canon(s):
    """Lo guardado ([[clave, valor], ...] de localStorage) con cada valor JSON escrito de una sola forma (sin espacios). Hace falta porque la página nueva
    guarda al abrir (spec 6bp.1 regla 5: las deudas sin color «toman color al abrir la app»; regla 11: «guarda sin disparar el respaldo») y la referencia,
    si nada cambió, deja el texto tal como llegó. Los datos tienen que ser los mismos, en el mismo orden; solo se iguala la forma de escribirlos."""
    try:
        L = json.loads(s)
    except Exception:
        return s
    if not (isinstance(L, list) and all(isinstance(x, list) and len(x) == 2 and isinstance(x[1], str) for x in L)):
        return s
    out = []
    for k, v in L:
        try:
            o = json.loads(v)
            v = json.dumps(o, ensure_ascii=False, separators=(',', ':')) if isinstance(o, (dict, list)) else v
        except Exception:
            pass
        out.append([k, v])
    return json.dumps(out, ensure_ascii=False, separators=(',', ':'))


def normaliza_ref(b):
    """La lectura de la REFERENCIA: solo la forma de escribir lo guardado (canon)."""
    for k in GUARDADO:
        if isinstance(b.get(k), str): b[k] = canon(b[k])
    return b


def normaliza_acciones_ref(B):
    return [canon(x) if isinstance(x, str) else x for x in B]


def normaliza(a, cuenta):
    """La lectura de la página NUEVA sin lo permitido en C (se cuenta todo lo que se quita)."""
    for k, v in list(a.items()):
        if isinstance(v, str):
            a[k] = _guardado(canon(v), cuenta) if k in GUARDADO else _texto(v, cuenta)
    for g in ('tabs', 'hojas', 'wiz', 'gastos'):
        for k, v in list((a.get(g) or {}).items()):
            if isinstance(v, str):
                a[g][k] = _texto(v, cuenta, k if g == 'hojas' else None)
    return a


def normaliza_acciones(A, cuenta):
    """Lo leído después de tocar (lo guardado y la pantalla), de la página NUEVA."""
    out = []
    for x in A:
        if isinstance(x, str): out.append(_guardado(canon(x), cuenta))
        elif isinstance(x, dict): out.append({k: (_texto(v, cuenta) if isinstance(v, str) else v) for k, v in x.items()})
        else: out.append(x)
    return out


# ---------------------------------------------------------------- F. spec 6bs: compras a cuotas con el mes a medias, el céntimo exacto y el último pago corto
MES_6BS = {'es': ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'setiembre', 'octubre', 'noviembre', 'diciembre'],
           'en': ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']}
# las frases que ya existían (6bs: «Sin texto nuevo»), como se leen en pantalla
T6 = {'es': {'fila': r'^.* al mes · (?:faltan (\d+)|falta (1)) · ', 'faltan': r'(?<= al mes · )(?:faltan \d+|falta 1)(?= · )', 'prox': r'La próxima termina en ([^\n]+)',
             'calc': r'Termina en ([^\n]+?)\.(?=\n|$)', 'left': r'(?<=Cuotas que faltan\n)(\d+)',
             'etq': ('¿Cuántas cuotas faltan, contando la de este mes?', '¿Cuántas cuotas faltan?'),
             'card': r'(?i:Tus cuotas)\n+([^\n]*: (?:última cuota|últimas cuotas) este mes\. Desde [^\n]*)\n*'},
      'en': {'fila': r'^.* a month · (\d+)() left · ', 'faltan': r'(?<= a month · )\d+ left(?= · )', 'prox': r'The next one ends in ([^\n]+)',
             'calc': r'It ends in ([^\n]+?)\.(?=\n|$)', 'left': r'(?<=Installments left\n)(\d+)',
             'etq': ("How many installments are left, counting this month's?", 'How many installments are left?'),
             'card': r'(?i:Your installments)\n+([^\n]*: (?:last installment|last installments) this month\. From [^\n]*)\n*'}}
TAPA = '«6bs»'


def _mes_txt(lang, ym, ym0, siempre_anio=False):
    y, m = int(ym[:4]), int(ym[5:])
    if y == int(ym0[:4]) and not siempre_anio:
        return MES_6BS[lang][m - 1]
    return f'{MES_6BS[lang][m - 1]} de {y}' if lang == 'es' else f'{MES_6BS[lang][m - 1]} {y}'


def _n(s):
    return re.sub(r'\s+', ' ', (s or '').replace('\u00a0', ' ').replace('\u202f', ' ')).strip()


def _ics_partir(ics, ids):
    """(el .ics sin los avisos de las compras `ids`, cuántos avisos se quitaron)."""
    if not isinstance(ics, str) or 'BEGIN:VEVENT' not in ics:
        return ics, 0
    partes = ics.split('BEGIN:VEVENT')
    pat = re.compile(r'UID:homecoming-(?:' + '|'.join(re.escape(i) for i in ids) + r')(?:-\d{6})?@homecoming\.app\r?\n')
    fuera = [x for x in partes[1:] if pat.search(x)]
    resto = [x for x in partes[1:] if not pat.search(x)]
    cola = ''
    if fuera and partes[-1] is fuera[-1] and 'END:VEVENT' in partes[-1]:          # lo que sigue al último aviso (END:VCALENDAR) se queda
        cola = partes[-1].split('END:VEVENT', 1)[1]
    return 'BEGIN:VEVENT'.join([partes[0]] + resto) + ('«cola»' + cola if cola else ''), len(fuera)


def _compras_6bs(ca, cb):
    """Las compras a cuotas del estado en la cuenta del spec: {id: {m, cl (clases), name, due, i, saldo, pasado}}. `ca`: el contexto de la página nueva;
    `cb`: el de la referencia, de donde sale si la fila de este mes ya cuenta como pagada (6bs no lo cambia)."""
    cuo, ym0 = ca.get('cuo') or [], ca.get('ym')
    md = {x['id']: x['md'] for x in (cb.get('cuo') or [])}
    de = lambda p: p['mes'] or p['date'][:7]
    C = {}
    for x in cuo:
        if not (B6.cent(x['min']) >= 1) or x['id'] not in md or not isinstance(x['id'], str):
            continue
        saldo = x['saldo'] if x['saldo'] > 0 else 0
        if saldo / x['min'] > 90000:          # cerca de cien mil cuotas: no se arma la lista; no se permite nada
            continue
        p = [sum(q['total'] for q in ca.get('pagos') or [] if q['debt'] == x['id'] and not q['extra'] and de(q) == B6.ym_mas(ym0, k)) for k in (0, 1)]
        m = B6.Compra(x['min'], saldo, p[0], p[1], md[x['id']])
        try:
            due = min(31, max(1, int(round(float(x['due']))) or 1))
        except Exception:
            due = 1
        C[x['id']] = {'m': m, 'cl': m.clases(), 'name': _n(x['name']), 'due': due, 'i': x['i'], 'saldo': saldo,
                      'pasado': ca.get('dia', 0) > min(due, calendar.monthrange(int(ym0[:4]), int(ym0[5:]))[1])}
    return C


def _tarjeta_hoy_6bs(ta, tb, C, pant, T, cuenta, mal):
    """Hoy: la tarjeta de la última cuota (6bs.1 punto 6) en la página nueva (`ta`) y en la referencia (`tb`). Una compra con clase sale si le falta un
    solo pago y el mes no está cerrado; cualquier otra, como en la referencia. Devuelve los dos textos sin la tarjeta (puede estar en uno solo)."""
    ka, kb = re.search(T['card'], ta), re.search(T['card'], tb)
    xa, xb = (ka.group(1).split(':')[0] if ka else ''), (kb.group(1).split(':')[0] if kb else '')
    for i, c in C.items():
        en_a, en_b = c['name'] in xa, c['name'] in xb
        if en_a == en_b:
            continue
        cuenta['6bs_numeros_revisados'] += 1
        if i not in pant or en_a != c['m'].ultima_este_mes():
            mal.append({'hoy_ultima_cuota': c['name'], 'nueva': en_a, 'referencia': en_b, 'spec': c['m'].ultima_este_mes() if i in pant else 'sin cambio', '6bs': '6bs.1 punto 6'})
    return re.sub(T['card'], '', ta), re.sub(T['card'], '', tb)


def permitir_6bs_acciones(A, B, cuenta):
    """Lo leído DESPUÉS de tocar («Ya pagué» y un pago extra): con lo que quedó guardado, la tarjeta de Hoy de la última cuota puede cambiar solo por una
    compra 'medias' o 'exacto' (spec 6bs.1 punto 6). Se comprueba y se quita de la pantalla leída en los dos lados; lo guardado se compara entero."""
    ca = next((x['ctx6'] for x in A if isinstance(x, dict) and 'ctx6' in x), None)
    cb = next((x['ctx6'] for x in B if isinstance(x, dict) and 'ctx6' in x), None)
    if not ca or not cb or not ca.get('cuo'):
        return []
    lang = ca.get('lang') if ca.get('lang') in T6 else 'es'
    C = _compras_6bs(ca, cb)
    pant = [i for i, c in C.items() if c['cl'] & {'medias', 'exacto'}]
    mal = []
    if not pant:
        return mal
    cuenta['6bs_despues_de_tocar'] += 1
    for j in range(min(len(A), len(B))):
        if isinstance(A[j], str) and isinstance(B[j], str) and not A[j].startswith('[') and not B[j].startswith('['):          # la pantalla (lo guardado empieza con «[»)
            A[j], B[j] = _tarjeta_hoy_6bs(A[j], B[j], C, pant, T6[lang], cuenta, mal)
    return mal


def permitir_6bs(a, b, cuenta):
    """spec 6bs (F): comprueba en la página NUEVA (`a`) los números de las compras a cuotas de las tres clases contra la cuenta del spec y tapa esos
    trozos en `a` y en la referencia `b`. Devuelve la lista de lo que está mal (vacía: bien). Lo que no tapa lo sigue comparando la prueba, entero."""
    ca, cb = a.get('pctx') or {}, b.get('pctx') or {}
    if not ca.get('cuo'):
        return []
    lang = ca.get('lang') if ca.get('lang') in T6 else 'es'
    T, ym0, cur = T6[lang], ca.get('ym'), ca.get('cur') or '₡'
    C = _compras_6bs(ca, cb)
    clases = set().union(*[c['cl'] for c in C.values()]) if C else set()
    if not clases:
        return []
    for k in ('medias', 'exacto', 'corto'):
        if k in clases: cuenta['6bs_estados_' + k] += 1
    mal = []
    # ---- el archivo .ics: los avisos de las compras con clase se comprueban contra 6bs.3 y se quitan de los dos lados; los demás se comparan enteros
    ids = [i for i, c in C.items() if c['cl']]
    def _crudo(o):          # el .ics llega como texto JSON (con \r\n escritos); se abre para leer los avisos
        v = o.get('ics')
        if isinstance(v, str) and v.startswith('"'):
            try: return json.loads(v)
            except Exception: return v
        return v
    ia, ib = _crudo(a), _crudo(b)
    if isinstance(ia, str) and 'BEGIN:VEVENT' in ia:
        for i in ids:
            c = C[i]
            if c['saldo'] <= 0:
                continue
            A = B6.avisos_ics(ia, i)
            desc = lambda col: (ca.get('rem') or '').replace('{amount}', cur + f'{col:,}')
            m6 = B6.revisar_archivo(A, c['m'].archivo(c['pasado']), ym0, i, desc, c['due'])
            cuenta['6bs_avisos_revisados'] += len(A)
            if m6: mal.append({'compra': c['name'], 'clases': sorted(c['cl']), 'ics': m6})
        a['ics'], _ = _ics_partir(ia, ids)
        if isinstance(ib, str): b['ics'], _ = _ics_partir(ib, ids)
    # ---- las pantallas: solo con una compra 'medias' o 'exacto'
    pant = [i for i, c in C.items() if c['cl'] & {'medias', 'exacto'}]
    if not pant:
        return mal
    por_nombre = {}
    for c in C.values():
        por_nombre.setdefault(c['name'], set()).add(c['m'].N)
    fin = lambda c: B6.ym_mas(ym0, c['m'].fin)
    vivas = [c for c in C.values() if c['saldo'] > .005]

    def filas(txt, donde):
        """Cada fila «{cuota} al mes · faltan N · …» dice el N de la cuenta (el nombre es el renglón de antes). Devuelve los nombres en orden."""
        L, nombres = (txt or '').split('\n'), []
        for j, ln in enumerate(L):
            mo = re.match(T['fila'], ln)
            if not mo or j == 0:
                continue
            nom, n = _n(L[j - 1]), int(mo.group(1) or mo.group(2))
            nombres.append(nom); cuenta['6bs_numeros_revisados'] += 1
            if nom in por_nombre and n not in por_nombre[nom]:
                mal.append({donde + '_faltan': [nom, n], 'spec': sorted(por_nombre[nom]), '6bs': '6bs.1'})
        return nombres

    def tapar(grupo, k, pats):
        for o in (a, b):
            v = (o.get(grupo) or {}).get(k)
            if isinstance(v, str):
                for pt in pats:
                    v = re.sub(pt, TAPA, v, flags=re.M) if not isinstance(pt, tuple) else v.replace(pt[0], TAPA).replace(pt[1], TAPA)
                o[grupo][k] = v
    # Deudas: «La próxima termina en …» y las filas
    td = (a.get('tabs') or {}).get('debts')
    if isinstance(td, str):
        mo = re.search(T['prox'], td)
        if mo and vivas:
            esp = _mes_txt(lang, min(fin(c) for c in vivas), ym0); cuenta['6bs_numeros_revisados'] += 1
            if _n(mo.group(1)) != esp: mal.append({'proxima_termina_en': _n(mo.group(1)), 'spec': esp, '6bs': '6bs.1 punto 4 y 6bs.2'})
        filas(td, 'deudas')
        tapar('tabs', 'debts', [T['prox'], T['faltan']])
    # «Tus cuotas»: las filas y el orden (por el mes en que terminan; las que ya no deben, al final)
    sc = (a.get('hojas') or {}).get('shCuotas')
    if isinstance(sc, str) and re.search(T['fila'], sc, flags=re.M):
        nombres = filas(sc, 'tus_cuotas')
        orden = [c['name'] for c in sorted(vivas, key=lambda c: (fin(c), c['i']))]
        if [x for x in nombres if x in orden] != orden and len(set(orden)) == len(orden):
            mal.append({'tus_cuotas_orden': nombres, 'spec': orden, '6bs': '6bs.1 punto 4'})
        tapar('hojas', 'shCuotas', [T['faltan']])
        for o in (a, b):          # el orden ya se comprobó: se comparan los mismos renglones, sin el orden
            if isinstance((o.get('hojas') or {}).get('shCuotas'), str): o['hojas']['shCuotas'] = '\n'.join(sorted(o['hojas']['shCuotas'].split('\n')))
    # la hoja de cada compra con clase: «Cuotas que faltan», y en «Cambiar» la línea «Termina en» y la etiqueta del campo
    for i in pant:
        c = C[i]
        h = (a.get('hojas') or {}).get('shHist_' + i)
        if isinstance(h, str):
            mo = re.search(T['left'], h)
            if mo:
                cuenta['6bs_numeros_revisados'] += 1
                if int(mo.group(1)) != c['m'].N: mal.append({'cuotas_que_faltan': [c['name'], int(mo.group(1))], 'spec': c['m'].N, '6bs': '6bs.1 punto 3'})
            tapar('hojas', 'shHist_' + i, [T['left']])
        h = (a.get('hojas') or {}).get('shDebt_' + i)
        if isinstance(h, str):
            mo = re.search(T['calc'], h, flags=re.M)
            if mo and c['saldo'] > .005:
                esp = _mes_txt(lang, fin(c), ym0, True); cuenta['6bs_numeros_revisados'] += 1
                if _n(mo.group(1)) != esp: mal.append({'linea_termina_en': [c['name'], _n(mo.group(1))], 'spec': esp, '6bs': '6bs.8'})
            etq = T['etq'][1] if c['m'].cerrado0 else T['etq'][0]
            if any(e in h for e in T['etq']) and not (etq in h and (etq == T['etq'][0] or T['etq'][0] not in h)):
                mal.append({'etiqueta_del_campo': c['name'], 'spec': etq, '6bs': '6bs.2'})
            tapar('hojas', 'shDebt_' + i, [T['calc'], T['etq']])
    # Hoy: la tarjeta de la última cuota (6bs.1 punto 6). Una compra con clase sale si le falta un solo pago y el mes no está cerrado; si no, como en la referencia
    ta, tb = (a.get('tabs') or {}).get('today'), (b.get('tabs') or {}).get('today')
    if isinstance(ta, str) and isinstance(tb, str):
        a['tabs']['today'], b['tabs']['today'] = _tarjeta_hoy_6bs(ta, tb, C, pant, T, cuenta, mal)
    return mal


# ---------------------------------------------------------------- D. el diccionario
# clave: (español, inglés, sección del spec). Solo estas pueden ser nuevas o cambiar, y solo con este texto.
TEXTOS = {
    # spec 6bp.2 (aprobados con W: Wilmer, 11 nov 01:46:10Z)
    'dcol_row': ('Color', 'Color', '6bp.2'), 'dcol_t': ('Color de {debt}', '{debt} color', '6bp.2'),
    'dcol_0': ('Azul', 'Blue', '6bp.2'), 'dcol_1': ('Naranja', 'Orange', '6bp.2'), 'dcol_2': ('Turquesa', 'Teal', '6bp.2'),
    'dcol_3': ('Morado', 'Purple', '6bp.2'), 'dcol_4': ('Mostaza', 'Mustard', '6bp.2'), 'dcol_5': ('Fucsia', 'Fuchsia', '6bp.2'),
    # spec 6bp.4, tabla del punto 1 y punto 7 (Wilmer, 11 nov 06:31:55Z: «si a los nombres de los colores»)
    'dcol_6': ('Verde', 'Green', '6bp.4'), 'dcol_7': ('Rojo', 'Red', '6bp.4'), 'dcol_8': ('Celeste', 'Sky blue', '6bp.4'),
    'dcol_9': ('Café', 'Brown', '6bp.4'), 'dcol_10': ('Lila', 'Lilac', '6bp.4'), 'dcol_11': ('Agua', 'Aqua', '6bp.4'),
    # spec 6bn.9, «Rótulo nuevo» (Wilmer, 11 nov 06:01:41Z: «1 ok»)
    'ing_sug_left': ('Podés ahorrar', 'You can save', '6bn.9'),
    # spec 6bo, «Respuestas de Wilmer (11 nov)»: título Q (01:46:10Z) y textos 2 a 7 (01:51:11Z, «si a los textos»)
    'yp_t': ('¿Ya pagaste?', 'Did you pay?', '6bo título'), 'yp_yes': ('Sí', 'Yes', '6bo texto 2'), 'yp_later': ('Recordame', 'Remind me', '6bo texto 3'),
    'yp_toast': ('Te pregunto de nuevo en 3 días.', "I'll ask again in 3 days.", '6bo texto 4'), 'yp_still': ('Todavía no', 'Not yet', '6bo texto 5'),
    'yp_sheet': ('Pagos hasta el {date}', 'Payments due by {date}', '6bo texto 6'), 'pd30_q': ('¿Te pagan el 30?', 'Is your payday the 30th?', '6bo texto 7'),
    # spec 6n.8 c (Wilmer «b», 11 nov 15:58:54Z): el espacio que no parte; las palabras no cambian
    'dh_zero': ('Esta deuda ya está en cero.', 'This debt is already at zero.', '6n.8 c'),
    # spec 6bq.1 (H): español aprobado; inglés aprobado por Wilmer el 11 nov 19:20:06Z («si a la traduccion»)
    'save_fail': ('No se pudo guardar en este teléfono.', "Couldn't save on this phone.", '6bq.1'),
}
# spec 6bq.1 (H): el español está aprobado; el inglés NO («Inglés: «Couldn't save on this phone.» Wilmer aprobó el español; el inglés va con foto para su sí.»).
# Mientras el spec no diga que dio el sí, la clave en inglés se reporta como sin aprobar y la prueba falla por ella.
SAVE_FAIL_ES = 'No se pudo guardar en este teléfono.'


def revisar_diccionario(dn, dv):
    """{} si el diccionario nuevo (dn) solo se diferencia del de la referencia (dv) en las claves de TEXTOS, con su texto exacto. Si no, qué está mal."""
    malo = {}
    for i, lg in enumerate(('es', 'en')):
        a, b = dn.get(lg, {}), dv.get(lg, {})
        m = {}
        mas = sorted(k for k in set(a) - set(b) if k not in TEXTOS and not (k == 'save_fail' and lg == 'es' and a[k] == SAVE_FAIL_ES))
        if 'save_fail' in mas and lg == 'en':
            mas.remove('save_fail'); m['sin_el_si_de_wilmer'] = {'save_fail': a['save_fail'], 'spec': '6bq.1: «el inglés va con foto para su sí»'}
        cambia = sorted(k for k in set(a) & set(b) if a[k] != b[k] and k not in TEXTOS)
        otro_texto = {k: a.get(k) for k, v in TEXTOS.items() if a.get(k) != v[i]}
        if mas: m['nuevas_sin_spec'] = mas
        if set(b) - set(a): m['quitadas'] = sorted(set(b) - set(a))
        if cambia: m['cambiadas_sin_spec'] = cambia
        if otro_texto: m['texto_distinto_del_spec'] = otro_texto
        if m: malo[lg] = m
    return malo
