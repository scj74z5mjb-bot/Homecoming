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
E. La versión y el caché: APP_V '7.114' y homecoming-v7.114 (regla 3 de CLAUDE.md); lo revisa cada prueba con su propia cuenta.
"""
import json, re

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
   nombres:S.debts.map(d=>[d.id,d.name]),mp:monthPayments().map(x=>({id:x.d.id,paid:!!x.paid,monto:n2(money(x.amount))}))};};
 const n2=s=>(s||'').replace(/[ \t]+/g,' ').trim();"""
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
            'pd30': 0, 'yp': 0, 'yp_filas_mes': 0, 'yp_filas_mes_siguiente': 0}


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
