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
    'ins_bad': ('La póliza tiene que ser menos que la cuota.', 'Insurance must be less than the payment.', '6bu.11'),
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
    "function _owed116(W,hi,mt){const f=X=>simulate(W,X,mt).months===1,H0=Math.ceil(hi);if(!(hi>0)||!f(H0))return null;if(f(0))return 0;"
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


if __name__ == '__main__':
    # Solo comprueba que cada parche entra una vez en las tres referencias de las pruebas de igualdad; la igualdad la miden ellas.
    import subprocess
    raiz = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
    out = {}
    for ref in ('86723f82', '8d9642f6', '2cad764c'):
        vs = subprocess.run(['git', 'show', ref + ':app/index.html'], cwd=raiz, capture_output=True, check=True).stdout.decode()
        out[ref] = len(parchear(vs, sin=())) - len(vs)
    print(json.dumps({'parches': NOMBRES, 'bytes_de_mas': out}, ensure_ascii=False))
    assert all(v > 0 for v in out.values())
