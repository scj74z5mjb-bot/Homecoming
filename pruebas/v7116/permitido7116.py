"""v7116/permitido7116.py · lo que la v7.116 puede mostrar o guardar distinto de una versión anterior, y nada más. Lo usan las pruebas «de igualdad»
(v7113/igual7112.py, v7113/igual7113.py, v7114/igual_color.py), encima de v7114/permitido7114.py. Cada permiso cita la sección de
docs/HOMECOMING-v7-SPEC.md que lo aprueba; lo que no está aquí sigue haciendo fallar la prueba, aunque sea ₡1 o una letra.

Regla 12: lo escribió un agente que no construyó la v7.116 (el que escribe pruebas, proto/v7116-t2), desde el texto del spec. Los parches de la referencia
son JS escrito desde lo que dice el spec, no copiado del código nuevo. Ojo, dicho claro: el que lo escribió leyó también el código de la v7.116 para
buscar dónde se ve cada cambio; las reglas de los parches salen del spec (las citas van al lado de cada uno).

A. Parches de la referencia (parchear): la referencia muestra lo aprobado y después se exige igualdad total.
   · spec 6bx.2 (P130): los tres nombres nuevos (d2 «Préstamo del banco», k1 «Tarjeta de crédito», k2 «Celular») y, con S.lang 'en' al cargar un
     ejemplo, los nombres de la tabla de 6bx.2 en inglés (Marchamo, Riteve y Asociación solidarista se quedan).
   · spec 6bz.2: la fila de cada deuda en Deudas y la de «Tus cuotas» dicen «pagado el …» cuando su fila del mes está pagada, con la misma condición y la
     misma fecha que «Cuánto va a cada deuda este mes» de la referencia (`paid_on` con el día). Un pago de otro mes que cuenta para este mes sigue sin
     permitirse en pantalla, como la fila de 6bt.1 desde la v7.115 («pagado el 15 nov.»): si un estado lo muestra, la prueba falla y lo nombra.
   · spec 6bu.8 (b2-13, 116-Q16): en la fila de tarjetas, préstamos y «Faltan de anotar» de Deudas, `minUp(d)` pasa a `dueMin(d)` (sin el interés anotado).
   · spec 6bw.4: `mn_o_debts_done` dice «Pagadas ✓» / «Paid ✓» (se cambia el texto en el diccionario de la referencia; abajo se exige el del spec).
   · spec 6cd.2 (18 nov, commit 50710dc5): `currency_hint` (Ajustes › Moneda) dice la frase nueva en los dos idiomas (se cambia el texto en el
     diccionario de la referencia, como 6bw.4; abajo, en TEXTOS, se exige el del spec letra por letra).
   · spec 6bu.9 (116-Q12, Q13): el paso 2 de Armá tu plan, con el campo cambiado y mínimos + lo de más ≥ «lo que se debe» (el monto entero más chico con
     el que simulate deja todo en cero en el mes 1), dice «Con ese monto pagás todas tus deudas de una vez.» y, si también va, «¿Escribiste el total?»
     debajo.
   · spec 6bu.21, 6bu.22 (116-Q23) y 6bu.23 (116-Q24): ¿Y si…? pide el monto (sin ₡1 o más), lee el porcentaje de 1 a 100 con un separador decimal como
     mucho, y con un gasto que deja el plan sin terminar culpa al gasto.
   · spec 6bx.4 (K099): dentro de la bienvenida o de Armá tu plan, shSettings() sin campo no abre nada.
   · spec 6bu.17 (b1-2, 116-Q25): en «Ya pagué» y en «Anotar un pago extra», un monto mayor que 0 y menor que ₡1 no se anota (sale `ob_err`), salvo que sea
     exactamente, al céntimo, lo que le queda a una deuda de menos de ₡1 (en «Ya pagué», la parte que baja el saldo). Las acciones de estas pruebas tocan
     esos dos campos con el monto que trae la hoja.
   · spec 6bv.2 (K064): con more0, «Lo de más va a» (moreTo, que también usan targetDebt y el paso 5) no mira la lista del mes 1: toma la primera lista con
     alguna deuda que se puede nombrar desde el mes 2.
B. Lo guardado (normaliza): spec 6bx.5 c (116-Q32, Q39): la clave `achWait` de lo guardado, una lista de `id` ganados sin repetidos. Se quita de la página
   nueva antes de comparar y se cuenta; con otra forma (texto, un id que no está en `earned`, repetidos) se cuenta como rara y la prueba falla.
C. El diccionario (TEXTOS): solo las claves de abajo, con el texto del spec letra por letra en español y en inglés.
D. La versión y el caché: APP_V '7.116' y homecoming-v7.116 (regla 3 de CLAUDE.md, commit 09759673); cada prueba lo revisa con su cuenta.
E. Para medir que cada parche hace falta: IGUAL116_SIN=nombre1,nombre2 deja esos parches fuera de la referencia (la prueba tiene que fallar).
F. spec 6bu.9 con 116-Q56, 116-Q57 y 116-Q58 (16 nov): el renglón wz_budget_all del paso 2 se quita de las dos lecturas y se comprueba en la pantalla
   de la nueva (Tu plan y #splitCard, como bu_todo t16), no contra la referencia. Ver la sección F abajo.

Lo que la v7.116 trae y aquí NO se permite, porque estas pruebas no lo pisan o no lo deberían ver (si aparece, la prueba falla y hay que mirarlo):
6bw.3 (`dA` con el pago del mes pasado, solo sin deudas con saldo), 6by.2 (el mes 1 de una deuda N2 ya pagada), 6bu.2–6bu.7 y 6bu.18–6bu.20 (lo
que entra en los campos: estas pruebas no escriben en esos campos; las fechas de las acciones son las de hoy), 6ca y 6cc (Armá tu plan con «No la sé» y lo guardado
dañado), 6bx.1 (atrás), 6bx.3 (el logo de la bienvenida: no es texto).
"""
import json, os

# ---------------------------------------------------------------- C. el diccionario
# clave: (español, inglés, sección del spec). Se suman a permitido7114.TEXTOS en cada prueba.
TEXTOS = {
    # spec 6bu.11, «Aprobados por Wil» (13 nov)
    'num_bad': ('No entendí ese monto. Escribilo solo con números, por ejemplo 150.000.', "I couldn't read that amount. Use numbers only, for example 150,000.", '6bu.11'),
    'num_big': ('Ese monto es demasiado grande. Revisalo.', 'That amount is too large. Please check it.', '6bu.11'),
    'rate_big': ('Revisá la tasa: ¿es {rate}% al año?', 'Check the rate: is it {rate}% a year?', '6bu.11 (sin espacio antes de %, 116-Q6)'),
    'sal_range': ('Revisá el salario: tiene que ser lo que te entra al mes, por ejemplo 450.000.',
                  'Check your salary: it should be what you get each month, for example 450,000.', '6bu.11'),
    'wz_budget_all': ('Con ese monto pagás todas tus deudas de una vez.', 'With that amount you pay off all your debts at once.', '6bu.11'),
    'ins_bad': ('La póliza tiene que ser menos que la cuota.', 'Insurance must be less than the installment.', '6bu.11, 6bu.16 (el inglés, Wil 16 nov 21:31:36Z, 3aa4cd56)'),
    'day_range': ('El día de pago va del 1 al 31.', 'Your payday goes from 1 to 31.', '6bu.11'),
    'rate_bad': ('No entendí esa tasa. Escribila solo con números, por ejemplo 36.', "I couldn't read that rate. Use numbers only, for example 36.", '6bu.11'),
    'hrs_range': ('Las horas a la semana van de 1 a 112.', 'Hours per week go from 1 to 112.', '6bu.11'),
    'wi_amt_hint': ('Escribí un monto, solo números.', 'Enter an amount, numbers only.', '6bu.11'),
    'wi_raise_hint': ('Escribí un porcentaje entre 1 y 100.', 'Enter a percentage from 1 to 100.', '6bu.11'),
    'wi_surprise_never': ('Con un gasto así, el plan no termina con tu pago de ahora.', "With an expense like that, the plan won't finish at your current payment.", '6bu.11'),
    # spec 6bu.11 (la tabla de App) y 6bu.1 (b2-15: «date_before_start, aprobado 08:08:10Z»)
    'date_before_start': ('Esa fecha es de antes de tu plan. Elegí una desde el {date}.', 'That date is before your plan started. Pick one from {date} on.', '6bu.11, 6bu.18'),
    # spec 6cc.3 y 116-Q53 (Wil, 14 nov 16:35:06Z, opción A)
    'bad_data': ('No pude leer tus datos guardados. Los guardé aparte para no perderlos. Si tenés un respaldo, restauralo.',
                 "I couldn't read your saved data. I saved it separately so it isn't lost. If you have a backup, restore it.", '6cc.3, 116-Q53'),
    # spec 6bw.4 (opción 13; el inglés, Wil 13 nov 22:30:26Z)
    'mn_o_debts_done': ('Pagadas ✓', 'Paid ✓', '6bw.4'),
    # spec 6cd.2 (Wil, 18 nov 09:21:32Z, opción 3; commit 50710dc5): la frase de Ajustes › Moneda
    'currency_hint': ('Elegí la moneda en que están tus deudas. Cambiarla no convierte lo que ya escribiste.',
                      "Pick the currency your debts are in. Switching won't convert what you've already entered.", '6cd.2'),
}

# ---------------------------------------------------------------- A. parches de la referencia (desde el spec)
# spec 6bx.2: la tabla de nombres ES → EN (por nombre; Marchamo, Riteve y Asociación solidarista no están porque se quedan)
NOMBRES_EN = {'Tarjeta': 'Card', 'Préstamo del banco': 'Bank loan', 'Carro': 'Car', 'Préstamo de la cooperativa': 'Co-op loan', 'Tarjeta principal': 'Main card',
              'Préstamo familiar': 'Family loan', 'Préstamo personal': 'Personal loan', 'Crédito en la tienda': 'Store credit', 'Mueblería': 'Furniture store',
              'Préstamo del celular': 'Phone loan', 'Préstamo de mi hermana': 'Loan from my sister', 'Hipoteca': 'Mortgage', 'Microcrédito': 'Microloan',
              'Tarjeta 1': 'Card 1', 'Tarjeta 2': 'Card 2', 'Préstamo con póliza': 'Loan with insurance', 'Tarjeta de crédito': 'Credit card', 'Celular': 'Phone',
              'Refri': 'Fridge', 'Zapatos': 'Shoes', 'Lentes': 'Glasses', 'Regalos de diciembre': 'December gifts', 'Útiles escolares': 'School supplies',
              'Seguro de la casa': 'Home insurance'}
# los textos que la referencia no tiene en su diccionario (se usan solo dentro de los parches; el diccionario se revisa aparte, con TEXTOS)
T_REF = {lg: {k: TEXTOS[k][i] for k in ('wz_budget_all', 'wi_amt_hint', 'wi_raise_hint', 'wi_surprise_never')} for i, lg in enumerate(('es', 'en'))}

AYUDA = (
    "/* permitido7116 · funciones escritas desde el spec para la referencia */\n"
    # 6bx.2: con S.lang 'en' al cargar, los nombres de la tabla
    "function _dl116(o){if(typeof S==='undefined'||!S||S.lang!=='en')return o;const M=" + json.dumps(NOMBRES_EN, ensure_ascii=False) + ";"
    "[...(o.debts||[]),...(o.yearly||[])].forEach(x=>{if(x&&Object.prototype.hasOwnProperty.call(M,x.name))x.name=M[x.name];});return o;}\n"
    # 6bz.2: la fila del mes de esa deuda pagada, con la fecha que usa «Cuánto va a cada deuda este mes» (paid_on con el día, en la referencia)
    "function _pg116(d){const x=monthPayments().find(y=>y.d===d||(!y.d.gone&&y.d.id===d.id));"
    "return x&&x.paid?t('paid_on',{day:ordDay(new Date(x.paid.date+'T12:00').getDate())}):t('due_day',{day:ordDay(dueThisMonth(d))});}\n"
    # textos de 6bu.11 que la referencia no tiene
    "function _t116(k){const T=" + json.dumps(T_REF, ensure_ascii=False) + ";return (T[S.lang]||T.es)[k];}\n"
    # 6bu.9 (116-Q12): el monto entero más chico con el que simulate deja todo en cero en el mes 1; null si con hi no termina en el mes 1
    # 116-Q58 a (81cc2dfc): si con ₡0 ya queda todo en cero, no hay «lo que se debe» (antes `return 0`, y la referencia avisaba sin nada que pagar)
    "function _owed116(W,hi,mt){const f=X=>simulate(W,X,mt).months===1,H0=Math.ceil(hi);if(!(hi>0)||!f(H0))return null;if(f(0))return null;"
    "let lo=0,H=H0;while(H-lo>1){const m=Math.floor((lo+H)/2);if(f(m))H=m;else lo=m;}return H;}\n"
    # 6bu.22 (116-Q23): sin espacios ni «%» al final; cifras con un separador como mucho (es el decimal); de 1 a 100, los dos incluidos
    "function _pct116(s){s=String(s==null?'':s).replace(/\\s/g,'').replace(/%$/,'');if(!/^\\d+(?:[.,]\\d+)?$/.test(s))return null;"
    "const x=+s.replace(',','.');return x>=1&&x<=100?x:null;}\n")

PARCHES = [
    # (nombre, sección del spec, texto viejo, texto nuevo)
    ('6bx2_nombres', '6bx.2', "name:'Préstamo Popular'", "name:'Préstamo del banco'"),
    ('6bx2_nombres', '6bx.2', "name:'Tarjeta Credix'", "name:'Tarjeta de crédito'"),
    ('6bx2_nombres', '6bx.2', "name:'Celular en Gollo'", "name:'Celular'"),
    ('6bx2_ingles', '6bx.2', "function sample(){return{", "function sample(){return _dl116(_sample116());}\nfunction _sample116(){return{"),
    ('6bx2_ingles', '6bx.2', "D.payments.sort((a,b)=>a.date.localeCompare(b.date));return D;}",
     "D.payments.sort((a,b)=>a.date.localeCompare(b.date));return _dl116(D);}"),
    ('ayuda', '-', "function shWhatIf(", AYUDA + "function shWhatIf("),
    ('6bz2_cuotas', '6bz.2', "${t('cuo_row',{cuota:money(minUp(d)),n:cuoLeft(d)})} · ${t('due_day',{day:ordDay(dueThisMonth(d))})}",
     "${t('cuo_row',{cuota:money(minUp(d)),n:cuoLeft(d)})} · ${_pg116(d)}"),
    ('6bz2_deudas', '6bz.2', "apr:esc(d.apr)})} · ${t('due_day',{day:ordDay(dueThisMonth(d))})}`:t('dh_zero')}",
     "apr:esc(d.apr)})} · ${_pg116(d)}`:t('dh_zero')}"),
    ('6bu8_fila', '6bu.8', "{amount:money(minUp(d))})+' · '+t('dv_apr_v',{apr:esc(d.apr)}):t(payKey('min_mo',d),{min:money(minUp(d)),apr:esc(d.apr)})}",
     "{amount:money(dueMin(d))})+' · '+t('dv_apr_v',{apr:esc(d.apr)}):t(payKey('min_mo',d),{min:money(dueMin(d)),apr:esc(d.apr)})}"),
    ('6bw4_rotulo', '6bw.4', 'mn_o_debts_done:"Pagadas este mes ✓"', 'mn_o_debts_done:"Pagadas ✓"'),
    ('6bw4_rotulo', '6bw.4', 'mn_o_debts_done:"Paid this month ✓"', 'mn_o_debts_done:"Paid ✓"'),
    ('6cd2_moneda', '6cd.2', 'currency_hint:"Solo cambia el símbolo. No se convierte nada."',
     'currency_hint:"Elegí la moneda en que están tus deudas. Cambiarla no convierte lo que ya escribiste."'),
    ('6cd2_moneda', '6cd.2', 'currency_hint:"Only the symbol changes. Nothing is converted."',
     'currency_hint:"Pick the currency your debts are in. Switching won\'t convert what you\'ve already entered."'),
    ('6bu9_todo', '6bu.9', "  if(need>0)x=wizNeedHtml(need);",
     "  const _e116=$('wBudget'),_X116=!!_e116&&edited('wBudget')&&!(_e116.dataset.nt!=null&&_e116.value===_e116.dataset.nt)?_owed116(W,m+v,mt):null;\n"
     "  if(_X116!=null&&m+v>=_X116)x=`<p class=\"brk-note\">${_t116('wz_budget_all')}</p>`+(m>0&&v>=m?`<p class=\"brk-note\">${t('wz2_total_q',{mins:M})}</p>`:'');\n"
     "  else if(need>0)x=wizNeedHtml(need);"),
    ('6bu21_22_ysi', '6bu.21, 6bu.22', "if(k!=='job'&&P.short)out=t('wi_short',{gap:money(mins()-S.budget)});",
     "if(k!=='job'&&P.short)out=t('wi_short',{gap:money(mins()-S.budget)});"
     "else if((k==='extra'||k==='surprise')&&!(v>=1))out=_t116('wi_amt_hint');"
     "else if(k==='raise'&&_pct116($('wAmt')&&$('wAmt').value)==null)out=_t116('wi_raise_hint');"),
    ('6bu21_22_ysi', '6bu.22', "else if(k==='raise'){const amt=S.salary*v/100,", "else if(k==='raise'){const amt=S.salary*_pct116($('wAmt').value)/100,"),
    ('6bu23_sorpresa', '6bu.23', "out=!R.ok?t('wi_no_plan'):C([[t('wi_cover'),money(f)]", "out=!R.ok?_t116('wi_surprise_never'):C([[t('wi_cover'),money(f)]"),
    ('6bu17_monto', '6bu.17', "if(pr<0||tot<=0)return;",
     "if(pr<0||tot<=0)return;if(tot<1&&!(d.balance<1&&Math.round(pr*100)===Math.round(d.balance*100))){toast(t('ob_err'));return;}"),
    ('6bu17_monto', '6bu.17', "if(!(v>0)||!isFinite(cents(v)))return;",
     "if(!(v>0)||!isFinite(cents(v)))return;if(v<1&&Math.round(v*100)!==Math.round(d.balance*100)){toast(t('ob_err'));return;}"),
    ('6bv2_lo_de_mas', '6bv.2', "for(const L of h){const nm=L.filter(i=>ds[i]&&liveName(ds[i]));if(nm.length)return nm;}return [];}",
     "for(const L of more0(E,budget,g)?h.slice(1):h){const nm=L.filter(i=>ds[i]&&liveName(ds[i]));if(nm.length)return nm;}return [];}"),
    ('6bx4_ajustes', '6bx.4', "if(k0){shSetField(k0);return;}\n  if(!onb()&&!wiz){", "if(k0){shSetField(k0);return;}if(onb()||wiz)return;\n  if(!onb()&&!wiz){"),
]
NOMBRES = sorted(set(n for n, *_ in PARCHES) - {'ayuda'})


def sin_env():
    """IGUAL116_SIN=a,b: los parches que se dejan fuera (para medir que cada uno hace falta)"""
    s = set(x.strip() for x in os.environ.get('IGUAL116_SIN', '').split(',') if x.strip())
    malos = s - set(NOMBRES)
    assert not malos, 'IGUAL116_SIN con nombres que no existen: %s (hay: %s)' % (sorted(malos), NOMBRES)
    return s


def parchear(vs, sin=None):
    """La referencia con lo aprobado en la v7.116 (A). Cada texto viejo tiene que estar una sola vez (regla 4)."""
    sin = sin_env() if sin is None else set(sin)
    for nom, spec, viejo, nuevo in PARCHES:
        assert vs.count(viejo) == 1, 'la referencia no tiene una sola vez lo que parchea %s (%s): %s' % (nom, spec, viejo[:80])
        if nom not in sin:
            vs = vs.replace(viejo, nuevo)
    return vs


# ---------------------------------------------------------------- B. lo guardado: achWait (spec 6bx.5 c)
KEY = 'homecoming.v7.proto'


def cuenta_nueva():
    return {'achWait_visto': 0, 'achWait_lleno': 0, 'achWait_raro': []}


def _sin_achwait_ls(s, cuenta):
    """s: localStorage como [[clave, valor], ...] en JSON. Quita `achWait` del estado principal y lo revisa."""
    try:
        L = json.loads(s)
    except Exception:
        return s
    if not (isinstance(L, list) and all(isinstance(x, list) and len(x) == 2 for x in L)):
        return s
    out = []
    for k, v in L:
        if k == KEY and isinstance(v, str):
            try:
                o = json.loads(v)
            except Exception:
                o = None
            if isinstance(o, dict) and 'achWait' in o:
                w = o.pop('achWait'); cuenta['achWait_visto'] += 1
                er = o.get('earned') if isinstance(o.get('earned'), list) else []
                if not (isinstance(w, list) and all(isinstance(x, str) and x in er for x in w) and len(set(w)) == len(w)):
                    cuenta['achWait_raro'].append(w)
                elif w:
                    cuenta['achWait_lleno'] += 1
                v = json.dumps(o, ensure_ascii=False, separators=(',', ':'))
        out.append([k, v])
    return json.dumps(out, ensure_ascii=False, separators=(',', ':'))


def normaliza(a, cuenta, claves=('ls0', 'lsHojas')):
    """La lectura de la página NUEVA sin `achWait` (antes de permitido7114.normaliza, que escribe todo de una sola forma)."""
    for k in claves:
        if isinstance(a.get(k), str):
            a[k] = _sin_achwait_ls(a[k], cuenta)
    return a


def normaliza_acciones(A, cuenta):
    return [_sin_achwait_ls(x, cuenta) if isinstance(x, str) else x for x in A]


def ok_cuenta(cuenta):
    """El permiso de achWait se usó (se vio con algo adentro) y nunca con otra forma."""
    return cuenta['achWait_lleno'] > 0 and not cuenta['achWait_raro']


# ---------------------------------------------------------------- F. el aviso del paso 2 de Armá tu plan (spec 6bu.9 con 116-Q56, 116-Q57 y 116-Q58)
# La referencia sigue con el parche 6bu9_todo (la regla de 116-Q12: simulate(...).months===1 con los saldos del plan). La v7.116 midió después
# «lo que se debe» con el plan que se muestra (116-Q56: el mismo cálculo que dice «Terminás», con lo ya pagado este mes y lo pagado a deudas
# quitadas), exige que cada fila no quitada de «Cuánto va a cada deuda este mes» quede en cero, esté pagada o no tenga saldo (116-Q57), y sin nada
# que pagar este mes (con ₡0 el plan ya queda en cero) no hay «lo que se debe» (116-Q58 a). Por eso el renglón wz_budget_all del paso 2 ya no se
# compara con la referencia: con el aviso en las dos se quita de las dos lecturas (en copias); con el aviso solo en la referencia, la nueva se compara
# con la referencia leída SIN el parche 6bu9_todo (lo que se ve sin aviso). Si el aviso sale o no se comprueba aparte, en la PANTALLA de la nueva
# (en una página aparte, para no cambiar lo que la página que se compara ya vio), como bu_todo t16
# (163d5d48, fa657417): con S.budget = X, Tu plan (Deudas) dice «Terminás todo este mes.» y las filas de #splitCard quedan en cero, pagadas o sin
# saldo. Con una sola deuda con saldo la tarjeta no sale y se sigue con monthPayments() (el mismo dato con el que decide el código: ahí la
# comprobación de las filas no es independiente; se cuenta en p2_filas_monthPayments).
# Cuándo tiene que salir (6bu.9 «La regla»): la persona cambió el campo (la misma condición del parche 6bu9_todo: edited y distinto de lo que la
# app escribió) y mínimos + lo de más ≥ lo que se debe, el entero más chico X con el que se cumple lo de arriba. Con la condición creciente en X,
# eso es «se cumple con X = piso(mínimos + lo de más)». Sin deudas con saldo, o si ya se cumple con X = 0 (116-Q58), no sale.
# Lo que no se lee en la pantalla: los mínimos (wizMins(), el número de «Tus pagos») y si el campo se cambió (edited, como en la referencia).
# Supuesto (dicho): el paso 2 trabaja con wizAll() y el camino de la persona; Tu plan con S.debts y S.method. En estos estados Armá tu plan se abre
# sobre las deudas guardadas sin cambiarlas, así que es el mismo plan; si no lo fuera, la prueba falla y lo nombra (no lo tapa).
AVISO_P2 = {lg: T_REF[lg]['wz_budget_all'] for lg in ('es', 'en')}
P2_TEXTOS = {'ahora': {'es': 'Terminás todo este mes.', 'en': 'Everything is paid this month.'},   # plan_end_now (6bl.3)
             'cero': {'es': 'con esto queda en cero', 'en': 'this pays it off'},                  # la nota de la fila (v7116/_c116.py, SPLIT_CERO)
             'pagado': {'es': 'pagado el ', 'en': 'paid on '}}                                    # paid_on (6bz.2)
P2_VIEJO = "if(f){f.value=val;wizBudgetPreview();}out.wiz['p2_'+val]=rd();"
P2_NUEVO = (P2_VIEJO + "out.p2i=out.p2i||{};out.p2i[val]=f?{ed:edited('wBudget')&&!(f.dataset.nt!=null&&f.value===f.dataset.nt),"
            "m:wizMins(),raw:String(f.value||'').trim()}:null;")
MEDIR_P2 = r"""([xs,T])=>{const N=s=>String(s||'').replace(/[\u00a0\u202f\u2009\u2007]/g,' ').replace(/[ \t]+/g,' ').replace(/\n+/g,'\n').trim();
 const cerrar=()=>{try{closeSheet(true)}catch(e){};try{if(typeof setScr!=='undefined'&&setScr)setClose()}catch(e){};try{setScr=null}catch(e){}};
 const L=S.lang==='en'?'en':'es',B0=S.budget,out={L,saldo:S.debts.some(d=>d.balance>.005),x:{}};
 for(const x of xs){cerrar();wiz=null;S.budget=x;tab='debts';render(true);
  const v=document.getElementById('view'),txt=N(v?v.innerText:''),c=document.getElementById('splitCard');let filas,fuente;
  if(c){fuente='pantalla';filas=[...c.querySelectorAll('.wz-row')].map(b=>{const h=b.querySelector('small'),id=b.getAttribute('data-id'),d=S.debts.find(y=>y.id===id),
     n=N(h?(h.innerText||h.textContent):'');return {quitada:!d,cero:n.includes(T.cero[L])||n.toLowerCase().startsWith(T.pagado[L])||!(d&&d.balance>.005)};});}
  else{fuente='monthPayments';filas=monthPayments().map(r=>({quitada:!!r.d.gone,cero:!!r.clears||!!r.paid||!(r.d.balance>.005)}));}
  const vivas=filas.filter(f=>!f.quitada);
  out.x[String(x)]={ahora:txt.includes(T.ahora[L]),filas:vivas.length>0&&vivas.every(f=>f.cero),n:vivas.length,fuente};}
 cerrar();S.budget=B0;tab='today';render(true);return out;}"""


def enganchar_p2(leer):
    """LEER de las pruebas de igualdad: además del texto del paso 2, guarda los mínimos y si el campo se cambió (out.p2i, no se compara)."""
    assert leer.count(P2_VIEJO) == 1, 'LEER no tiene una sola vez la lectura del paso 2'
    return leer.replace(P2_VIEJO, P2_NUEVO)


def cuenta_p2():
    return {'p2_leidos': 0, 'p2_aviso_bien': 0, 'p2_sin_aviso_bien': 0, 'p2_ref_si_nueva_no_q56q57': 0, 'p2_ref_si_nueva_no_q58': 0,
            'p2_ref_no_nueva_si': 0, 'p2_filas_pantalla': 0, 'p2_filas_monthPayments': 0, 'p2_mal': 0, 'p2_distintos_de_la_ref': [],
            'p2_comparados_con_la_ref_sin_6bu9': 0}


def _xs_p2(a):
    xs = {0}
    for val, i in (a.get('p2i') or {}).items():
        if i and i.get('ed') and i.get('raw'):
            xs.add(int((i['m'] + float(val)) // 1))
    return sorted(xs)


async def medir_p2(pg, a):
    """En la página NUEVA, con el estado recién cargado: Tu plan y las filas con S.budget = cada X que hace falta (y X = 0)."""
    return await pg.evaluate(MEDIR_P2, [_xs_p2(a), P2_TEXTOS])


def p2_ref_si_nueva_no(a, b):
    """Las claves del paso 2 donde la referencia muestra el aviso y la nueva no (hace falta la lectura sin el parche 6bu9_todo)."""
    out = []
    for k, tn in (a.get('wiz') or {}).items():
        tr = (b.get('wiz') or {}).get(k)
        if k.startswith('p2_') and isinstance(tn, str) and isinstance(tr, str) and any(av in tr and av not in tn for av in AVISO_P2.values()):
            out.append(k)
    return out


def quitar_aviso_p2(a6, b6, c=None, cuenta=None):
    """En las copias que se comparan. Con el aviso en las dos: se quita el renglón de las dos (el resto tiene que ser igual). Con el aviso solo
    en la referencia: la nueva no avisa, así que su paso 2 tiene que ser el de la referencia SIN el parche 6bu9_todo (c, leída con la misma
    regla de lectura): ahí el aviso no tapa la línea de siempre («Pagando ₡… al mes, terminás…», «Con eso pagás menos intereses…»). Que no avisar
    esté bien lo dice revisar_p2, en la pantalla. Con el aviso solo en la nueva no se toca nada: falla y se lee."""
    for k, tn in list((a6.get('wiz') or {}).items()):
        tr = (b6.get('wiz') or {}).get(k)
        if not (k.startswith('p2_') and isinstance(tn, str) and isinstance(tr, str)):
            continue
        for av in AVISO_P2.values():
            if av in tn and av in tr:
                quita = lambda v: v.replace('\n' + av + '\n', '\n').replace('\n' + av, '').replace(av + '\n', '')
                a6['wiz'][k] = quita(tn); b6['wiz'][k] = quita(tr)
            elif av in tr and av not in tn:
                cc = ((c or {}).get('wiz') or {}).get(k)
                if isinstance(cc, str) and not any(x in cc for x in AVISO_P2.values()):
                    b6['wiz'][k] = cc
                    if cuenta is not None:
                        cuenta['p2_comparados_con_la_ref_sin_6bu9'] += 1


def revisar_p2(a, b, med, cuenta, nom=None):
    """El aviso del paso 2 en la nueva contra la regla, medida en su pantalla. Devuelve lo que está mal (vacío si está bien)."""
    mal = []
    L = med['L']; av = AVISO_P2[L]
    def cumple(x):
        r = med['x'].get(str(x))
        if r is None:
            return None
        cuenta['p2_filas_' + ('pantalla' if r['fuente'] == 'pantalla' else 'monthPayments')] += 1
        return bool(r['ahora'] and r['filas'])
    for k, tn in sorted((a.get('wiz') or {}).items()):
        if not k.startswith('p2_') or not isinstance(tn, str) or tn.startswith('(') or tn.startswith('error:'):
            continue
        val = k[3:]; i = (a.get('p2i') or {}).get(val)
        tr = (b.get('wiz') or {}).get(k) or ''
        avn, avr = av in tn, av in tr
        cuenta['p2_leidos'] += 1
        cero = not med['saldo'] or bool(cumple(0))
        X = int((i['m'] + float(val)) // 1) if i and i.get('raw') else None
        debe = bool(i and i.get('ed') and i.get('raw') and not cero and cumple(X))
        if avn != debe:
            cuenta['p2_mal'] += 1
            mal.append({'paso2': val, 'aviso_nueva': avn, 'aviso_ref': avr, 'debe': debe, 'editado': bool(i and i.get('ed')), 'X': X,
                        'con_X': med['x'].get(str(X)), 'con_0': med['x'].get('0'), 'con_saldo': med['saldo']})
            continue
        cuenta['p2_aviso_bien' if avn else 'p2_sin_aviso_bien'] += 1
        if avr and not avn:
            cuenta['p2_ref_si_nueva_no_q58' if cero else 'p2_ref_si_nueva_no_q56q57'] += 1
        elif avn and not avr:
            cuenta['p2_ref_no_nueva_si'] += 1
        if avr != avn:   # para leer caso por caso (con FALLAS se guarda entera)
            cuenta['p2_distintos_de_la_ref'].append({'caso': nom, 'paso2': val, 'aviso_nueva': avn, 'X': X, 'con_X': med['x'].get(str(X)),
                                                     'con_0': med['x'].get('0'), 'con_saldo': med['saldo'], 'por': 'Q58' if cero else 'Q56/Q57'})
    return mal


def ok_p2(cuenta):
    """El permiso se usó en los dos sentidos (un aviso que sale bien y uno que no sale bien) y nunca contra la regla."""
    return (cuenta['p2_mal'] == 0 and cuenta['p2_aviso_bien'] > 0 and cuenta['p2_sin_aviso_bien'] > 0
            and cuenta['p2_filas_pantalla'] > 0)


if __name__ == '__main__':
    # Solo comprueba que cada parche entra una vez en las tres referencias de las pruebas de igualdad; la igualdad la miden ellas.
    import subprocess
    raiz = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
    out = {}
    for ref in ('86723f82', '8d9642f6', '2cad764c'):
        incluida = os.path.join(raiz, 'tanda4', 'refs-app', ref, 'app', 'index.html')
        if os.path.exists(incluida):
            vs = open(incluida, encoding='utf-8').read()
        else:
            vs = subprocess.run(['git', 'show', ref + ':app/index.html'], cwd=raiz, capture_output=True, check=True).stdout.decode()
        out[ref] = len(parchear(vs, sin=())) - len(vs)
    print(json.dumps({'parches': NOMBRES, 'bytes_de_mas': out}, ensure_ascii=False))
    assert all(v > 0 for v in out.values())
