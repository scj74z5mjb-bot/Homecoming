"""v6bz/sugerir.py · spec «### 6bz.7»: la hoja «¿Querés ahorrar? Acá te ayudo» sugiere cuánto apartar.

Regla 12: la escribió un agente que NO construye 6bz.7, desde el texto de 6bz.7 (y de 6bz.1–6bz.4, que cita), sin leer código nuevo de
app/index.html. La cuenta NO está aquí: sale de la referencia independiente `v6bz/sug7_ref.py` (otro agente, solo desde 6bz.7), función
sugerencia(e, f, m, D, cur, hoy). Esta prueba pone los datos en la app, lee D de la propia app y compara lo que SE VE con la referencia.
De la app se usa solo lo que ya existía antes de 6bz.7 (v7.105 / proto/v7107) para LLEGAR y para LEER:
  · llegar: el estado en localStorage, S, save(), loadDemo(k) («Datos de ejemplo»), las pestañas (.tabs [data-tab]), la fila cah_h de
    #fundProg (6bz.1) y su hoja (6bz.2), shPay(id) + #pTotal + [data-action=pay-confirm] (el «Ya pagué» de siempre, para el pago de más),
    cerrar tocando afuera (_pant781.toca_afuera), la confirmación de siempre (#confirm, #confirmYes);
  · leer: #untilCard de Hoy («Hasta tu día de pago»: lo que te queda, o «No alcanza por {amount}»), #sheet / #sheetBody (su h3), #sFund
    (el campo de la hoja chica «Ahorro al mes»), S.fund.monthly, S.essentials, S.fund.balance, S.cur; y, solo como control, freeCash().
Lo nuevo (los dos renglones y el botón) se busca por su TEXTO exacto (6bz.7 «Textos»), no por clases ni ids: 6bz.7 no les pone nombre.
v7.111 · spec 6bj.4 (Wilmer eligió Q, 7 nov 04:17:14Z): cah_sug0 y cah_sug1 sin punto final; la sugerencia entera (renglón, fecha y «›») es
un solo botón, que abre «Ahorro al mes» con S como el de antes; ya no hay botón «Apartar {S}» (wz3_use_max) en la hoja. Lo demás de 6bj.4
(de borde a borde, suave, el pie con «Atrás» y «Agregué») lo mide v7111/q_ahorro.py. Los textos se copian aquí del spec; los que ya existen, de la v7.105. Nunca del I18N nuevo.

D (6bz.7 «Datos», con la «Corrección de la Revisión» de 915c8227): `D = leftNow() + m`, «el número de “Lo que te queda” en Hoy más lo
que ya apartás». Se lee de la PANTALLA, no de la fórmula: el número de #untilCard en Hoy (negativo si dice «No alcanza por …») + m, con
m = Math.round(S.fund.monthly) (el que se ve en la fila 1 y en Ajustes). ē = Math.round(S.essentials) solo entra en B; los escalones y F
usan S.essentials crudo. Solo como control (ok_control_*_D_igual_app): D de Hoy = leftNow() + m. Ningún estado prende el PRO; los gastos en
«Otros» se anotan sin el PRO (Tu plata › «Anotar a mano», o proAdd(v,'otros','','mano') en los de azar).

Reloj fijo: viernes 6 nov 2026, 10:00 en Costa Rica (6bz.7: «hoy = noviembre 2026»; los D de la tabla se midieron ese día y dan igual
el 1, 6, 16 y 29 de noviembre). «small mes a mes» mueve el reloj un mes por fila (nov. 2026 a jun. 2027), día 6.

Casos (SOLO=small corre uno; SOLO=small,azar varios):
  · base, small, house, split, tight, cuotas, cards   loadDemo(k), tal cual (6bz.7, «Casos fijos»)
  · small30    small + un pago de verdad de ₡30,000 a «Mueblería» hoy («Ya pagué»: shPay + #pTotal + «Anotar el pago»); su fila del mes ya
               estaba pagada, así que es de más. Al tocar «Apartar ₡36,000» y «Guardar», Hoy dice ₡37,333 (6bz.7)
  · small60    small + ₡60,000 anotados en «Otros» por la pantalla (Tu plata › «Anotar a mano»): D ₡43,333, «subir a ₡21,000»; al
               guardar, Hoy dice ₡22,333 (ejemplo medido de la corrección de la Revisión; no está en la tabla de 6bz.7)
  · centimos   small con ahorro al mes ₡50,999.60: la fila 1 dice ₡51,000 y no sale nada (m = 51,000 ≥ S; corrección de la Revisión)
  · sinfecha   e ₡1,000,000, f 0, m 0, D ₡2,000 (salario 1,102,000, un pago al mes de ₡100,000): «Te sugiero apartar ₡1,000 al mes.»
               sin renglón de fecha (n = 231)
  · mesames    small con m = 51,000 − 1 = ₡50,999 y f = 40,000 + 51,000·k, k = 0…7, hoy = nov. 2026 + k meses: el mismo ₡51,000 los 8
  · azar       N estados al azar (N=60; SUG7_N=…, SUG7_SEMILLA=…): monedas ₡ $ € £ MX$, con y sin deudas con saldo (H5), D negativo,
               D chico (fecha > 12 meses), sin lo básico, con los tres meses, f a medio céntimo de un escalón, m = S y m = S − 1,
               m = S − 0,4 y S − 0,6 (redondeo de m), lo básico con céntimos en un múltiplo de 6·U (ē en B), gastos en «Otros» y un
               grupo gastado por encima de lo básico (lo que Hoy resta)
Cada caso fijo corre a 320 × 568 y 440 × 956, de día y de noche, en español e inglés (8 combinaciones; SUG7_COMBOS=320_dark_es,440_light_en
elige). Los de azar se reparten entre las 8 combinaciones (uno a cada una, en ronda).

Qué se exige (ok_*; info_* solo cuando algo falla, o para contar):
  · ok_{c}_{k}_ve_ref      lo que se ve en la hoja = la referencia: renglón 1 (cah_sug0 con m = 0, cah_sug1 con m > 0) con money(S), renglón 2
                           (cah_llw/ll1/ll2/ll3 con el mes corto de la app, «ene. 2027» / «Jan 2027») solo si n ≤ 12, y el botón
                           que el renglón 1 (y la fecha, si la hay) estén dentro de un solo botón que termina en «›» (6bj.4), y ningún
                           «Apartar {S}»; sin sugerencia, ninguno de los seis renglones ni ese botón
  · ok_{c}_{k}_ve_tabla    lo mismo contra los números escritos en la tabla de 6bz.7 (S, la clave, el mes cuando la tabla lo da)
  · ok_ref_tabla_{k}       la referencia da lo de la tabla (si no, 6bz.7: «se para y se le pregunta a Wilmer»)
  · ok_{c}_{k}_orden       debajo de la fila 1 (y de su línea chica) el botón; dentro, primero el monto y después la fecha; y antes de la fila 2
  · ok_{c}_{k}_btn_abre    el botón de la sugerencia abre la hoja chica «Ahorro al mes» (h3 = f_fundm) con #sFund visible y S escrito (el número)
  · ok_{c}_{k}_salir_no_cambia / _salir_vuelve   «Atrás» (y «Salir» si pregunta «¿Salir sin guardar?») deja S.fund.monthly como estaba y
                           vuelve a la hoja de ahorro (h3 = cah_h)
  · ok_{c}_{k}_guardar_cambia / _guardar_vuelve  «Guardar» pone S.fund.monthly = S y vuelve a la hoja de ahorro
  · ok_{c}_{k}_despues     ya en la hoja de ahorro: la fila 1 dice money(S) y no hay sugerencia (m = S: «la app nunca sugiere bajar»)
  · ok_{c}_{k}_hoy_despues Hoy dice money(D − S) (en small30 y small60, además, ₡37,333 y ₡22,333: ok_{c}_{k}_hoy_tabla)
  · ok_{c}_{k}_fila1       con m > 0, la fila 1 trae un solo monto y es money(S.fund.monthly) (el m que usa la regla)
  · ok_{c}_{k}_no_en_pantallas  ni Hoy, ni Tu plata, ni Progreso traen los renglones nuevos (6bz.7 «Lo que no hace»)
  · ok_{c}_{k}_sin_desborde     nada de #sheet sale de 0..innerWidth (hoja de ahorro y hoja chica)
  · ok_{c}_{k}_sin_errores      ni errores de consola ni pageerror
  · azar: ok_azar_{i}_{c} (ve_ref + orden + botón que abre con S + «Atrás» no cambia + sin desborde, todo junto; info con lo que falló)
  · controles (ok_control_*, pasan también sin 6bz.7): D de Hoy = la tabla en los casos fijos; D de Hoy = freeCash()+m; el pago de más quedó
    anotado; la hoja de ahorro abre.

Uso:  python v6bz/sugerir.py [carpeta-app]   (sin nada: ../../app; CHROME=… si Chromium no está en /opt/pw-browsers)
      SOLO=small · SUG7_COMBOS=390… · SUG7_N=60 · SUG7_SEMILLA=6207 · SUG7_REF=ruta/a/otra_ref.py (para probar la prueba)
Imprime un JSON por caso y termina con assert: sale distinto de 0 si algo falla. Tarda unos 25 min entera (8 combinaciones).
"""
import asyncio, importlib.util, json, os, random, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
if not os.environ.get('CHROME') and os.path.exists('/opt/pw-browsers/chromium'):
    os.environ['CHROME'] = '/opt/pw-browsers/chromium'
sys.path.insert(0, AQUI)
import ahorrar as A  # noqa: E402  (la prueba de 6bz.4: sus textos, din(), cifra(), abrir la hoja, cerrar, desbordes)
from _v7100 import abrir, ir, norm, ok, correr, combos  # noqa: E402
from _comun import esperar, cerrar_recorrido, BASE, KEY_POR_DEFECTO, estado, deuda  # noqa: E402

# ---------------------------------------------------------------- la referencia (otro agente, solo desde 6bz.7)
REF_PATH = os.environ.get('SUG7_REF') or os.path.join(AQUI, 'sug7_ref.py')
_spec = importlib.util.spec_from_file_location('sug7_ref', REF_PATH)
REF = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(REF)
sugerencia = REF.sugerencia

RELOJ = '2026-11-06T10:00:00-06:00'
HOY = (2026, 11)
TAMANOS = [(320, 568), (440, 956)]
TEMAS = ['light', 'dark']
TIPS = {'today': True, 'debts': True, 'money': True, 'progress': True}   # ningún recorrido encima

# ---------------------------------------------------------------- textos: 6bz.7 (nuevos) y v7.105 (los que ya existen)
TX7 = {
    'es': {
        # v7.111 · spec 6bj.4 (Wilmer eligió Q, 7 nov 04:17:14Z): cah_sug0 y cah_sug1 pierden el punto final, en español y en inglés
        'cah_sug0': 'Te sugiero apartar {amt} al mes',
        'cah_sug1': 'Te sugiero subir a {amt} al mes',
        'cah_llw': 'Así llegás a una semana de lo básico en {month}.',
        'cah_ll1': 'Así llegás a un mes de lo básico en {month}.',
        'cah_ll2': 'Así llegás a dos meses de lo básico en {month}.',
        'cah_ll3': 'Así llegás a tres meses de lo básico en {month}.',
        # ya existen (v7.105)
        'wz3_use_max': 'Apartar {max}',
        'save': 'Guardar',
        'ob_back': 'Atrás',
        'r_h_short': 'No alcanza por {amount}',
        'date_my_short': '{month} {year}',
        'months_abbr': 'ene.,feb.,mar.,abr.,may.,jun.,jul.,ago.,set.,oct.,nov.,dic.'.split(','),
    },
    'en': {
        'cah_sug0': 'I suggest setting aside {amt} a month',   # 6bj.4: sin punto
        'cah_sug1': 'I suggest going up to {amt} a month',
        'cah_llw': 'That way you reach one week of your essentials by {month}.',
        'cah_ll1': 'That way you reach one month of your essentials by {month}.',
        'cah_ll2': 'That way you reach two months of your essentials by {month}.',
        'cah_ll3': 'That way you reach three months of your essentials by {month}.',
        'wz3_use_max': 'Set aside {max}',
        'save': 'Save',
        'ob_back': 'Back',
        'r_h_short': 'Short by {amount}',
        'date_my_short': '{month} {year}',
        'months_abbr': 'Jan,Feb,Mar,Apr,May,Jun,Jul,Aug,Sep,Oct,Nov,Dec'.split(','),
    },
}
LINEAS = ['cah_sug0', 'cah_sug1']
FECHAS = ['cah_llw', 'cah_ll1', 'cah_ll2', 'cah_ll3']
AMT_RE = r'(?:MX\$|[₡$€£])-?\d[\d,]*(?:\.\d+)?'


def mes_corto(lang, aaaamm):
    y, m = aaaamm.split('-')
    T = TX7[lang]
    return T['date_my_short'].replace('{month}', T['months_abbr'][int(m) - 1]).replace('{year}', str(int(y)))


def txt_linea(lang, clave, S, cur):
    return TX7[lang][clave].replace('{amt}', A.din(S, cur))


def txt_fecha(lang, clave, aaaamm):
    return TX7[lang][clave].replace('{month}', mes_corto(lang, aaaamm))


def txt_boton(lang, S, cur):
    return TX7[lang]['wz3_use_max'].replace('{max}', A.din(S, cur))


def _js_esc(s):
    return re.sub(r'([.*+?^${}()|\[\]\\/])', r'\\\1', s)


def patron(plantilla):
    """La plantilla del diccionario como expresión regular de JS (sin lookbehind): {amt}/{max} = un monto, {month} = cualquier cosa."""
    p = _js_esc(norm(plantilla))
    return p.replace(r'\{amt\}', AMT_RE).replace(r'\{max\}', AMT_RE).replace(r'\{month\}', '.+?')


def esperado_de(r, lang, cur):
    """Lo que se tiene que ver según un resultado (dict de la referencia o de la tabla): {'linea': texto|None, 'fecha': texto|None, 'boton': BOTON|None}.
    v7.111 · spec 6bj.4: el botón es la sugerencia misma (BOTON: un solo botón con el renglón, la fecha si la hay, y «›»); ya no hay «Apartar {S}»."""
    if r.get('caso') != 'sugiere':
        return {'linea': None, 'fecha': None, 'boton': None}
    return {'linea': norm(txt_linea(lang, r['linea'], r['S'], cur)),
            'fecha': norm(txt_fecha(lang, r['escalon'], r['fecha'])) if r.get('fecha') else None,
            'boton': BOTON}


BOTON = 'la sugerencia es el botón'   # 6bj.4


# ---------------------------------------------------------------- la tabla de 6bz.7 («Casos fijos», hoy = noviembre 2026)
# ve: None = «nada»; si no, (clave del renglón 1, clave del renglón 2 o '?' si la tabla no la dice, mes 'AAAA-MM', None = sin renglón, o '?')
FIJOS = {
    'base':     dict(demo='base',   e=800000,  f=1800000, m=60000, D=101292, S=50000,  ve=None),
    'small':    dict(demo='small',  e=480000,  f=40000,   m=10000, D=103333, S=51000,  ve=('cah_sug1', 'cah_llw', '2027-01')),
    'house':    dict(demo='house',  e=1100000, f=600000,  m=50000, D=237083, S=118000, ve=('cah_sug1', 'cah_ll1', '2027-04')),
    'split':    dict(demo='split',  e=480000,  f=30000,   m=10000, D=150000, S=75000,  ve=('cah_sug1', 'cah_llw', '2027-01')),
    'tight':    dict(demo='tight',  e=450000,  f=0,       m=0,     D=-43000, S=0,      ve=None),
    'cuotas':   dict(demo='cuotas', e=430000,  f=20000,   m=10000, D=120000, S=60000,  ve=('cah_sug1', 'cah_llw', '2027-01')),
    'cards':    dict(demo='cards',  e=650000,  f=150000,  m=20000, D=113750, S=56000,  ve=('cah_sug1', 'cah_ll1', '2027-08')),
    'small30':  dict(demo='small',  e=480000,  f=40000,   m=10000, D=73333,  S=36000,  ve=('cah_sug1', '?', '?'), hoy=37333),
    'small60':  dict(demo='small',  e=480000,  f=40000,   m=10000, D=43333,  S=21000,  ve=('cah_sug1', '?', '?'), hoy=22333),
    'centimos': dict(demo='small',  e=480000,  f=40000,   m=50999.6, mr=51000, D=103333, S=51000, ve=None, ajuste='S.fund.monthly=50999.6;'),
    'sinfecha': dict(demo=None,     e=1000000, f=0,       m=0,     D=2000,   S=1000,   ve=('cah_sug0', None, None)),
}
MESES = 8   # small mes a mes: f 40,000 → 397,000 con m = 51,000 − 1


def tabla_como_ref(F):
    """La fila de la tabla en la forma de la referencia (lo que la tabla dice; '?' = no lo dice)."""
    if F['ve'] is None:
        return {'caso': 'nada', 'S': F['S']}
    linea, esc_, mes = F['ve']
    return {'caso': 'sugiere', 'S': F['S'], 'linea': linea, 'escalon': esc_, 'fecha': mes}


def ref_igual_tabla(r, F):
    t = tabla_como_ref(F)
    if r.get('S') != t['S']:
        return False
    if t['caso'] == 'nada':
        return r['caso'] != 'sugiere'
    if r['caso'] != 'sugiere' or r['linea'] != t['linea']:
        return False
    if t['escalon'] not in ('?', None) and r['escalon'] != t['escalon']:
        return False
    if t['fecha'] != '?' and r.get('fecha') != t['fecha']:
        return False
    return True


# ---------------------------------------------------------------- JS
SUG_JS = "(X)=>{" + A.N_JS + r"""
  const sb=document.getElementById('sheetBody'),sh=document.getElementById('sheet');if(!sb||!sh)return {abierta:false};
  const h=sb.querySelector('h3,h2');const all=[...sb.querySelectorAll('*')].filter(vis);
  const deep=re=>all.filter(e=>re.test(N(e.textContent))&&![...e.children].some(c=>re.test(N(c.textContent))));
  // v7.111 · spec 6bj.4: el renglón y la fecha pueden ser texto suelto dentro del botón (con otros hijos): se buscan también como nodos de texto
  const lineas=[];for(const k of Object.keys(X.re)){const re=new RegExp('^'+X.re[k]+'$');const vistos=new Set();
    for(const e of deep(re)){lineas.push({k,txt:N(e.textContent),r:R(e),el:e});vistos.add(e);}
    const w=document.createTreeWalker(sb,NodeFilter.SHOW_TEXT);let n;
    while((n=w.nextNode())){const p=n.parentElement;if(!p||vistos.has(p)||!vis(p)||!re.test(N(n.data)))continue;const rg=document.createRange();rg.selectNodeContents(n);
      const q=rg.getBoundingClientRect();if(q.width<1)continue;lineas.push({k,txt:N(n.data),r:{l:q.left,t:q.top,r:q.right,b:q.bottom,w:q.width,h:q.height},el:p});}}
  const clic='button,a,[role=button]';
  // el botón de la sugerencia (6bj.4): lo tocable que tiene el renglón 1; «Apartar {S}» (wz3_use_max) ya no tiene que estar
  const reB=new RegExp('^'+X.reb+'$');
  const apartar=[...sb.querySelectorAll('button,a,[role=button],[data-action]')].filter(e=>vis(e)&&reB.test(N(e.textContent))&&!e.parentElement.closest(clic)).map(e=>N(e.textContent));
  const btns=[];for(const x of lineas){if(!X.lin.includes(x.k))continue;const b=x.el.closest(clic);if(b&&!btns.includes(b))btns.push(b);}
  btns.forEach((e,i)=>e.setAttribute('data-t6bz7','btn'+i));
  const dentroDe=new Map(btns.map(b=>[b,lineas.filter(x=>b.contains(x.el)).map(x=>x.k)]));const dentro=b=>dentroDe.get(b)||[];
  for(const x of lineas)delete x.el;
  const lab=s=>{const t=N(s);const c=all.filter(e=>N(e.textContent).includes(t)&&![...e.children].some(x=>N(x.textContent).includes(t)));return c[0]?R(c[0]):null};
  const rs=/sugier|suggest|llegás a|you reach/i;
  const sus=all.filter(e=>rs.test(N(e.textContent))&&![...e.children].some(c=>rs.test(N(c.textContent)))).map(e=>N(e.textContent).slice(0,90)).slice(0,6);
  const f1=[...sb.querySelectorAll('*')].filter(e=>N(e.textContent).includes(N(X.l1))&&!N(e.textContent).includes(N(X.l2))).pop();
  let fila1=null;if(f1){let e=f1;while(e.parentElement&&e.parentElement!==sb&&!N(e.parentElement.textContent).includes(N(X.l2)))e=e.parentElement;fila1=N(e.textContent);}
  return {abierta:sh.classList.contains('open'),titulo:h?N(h.textContent):'',lineas,apartar,btns:btns.map(e=>({txt:N(e.textContent),r:R(e),act:e.getAttribute('data-action'),dentro:dentro(e),flecha:N(e.textContent).endsWith('›')})),
    l1:lab(X.l1),l1s:X.l1s.map(lab).filter(Boolean)[0]||null,l2:lab(X.l2),sus,fila1,W:innerWidth}}"""

VISTA_JS = "(X)=>{" + A.N_JS + r"""
  const v=document.getElementById('view');if(!v)return [];const re=new RegExp(X.join('|'));
  return [...v.querySelectorAll('*')].filter(e=>vis(e)&&re.test(N(e.textContent))&&![...e.children].some(c=>re.test(N(c.textContent)))).map(e=>N(e.textContent).slice(0,90)).slice(0,4)}"""

HOY_JS = "()=>{" + A.N_JS + r"""
  const c=document.getElementById('untilCard');if(!c)return null;const n=c.querySelector('.num');
  return {txt:N(c.textContent),num:n?N(n.textContent):null}}"""

CAMPO_JS = r"""()=>{const s=document.getElementById('sheet'),b=document.getElementById('sheetBody'),f=document.getElementById('sFund');
  const h=b&&b.querySelector('h3,h2');const r=f&&f.getBoundingClientRect();
  return {abierta:!!s&&s.classList.contains('open'),titulo:h?h.textContent.replace(/\s+/g,' ').trim():'',en_hoja:!!f&&!!s&&s.contains(f),
    visible:!!r&&r.width>0&&r.height>0&&getComputedStyle(f).visibility!=='hidden',valor:f?f.value:null,m:S.fund.monthly,
    preg:(()=>{const x=document.getElementById('confirm');return !!x&&x.classList.contains('open')})()}}"""


def patrones(lang):
    T = TX7[lang]
    return {k: patron(T[k]) for k in LINEAS + FECHAS}


async def leer_sug(pg, lang):
    T, T0 = TX7[lang], A.TX[lang]
    return await pg.evaluate(SUG_JS, {'re': patrones(lang), 'lin': LINEAS, 'reb': patron(T['wz3_use_max']), 'l1': T0['cah_1'], 'l1s': [T0['cah_1s'], T0['cah_1z']],
                                      'l2': T0['cah_2']})


async def en_vista(pg, lang):
    return await pg.evaluate(VISTA_JS, list(patrones(lang).values()))


def monto(s):
    """El número de un texto con money() (₡1,234 → 1234), o None."""
    m = re.search(AMT_RE, s or '')
    return A.cifra(re.sub(r'^(?:MX\$|[₡$€£])', '', m.group(0))) if m else None


async def leer_hoy(pg, lang, cur):
    """Hoy › «Hasta tu día de pago»: lo que te queda (con signo: «No alcanza por X» es −X). None si no está."""
    await A.cerrar_todo(pg)
    if await pg.evaluate("()=>tab") != 'today':
        await ir(pg, 'today')
    await esperar(pg, 300)
    x = await pg.evaluate(HOY_JS)
    if not x or not x.get('num'):
        return None, x
    v = monto(x['num'])
    if v is None:
        return None, x
    corto = norm(x['num']).startswith(norm(TX7[lang]['r_h_short'].split('{amount}')[0]))
    return (-v if corto else v), x


async def poner(pg, est_):
    """Pone el estado como lo dejaría la app (localStorage, desde otra página del mismo origen) y abre la app."""
    await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY_POR_DEFECTO, json.dumps(est_, ensure_ascii=False)])
    await pg.goto(BASE + '/index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, 500)
    await cerrar_recorrido(pg)


async def demo(pg, k, ajuste=''):
    await pg.evaluate("([d,t,a])=>{loadDemo(d);S.toured=true;S.tips=JSON.parse(t);delete S.tourStep;(new Function(a))();save(true)}",
                      [k, json.dumps(TIPS), ajuste])
    await pg.reload()
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, 500)
    await cerrar_recorrido(pg)


async def datos(pg):
    """e, f, m crudos de S; mr = Math.round(m) y er = Math.round(e) (6bz.7 «Datos»: los que se ven); ln = leftNow() solo para un control."""
    return await pg.evaluate("()=>({e:S.essentials,f:S.fund.balance,m:S.fund.monthly||0,mr:Math.round(S.fund.monthly||0),er:Math.round(S.essentials||0),"
                             "cur:S.cur||'₡',ln:leftNow(),pro:!!(S.pro&&S.pro.on),hoy:new Date().toISOString()})")


async def abrir_ahorrar(pg, lang):
    A.TX_LANG[0] = A.TX[lang]
    await A.cerrar_todo(pg)
    ab = await A.abrir_hoja(pg)
    return ab and await A.titulo(pg) == norm(A.TX[lang]['cah_h'])


def comparar(v, esp, lang):
    """Lo visto (leer_sug) contra lo esperado (esperado_de). Devuelve la lista de diferencias (vacía = bien) y el orden por separado."""
    mal = []
    L = [x for x in v.get('lineas', []) if x['k'] in LINEAS]
    Fc = [x for x in v.get('lineas', []) if x['k'] in FECHAS]
    B = v.get('btns', [])
    if esp['linea'] is None:
        if L:
            mal.append({'sobra_renglon_1': [x['txt'] for x in L]})
    elif len(L) != 1 or L[0]['txt'] != esp['linea']:
        mal.append({'renglon_1': [x['txt'] for x in L], 'esperado': esp['linea']})
    if esp['fecha'] is None:
        if Fc:
            mal.append({'sobra_renglon_fecha': [x['txt'] for x in Fc]})
    elif len(Fc) != 1 or Fc[0]['txt'] != esp['fecha']:
        mal.append({'renglon_fecha': [x['txt'] for x in Fc], 'esperado': esp['fecha']})
    # 6bj.4: ningún «Apartar {S}»; con sugerencia, un solo botón que trae el renglón 1, la fecha (si la hay) y termina en «›»
    if v.get('apartar'):
        mal.append({'sobra_apartar': v['apartar']})
    if esp['boton'] is None:
        if B:
            mal.append({'sobra_boton': [x['txt'] for x in B]})
    elif (len(B) != 1 or not B[0].get('flecha') or not any(k in LINEAS for k in B[0].get('dentro', []))
          or (esp['fecha'] is not None and not any(k in FECHAS for k in B[0].get('dentro', [])))):
        mal.append({'boton': [{'txt': x['txt'], 'dentro': x.get('dentro'), 'flecha': x.get('flecha')} for x in B], 'esperado': esp['boton']})
    if mal and v.get('sus'):
        mal.append({'parecidos_en_la_hoja': v['sus']})
    return mal


def orden_ok(v, esp):
    """Debajo de la fila 1 y su línea chica: el botón (6bj.4: con el renglón 1 arriba y la fecha debajo, dentro) < fila 2. Sin sugerencia: True."""
    if esp['linea'] is None:
        return True, None
    L = [x for x in v.get('lineas', []) if x['k'] in LINEAS]
    Fc = [x for x in v.get('lineas', []) if x['k'] in FECHAS]
    B = v.get('btns', [])
    if not (L and B and v.get('l1') and v.get('l2') and (Fc or esp['fecha'] is None)):
        return False, 'falta algo'
    tops = [v['l1']['t'], (v['l1s'] or v['l1'])['b'] - 1, B[0]['r']['t'], L[0]['r']['t']] + ([Fc[0]['r']['t']] if Fc else []) + [B[0]['r']['b'], v['l2']['t']]
    bien = v['l1']['t'] < L[0]['r']['t'] and all(tops[j] <= tops[j + 1] + 1 for j in range(1, len(tops) - 1))
    return bien, [round(x) for x in tops]


async def tocar_texto(pg, dentro, texto, marca):
    """Marca y toca el último botón de `dentro` cuyo texto es `texto`. False si no hay."""
    hay = await pg.evaluate("([d,t,m])=>{const N=s=>(s||'').replace(/[   ]/g,' ').replace(/\\s+/g,' ').trim();"
                            "const b=[...document.querySelectorAll(d+' button,'+d+' [role=button]')].filter(e=>N(e.textContent)===N(t));"
                            "if(!b.length)return false;b[b.length-1].setAttribute('data-t6bz7',m);return true}", [dentro, texto, marca])
    if hay:
        await A.tocar(pg, f'{dentro} [data-t6bz7={marca}]')
    return hay


async def boton(pg, lang, S, cur, m0, guardar):
    """El botón «Apartar {S}»: abre «Ahorro al mes» con S; «Atrás» no cambia; con guardar=True, «Guardar» pone S. Devuelve dict de resultados."""
    T, T0 = TX7[lang], A.TX[lang]
    out = {}
    v = await leer_sug(pg, lang)
    if not v.get('btns'):
        out['btn_abre'] = (False, 'no hay botón con la sugerencia (6bj.4)')
        return out
    await A.tocar(pg, '#sheetBody [data-t6bz7=btn0]')
    c = await pg.evaluate(CAMPO_JS)
    out['btn_abre'] = (c['abierta'] and norm(c['titulo']) == norm(T0['f_fundm']) and c['en_hoja'] and c['visible'] and A.cifra(c['valor']) == S, c)
    d = await A.desborde(pg, ['#sheet'])
    out['sin_desborde_ajustes'] = (d['n'] == 0, d)
    if not (c['abierta'] and c['en_hoja']):
        return out
    # salir sin guardar: «Atrás»; si pregunta «¿Salir sin guardar?», «Salir»
    hay = await tocar_texto(pg, '#sheet', T['ob_back'], 'atras')
    preg = (await pg.evaluate(CAMPO_JS))['preg']
    if preg:
        await pg.click('#confirmYes'); await esperar(pg, 700)
    x = await pg.evaluate(CAMPO_JS)
    out['salir_no_cambia'] = (hay and x['m'] == m0, {'hay_atras': hay, 'pregunto': preg, 'm': x['m'], 'antes': m0})
    out['salir_vuelve'] = (x['abierta'] and norm(x['titulo']) == norm(T0['cah_h']), x['titulo'])
    if not guardar:
        return out
    if not out['salir_vuelve'][0]:
        return out
    v = await leer_sug(pg, lang)
    if not v.get('btns'):
        out['guardar_cambia'] = (False, 'al volver ya no está el botón')
        return out
    await A.tocar(pg, '#sheetBody [data-t6bz7=btn0]')
    hay = await tocar_texto(pg, '#sheet', T['save'], 'guardar')
    await esperar(pg, 400)
    x = await pg.evaluate(CAMPO_JS)
    out['guardar_cambia'] = (hay and x['m'] == S, {'hay_guardar': hay, 'm': x['m'], 'esperado': S})
    out['guardar_vuelve'] = (x['abierta'] and norm(x['titulo']) == norm(T0['cah_h']), x['titulo'])
    if out['guardar_vuelve'][0]:
        v = await leer_sug(pg, lang)
        nada = comparar(v, {'linea': None, 'fecha': None, 'boton': None}, lang)
        f1 = v.get('fila1') or ''
        out['despues'] = (not nada and A.din(S, cur) in f1 and (A.MONTO.findall(f1) == [A.din(S, cur)]), {'sobra': nada, 'fila1': f1})
    return out


# ---------------------------------------------------------------- un caso fijo en una combinación
async def uno_fijo(b, R, nombre, F, W, H, tema, lang, reloj=RELOJ, ajuste_pg=None, hoy=HOY, flujo=True):
    c = f'{W}_{tema}_{lang}'
    k = f'{c}_{nombre}'
    ctx, pg, errs = await abrir(b, W, H, A.base_vacia(lang), tema, lang, reloj=reloj)
    try:
        if F.get('demo'):
            await demo(pg, F['demo'], F.get('ajuste', ''))
        else:
            e = estado([deuda('d1', 'Tarjeta', 'card', 500000, 100000, 15)], salary=1102000, essentials=1000000, budget=100000,
                       fund={'balance': 0, 'monthly': 0}, yearly=[], lang=lang, theme=tema, tips=TIPS)
            await poner(pg, e)
        if ajuste_pg:
            ok(R, f'control_{k}_preparado', await ajuste_pg(pg, lang))
        x = await datos(pg)
        cur = x['cur']
        Dh, hx = await leer_hoy(pg, lang, cur)
        D = None if Dh is None else Dh + x['mr']
        ok(R, f'control_{k}_D_hoy', D == F['D'], {'D_hoy': D, 'tabla': F['D'], 'hoy': hx})
        ok(R, f'control_{k}_D_igual_app', D is not None and abs(D - (x['ln'] + x['mr'])) < 0.5, {'D_hoy': D, 'leftNow+m': x['ln'] + x['mr']})
        # 20 nov (spec 6v8.45, sin PRO): el PRO está siempre prendido; antes se pedía apagado. Sin grupos la cuenta es la misma (6ad.2, invariante).
        ok(R, f'control_{k}_datos', (x['e'], x['f'], x['m']) == (F['e'], F['f'], F['m']) and x['pro'], x)
        r = sugerencia(x['e'], x['f'], x['mr'], D if D is not None else F['D'], cur, hoy, ess=x['er'], m_raw=x['m'])
        R[f'info_{k}_ref'] = r
        esp = esperado_de(r, lang, cur)
        if F['ve'] is None:
            est = {'linea': None, 'fecha': None, 'boton': None}
        else:   # la tabla: renglón 1 y botón con su S; la fecha con su mes, o la de la referencia cuando la tabla no la da ('?')
            linea, esc_, mes = F['ve']
            est = {'linea': norm(txt_linea(lang, linea, F['S'], cur)),
                   'fecha': None if mes is None else esp['fecha'] if mes == '?' else norm(txt_fecha(lang, esc_, mes)),
                   'boton': BOTON}
        no = await en_vista(pg, lang)
        await ir(pg, 'savings'); no += await en_vista(pg, lang)
        await ir(pg, 'progress'); no += await en_vista(pg, lang)
        ok(R, f'{k}_no_en_pantallas', not no, no)
        ab = await abrir_ahorrar(pg, lang)
        ok(R, f'control_{k}_hoja_abre', ab)
        v = await leer_sug(pg, lang) if ab else {'lineas': [], 'btns': []}
        if x['mr'] > 0:
            ok(R, f'{k}_fila1', ab and A.MONTO.findall(v.get('fila1') or '') == [A.din(x['m'], cur)], {'fila1': v.get('fila1'), 'esperado': A.din(x['m'], cur)})
        mal = comparar(v, esp, lang)
        ok(R, f'{k}_ve_ref', ab and not mal, mal)
        mal_t = comparar(v, est, lang)
        ok(R, f'{k}_ve_tabla', ab and not mal_t, {'diferencias': mal_t, 'tabla': est})
        bien, tops = orden_ok(v, esp)
        ok(R, f'{k}_orden', ab and bien, tops)
        d = await A.desborde(pg, ['#sheet'])
        ok(R, f'{k}_sin_desborde', d['n'] == 0, d)
        if flujo and r['caso'] == 'sugiere' and ab:
            o = await boton(pg, lang, r['S'], cur, x['m'], guardar=True)
            for q in ('btn_abre', 'salir_no_cambia', 'salir_vuelve', 'guardar_cambia', 'guardar_vuelve', 'despues'):
                bien_, info = o.get(q, (False, 'no se llegó'))
                ok(R, f'{k}_{q}', bien_, info)
            bien_, info = o.get('sin_desborde_ajustes', (True, None))
            ok(R, f'{k}_sin_desborde_ajustes', bien_, info)
            if o.get('guardar_cambia', (False,))[0]:
                Dh2, hx2 = await leer_hoy(pg, lang, cur)
                ok(R, f'{k}_hoy_despues', Dh2 is not None and Dh2 == D - r['S'], {'hoy': hx2, 'esperado': A.din(D - r['S'], cur)})
                if F.get('hoy') is not None:
                    ok(R, f'{k}_hoy_tabla', hx2 and norm(hx2.get('num')) == A.din(F['hoy'], cur), {'hoy': hx2, 'tabla': A.din(F['hoy'], cur)})
            else:
                ok(R, f'{k}_hoy_despues', False, 'no se guardó')
                if F.get('hoy') is not None:
                    ok(R, f'{k}_hoy_tabla', False, 'no se guardó')
        elif flujo and r['caso'] == 'sugiere':
            ok(R, f'{k}_btn_abre', False, 'no abrió la hoja de ahorro')
    except Exception as ex:
        ok(R, f'{k}_sin_excepcion', False, (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:300])
    finally:
        ok(R, f'{k}_sin_errores', not errs, errs[:3])
        R['errores'] += errs[:3]
        await ctx.close()


def los_combos():
    return list(combos(var='SUG7_COMBOS', temas=TEMAS, tamanos=TAMANOS))


async def pago_de_mas(pg, lang):
    """small: «Ya pagué» de ₡30,000 a Mueblería (s2), cuya fila de noviembre ya está pagada (₡32,000 el 5 nov). Devuelve True si quedó anotado."""
    n0 = await pg.evaluate("()=>S.payments.length")
    await pg.evaluate("()=>shPay('s2')"); await esperar(pg, 600)
    await pg.fill('#pTotal', '30000'); await esperar(pg, 200)
    await pg.click('#sheet [data-action=pay-confirm]'); await esperar(pg, 1200)
    for _ in range(3):   # lo que salga después (la pregunta de las horas, un logro): se cierra tocando afuera
        if await pg.evaluate("()=>{const x=document.getElementById('confirm');return !!x&&x.classList.contains('open')}"):
            await pg.click('#confirmNo'); await esperar(pg, 500)
    await A.cerrar_todo(pg)
    p = await pg.evaluate("(n)=>S.payments.slice(n)", n0)
    return len(p) == 1 and p[0]['debt'] == 's2' and round(p[0]['total']) == 30000 and p[0]['date'] == '2026-11-06' and not p[0].get('extra')


async def anotar_otros(pg, lang, monto_=60000):
    """Tu plata › «Anotar a mano» › ₡60,000 sin elegir grupo (va a «Otros») › «Anotar», sin el PRO. True si quedó anotado."""
    await A.cerrar_todo(pg)
    await ir(pg, 'savings')
    if not await pg.evaluate("()=>!!document.querySelector('#view [data-action=pf-hand]')"):
        return False
    await pg.evaluate("()=>document.querySelector('#view [data-action=pf-hand]').click()"); await esperar(pg, 700)   # en la v8 la fila está escondida (6v8.1 fila 26: se llega por «Anotar» de la barra)
    await pg.fill('#pfAmt', str(monto_)); await esperar(pg, 200)
    await pg.click('#sheet [data-action=pf-hand-add]'); await esperar(pg, 900)
    await A.cerrar_todo(pg)
    g = await pg.evaluate("()=>(S.pro&&S.pro.g||[]).map(x=>({a:x.a,k:x.k,d:x.d}))")
    # 20 nov (spec 6v8.45, sin PRO): el PRO está siempre prendido; sin grupos la cuenta es la misma (6ad.2, invariante), así que ya no se pide «sin el PRO».
    return g == [{'a': monto_, 'k': 'otros', 'd': '2026-11-06'}]


def hacer_fijo(nombre):
    F = FIJOS[nombre]

    async def caso(b):
        R = {'errores': []}
        r = sugerencia(F['e'], F['f'], F.get('mr', F['m']), F['D'], '₡', HOY, ess=round(F['e']), m_raw=F['m'])
        ok(R, f'ref_tabla_{nombre}', ref_igual_tabla(r, F), {'ref': r, 'tabla': tabla_como_ref(F)})
        for W, H, tema, lang in los_combos():
            await uno_fijo(b, R, nombre, F, W, H, tema, lang, ajuste_pg={'small30': pago_de_mas, 'small60': anotar_otros}.get(nombre))
        return R
    return caso


def caso_mesames():
    async def caso(b):
        R = {'errores': []}
        for W, H, tema, lang in los_combos():
            for k in range(MESES):
                y, mo = 2026 + (10 + k) // 12, (10 + k) % 12 + 1
                f = 40000 + 51000 * k
                F = dict(demo='small', e=480000, f=f, m=50999, D=103333, S=51000, ve=('cah_sug1', '?', '?'),
                         ajuste=f'S.fund.balance={f};S.fund.monthly=50999;')
                r = sugerencia(480000, f, 50999, 103333, '₡', (y, mo))
                ok(R, f'ref_tabla_mes{k + 1}', r['caso'] == 'sugiere' and r['S'] == 51000, r)
                # el flujo del botón ya se prueba en small; aquí, solo que se ve el mismo monto (contra la tabla) y la fecha de la referencia
                await uno_fijo(b, R, f'mes{k + 1}', F, W, H, tema, lang, reloj=f'{y}-{mo:02d}-06T10:00:00-06:00', hoy=(y, mo), flujo=False)
        return R
    return caso


# ---------------------------------------------------------------- al azar
MONEDAS = ['₡'] * 11 + ['$'] * 3 + ['€'] * 2 + ['£'] * 2 + ['MX$'] * 2
TIPOS = ['sug'] * 30 + ['larga'] * 8 + ['neg'] * 4 + ['sinbasico'] * 3 + ['tres'] * 5 + ['m_igual'] * 6 + ['m_menos1'] * 6 + ['borde'] * 8 + \
        ['chico'] * 4 + ['sindeudas'] * 6 + ['otros'] * 10 + ['pasado'] * 3 + ['m_cent4'] * 4 + ['m_cent6'] * 4 + ['e_cent'] * 5


def azar_estado(rng, lang, tema):
    cur = rng.choice(MONEDAS)
    U = 1000 if cur == '₡' else 1
    k = 1 if cur == '₡' else 1 / 500
    tipo = rng.choice(TIPOS)
    dec = (lambda v: round(v, 2)) if (cur != '₡' and rng.random() < 0.5) else (lambda v: float(round(v)))
    e = dec(rng.uniform(150000, 1500000) * k) if tipo != 'sinbasico' else 0
    if tipo == 'e_cent':   # lo básico con céntimos justo en un múltiplo de 6·U: B cambia si se usa el crudo en vez del que se ve
        e = rng.randint(25, 250) * 6 * U + rng.choice([0.4, 0.5, 0.6, -0.4, -0.5])
    pasos = [e * 12 / 52, e, 2 * e, 3 * e]
    if tipo == 'tres':
        f = rng.choice([3 * e, 3 * e - 0.004, 3 * e + rng.uniform(0, e)])
    elif tipo == 'borde':
        f = rng.choice(pasos) - rng.choice([0.004, 0.006, 0, 0.5, 1.0])
    else:
        i = rng.randrange(4)
        lo = 0 if i == 0 else pasos[i - 1]
        f = rng.choice([0.0, rng.uniform(lo, pasos[i])]) if e > 0 else rng.uniform(0, 100000 * k)
    f = max(0.0, round(f, rng.choice([0, 2])) if tipo != 'borde' else round(f, 3))
    if tipo == 'neg':
        Dt = -rng.uniform(1000, 80000) * k
    elif tipo == 'larga':
        Dt = rng.uniform(2, 30) * U
    elif tipo == 'chico':
        Dt = rng.uniform(0, 1.99) * U
    else:
        Dt = rng.uniform(0.05, 1.2) * max(e, 300000 * k)
    debts = []
    if tipo == 'sindeudas':
        debts = [deuda('a1', 'Tarjeta vieja', 'card', 0, round(20000 * k), 10)] if rng.random() < 0.7 else []
    else:
        for j in range(rng.randint(1, 3)):
            bal = round(rng.uniform(0.5, 3) * max(e, 200000 * k))
            debts.append(deuda(f'a{j + 1}', ['Tarjeta', 'Préstamo', 'Mueblería'][j], rng.choice(['card', 'loan']), bal,
                               max(1, round(bal * rng.uniform(0.02, 0.06))), rng.randint(1, 28), apr=rng.choice([0, 18, 24, 30, 36])))
    mins = sum(d['min'] for d in debts)
    budget = mins + round(rng.uniform(0, 0.2) * max(e, 200000 * k)) if debts else round(rng.uniform(0, 0.2) * 300000 * k)
    yearly = [{'id': f'y{j}', 'name': ['Marchamo', 'Regalos'][j], 'amount': round(rng.uniform(10000, 200000) * k), 'month': rng.randint(1, 12)}
              for j in range(rng.randint(0, 2))]
    yrm = sum(round(y['amount'] / 12) for y in yearly)
    live = any(d['balance'] > 0 for d in debts)
    salary = max(1, round(e + (budget if live else 0) + yrm + Dt))
    m = 0 if rng.random() < 0.4 else round(rng.uniform(1, max(1, Dt * 0.6)))
    if tipo == 'sinbasico':
        salary = max(1, round(rng.uniform(300000, 900000) * k))
    est_ = estado(debts, salary=salary, essentials=e, budget=budget, cur=cur, payday=rng.randint(1, 31),
                  fund={'balance': f, 'monthly': m}, yearly=yearly, lang=lang, theme=tema, tips=TIPS)
    gastos = []
    if tipo == 'otros':     # anotado en «Otros» sin el PRO («Anotar a mano»): Hoy lo resta (6bz.7, corrección de la Revisión)
        gastos = [(max(1, round(rng.uniform(0.02, 0.5) * max(Dt, 20000 * k))), 'otros') for _ in range(rng.randint(1, 3))]
    elif tipo == 'pasado':  # gastado en un grupo más que todo lo básico: «lo que te pasaste de lo básico»
        gastos = [(round(e + rng.uniform(1000, 60000) * k), 'comida')]
    return tipo, est_, gastos


def caso_azar():
    async def caso(b):
        R = {'errores': []}
        N = int(os.environ.get('SUG7_N', '60'))
        rng = random.Random(int(os.environ.get('SUG7_SEMILLA', '6207')))
        CS = los_combos()
        cuenta = {}
        planes = [(i, CS[i % len(CS)]) for i in range(N)]
        semillas = [rng.random() for _ in range(N)]   # cada estado depende solo de su número, no del orden de las combinaciones
        for ci, (W, H, tema, lang) in enumerate(CS):
            mios = [i for i, cc in planes if cc == (W, H, tema, lang)]
            if not mios:
                continue
            ctx, pg, errs = await abrir(b, W, H, A.base_vacia(lang), tema, lang, reloj=RELOJ)
            try:
                for i in mios:
                    rr = random.Random(semillas[i])
                    tipo, est_, gastos = azar_estado(rr, lang, tema)
                    k = f'azar_{i:03d}_{W}_{tema}_{lang}'
                    try:
                        await poner(pg, est_)
                        if gastos:
                            await pg.evaluate("(g)=>{for(const [v,k] of g)proAdd(v,k,'','mano');save(true)}", gastos)
                            await pg.reload(); await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
                            await esperar(pg, 400)
                        x = await datos(pg)
                        cur = x['cur']
                        if x['e'] > 0:
                            Dh, hx = await leer_hoy(pg, lang, cur)
                            D = None if Dh is None else Dh + x['mr']
                        else:
                            D, hx = 0, 'sin lo básico: Hoy no da número; D no importa (regla 1)'
                        if x['e'] > 0:
                            ok(R, f'control_{k}_D_igual_app', D is not None and abs(D - (x['ln'] + x['mr'])) < 0.5,
                               {'D_hoy': D, 'leftNow+m': x['ln'] + x['mr'], 'hoy': hx})
                        if D is None:
                            ok(R, k, False, {'no se pudo leer D en Hoy': hx, 'tipo': tipo}); continue
                        if tipo in ('m_igual', 'm_menos1', 'm_cent4', 'm_cent6'):   # m en el borde de la regla 8 (D no depende de m)
                            r0 = sugerencia(x['e'], x['f'], 0, D, cur, HOY, ess=x['er'])
                            if r0.get('S', 0) >= 2:
                                m2 = r0['S'] - {'m_igual': 0, 'm_menos1': 1, 'm_cent4': 0.4, 'm_cent6': 0.6}[tipo]   # S − 0,4 se ve S: no sugiere
                                await pg.evaluate("(m)=>{S.fund.monthly=m;save(true)}", m2)
                                await pg.reload(); await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
                                await esperar(pg, 400)
                                x = await datos(pg)
                        r = sugerencia(x['e'], x['f'], x['mr'], D, cur, HOY, ess=x['er'], m_raw=x['m'])
                        cuenta[r['caso']] = cuenta.get(r['caso'], 0) + 1
                        if r['caso'] == 'sugiere':
                            cuenta['con_fecha' if r.get('fecha') else 'sin_fecha'] = cuenta.get('con_fecha' if r.get('fecha') else 'sin_fecha', 0) + 1
                            cuenta[r['linea']] = cuenta.get(r['linea'], 0) + 1
                            cuenta[r['escalon']] = cuenta.get(r['escalon'], 0) + 1
                        cuenta['moneda_' + cur] = cuenta.get('moneda_' + cur, 0) + 1
                        esp = esperado_de(r, lang, cur)
                        malo = {}
                        if not await abrir_ahorrar(pg, lang):
                            malo['hoja'] = 'no abrió la hoja de ahorro'
                        else:
                            v = await leer_sug(pg, lang)
                            mal = comparar(v, esp, lang)
                            if mal:
                                malo['ve'] = mal
                            bien, tops = orden_ok(v, esp)
                            if not bien:
                                malo['orden'] = tops
                            d = await A.desborde(pg, ['#sheet'])
                            if d['n']:
                                malo['desborde'] = d
                            if r['caso'] == 'sugiere' and not mal:
                                o = await boton(pg, lang, r['S'], cur, x['m'], guardar=False)
                                for q, (bq, iq) in o.items():
                                    if not bq:
                                        malo[q] = iq
                        ok(R, k, not malo, {'tipo': tipo, 'e': x['e'], 'f': x['f'], 'm': x['m'], 'D': D, 'cur': cur, 'gastos': gastos, 'ref': r, **malo})
                    except Exception as ex:
                        ok(R, k, False, {'tipo': tipo, 'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:300]})
            finally:
                ok(R, f'azar_{W}_{tema}_{lang}_sin_errores', not errs, errs[:3])
                R['errores'] += errs[:3]
                await ctx.close()
        R['info_azar_cuenta'] = cuenta
        return R
    return caso


CASOS = [(n, hacer_fijo(n)) for n in FIJOS] + [('mesames', caso_mesames()), ('azar', caso_azar())]

if __name__ == '__main__':
    print(json.dumps({'ref': REF_PATH, 'reloj': RELOJ, 'combos': [f'{w}_{t}_{l}' for w, _, t, l in los_combos()]}, ensure_ascii=False))
    asyncio.run(correr(CASOS, 'v6bz/sugerir'))
