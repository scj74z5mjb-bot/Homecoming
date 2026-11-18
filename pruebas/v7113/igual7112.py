"""v7113/igual7112.py · la v7.113 muestra lo mismo que la v7.112 (86723f82), salvo lo aprobado en 6bl. Regresión.

Regla 12: la escribió un agente que no construyó la v7.113, desde el spec (sección 6bl, v7.113), sobre el molde de v7112/igual7111.py.

La referencia es `git show 86723f82:app/index.html`, servida con los archivos de app/ de esa versión (su sw.js, su guia.html, su encuesta.html y
su presupuesto.html). Las dos páginas, en el mismo navegador, con el mismo estado, el mismo reloj y el mismo Math.random. Lo único que puede ser
distinto, y cada cosa se comprueba exacta:
  · APP_V '7.113' y el caché homecoming-v7.113 (sw.js: solo esa palabra; en la hoja shFb la línea «Homecoming 7.113 · 390 × 844 · día|noche»).
  · 6bl.1: del 16 al fin de mes, la cajita #pfQNow. En la referencia se parchea el número con la regla del spec («Lo que te queda» de Tu plata:
    leftNow(), con pfSigned) y después se exige igualdad total. Además, en la página nueva: el número de la cajita es el de la fila «Lo que te
    queda» de Tu plata (#mnTot, el texto que se ve, al colón) y su línea chica sigue el signo; del 1 al 15, 6an.5 (q1' + mín(0, q2')) sin cambio.
  · 6bl.2: el porcentaje del camino (Hoy, Progreso, la hoja shWay) y el «{pct}% pagado» de cada deuda en Deudas. En la referencia, wayPct(),
    debtPaidPct() y la cuenta de shWay se reemplazan por la regla del spec escrita aquí (céntimos enteros con BigInt, hacia abajo, 99 con saldo
    > 0.005, 100 sin saldo, 0 sin deuda de partida) y se exige igualdad total.
  · 6bl.4: la hoja de un gasto anotado (shGasto): en vez de la cajita (#gastoCaj), `.big.pf-big` y `.pf-date` con el mismo monto y la misma
    fecha, justo después del título y en ese orden, cero cajitas; con eso quitado de cada lado, el texto de la hoja es el mismo letra por letra.
  · 6bl.3 (meses de calendario, con la opción A del último mes; sube solo con el sí de Wilmer): la referencia lleva la regla del spec escrita
    aquí: N = m - 1 + sh en Deudas («Terminás todo en unos N meses», con «este mes» y «1 mes» para 0 y 1), el paso 2 de Armá tu plan
    (wz_in y el «en» pasado de wz2_zero y wz2_ends al número), el paso 4 (N = el mes en que queda en cero en la misma cuenta que el paso 5 - 1: planEndQ desde la base del mes y, en el camino viejo, el plan desde los saldos de hoy + 1 si su pago ya está; «en 21 meses» / «en 1 mes» /
    «este mes» con tl_in, wi_months, tl_m1 y tl_now), el paso 5 (con 0 y 1, tlIn: «este mes», «en 1 mes») y «Tus intereses» (mA = m - 1 + sh,
    mB = el más largo de solo el mínimo - 1 y, en el camino viejo, +1 por cada deuda con su pago de este mes ya anotado; int_same con mA > 0). El diccionario cambia exactamente: 4 claves nuevas por idioma (plan_end_now, plan_end_one,
    wz_in_now, wz_in_one) con el texto del spec y wz2_zero, wz2_ends, wz_in y las wz4_why_* con «cero {m}» / «zero {m}»; nada más. Los
    pasos 2, 4 y 5 de Armá tu plan se leen aquí (a 0, 30000 y 600000 de lo de más, los dos caminos). IGUAL7112_MESES=1 (que antes no permitía
    nada) ya no hace falta: la permisión está siempre; el interruptor se deja y no cambia nada.
  · 6bl.5 (netlify.toml, sync.mjs, presupuesto.html): no se ve en la app, no permite nada en pantalla. Solo se revisa que en app/ cambien
    index.html, sw.js y presupuesto.html (que sale) y nada más.
  · el diccionario: ninguna clave nueva ni cambiada (6bl no tiene texto nuevo todavía).
Todo lo demás se compara (como en igual7111):
  números   plan() y simulate() con el otro camino, planEndQ(), minVsPlan(), monthParts(), monthPayments(), freeCash(), leftNow(), proQuin(),
            bgState().G, savSug(), savNext()
  texto     Hoy, Deudas, Tu plata, Progreso y Ajustes enteros; 22 hojas sin argumentos, la de cada deuda (shDebt) y su historial (shHist),
            cada gasto del año, cada gasto anotado (shGasto, 6bl.4), shFund, ¿Y si…?, el pago extra; el CSV y el .ics de recordatorios
  guardado  todo localStorage al cargar, después de abrir las hojas, y después de «Ya pagué» › Anotar y de un pago extra
Estados: fijos (los de igual7111 con gastos anotados en algunos, más seis de la quincena del 16 al fin de mes y casos de 6bl.2: 29 % exacto,
₡300,000 de ₡301,000, el 3,66 % del spec, ₡0.004 y ₡0.006 de saldo) y IGUAL7112_N (300) al azar con semilla fija (IGUAL7112_SEMILLA, 7113), con
gastos anotados al azar. Cualquier otra diferencia, aunque sea ₡1 o una letra, hace fallar la prueba: imprime el estado, qué cambió y la
pantalla.
v7.114 (spec 6bn; puesta al día el 11 nov): la app ya trae el aguinaldo de 6bn, así que la referencia lleva además los parches de 6bn escritos desde
el spec en v7113/igual7113.py (se importan de ahí, no se copian del código de la app): spec 6bn.1, 6bn.5 y 6bn.7 (aguiParts con el tope de «lo que falta»),
spec 6bn.2 (wiNeed: un resto menor que ₡1 cuenta 0), spec 6bn.3 (tocar el paso no pone el año) y spec 6bn.8 b (reemplaza a 6bn.8: del 1 nov al 20 dic el paso del
aguinaldo va después de los urgentes y antes de los demás en «Tus próximos pasos», y Hoy pinta el urgente arriba y el del aguinaldo debajo). El diccionario permite exactamente una clave más por idioma, ing_sug_left («Podés ahorrar» / «You can save», spec 6bn.9).
Nada más se permite: sin el parche de 6bn.8 fallan los estados de noviembre con un paso pendiente (125 de 384 el 11 nov). Los estados de esta prueba no
traen aguinaldo, así que la sugerencia y el control de 6bn.9 no salen aquí: eso lo miden igual7113.py, v7114/aguinaldo.py y v7114/lo_que_sobra.py.
v7.114 entera (puesta al día el 11 nov, con la integración): la app trae además lo aprobado en 6bq, 6bp, 6bo y 6n.8 c. Cada permiso está en
v7114/permitido7114.py con su sección del spec, y se comprueba exacto:
  · la referencia lleva además los parches de spec 6bq.5b 1 (M1: «Tus deudas» solo en lista, sin carrusel ni «Ver todas en lista»), spec 6bq.5b 2 (M2: Hoy con 2
    cajitas) y spec 6bq.2 (L: sin deudas no hay «Tu próximo pago»). Lo de 6bq.5b 3 a 6 (el sol, la caja del consejo, los dibujos) no es texto: no se parchea.
  · de la página nueva se leen aparte y se quitan «¿Te pagan el 30?» (spec 6bo.8 b) y la tarjeta «¿Ya pagaste?» (spec 6bo.1, 6bo.2, 6bo.4 regla 1, 6bo.9).
  · en lo guardado y en los números, el campo `color` de cada deuda (spec 6bp.1 reglas 1 y 5, 6bp.4 punto 1); en la hoja de cada deuda, la fila «Color»
    (spec 6bp.1 regla 6); `dh_zero` con el espacio que no parte (spec 6n.8 c); el día de pago en el borrador de la bienvenida (spec 6bo.8 a punto 5).
  · el diccionario: además de lo de 6bl.3, solo las claves de permitido7114.TEXTOS con el texto del spec. `save_fail` en inglés NO se permite (spec 6bq.1:
    «el inglés va con foto para su sí»): la prueba falla por esa clave hasta que Wilmer la apruebe.
  · APP_V y el caché: '7.113', '7.114' o '7.115' (homecoming-v + APP_V, regla 3 de CLAUDE.md).
  · v7.115 (12 nov): además, la clave `paid_on_m` con el texto del spec 6bt.1; nada más.
  · v7.116 (14 nov): APP_V '7.116' y caché homecoming-v7.116 (regla 3, commit 09759673), y lo de v7116/permitido7116.py, cada permiso con su sección del
    spec: parches de la referencia de 6bx.2, 6bz.2, 6bu.8, 6bw.4, 6bu.9, 6bu.17, 6bu.21 a 6bu.23, 6bv.2 y 6bx.4; `achWait` en lo guardado (6bx.5 c); las claves de 6bu.11,
    6cc.3 y 6bw.4 con el texto del spec. Por 6bx.4, en la bienvenida Ajustes no abre: el control cuenta «nada» (bienvenida_ajustes_nada) y Contanos no se
    alcanza desde ahí (contanos_6bx4). IGUAL116_SIN=parche deja uno fuera (la prueba tiene que fallar).
    · spec 6bu.9 con 116-Q56, 116-Q57 y 116-Q58 (16 nov, permitido7116 F): el renglón «Con ese monto pagás todas tus deudas de una vez.» del paso 2 ya no se
      compara con la referencia (que sigue con la regla de 116-Q12): se quita de las dos y se comprueba en la pantalla de la nueva, como bu_todo t16: sale si
      y solo si el campo se cambió, hay algo que pagar (con ₡0 no queda todo en cero, 116-Q58) y con S.budget = piso(mínimos + lo de más) Tu plan dice
      «Terminás todo este mes.» y cada fila no quitada de #splitCard queda en cero, está pagada o no tiene saldo. aviso_p2 cuenta cada caso.
  · spec 6bs (N3, N4 y N5; puesta al día el 12 nov): las compras a cuotas de tres clases, y nada más (permitido7114, F): 'medias' (un mes pagado a medias:
    «faltan N», «termina en», el orden de «Tus cuotas», la línea de «Cambiar», la tarjeta de Hoy y el .ics), 'exacto' (el mes pagado exacto al céntimo sin
    que la fila cuente como pagada: «termina en», la etiqueta del campo, la tarjeta de Hoy y el .ics) y 'corto' (el último pago dice otro monto que la
    cuota: solo el archivo .ics). En la página nueva cada número se comprueba contra v7114/ref_6bs.py (la cuenta del spec); esos trozos se tapan en
    copias de las dos lecturas y el resto se compara entero. Medido el 12 nov: 192 estados de 384 se ven distintos de la v7.112 y los 192 caen en esas
    clases (176 solo en el .ics). Un estado sin compras en esas clases no tapa nada.
Control: contra la referencia SIN los parches de 6bl.1 y 6bl.2 (con los de 6bq), algún estado tiene que dar distinto en la cajita y algún otro en el camino o
en Deudas; y contra la referencia SIN los parches de 6bq (uno de cada IGUAL7112_CTRL6BQ), Deudas y Hoy tienen que dar distinto. Si no, la permisión no se
estaría probando.

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7113/igual7112.py                                   (../app contra la v7.112)
  IGUAL7112_N=60 python v7113/igual7112.py                    (menos estados al azar)
JSON de resumen al final y assert. Solo Chromium; no comprobado en iPhone ni en WebKit.
"""
import asyncio, copy, functools, json, os, random, re, shutil, socket, subprocess, sys, tempfile, threading
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v7114'))
import permitido7114 as P  # noqa: E402  (lo aprobado en 6bq, 6bp, 6bo y 6n.8 c, con su sección del spec)
sys.path.insert(0, os.path.join(AQUI, '..', 'v7116'))
import permitido7116 as Q  # noqa: E402  (lo aprobado en la v7.116, con su sección del spec)
REPO = os.path.abspath(os.path.join(AQUI, '..', '..'))
_h = os.environ.get('IGUAL7112_HTML') or os.environ.get('APP') or os.path.join(REPO, 'app', 'index.html')
HTML = os.path.join(_h, 'index.html') if os.path.isdir(_h) else os.path.abspath(_h)
REF = '86723f82'   # la v7.112
_CH = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
CHROME = os.environ.get('CHROME') or (_CH if os.path.exists(_CH) else None)
KEY = 'homecoming.v7.proto'
SEMILLA = int(os.environ.get('IGUAL7112_SEMILLA', '7113'))
N = int(os.environ.get('IGUAL7112_N', '300'))
ACC = int(os.environ.get('IGUAL7112_ACC', '10'))
CTRL6BQ = int(os.environ.get('IGUAL7112_CTRL6BQ', '10'))   # el control contra la referencia sin los parches de 6bq: uno de cada CTRL6BQ
CTRL = int(os.environ.get('IGUAL7112_CTRL', '3'))   # el control contra la referencia sin parches se corre en todos los fijos y en uno de cada CTRL
MESES = os.environ.get('IGUAL7112_MESES') == '1'   # 6bl.3 ya está construido: la permisión está siempre (ver el docstring)
DIAS = ['2026-10-28', '2026-10-01', '2026-10-31', '2026-10-15', '2026-11-06', '2026-11-07', '2026-11-13', '2026-10-16', '2026-10-20']
ERRS, TMP = [], []
FRASE = re.compile(r'(?:Terminás todo[^.]*\.|Everything is paid[^.]*\.)')
APP_V_REF = '7.112'
_m = re.search(r"APP_V='([0-9.]+)'", open(HTML, encoding='utf-8').read())
APP_V = _m.group(1) if _m and _m.group(1) in ('7.113', '7.114', '7.115', '7.116') else '7.113'   # la app puede ser la 7.113 a la 7.116 (regla 3: cada versión sube el caché; 7.116: commit 09759673); otra versión falla
# Puesta al día (12 nov) · v7.115: regla 3 de CLAUDE.md (APP_V 7.115 y caché homecoming-v7.115, commit ec800975) y spec 6bt.1 (V-1): la única clave nueva del
# diccionario es `paid_on_m`, con el texto del spec en los dos idiomas. Nada más se permite: una fila pagada que diga el mes («pagado el 15 nov.») sigue haciendo
# fallar la prueba si un estado la muestra. FALLAS=archivo guarda todos los estados distintos (la salida trae solo 12).
P.TEXTOS = dict(P.TEXTOS, paid_on_m=('pagado el {day} {month}', 'paid on {month} {day}', '6bt.1'))
P.TEXTOS = dict(P.TEXTOS, **Q.TEXTOS)   # v7.116 · spec 6bu.11, 6cc.3 (116-Q53) y 6bw.4: las claves nuevas o cambiadas, con el texto del spec

# ---------------------------------------------------------------- lo que dice el spec (se escribe aquí desde 6bl, no se copia del código)
# 6bl.1: del 16 al fin de mes el número de la cajita es leftNow() ('Lo que te queda' de Tu plata); del 1 al 15 queda q1' + mín(0, q2')
P1_VIEJO = "const v=Q.h===1?Q.q1p+Math.min(0,Q.q2p):Q.q2p+Math.min(0,Q.q1p);"
P1_SPEC = "const v=Q.h===1?Q.q1p+Math.min(0,Q.q2p):leftNow(); /* igual7112: 6bl.1 desde el spec */"
# 6bl.2: céntimos enteros, hacia abajo; 0 sin deuda de partida; 100 sin saldo de más de 0.005; 99 como tope con saldo
P2A_VIEJO = "function wayPct(){const paid=principalPaid(),start=startingDebt();return start>0?paid/start*100:0;}"
P2A_SPEC = ("function igPct(p,tt){const P=BigInt(Math.round(p*100)),T=BigInt(Math.round(tt*100));if(T<=0n)return 0;const q=P*100n/T;"
            "return Number(P<0n&&q*T!==P*100n?q-1n:q);}"
            "function wayPct(){const start=startingDebt();if(!(start>0))return 0;if(!S.debts.some(d=>d.balance>.005))return 100;"
            "return Math.min(99,igPct(principalPaid(),start));} /* igual7112: 6bl.2 desde el spec */")
P2B_VIEJO = "return tt>0?Math.min(99,Math.floor(p/tt*100)):0;}"
P2B_SPEC = "return tt>0?Math.min(99,igPct(p,tt)):0;}"
P2C_VIEJO = "pct=start>0?paid/start*100:0;"
P2C_SPEC = "pct=wayPct();"
# 6bl.3: N = m - 1 + sh. Deudas, monthsLabel, wizWhy, paso 5 y Tus intereses
M1_VIEJO = "parts.push(t('plan_end_about',{n:planEndQ(S.debts,S.budget,S.method,P,monthPayments()).m}));"
M1_SPEC = ("{const Qe=planEndQ(S.debts,S.budget,S.method,P,monthPayments()),ne=Qe.m-1+(Qe.sh||0);"
           "parts.push(t(ne===0?'plan_end_now':ne===1?'plan_end_one':'plan_end_about',{n:ne}));}")
M2_VIEJO = "return t('wz_in',{n:m,date:t('date_my',{month:monthName(d.getMonth()),year:d.getFullYear()})});}"
M2_SPEC = ("const n=Math.max(0,m-1+sh) /* el spec no dice nada de m=0 (sin nada que pagar: la fecha cae antes de este mes); un N negativo no se lee, se toma 0 */;return t(n===0?'wz_in_now':n===1?'wz_in_one':'wz_in',{n,date:t('date_my',{month:monthName(d.getMonth()),year:d.getFullYear()})});}"
           "function igMes(pick,me,R){const W=wizAll(),mp=R.ok?wizMP(W,wiz.budget,pick):null,e=planEndQ(W,wiz.budget,pick,R,mp,{to:wizTo()}),"
           "p=e.q?e.R.payoff[me.id]:R.payoff[me.id];if(!(p>0))return t('tl_in',{time:t('wi_months',{n:'?'})});"
           "const n=p-1+(e.q?0:(monthDone(me,mp)?1:0));"
           "return n===0?t('tl_now'):n===1?t('tl_in',{time:t('tl_m1',{n:1})}):t('tl_in',{time:t('wi_months',{n})});}"
           "function igFin(n){return n<=1?tlIn(Math.max(0,n)):t('wz5_k_end_in',{n});} /* igual7112: 6bl.3 desde el spec */")
M3_VIEJO = "m=t('wi_months',{n:R.payoff[me.id]||'?'}),K=k=>"
M3_SPEC = "m=igMes(pick,me,R),K=k=>"
M4_VIEJO = "${t('wz5_k_end_in',{n:e5.m})}"
M4_SPEC = "${igFin(e5.m-1+(e5.sh||0))}"
M5_VIEJO = "mA:Q.m,mB:M,"
M5_SPEC = "mA:Math.max(0,Q.m-1+(Q.sh||0)),mB:M,"
M5B_VIEJO = "I=cents(I+r.interest);M=Math.max(M,r.months);});"
# 6bl.3 punto 5: el más largo de los planes de solo el mínimo, menos 1; con la fecha por el camino viejo, cada deuda con su corrimiento (+1 si su pago de este mes ya está)
M5B_SPEC = "I=cents(I+r.interest);M=Math.max(M,r.months-1+(Q.q?0:(monthDone(d,mp)?1:0)));});"
M6_VIEJO = "V.save===0&&V.mA>1&&V.later"
M6_SPEC = "V.save===0&&V.mA>0&&V.later"
# el diccionario de 6bl.3 (textos del spec)
NUEVAS = {'es': {'plan_end_now': 'Terminás todo este mes.', 'plan_end_one': 'Terminás todo en 1 mes.', 'wz_in_now': 'este mes ({date})', 'wz_in_one': 'en 1 mes ({date})'},
          'en': {'plan_end_now': 'Everything is paid this month.', 'plan_end_one': 'Everything is paid in 1 month.', 'wz_in_now': 'this month ({date})', 'wz_in_one': 'in 1 month ({date})'}}
CAMBIA_EN_ES = [('wz2_zero:"Pagando {mins} al mes, terminás en {m}."', 'wz2_zero:"Pagando {mins} al mes, terminás {m}."'),
                ('wz2_ends:"Con eso terminás en {m}."', 'wz2_ends:"Con eso terminás {m}."'),
                ('wz_in:"{n} meses ({date})",', 'wz_in:"en {n} meses ({date})", wz_in_one:"%s", wz_in_now:"%s",' % (NUEVAS['es']['wz_in_one'], NUEVAS['es']['wz_in_now'])),
                ('plan_end_about:"Terminás todo en unos {n} meses.",', 'plan_end_about:"Terminás todo en unos {n} meses.", plan_end_one:"%s", plan_end_now:"%s",' % (NUEVAS['es']['plan_end_one'], NUEVAS['es']['plan_end_now']))]
CAMBIA_EN_EN = [('wz2_zero:"Paying {mins} a month, you finish in {m}."', 'wz2_zero:"Paying {mins} a month, you finish {m}."'),
                ('wz2_ends:"With that you finish in {m}."', 'wz2_ends:"With that you finish {m}."'),
                ('wz_in:"{n} months ({date})",', 'wz_in:"in {n} months ({date})", wz_in_one:"%s", wz_in_now:"%s",' % (NUEVAS['en']['wz_in_one'], NUEVAS['en']['wz_in_now'])),
                ('plan_end_about:"Everything is paid in about {n} months.",', 'plan_end_about:"Everything is paid in about {n} months.", plan_end_one:"%s", plan_end_now:"%s",' % (NUEVAS['en']['plan_end_one'], NUEVAS['en']['plan_end_now']))]


def git(*a):
    return subprocess.run(['git', '-C', REPO, *a], capture_output=True, check=True).stdout


def arbol(ref, ruta):
    """{nombre: (tipo, hash)} de un directorio en un commit"""
    out = {}
    for ln in git('ls-tree', ref, ruta.rstrip('/') + '/').decode().splitlines():
        meta, nombre = ln.split('\t', 1)
        _, tipo, h = meta.split()
        out[os.path.basename(nombre)] = (tipo, h)
    return out


def armar_ref(dest, ruta='app'):
    """Copia app/ de la v7.112 en dest: lo que es igual en HEAD se enlaza, lo distinto (index.html, sw.js, presupuesto.html) se escribe"""
    viejo, nuevo = arbol(REF, ruta), arbol('HEAD', ruta)
    os.makedirs(dest, exist_ok=True)
    for n, (tp, h) in viejo.items():
        src = os.path.join(REPO, ruta, n)
        if nuevo.get(n) == (tp, h) and os.path.exists(src):
            os.symlink(src, os.path.join(dest, n))
        elif tp == 'tree':
            armar_ref(os.path.join(dest, n), ruta + '/' + n)
        else:
            open(os.path.join(dest, n), 'wb').write(git('show', f'{REF}:{ruta}/{n}'))

# v7.114 · spec 6bn (6bn.1, .2, .3, .5, .7, .8 y la clave de 6bn.9): los parches del spec que igual7113.py le pone a la v7.113 valen igual para la v7.112
# (el código de esas funciones es el mismo; se comprueba abajo que cada trozo está una sola vez)
import sys as _sys
_sys.path.insert(0, AQUI)
from igual7113 import (G_VIEJO_INICIO, G_SPEC, W_VIEJO, W_SPEC, S_VIEJO, S_SPEC, H_VIEJO, H_SPEC, T_VIEJO, T_SPEC, NUEVAS as NUEVAS_6BN)  # noqa: E402
assert NUEVAS_6BN == {'es': {'ing_sug_left': 'Podés ahorrar'}, 'en': {'ing_sug_left': 'You can save'}}   # el texto del spec 6bn.9, escrito aquí


def servir(html_bytes, ref):
    d = tempfile.mkdtemp(prefix='igual7112-'); TMP.append(d)
    if ref:
        armar_ref(d)
    else:
        app = os.path.join(REPO, 'app')
        for n in os.listdir(app):
            if n != 'index.html':
                os.symlink(os.path.join(app, n), os.path.join(d, n))
    p = os.path.join(d, 'index.html')
    if os.path.islink(p): os.unlink(p)
    open(p, 'wb').write(html_bytes)

    class H(SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    s = socket.socket(); s.bind(('127.0.0.1', 0)); port = s.getsockname()[1]; s.close()
    srv = ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=d))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{port}'


# ---------------------------------------------------------------- estados
def deuda(i, nm, tp, b, mn, due, apr=0, **k):
    d = {'id': i, 'onb': False, 'name': nm, 'type': tp, 'balance': b, 'apr': 0 if tp == 'cuotas' else apr, 'min': mn, 'due': due, 'ins': 0}
    d.update(k); return d


def pago(i, debt, date, total, **k):
    p = {'id': i, 'debt': debt, 'date': date, 'total': total, 'interest': 0, 'ins': 0}
    p.update(k); return p


def gasto(i, d, a, k='comida', m='', src='mano'):
    return {'id': i, 'd': d, 'a': a, 'k': k, 'g': 'q' if k == 'otros' else 'b', 'm': m, 'src': src}


def base(debts, pays, budget, lang='es', **k):
    e = {'lang': lang, 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': 'Ana', 'nameAsked': True, 'salary': 900000, 'hours': 173,
         'essentials': 400000, 'payday': 30, 'budget': budget, 'method': 'snowball', 'planDone': True, 'debts': debts,
         'fund': {'balance': 80000, 'monthly': 50000}, 'yearly': [], 'payments': pays, 'toured': True,
         'tips': {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True},
         'pro': {'on': False, 'g': [], 'q': {'on': False, 'a': 0}}}
    e.update(k); return e


# 6bl.2: lo que dice el spec para cada caso: (camino, {deuda: «% pagado»})
CAMINO_ESP = {}
MESES_ESP = {}   # 6bl.3: lo que dice el spec para los planes de un solo caso: (idioma, N)


def fijos():
    """(nombre, estado, día, con céntimos, enorme). Un estado que es texto es un ejemplo de la app: 'demo:<k>:<lang>'."""
    c2 = lambda a, b: [deuda('d2', 'Celular', 'cuotas', 1000, a, 5, n=10), deuda('d3', 'Tele', 'cuotas', 2000, b, 10, n=10)]
    T = '2026-10-28'
    pro_q = {'on': True, 'g': [], 'q': {'on': True, 'a': 400000}}
    t1 = deuda('t', 'Tarjeta', 'card', 300000, 15000, 20, 30)
    F = [
        ('spec_a_medias', base(c2(100.50, 200.50), [pago('k1', 'd2', '2026-10-05', 100.50), pago('k2', 'd3', '2026-10-06', 50.50)], 301, pro=pro_q), T, True),
        ('spec_todo_pagado', base(c2(100.50, 200.50), [pago('k1', 'd2', '2026-10-05', 100.50), pago('k2', 'd3', '2026-10-06', 50.50),
                                                       pago('k3', 'd3', '2026-10-20', 150)], 301), T, True),
        ('dos_cuotas_pagadas', base(c2(100.50, 200.50), [pago('k1', 'd2', '2026-10-05', 100.50), pago('k2', 'd3', '2026-10-06', 200.50)], 301, lang='en'), T, True),
        ('tres_cuotas_049', base([deuda(i, i.upper(), 'cuotas', 9000, 1000.49, 5 + k, n=9) for k, i in enumerate('abc')],
                                 [pago('k' + i, i, '2026-10-0' + str(5 + k), 1000.49) for k, i in enumerate('abc')], 3002), T, True),
        ('cuota_19732_32', base([deuda('d1', 'Tarjeta', 'card', 128.15, 109, 12, 30), deuda('d2', 'Cuota', 'cuotas', 276, 19732.32, 14, n=3)],
                                [pago('k1', 'd2', '2026-10-14', 19732.32), pago('k2', 'd1', '2026-10-12', 2493.15)], 19842), T, True),
        ('csv_ruido', base([deuda('d1', 'Préstamo', 'loan', 900000, 67089.25, 3, 24, ins=4500)],
                           [pago('k1', 'd1', '2026-10-03', 67089.25, interest=26250.12, ins=4500)], 67089.25 + 4500), T, True),
        ('sin_centimos_a_medias', base(c2(100, 200), [pago('k1', 'd2', '2026-10-05', 100), pago('k2', 'd3', '2026-10-06', 50)], 300, pro=pro_q), T, False),
        ('sin_centimos_todo', base(c2(100, 200), [pago('k1', 'd2', '2026-10-05', 100), pago('k2', 'd3', '2026-10-06', 200)], 300), T, False),
        ('hipoteca_23', base([deuda('h', 'Hipoteca', 'loan', 30000000, 260000, 1, 8.5, ins=15000)], [], 275000), T, False),
        ('no_baja', base([deuda('t', 'Tarjeta', 'card', 2000000, 5000, 10, 51.51)], [], 5000), T, False),
        ('sin_deudas_ni_pagos', base([], [], 0, fund={'balance': 0, 'monthly': 0}), T, False),
        ('solo_pagos_de_quitada', base([], [pago('k1', 'dx', '2026-10-05', 25000, interest=4000, name='Tarjeta vieja')], 0), T, False),
        ('dia_tip37', base([t1], [pago('k1', 't', '2026-11-03', 15000, interest=7500)], 40000, fund={'balance': 0, 'monthly': 0}), '2026-11-13', False),
        ('ahorro_done', base([t1], [], 40000, fund={'balance': 1200000, 'monthly': 50000}), '2026-11-07', False),
        ('ahorro_ok', base([t1], [], 40000, fund={'balance': 80000, 'monthly': 100000}), '2026-11-07', False),
        ('ahorro_no', base([t1], [], 40000, salary=300000, fund={'balance': 0, 'monthly': 0}), '2026-11-07', False),
        ('ahorro_no_en', base([t1], [], 40000, lang='en', salary=300000, fund={'balance': 0, 'monthly': 0}), '2026-11-07', False),
        ('ahorro_sin_basico', base([t1], [], 40000, essentials=0), '2026-11-07', False),
        ('noche_dolares', base([deuda('t', 'Card', 'card', 3000.5, 120.25, 20, 30)], [pago('k1', 't', '2026-11-02', 120.25, interest=60.1)], 300,
                               lang='en', theme='dark', cur='$', salary=2500, essentials=1200, fund={'balance': 100, 'monthly': 50}), '2026-11-07', True),
        ('bienvenida', base([], [], 0, onboarded=False, planDone=False, toured=False, name='', nameAsked=False, fund={'balance': 0, 'monthly': 0}), '2026-11-07', False),
        ('enorme_min_1e21', base([deuda('e', 'Enorme', 'card', 1e22, 1e21, 10, 30)], [], 1e21), T, False),
        ('enorme_saldo_2e15', base([deuda('e', 'Enorme', 'loan', 2e15 + .5, 5e12 + .25, 10, 12), t1], [pago('k1', 'e', '2026-10-10', 5e12 + .25)], 5e12 + 15000.25), T, True),
        ('enorme_salario', base([t1], [], 40000, salary=1e16, essentials=3e15, fund={'balance': 1e15, 'monthly': 2e15}), T, False),
        ('casi_1e15', base([deuda('e', 'Casi', 'loan', 999999999999999.5, 1e12 + .5, 10, 12)], [pago('k1', 'e', '2026-10-10', 1e12 + .5)], 1e12 + .5), T, True),
    ]
    # 6bl.4: gastos anotados (la hoja de cada uno)
    G3 = [gasto('ga1', '2026-11-03', 18750, 'comida', 'Súper'), gasto('ga2', '2026-11-05', 4200, 'pasajes', 'Uber'), gasto('ga3', '2026-11-06', 1500, 'otros')]
    F += [
        ('gastos_basicos', base([t1], [], 40000, pro={'on': True, 'g': G3, 'q': {'on': False, 'a': 0}}), '2026-11-07', False),
        ('gastos_noche_en', base([t1], [], 40000, lang='en', theme='dark', pro={'on': True, 'g': [gasto('gb1', '2026-11-04', 99999999, 'casa', 'Maxi <b>Pali</b> & "más"'),
                                                                                              gasto('gb2', '2026-11-05', 1, 'gustos', 'x' * 60),
                                                                                              gasto('gb3', '2026-11-06', 250000, 'familia')], 'q': {'on': False, 'a': 0}}),
         '2026-11-07', False),
        ('gastos_largos', base([t1], [], 40000, pro={'on': True, 'g': [gasto('gc1', '2026-10-28', 2500000, 'casa', 'Alquiler del apartamento de la montaña'),
                                                                    gasto('gc2', '2026-10-02', 800, 'comida', 'Café')], 'q': {'on': True, 'a': 400000}}), '2026-10-28', False),
    ]
    # 6bl.1: la cajita de la quincena, del 16 al fin de mes (y del 1 al 15, que no cambia)
    t5 = deuda('t5', 'Tarjeta', 'card', 2000000, 120000, 5, 30)     # vence del 1 al 15
    t20 = deuda('t20', 'Tarjeta', 'card', 2000000, 120000, 20, 30)  # vence del 16 al fin
    gq = [gasto('gq1', '2026-10-17', 30000, 'otros'), gasto('gq2', '2026-10-20', 12000, 'comida', 'Súper')]
    for dia in ('2026-10-16', '2026-10-20', '2026-10-31'):
        F.append((f'quin_1sobra_2corta_{dia[-2:]}', base([t20], [], 120000, essentials=400000, fund={'balance': 0, 'monthly': 400000},
                                                       pro={'on': True, 'g': [], 'q': {'on': True, 'a': 400000}}), dia, False))
        F.append((f'quin_ambas_cortas_{dia[-2:]}', base([t5, t20], [], 240000, essentials=400000, fund={'balance': 0, 'monthly': 600000},
                                                      pro={'on': True, 'g': gq, 'q': {'on': True, 'a': 250000}}), dia, False))
        F.append((f'quin_1corta_2sobra_{dia[-2:]}', base([t5], [], 120000, essentials=400000, fund={'balance': 0, 'monthly': 0},
                                                       pro={'on': True, 'g': gq, 'q': {'on': True, 'a': 300000}}), dia, False))
        F.append((f'quin_ambas_sobran_{dia[-2:]}', base([t20], [], 120000, essentials=400000, fund={'balance': 0, 'monthly': 20000},
                                                      pro={'on': True, 'g': gq, 'q': {'on': True, 'a': 450000}}), dia, False))
    F.append(('quin_en_1sobra_2corta_20', base([t20], [], 120000, lang='en', fund={'balance': 0, 'monthly': 400000},
                                             pro={'on': True, 'g': gq, 'q': {'on': True, 'a': 400000}}), '2026-10-20', False))
    for dia in ('2026-10-01', '2026-10-10', '2026-10-15'):
        F.append((f'quin_h1_{dia[-2:]}', base([t5, t20], [], 240000, fund={'balance': 0, 'monthly': 600000},
                                            pro={'on': True, 'g': gq[:1] if dia == '2026-10-15' else [], 'q': {'on': True, 'a': 250000}}), dia, False))
    # 6bl.2: el porcentaje del camino y el de cada deuda (el spec lo da exacto para estos seis casos)
    D = '2026-11-07'
    cam = [('w1_300mil_de_301mil', deuda('d1', 'Tarjeta', 'card', 1000, 1000, 10, 0), 300000, 99, 99),
           ('w2_medio_por_ciento', deuda('d1', 'Tarjeta', 'card', 99500, 1000, 10, 0), 500, 0, 0),
           ('w3_queda_0004', deuda('d1', 'Tarjeta', 'card', 0.004, 1000, 10, 0), 1000, 100, 100),
           ('w4_queda_0006', deuda('d1', 'Tarjeta', 'card', 0.006, 1000, 10, 0), 1000, 99, 99),
           ('w5_366_por_ciento', deuda('d1', 'Tarjeta', 'card', 5000000, 100000, 10, 36), 190000, 3, 3),
           ('w6_290_de_1000', deuda('d1', 'Tarjeta', 'card', 710, 100, 10, 0), 290, 29, 29)]
    for nm, d, pagado, esp_c, esp_d in cam:
        F.append((nm, base([d], [pago('k1', 'd1', '2026-11-03', pagado)], d['min'] + 190000 if nm.startswith('w5') else d['min'], fund={'balance': 0, 'monthly': 0}), D, True))
        CAMINO_ESP[nm] = (esp_c, {'d1': esp_d})
    # 6bl.3: planes que terminan este mes, el mes que viene, en 12, en 13 y en 21 meses (una tarjeta sin interés, solo el mínimo), con el pago de este mes
    # anotado y sin anotar. Terminás = mes de hoy + (meses - 1); N esperado = meses - 1 (el pago de este mes no mueve la fecha)
    for lg in ('es', 'en'):
        for meses in (1, 2, 12, 13, 21):
            d = deuda('d1', 'Tarjeta', 'card', 10000 * meses - (2000 if meses == 1 else 0), 10000, 10, 0)
            F.append((f'meses_{meses}_sin_anotar_{lg}', base([d], [], 10000, lang=lg, fund={'balance': 0, 'monthly': 0}), D, False))
            MESES_ESP[f'meses_{meses}_sin_anotar_{lg}'] = (lg, meses - 1)
            if meses > 1:
                d2 = dict(d, balance=d['balance'] - 10000)
                F.append((f'meses_{meses}_anotado_{lg}', base([d2], [pago('k1', 'd1', '2026-11-03', 10000)], 10000, lang=lg, fund={'balance': 0, 'monthly': 0}), D, False))
                MESES_ESP[f'meses_{meses}_anotado_{lg}'] = (lg, meses - 1)
    F.append(('meses_tres_deudas_snowball', base([deuda('a', 'A', 'card', 30000, 5000, 5, 24), deuda('b', 'B', 'loan', 400000, 20000, 12, 18), deuda('c', 'C', 'card', 90000, 8000, 20, 40)],
                                                [], 33000 + 10000, fund={'balance': 0, 'monthly': 0}), D, False))
    F.append(('meses_tres_deudas_aval_en', base([deuda('a', 'A', 'card', 30000, 5000, 5, 24), deuda('b', 'B', 'loan', 400000, 20000, 12, 18), deuda('c', 'C', 'card', 90000, 8000, 20, 40)],
                                               [pago('k1', 'a', '2026-11-03', 5000)], 33000 + 10000, lang='en', method='avalanche', fund={'balance': 0, 'monthly': 0}), D, False))
    CAMINO_ESP['w7_dos_deudas_una_pagada'] = (None, None)
    F.append(('w7_dos_deudas_una_pagada', base([deuda('d1', 'A', 'card', 0, 1000, 10, 0), deuda('d2', 'B', 'card', 5000, 1000, 12, 0)],
                                              [pago('k1', 'd1', '2026-11-03', 5000), pago('k2', 'd2', '2026-11-04', 5000)], 2000, fund={'balance': 0, 'monthly': 0}), D, False))
    out = [(n, s, d, c, n.startswith('enorme')) for n, s, d, c in F]
    for k in ('base', 'cards', 'small', 'house', 'tight', 'split', 'cuotas'):
        for lg in ('es', 'en'):
            out.append((f'ejemplo_{k}_{lg}', f'demo:{k}:{lg}', '2026-11-07', True, False))
    return out


def cen(rng, hi, p, con):
    v = rng.randint(0, hi)
    if con and rng.random() < p:
        v += rng.choice([.5, .4, .6, .49, .51, .05, .95, .3, .7, .15, .25, .75, .01, .99]) if rng.random() < .7 else rng.randint(1, 99) / 100
    return round(v, 2)


def azar(rng, dia, con):
    ym = dia[:7]; y, m, dd = int(dia[:4]), int(dia[5:7]), int(dia[8:10])
    pm_ = f'{y}-{m-1:02d}' if m > 1 else f'{y-1}-12'
    debts = []
    for i in range(rng.randint(1, 4)):
        tp = rng.choice(['card', 'loan', 'cuotas', 'cuotas', 'card'])
        bal = cen(rng, rng.choice([800, 5000, 60000, 400000]), .7, con)
        if rng.random() < .08: bal = 0
        if con and rng.random() < .05: bal = round(rng.randint(0, 99) / 100, 2)
        mn = max(1, cen(rng, rng.choice([300, 3000, 25000]), .7, con))
        d = deuda(f'd{i+1}', f'Deuda {i+1}', tp, bal, mn, rng.randint(1, 28), rng.choice([0, 18, 30, 42, 51.51]))
        if tp == 'loan' and rng.random() < .5: d['ins'] = cen(rng, 3000, .7, con)
        if tp == 'cuotas': d['n'] = rng.randint(1, 24)
        debts.append(d)
    ids = [d['id'] for d in debts]
    mins = sum(d['min'] + d['ins'] for d in debts)
    budget = round(mins + rng.choice([0, 0, rng.randint(0, 2000), rng.randint(0, 50000)]) + (rng.choice([0, .5, .4, .6]) if con and rng.random() < .3 else 0), 2)
    if rng.random() < .1: budget = round(mins * rng.random(), 2 if con else 0)
    pays = []
    for j in range(rng.randint(0, 7)):
        k = rng.random(); debt = rng.choice(ids)
        p = pago(f'p{j+1}', debt, f'{ym}-{rng.randint(1, dd):02d}', cen(rng, rng.choice([200, 3000, 30000]), .8, con))
        if rng.random() < .3: p['interest'] = round(p['total'] * rng.random() * .4, 2 if con else 0)
        if rng.random() < .15: p['ins'] = round(p['total'] * rng.random() * .1, 2 if con else 0)
        if k < .1: p['extra'] = True
        elif k < .2: p['debt'] = 'dx'; p['name'] = 'Tarjeta vieja'
        elif k < .27: p['date'] = f'{pm_}-{rng.randint(1, 28):02d}'
        elif k < .31 and dd < 28: p['date'] = f'{ym}-{rng.randint(dd + 1, 28):02d}'
        elif k < .40: p['all'] = 1
        elif k < .44:
            p['debt'] = 'onb0'; p['pre'] = True
            if rng.random() < .5: p['to'] = rng.choice(ids)
        elif k < .60: p['total'] = next(d['min'] for d in debts if d['id'] == debt)
        if con and rng.random() < .08: p['total'] = round(rng.randint(1, 49) / 100, 2)
        pays.append(p)
    pro_on = rng.random() < .35
    ess = rng.choice([0, 200000, 400000.5 if con else 400000])
    gs = []
    if rng.random() < .6:
        for j in range(rng.randint(1, 4)):
            mes = ym if rng.random() < .8 else pm_
            gs.append(gasto(f'g{j+1}', f'{mes}-{rng.randint(1, 28):02d}', rng.choice([1500, 7800, 25000, 120000, 450000]), rng.choice(['casa', 'comida', 'pasajes', 'familia', 'gustos', 'otros']),
                            rng.choice(['', 'Súper', 'Maxi <b>Pali</b>', 'Uber & más'])))
    return base(debts, pays, budget, rng.choice(['es', 'en']), salary=rng.choice([450000, 900000, 652317.48 if con else 652317]),
                essentials=ess, payday=rng.choice([15, 30, 1, 28]),
                method=rng.choice(['snowball', 'avalanche']),
                fund={'balance': rng.choice([0, 80000, 1300000, ess * 3]), 'monthly': rng.choice([0, 50000, 12500, 100000])},
                yearly=[{'id': 'y1', 'name': 'Marchamo', 'amount': 210000, 'month': 12}] if rng.random() < .3 else [],
                theme=rng.choice(['light', 'light', 'light', 'dark']),
                pro={'on': pro_on, 'g': gs, 'q': {'on': rng.random() < .6, 'a': rng.choice([300000, 400000, 450000])}})


# ---------------------------------------------------------------- lo que se lee en la página
SEMBRAR = "(()=>{let s=7113;Math.random=()=>{s=(s*1103515245+12345)%2147483648;return s/2147483648;};})()"

CARGAR = r"""([key,json,demo])=>{try{closeSheet(true)}catch(e){};try{if(typeof setScr!=='undefined')setScr=null}catch(e){};
 localStorage.clear();localStorage.setItem(key,json);load();
 if(demo){S.lang=demo[1];loadDemo(demo[0]);save(true);}
 tab='today';render(true);
 return JSON.stringify(Object.keys(localStorage).sort().map(k=>[k,localStorage.getItem(k)]));}"""

LS = "()=>JSON.stringify(Object.keys(localStorage).sort().map(k=>[k,localStorage.getItem(k)]))"

LEER = r"""([wiAmt,xAmt])=>{
 const N=s=>(s||'').replace(/[   ]/g,' ').replace(/[ \t]+/g,' ').replace(/\n+/g,'\n').trim();
 const J=R=>JSON.stringify(R===undefined?null:R,(k,v)=>v===Infinity?'Inf':v===-Infinity?'-Inf':(typeof v==='number'&&isNaN(v))?'NaN':typeof v==='function'?'fn':v);
 const cerrar=()=>{try{closeSheet(true)}catch(e){}};
 const fuera=()=>{cerrar();try{if(setScr)setClose()}catch(e){};setScr=null;};
 const hoja=()=>{const s=document.getElementById('sheet');return s&&sheetOpen()?N(s.innerText):'(sin hoja)';};
 const ok=f=>{try{return J(f())}catch(e){return 'error:'+e.message}};
 const LSd=()=>JSON.stringify(Object.keys(localStorage).sort().map(k=>[k,localStorage.getItem(k)]));
 const mp=monthPayments();const P=plan();
 const out={M:J(monthParts()),sim:J(P),simO:ok(()=>simulate(S.debts,S.budget,S.method==='snowball'?'avalanche':'snowball')),
   pq:ok(()=>planEndQ(S.debts,S.budget,S.method,P,mp)),mvp:ok(()=>minVsPlan()),
   mp:J(mp.map(x=>({id:x.d.id,gone:!!x.d.gone,due:x.d.due,amount:x.amount,paid:x.paid?x.paid.id:null,paidTotal:x.paidTotal,part:x.part,target:x.target,clears:x.clears,plan:x.plan,all:!!x.all,rest:x.rest,fin:!!x.fin}))),
   free:ok(()=>freeCash()),left:ok(()=>leftNow()),quin:ok(()=>typeof proQuin==='function'?proQuin():null),G:ok(()=>bgState().G),
   sug:ok(()=>savSug()),nxt:ok(()=>savNext()),tabs:{},hojas:{},
   respaldo:{bandera:typeof window.HC_RESPALDO,SY:(()=>{try{return !!SY}catch(e){return 'x'}})()},
   appv:typeof APP_V==='undefined'?null:APP_V,dark:isDark(),
   camino:ok(()=>({way:wayPct(),debts:S.debts.map(d=>[d.id,debtPaidPct(d)])}))};
 for(const tb of ['today','debts','savings','progress']){fuera();tab=tb;render(true);const v=document.getElementById('view');out.tabs[tb]=N(v?v.innerText:'');}
 tab='savings';render(true);out.pfQuin=(e=>e?N(e.innerText):null)(document.getElementById('pfQuin'));
 /* 6bl.1: la cajita de la quincena y la fila «Lo que te queda» de Tu plata (#mnTot), lo que se ve */
 out.qn=(()=>{const e=document.getElementById('pfQNow'),m=document.getElementById('mnTot');let Q=null;try{Q=proQuin()}catch(x){}
   const tx=(el,s)=>{const x=el&&el.querySelector(s);return x?N(x.textContent):null;};
   return {h:Q?Q.h:null,q1p:Q?Q.q1p:null,q2p:Q?Q.q2p:null,eb:tx(e,'.eyebrow'),num:tx(e,'.num'),sub:tx(e,'.sub'),
     mnName:tx(m,'.name'),mnAmt:tx(m,'.amt'),short:N(t('mn_short')),falta:N(t('pf_q_falta')),queda:N(t('pf_q_queda')),qn1:N(t('pf_qn1')),qn2:N(t('pf_qn2')),left:leftNow()};})();
 /* Ajustes: a pantalla completa (o la hoja, en la bienvenida) */
 fuera();tab='today';render(true);shSettings();
 {const pant=!!setScr,cont=pant?document.getElementById('view'):document.getElementById('sheet');out.ajModo=pant?'pantalla':(sheetOpen()?'hoja':'nada');
  out.tabs.ajustes=cont?N(cont.innerText):'';}
 fuera();
 const SH=['shMonth','shPerDay','shQuin','shPays','shFundLog','shTotal','shAlbum','shInt','shMore','shCurrency','shBudget','shEss','shCuotas',
   'shSavNext','shWay','shWhy','shYrList','shIng','shPro','shInst','shCal','shName','shAhorrar'];
 for(const f of SH){fuera();tab='today';render(true);if(typeof window[f]!=='function'){out.hojas[f]='(no hay)';continue;}
   try{window[f]();out.hojas[f]=hoja();}catch(e){out.hojas[f]='error:'+e.message;}}
 for(const d of S.debts.slice()){for(const f of ['shDebt','shHist']){fuera();try{window[f](d.id);out.hojas[f+'_'+d.id]=hoja();}catch(e){out.hojas[f+'_'+d.id]='error:'+e.message;}}}
 for(const y of (S.yearly||[]).slice()){fuera();try{shYearlyView(y.id);out.hojas['yr_'+y.id]=hoja();}catch(e){out.hojas['yr_'+y.id]='error:'+e.message;}}
 for(const k of ['add','use']){fuera();try{shFund(k);out.hojas['fund_'+k]=hoja();}catch(e){out.hojas['fund_'+k]='error:'+e.message;}}
 /* 6bl.4: la hoja de cada gasto anotado. Se lee la cajita (v7.112) o el monto grande y la fecha (v7.113), y se quitan para comparar el resto */
 out.gastos={};
 for(const x of proList().slice(0,5)){fuera();tab='today';render(true);
   try{shGasto(x.id);const sh=document.getElementById('sheet');if(!sh||!sheetOpen()){out.gastos[x.id]='(sin hoja)';continue;}
     const tx=(el,s)=>{const y=el&&el.querySelector(s);return y?N(y.textContent):null;};
     const cj=sh.querySelector('#gastoCaj .cajita'),big=sh.querySelector('.big.pf-big'),dt=sh.querySelector('.pf-date'),h3=sh.querySelector('h3');
     const r={nCaj:sh.querySelectorAll('.cajita').length,nGastoCaj:sh.querySelectorAll('#gastoCaj').length,cajNum:tx(cj,'.num'),cajSub:tx(cj,'.sub'),cajEb:tx(cj,'.eyebrow'),
       big:big?N(big.textContent):null,date:dt?N(dt.textContent):null,nBig:sh.querySelectorAll('.big.pf-big').length,nDate:sh.querySelectorAll('.pf-date').length,
       orden:big&&dt&&h3?(h3.nextElementSibling===big&&big.nextElementSibling===dt):null,bigTag:big?big.tagName+'.'+big.className:null,dateTag:dt?dt.tagName+'.'+dt.className:null,
       money:N(money(x.a)),words:N(dateWords(x.d)),fAmount:N(t('f_amount'))};
     sh.querySelectorAll('#gastoCaj,.big.pf-big,.pf-date').forEach(e=>e.remove());
     r.resto=hoja();out.gastos[x.id]=r;}catch(e){out.gastos[x.id]='error:'+e.message;}}
 fuera();
 /* 6bl.3: los pasos 2, 4 y 5 de Armá tu plan (el paso 2 con lo de más que se escribe; 4 y 5 con tres montos de lo de más y los dos caminos) */
 out.wiz={};
 {const rd=()=>{const v=document.getElementById('view');return N(v?v.innerText:'');};
  const abrir=()=>{fuera();try{localStorage.removeItem(KEY+'.wizPausa')}catch(e){};tab='today';render(true);wiz=null;wizOpen();return !!wiz;};
  try{
   for(const val of ['','0','5000','80000','4000000']){try{if(!abrir()){out.wiz['p2_'+val]='(no abre)';continue;}wiz.step=2;render(true);const f=document.getElementById('wBudget');
     if(f){f.value=val;wizBudgetPreview();}out.wiz['p2_'+val]=rd();}catch(e){out.wiz['p2_'+val]='error:'+e.message;}}
   for(const x of [0,30000,600000])for(const st of [4,5])for(const mth of ['snowball','avalanche']){const key='p'+st+'_'+x+'_'+mth;
     try{if(!abrir()){out.wiz[key]='(no abre)';continue;}wiz.more=x;wiz.budget=wizMins()+x;wiz.step=st;wiz.method=mth;render(true);out.wiz[key]=rd();}catch(e){out.wiz[key]='error:'+e.message;}}
  }finally{wiz=null;try{localStorage.removeItem(KEY+'.wizPausa')}catch(e){};fuera();tab='today';render(true);}}
 fuera();
 for(const k of ['extra','raise','surprise']){fuera();shWhatIf(k);const f=document.getElementById('wAmt');
   if(f){f.value=k==='raise'?'10':String(wiAmt);f.dispatchEvent(new Event('input',{bubbles:true}));}
   out.hojas['wi_'+k]=hoja();}
 fuera();
 if(S.debts.some(d=>d.balance>.005)){shExtra();const f=document.getElementById('xAmt');
   if(f){const tot=S.debts.reduce((a,d)=>a+Math.max(0,d.balance),0),d=S.debts.find(x=>x.id===document.getElementById('xDebt').value),b=d?d.balance:0;
     f.value=(b+(tot-b)*xAmt[0]+xAmt[1]).toFixed(2);f.dispatchEvent(new Event('input',{bubbles:true}));}
   const xp=document.getElementById('xPrev');out.xprev=xp?N(xp.innerText):null;out.hojas.extra=hoja();}
 fuera();
 {let s='';try{s=csv();}catch(e){s='error:'+e.message;}out.csv=s;}
 out.ics=ok(()=>remindersICS());
 out.lsHojas=LSd();
 fuera();tab='today';render(true);
 return out;}"""
LEER = P.enganchar(LEER)   # v7.114 · spec 6bo.8 b y 6bo.9: las dos tarjetas nuevas se leen aparte y se quitan antes de comparar
LEER = Q.enganchar_p2(LEER)   # v7.116 · spec 6bu.9 (116-Q56, Q57, Q58): los mínimos y si el campo del paso 2 se cambió (permitido7116, F)

CONTANOS = r"""()=>{try{closeSheet(true)}catch(e){};setScr=null;tab='today';render(true);shSettings();
 const b=document.querySelector('[data-action="fb-sheet"]');if(!b)return null;b.click();
 const h=document.querySelector('#sheet h3'),l=document.getElementById('fbLine');
 const r={h3:h?h.textContent.trim():null,linea:l?l.textContent:null,ta:!!document.querySelector('#sheet textarea#fbTxt[maxlength="1000"]'),
   w:innerWidth,h:innerHeight,dark:isDark(),txt:(document.getElementById('sheet')||{innerText:''}).innerText};
 try{closeSheet(true)}catch(e){};try{if(setScr)setClose()}catch(e){};setScr=null;tab='today';render(true);return r;}"""


async def acciones(pg, ch):
    out = []
    if await pg.evaluate("()=>monthPayments().length>0"):
        await pg.evaluate("()=>{try{closeSheet(true)}catch(e){};setScr=null;shMonth()}"); await pg.wait_for_timeout(120)
        if await pg.locator('#mpPay').count():
            await pg.click('#mpPay'); await pg.wait_for_timeout(150)
            b = pg.locator('[data-action="pay-confirm"]')
            if await b.count():
                await b.first.click(); await pg.wait_for_timeout(200)
                pa = pg.locator('[data-action="pay-all"]')
                if await pa.count():
                    await pa.nth(ch[0]).click(); await pg.wait_for_timeout(150)
        await pg.wait_for_timeout(1300)   # los logros se anotan después (setTimeout)
        out.append(await pg.evaluate(LS))
    if await pg.evaluate("()=>S.debts.some(d=>d.balance>.005)"):
        await pg.evaluate("()=>{try{closeSheet(true)}catch(e){};setScr=null;shExtra()}"); await pg.wait_for_timeout(150)
        tot = await pg.evaluate("()=>S.debts.reduce((a,d)=>a+Math.max(0,d.balance),0)")
        bal = await pg.evaluate("()=>{const d=S.debts.find(x=>x.id===document.getElementById('xDebt').value);return d?d.balance:0}")
        await pg.fill('#xAmt', f'{round(bal + (tot - bal) * ch[1] + ch[2], 2):.2f}'); await pg.wait_for_timeout(120)
        bt = pg.locator('#xBtn')
        if await bt.count() and await bt.is_enabled():
            await bt.click()
        await pg.wait_for_timeout(1300)
        out.append(await pg.evaluate(LS))
        out.append(await pg.evaluate("()=>{" + P.JS_QUITAR + "const v=document.getElementById('view');return v?v.innerText:''}"))   # sin las tarjetas de 6bo
    out.append({'ctx6': await pg.evaluate(P.JS_CTX6)})   # v7.114 · spec 6bs: las compras a cuotas como quedaron guardadas (para permitir_6bs_acciones)
    return out


def primera_dif(a, b):
    if a == b: return None
    a, b = str(a), str(b); i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]: i += 1
    return {'nueva': a[max(0, i - 60):i + 80], 'v7112': b[max(0, i - 60):i + 80]}


def revisar_diccionario(dn, dv):
    malo = {}
    for lg in ('es', 'en'):
        a, b = dn.get(lg, {}), dv.get(lg, {})
        mas, menos = sorted(set(a) - set(b)), sorted(set(b) - set(a))
        cambia = sorted(k for k in set(a) & set(b) if a[k] != b[k])
        if mas or menos or cambia:
            malo[lg] = {'nuevas': mas, 'quitadas': menos, 'cambiadas': cambia}
    return malo


def revisar_sw():
    d = os.path.dirname(HTML)
    nuevo = open(os.path.join(d, 'sw.js'), encoding='utf-8').read() if os.path.exists(os.path.join(d, 'sw.js')) \
        else open(os.path.join(REPO, 'app', 'sw.js'), encoding='utf-8').read()
    viejo = git('show', REF + ':app/sw.js').decode()
    return f"const CACHE='homecoming-v{APP_V}';" in nuevo and viejo.count('homecoming-v' + APP_V_REF) == 1 and nuevo == viejo.replace('homecoming-v' + APP_V_REF, f'homecoming-v{APP_V}')


def revisar_app_cambios():
    """6bl.5: en app/ cambian index.html, sw.js y presupuesto.html (que sale); nada más"""
    v, n = arbol(REF, 'app'), arbol('HEAD', 'app')
    cambia = sorted(k for k in set(v) | set(n) if v.get(k) != n.get(k))
    return cambia, cambia == ['index.html', 'presupuesto.html', 'sw.js'] and 'presupuesto.html' not in n


async def abrir(br, h, ref, nm, primero):
    b = servir(h, ref)
    ctx = await br.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica',
                               reduced_motion='reduce', locale='es-CR')
    await ctx.add_init_script(SEMBRAR)
    pg = await ctx.new_page()
    pg.on('pageerror', lambda e, nm=nm: ERRS.append((nm, 'pageerror: ' + str(e)[:200])))
    pg.on('console', lambda m, nm=nm: ERRS.append((nm, 'console: ' + m.text[:200])) if m.type == 'error' and 'favicon' not in (m.location or {}).get('url', '') and '404' not in m.text else None)
    await pg.clock.set_fixed_time(DIAS[0] + 'T10:00:00-06:00')
    await pg.goto(b + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>localStorage.setItem(k,v)", [KEY, json.dumps(primero)])
    await pg.goto(b + '/index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await pg.wait_for_timeout(800)
    return pg


async def cargar(pg, st, dia, F0):
    await pg.clock.set_fixed_time(dia + 'T10:00:00-06:00')
    await pg.evaluate(SEMBRAR)
    if isinstance(st, str):
        _, k, lg = st.split(':')
        return await pg.evaluate(CARGAR, [KEY, json.dumps(F0, ensure_ascii=False), [k, lg]])
    return await pg.evaluate(CARGAR, [KEY, json.dumps(st, ensure_ascii=False), None])


POST = {'w3_queda_0004': .004, 'w4_queda_0006': .006}   # load() redondea los saldos al céntimo: estos dos se ponen después de cargar


async def cargar_leer(pg, st, dia, wiAmt, xAmt, F0, nom=None):
    ls0 = await cargar(pg, st, dia, F0)
    if nom in POST:
        # v7.116 · spec 6bx.5 c (116-Q32): la app nueva guarda S 300 ms después de mostrar un logro (achShow); el saldo
        # puesto solo en memoria se guardaba entonces en la nueva y no en la de referencia. Se guarda en las dos aquí.
        await pg.evaluate("(v)=>{S.debts[0].balance=v;save(true);tab='today';render(true);}", POST[nom])
    await pg.evaluate(SEMBRAR)
    return {'ls0': ls0, **(await pg.evaluate(LEER, [wiAmt, xAmt]))}


def comparar(a, b):
    """dif de todo, sin lo de 6bl.4 (los gastos se revisan aparte, con la normalización)"""
    dif, pant = {}, None
    for c in ('ls0', 'M', 'sim', 'simO', 'pq', 'mvp', 'mp', 'free', 'left', 'quin', 'G', 'sug', 'nxt', 'pfQuin', 'ics', 'lsHojas', 'xprev', 'ajModo', 'dark', 'csv', 'camino'):
        x = primera_dif(a.get(c), b.get(c))
        if x: dif[c] = x
    for grupo in ('tabs', 'hojas', 'wiz'):
        for t in sorted(set(a[grupo]) | set(b[grupo])):
            x = primera_dif(a[grupo].get(t), b[grupo].get(t))
            if x:
                dif[(grupo[:-1] if grupo != 'wiz' else 'wiz') + '_' + t] = x
                if pant is None: pant = {'que': t, 'nueva': (a[grupo].get(t) or '')[:2500], 'v7112': (b[grupo].get(t) or '')[:2500]}
    return dif, pant


def revisar_gastos(a, b, R):
    """6bl.4, exacto: en la nueva, `.big.pf-big` y `.pf-date` con el monto y la fecha de la cajita de la v7.112, justo después del título, cero cajitas;
    con eso quitado de cada lado, el resto de la hoja es el mismo"""
    mal = []
    if set(a['gastos']) != set(b['gastos']): return [{'ids': [sorted(a['gastos']), sorted(b['gastos'])]}]
    for g, ra in a['gastos'].items():
        rb = b['gastos'][g]
        if not isinstance(ra, dict) or not isinstance(rb, dict):
            mal.append({g: [ra, rb]}); continue
        R['gastos_vistos'] += 1
        e = []
        if not (ra['nCaj'] == 0 and ra['nGastoCaj'] == 0): e.append('la nueva tiene cajita')
        if not (rb['nCaj'] == 1 and rb['nGastoCaj'] == 1 and rb['big'] is None and rb['date'] is None): e.append('la v7.112 no tiene la cajita de siempre')
        if not (ra['nBig'] == 1 and ra['nDate'] == 1 and ra['orden'] is True): e.append('falta big/date o no van justo después del título, en ese orden')
        if ra['bigTag'] != 'DIV.big pf-big' or ra['dateTag'] != 'P.hint pf-date': e.append('etiquetas ' + str([ra['bigTag'], ra['dateTag']]))
        if not (ra['big'] == rb['cajNum'] == ra['money'] and rb['cajNum'] is not None): e.append('monto ' + str([ra['big'], rb['cajNum'], ra['money']]))
        if not (ra['date'] == rb['cajSub'] == ra['words'] and rb['cajSub']): e.append('fecha ' + str([ra['date'], rb['cajSub'], ra['words']]))
        if ra['resto'] != rb['resto']: e.append({'resto': primera_dif(ra['resto'], rb['resto'])})
        if e: mal.append({g: e})
    return mal


def revisar_quincena(a, b, R):
    """6bl.1 en la página nueva, desde lo que se ve: del 16 al fin de mes, el número de la cajita es el de la fila «Lo que te queda» de Tu plata"""
    q = a['qn']
    if q['h'] is None:
        return []
    mal = []
    if q['mnAmt'] is None or q['num'] is None: return [{'falta': q}]
    neg = q['mnName'] == q['short']          # «No alcanza por»: la fila de Tu plata es negativa
    R['quincena_h%d' % q['h']] += 1
    if q['h'] == 2:
        esp_num = ('−' + q['mnAmt']) if neg else q['mnAmt']
        esp_sub = q['falta'] if neg else q['queda']
        if q['num'] != esp_num: mal.append({'numero': [q['num'], esp_num]})
        if q['sub'] != esp_sub: mal.append({'linea': [q['sub'], esp_sub]})
        if q['eb'] != q['qn2']: mal.append({'rotulo': [q['eb'], q['qn2']]})
        if abs(q['q1p'] + q['q2p'] - q['left']) > .005 and 'quincena_suma_dif' in R: R['quincena_suma_dif'].append([q['q1p'], q['q2p'], q['left']])
        c = ('1sobra_2corta' if q['q1p'] >= 0 > q['q2p'] else '1corta_2sobra' if q['q2p'] >= 0 > q['q1p'] else 'ambas_cortas' if q['q1p'] < 0 and q['q2p'] < 0 else 'ambas_sobran')
        R['quincena_h2_' + c] += 1
        if neg: R['quincena_h2_falta'] += 1
        # la v7.112 daba q2' + mín(0, q1'): donde eso no es lo que te queda, el cambio se ve
        if abs((q['q2p'] + min(0, q['q1p'])) - q['left']) > .5: R['quincena_h2_cambia'] += 1
    else:
        if q['eb'] != q['qn1']: mal.append({'rotulo': [q['eb'], q['qn1']]})
        esp = q['q1p'] + min(0, q['q2p'])
        if (esp < 0) != (q['sub'] == q['falta']): mal.append({'linea_h1': [q['sub'], esp]})
    return mal


def revisar_camino(nm, a):
    if nm not in CAMINO_ESP or CAMINO_ESP[nm][0] is None: return []
    c = json.loads(a['camino']); esp_c, esp_d = CAMINO_ESP[nm]
    got_d = {k: v for k, v in c['debts']}
    mal = []
    if c['way'] != esp_c: mal.append({'camino': [c['way'], esp_c]})
    if got_d != esp_d: mal.append({'deudas': [got_d, esp_d]})
    # y se ve: «{pct}%» en Progreso/Deudas y en la hoja
    pct = f"{esp_c}%"
    if pct not in a['hojas']['shWay'].replace(' ', ''): mal.append({'hoja_shWay_sin': pct})
    return mal


async def main():
    nuevo = open(HTML, 'rb').read()
    viejo_crudo = git('show', REF + ':app/index.html')
    vs = viejo_crudo.decode('utf-8')
    for x in (P1_VIEJO, P2A_VIEJO, P2B_VIEJO, P2C_VIEJO, M1_VIEJO, M2_VIEJO, M3_VIEJO, M4_VIEJO, M5_VIEJO, M5B_VIEJO, M6_VIEJO) + tuple(a for a, _ in CAMBIA_EN_ES + CAMBIA_EN_EN):
        assert vs.count(x) == 1, 'la v7.112 no tiene esto como se esperaba (una sola vez): ' + x[:70]
    for x in (G_VIEJO_INICIO, W_VIEJO, S_VIEJO, H_VIEJO, T_VIEJO):   # spec 6bn (S y H: spec 6bn.8 b)
        assert vs.count(x) == 1, 'la v7.112 no tiene esto como se esperaba (una sola vez): ' + x[:70]
    _i = vs.index(G_VIEJO_INICIO); _j = vs.index('\n', _i)
    vs6 = (vs[:_i] + G_SPEC + vs[_j:]).replace(W_VIEJO, W_SPEC).replace(S_VIEJO, S_SPEC).replace(H_VIEJO, H_SPEC).replace(T_VIEJO, T_SPEC)   # spec 6bn.1, .5, .7 · 6bn.2 · 6bn.8 b · 6bn.3
    for x in (P1_VIEJO, P2A_VIEJO, P2B_VIEJO, P2C_VIEJO, M1_VIEJO, M2_VIEJO, M3_VIEJO, M4_VIEJO, M5_VIEJO, M5B_VIEJO, M6_VIEJO):
        assert vs6.count(x) == 1, 'el parche de 6bn tocó un trozo de 6bl: ' + x[:70]
    pv = vs6.replace(P1_VIEJO, P1_SPEC).replace(P2A_VIEJO, P2A_SPEC).replace(P2B_VIEJO, P2B_SPEC).replace(P2C_VIEJO, P2C_SPEC)
    pv = pv.replace(M1_VIEJO, M1_SPEC).replace(M2_VIEJO, M2_SPEC).replace(M3_VIEJO, M3_SPEC).replace(M4_VIEJO, M4_SPEC).replace(M5_VIEJO, M5_SPEC).replace(M5B_VIEJO, M5B_SPEC).replace(M6_VIEJO, M6_SPEC)
    for a, b in CAMBIA_EN_ES + CAMBIA_EN_EN: pv = pv.replace(a, b)
    # las wz4_why_*: «cero en {m}» pasa a «cero {m}» (ES) y «zero in {m}» a «zero {m}» (EN)
    n4 = {'es': 0, 'en': 0}
    def f4(mo):
        k, v = mo.group(1), mo.group(2)
        for lg, (a, b) in (('es', ('cero en {m}', 'cero {m}')), ('en', ('zero in {m}', 'zero {m}'))):
            if a in v: n4[lg] += 1; v = v.replace(a, b)
        return k + '"' + v + '"'
    pv = re.sub(r'(wz4_why_[a-z_]+:)"([^"]*)"', f4, pv)
    R_N4 = dict(n4)
    pv_sin6bu9 = Q.parchear(pv, sin=Q.sin_env() | {'6bu9_todo'})   # v7.116 · spec 6bu.9 (116-Q56, Q57, Q58): lo que se ve sin el aviso (permitido7116, F)
    pv = Q.parchear(pv); vs = Q.parchear(vs)   # v7.116 · spec 6bx.2, 6bz.2, 6bu.8, 6bw.4, 6bu.9, 6bu.17, 6bu.21 a 6bu.23, 6bv.2 y 6bx.4 (v7116/permitido7116.py), también en los controles
    viejo = P.parchear_ref(pv).encode('utf-8')   # v7.114 · spec 6bq.5b 1 y 2, 6bq.2
    viejo_crudo = P.parchear_ref(vs).encode('utf-8')   # el control de 6bl: sin los parches de 6bl ni de 6bn, con los de 6bq (si no, Hoy y Deudas darían distinto siempre)
    viejo_sin6bq = pv.encode('utf-8')   # el control de 6bq: con todos los demás parches, sin los de 6bq
    CU = P.cuenta_nueva()
    CQ = Q.cuenta_nueva()   # v7.116 · spec 6bx.5 c: achWait
    CP = Q.cuenta_p2()   # v7.116 · spec 6bu.9 con 116-Q56, Q57 y Q58: el aviso del paso 2
    rng = random.Random(SEMILLA)
    F = fijos(); nf = len(F)
    casos = list(F)
    for i in range(N):
        dia = DIAS[i % len(DIAS)]; con = (i % 4) != 3
        casos.append((f'azar{i}', azar(rng, dia, con), dia, con, False))
    F0 = F[0][1]
    if os.environ.get('SOLO'):   # depurar: solo los casos cuyo nombre empieza así (los controles pueden fallar)
        casos = [c for c in casos if c[0].startswith(tuple(os.environ['SOLO'].split(',')))]; nf = len([c for c in casos if not c[0].startswith('azar')])
    R = {'resumen': 'igual7112', 'html': HTML, 'ref': REF, 'semilla': SEMILLA, 'casos': 0, 'acciones': 0, 'hojas_leidas': 0,
         'meses_permitido': 'la regla de 6bl.3 (opción A) escrita desde el spec',
         'gastos_vistos': 0, 'contanos_hoja': 0, 'quincena_h1': 0, 'quincena_h2': 0, 'quincena_h2_1sobra_2corta': 0, 'quincena_h2_1corta_2sobra': 0,
         'quincena_h2_ambas_cortas': 0, 'quincena_h2_ambas_sobran': 0, 'quincena_h2_falta': 0, 'quincena_h2_cambia': 0, 'quincena_suma_dif': [],
         'camino_fijos_ok': 0, 'caminos_distintos_de_cero': 0, 'noche': 0, 'bienvenida_ajustes_nada': 0, 'contanos_6bx4': 0, 'quincena_vista': 0,
         'meses_visto': 0, 'control_meses_deudas': 0, 'control_meses_int': 0, 'control_meses_wiz': 0, 'meses_frases': {},
         'control_6bq_n': 0, 'control_6bq_deudas': 0, 'control_6bq_hoy': 0, 'control_6bq2': 0, 'control_n': 0, 'control_cajita': 0, 'control_camino': 0, 'control_gastos_estructura': 0, 'fallan': []}
    pantalla = None
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CHROME)
        pgs = [await abrir(br, nuevo, False, 'nueva', F0), await abrir(br, viejo, True, 'v7.112 (parcheada)', F0)]
        pg_cruda = await abrir(br, viejo_crudo, True, 'v7.112 cruda', F0)
        pg_sin6bq = await abrir(br, viejo_sin6bq, True, 'v7.112 sin 6bq', F0)
        pg_sin6bu9 = await abrir(br, P.parchear_ref(pv_sin6bu9).encode('utf-8'), True, 'v7.112 sin 6bu9_todo', F0)   # permitido7116, F
        pg_medir = await abrir(br, nuevo, False, 'nueva (medir el aviso del paso 2)', F0)   # permitido7116, F: aparte, para no tocar la historia de la que se compara
        dic = [json.loads(await pg.evaluate("()=>JSON.stringify({es:I18N.es,en:I18N.en})")) for pg in pgs]
        R['diccionario'] = revisar_diccionario(*dic)   # lo que cambió contra la referencia parcheada (para leerlo)
        # v7.114: contra la referencia parcheada, solo las claves de permitido7114.TEXTOS (6bp.2, 6bp.4, 6bn.9, 6bo, 6n.8 c) con el texto del spec en los dos
        # idiomas; cualquier otra cosa es un fallo. save_fail en inglés no está aprobado (spec 6bq.1) y sale aquí
        R['diccionario_malo'] = P.revisar_diccionario(*dic)
        R['ok_dic_6bn9'] = (R['diccionario_malo'] == {} and all(dic[0][lg][k] == v for lg in ('es', 'en') for k, v in NUEVAS_6BN[lg].items()))
        # 6bl.3: contra la v7.112 SIN parches el diccionario cambia exactamente lo que dice el spec y nada más
        dic_cruda = json.loads(await pg_cruda.evaluate("()=>JSON.stringify({es:I18N.es,en:I18N.en})"))
        R['dic_6bl3'] = {}
        for lg in ('es', 'en'):
            nv, vj = dic[0][lg], dic_cruda[lg]
            cambia = sorted(k for k in set(nv) & set(vj) if nv[k] != vj[k])
            # v7.114: las claves de permitido7114.TEXTOS y save_fail las juzga diccionario_malo (arriba); aquí queda lo de 6bl.3
            v7114 = set(P.TEXTOS) | {'save_fail'}
            R['dic_6bl3'][lg] = {'nuevas': sorted(set(nv) - set(vj) - v7114), 'quitadas': sorted(set(vj) - set(nv)), 'cambiadas_n': len(cambia),
                                 'cambiadas': [k for k in cambia if not k.startswith('wz4_why_') and k not in v7114], 'wz4_cambiadas_n': len([k for k in cambia if k.startswith('wz4_why_')])}
        R['ok_dic_6bl3'] = all(R['dic_6bl3'][lg]['nuevas'] == sorted(NUEVAS[lg]) and not R['dic_6bl3'][lg]['quitadas'] and R['dic_6bl3'][lg]['cambiadas'] == ['wz2_ends', 'wz2_zero', 'wz_in']
                               and R['dic_6bl3'][lg]['wz4_cambiadas_n'] == 12 and all(dic[0][lg][k] == v for k, v in NUEVAS[lg].items()) for lg in ('es', 'en'))
        R['wz4_reemplazos_en_referencia'] = R_N4
        R['sw_solo_cache'] = revisar_sw()
        R['app_cambios'], R['ok_app_cambios'] = revisar_app_cambios()
        for k, (nom, st, dia, con, enorme) in enumerate(casos):
            R['casos'] += 1
            wiAmt = [300000, 150000.5 if con else 150000, 1000][k % 3]
            xAmt = [(k * 37 % 100) / 100, ([0, .5, .3, .7, .01] if con else [0, 1, 2, 7, 13])[k % 5]]
            a = await cargar_leer(pgs[0], st, dia, wiAmt, xAmt, F0, nom)
            b = await cargar_leer(pgs[1], st, dia, wiAmt, xAmt, F0, nom)
            R['hojas_leidas'] += len(a['hojas'])
            Q.normaliza(a, CQ)   # v7.116 · spec 6bx.5 c: achWait se quita de lo guardado de la nueva y se revisa
            P.normaliza(a, CU); P.normaliza_ref(b)   # v7.114 · spec 6bp.1, 6n.8 c, 6bo.8 a: lo permitido se quita de la nueva y se cuenta
            a6, b6 = copy.deepcopy(a), copy.deepcopy(b)
            c9 = P.normaliza_ref(await cargar_leer(pg_sin6bu9, st, dia, wiAmt, xAmt, F0, nom)) if Q.p2_ref_si_nueva_no(a, b) else None
            Q.quitar_aviso_p2(a6, b6, c9, CP)   # v7.116 · spec 6bu.9 (116-Q56, Q57, Q58): el renglón wz_budget_all se revisa aparte, abajo
            m6 = P.permitir_6bs(a6, b6, CU)   # v7.114 · spec 6bs (N3, N4 y N5): las compras a cuotas de las tres clases se comprueban contra el spec y se tapan en copias
            dif, pant = comparar(a6, b6)
            if m6: dif['cuotas_6bs'] = m6
            mn = P.revisar_nuevo(a, CU)   # v7.114 · spec 6bo.8 b y 6bo.9: las tarjetas que se quitaron, contra el spec
            if mn: dif['tarjetas_6bo'] = mn
            if a['respaldo'] != {'bandera': 'undefined', 'SY': False} or b['respaldo'] != {'bandera': 'undefined', 'SY': False}:
                dif['respaldo_prendido'] = {'nueva': a['respaldo'], 'v7112': b['respaldo']}
            if a['appv'] != APP_V or b['appv'] != APP_V_REF:
                dif['appv'] = [a['appv'], b['appv']]
            mg = revisar_gastos(a, b, R)
            if mg: dif['gasto_6bl4'] = mg
            mq = revisar_quincena(a, b, R)
            if mq: dif['quincena_6bl1'] = mq
            mc = revisar_camino(nom, a)
            if mc: dif['camino_6bl2'] = mc
            elif nom in CAMINO_ESP and CAMINO_ESP[nom][0] is not None: R['camino_fijos_ok'] += 1
            if nom in MESES_ESP:
                lg, n = MESES_ESP[nom]; fr = FRASE.findall(a['tabs']['debts'])
                esp = (('Terminás todo este mes.' if n == 0 else 'Terminás todo en 1 mes.' if n == 1 else f'Terminás todo en unos {n} meses.') if lg == 'es' else
                       ('Everything is paid this month.' if n == 0 else 'Everything is paid in 1 month.' if n == 1 else f'Everything is paid in about {n} months.'))
                R['meses_frases'][nom] = fr
                if fr == [esp]: R['meses_visto'] += 1
                else: dif['meses_frase_deudas'] = {'lee': fr, 'espera': esp}
            if json.loads(a['camino'])['way'] > 0: R['caminos_distintos_de_cero'] += 1
            if nom == 'bienvenida' and a['ajModo'] == 'nada' and b['ajModo'] == 'nada': R['bienvenida_ajustes_nada'] += 1   # v7.116 · spec 6bx.4: en la bienvenida, Ajustes no abre
            if a['quin'] not in ('null', None): R['quincena_vista'] += 1
            if a['dark']: R['noche'] += 1
            # el control: la referencia SIN los parches de 6bl.1 y 6bl.2
            if k < nf or k % CTRL == 0:
                R['control_n'] += 1
                c = P.normaliza_ref(await cargar_leer(pg_cruda, st, dia, wiAmt, xAmt, F0, nom))
                dc, _ = comparar(a, c)
                if any(x in dc for x in ('pfQuin', 'tab_savings')): R['control_cajita'] += 1
                if any(x in dc for x in ('tab_today', 'tab_progress', 'tab_debts', 'hoja_shWay', 'camino')): R['control_camino'] += 1
                if any(x.startswith('wiz_') for x in dc): R['control_meses_wiz'] += 1
                if 'hoja_shInt' in dc: R['control_meses_int'] += 1
                if FRASE.findall(a['tabs']['debts']) != FRASE.findall(c['tabs']['debts']): R['control_meses_deudas'] += 1
                if any(isinstance(v, dict) and v.get('nCaj') == 1 for v in c['gastos'].values()) and any(isinstance(v, dict) and v.get('nCaj') == 0 for v in a['gastos'].values()):
                    R['control_gastos_estructura'] += 1
            # el control de 6bq: la referencia SIN los parches de 6bq.5b 1, 6bq.5b 2 y 6bq.2 tiene que dar distinto en Deudas (con deudas) y en Hoy
            if k % CTRL6BQ == 0 or nom == 'sin_deudas_ni_pagos':
                R['control_6bq_n'] += 1
                c = P.normaliza_ref(await cargar_leer(pg_sin6bq, st, dia, wiAmt, xAmt, F0, nom))
                dc, _ = comparar(a, c)
                if 'tab_debts' in dc: R['control_6bq_deudas'] += 1
                if 'tab_today' in dc: R['control_6bq_hoy'] += 1
                if nom == 'sin_deudas_ni_pagos' and 'tab_today' in dc and 'Tu próximo pago' in dc['tab_today']['v7112']: R['control_6bq2'] += 1
            # Contanos: la hoja es la misma, con la versión
            if k < nf:
                ha = await pgs[0].evaluate(CONTANOS); hb = await pgs[1].evaluate(CONTANOS)
                lang = await pgs[0].evaluate("()=>S.lang")
                if ha and hb and ha['linea'] == hb['linea'].replace(APP_V_REF, APP_V) and ha['linea'].startswith(f'Homecoming {APP_V} · 390 × 844 · ') \
                        and ha['txt'] == hb['txt'].replace(APP_V_REF, APP_V) and ha['h3'] == hb['h3'] and ha['ta'] and hb['ta'] and ha['dark'] == hb['dark']:
                    R['contanos_hoja'] += 1
                elif ha is None and hb is None and nom == 'bienvenida': R['contanos_6bx4'] += 1   # v7.116 · spec 6bx.4: sin Ajustes en la bienvenida, Contanos no se alcanza
                else: dif['contanos_hoja'] = {'nueva': ha, 'v7112': hb}
            # guardado después de tocar
            if k < nf or k % ACC == 0:
                R['acciones'] += 1
                A = []
                ch = [k % 2, (k * 53 % 100) / 100, ([0, .5, .3, .7, .01] if con else [0, 1, 3])[k % (5 if con else 3)]]
                for pg in pgs:
                    await pg.evaluate(SEMBRAR)
                    A.append(await acciones(pg, ch))
                A[0] = P.normaliza_acciones(Q.normaliza_acciones(A[0], CQ), CU); A[1] = P.normaliza_acciones_ref(A[1])   # v7.114 · lo permitido (permitido7114, C); v7.116 · 6bx.5 c
                m6a = P.permitir_6bs_acciones(A[0], A[1], CU)   # v7.114 · spec 6bs.1 punto 6: la tarjeta de Hoy después de tocar
                if m6a: dif['cuotas_6bs_despues_de_tocar'] = m6a
                if A[0] != A[1]:
                    dif['despues_de_tocar'] = primera_dif(A[0], A[1])
            # v7.116 · spec 6bu.9 con 116-Q56, 116-Q57 y 116-Q58 (permitido7116, F): el aviso del paso 2 contra la regla, medida en la pantalla de la nueva
            await cargar(pg_medir, st, dia, F0)
            if nom in POST: await pg_medir.evaluate("(v)=>{S.debts[0].balance=v;}", POST[nom])
            mp2 = Q.revisar_p2(a, b, await Q.medir_p2(pg_medir, a), CP, nom)
            if mp2: dif['aviso_p2_6bu9'] = mp2
            if dif:
                R['fallan'].append({'caso': nom, 'dia': dia, 'centimos': con, 'que': dif, 'estado': st if len(R['fallan']) < 3 else None})
                if pantalla is None and pant: pantalla = {'caso': nom, **pant}
        await br.close()
    for d in TMP: shutil.rmtree(d, True)
    R['errores_consola'] = ERRS[:10]
    R['permitido_v7114'] = {k: (v[:5] if isinstance(v, list) else v) for k, v in CU.items()}
    # los permisos de la v7.114 se usaron de verdad y bien: colores enteros de 0 a 11 y ninguno raro, la fila «Color» solo en la hoja de la deuda,
    # las dos tarjetas de 6bo vistas, el espacio que no parte visto, y la referencia sin los parches de 6bq da distinto
    R['ok_permitido_v7114'] = (CU['color_bien'] > 0 and CU['color_raro'] == 0 and CU['filas_color'] > 0 and not CU['fila_en_otro_lado'] and CU['pd30'] > 0
                               and CU['yp'] > 0 and CU['yp_filas_mes'] > 0 and CU['cero_nbsp'] > 0 and R['control_6bq_deudas'] > 0 and R['control_6bq_hoy'] > 0
                               and R['control_6bq2'] > 0
                               and CU['6bs_estados_medias'] > 0 and CU['6bs_estados_corto'] > 0 and CU['6bs_avisos_revisados'] > 0 and CU['6bs_numeros_revisados'] > 0)   # spec 6bs: el permiso se usó
    R['permitido_v7116'] = {'achWait': {k: (v[:5] if isinstance(v, list) else v) for k, v in CQ.items()}, 'parches_fuera': sorted(Q.sin_env())}
    R['ok_permitido_v7116'] = Q.ok_cuenta(CQ)   # v7.116 · spec 6bx.5 c: achWait visto con algo adentro y nunca raro
    R['aviso_p2'] = {k: (v if not isinstance(v, list) else len(v)) for k, v in CP.items()}   # v7.116 · spec 6bu.9 (116-Q56, Q57, Q58)
    R['aviso_p2_distintos_primeros'] = CP['p2_distintos_de_la_ref'][:3]
    R['ok_aviso_p2'] = Q.ok_p2(CP)   # nunca contra la regla, y visto saliendo y no saliendo
    R['ok_todo_igual'] = not R['fallan']; R['ok_dic_6bl3'] = R.get('ok_dic_6bl3', False)
    R['ok_sin_errores'] = not ERRS
    R['ok_diccionario'] = R['ok_dic_6bn9']   # v7.114 · antes: sin ninguna diferencia; ahora solo la clave de 6bn.9
    R['ok_sw'] = R['sw_solo_cache']
    nq = lambda x: R[x] > 0
    nb = len([1 for c in casos[:nf] if c[0] == 'bienvenida'])
    R['ok_controles'] = (R['contanos_hoja'] == nf - nb and R['contanos_6bx4'] == nb and R['bienvenida_ajustes_nada'] == nb and R['camino_fijos_ok'] == 6 and R['gastos_vistos'] > 0 and all(nq(x) for x in (
        'quincena_h1', 'quincena_h2', 'quincena_h2_1sobra_2corta', 'quincena_h2_1corta_2sobra', 'quincena_h2_ambas_cortas', 'quincena_h2_ambas_sobran',
        'quincena_h2_falta', 'quincena_h2_cambia', 'caminos_distintos_de_cero', 'quincena_vista', 'acciones', 'noche',
        'control_cajita', 'control_camino', 'control_gastos_estructura', 'control_meses_deudas', 'control_meses_int', 'control_meses_wiz', 'meses_visto')) and R['ok_app_cambios'] and R['ok_dic_6bl3'])
    if os.environ.get('FALLAS'):   # todos los estados distintos, para leerlos uno por uno
        json.dump({'fallan': R['fallan'], 'errores': ERRS, 'aviso_p2_distintos': CP['p2_distintos_de_la_ref']}, open(os.environ['FALLAS'], 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=str)
    R['fallan_n'] = len(R['fallan']); R['fallan'] = R['fallan'][:12]
    R['quincena_suma_dif'] = R['quincena_suma_dif'][:5]
    R['pantalla_del_primero'] = pantalla
    R['pasa'] = R['ok_todo_igual'] and R['ok_sin_errores'] and R['ok_diccionario'] and R['ok_sw'] and R['ok_controles'] and R['ok_permitido_v7114'] and R['ok_permitido_v7116'] and R['ok_aviso_p2']
    print(json.dumps(R, ensure_ascii=False, indent=1))
    assert R['pasa'], 'igual7112 falla: %d estados distintos de la v7.112 (el primero: %s); diccionario %s; sw %s; controles %s; permitido v7.114 %s; errores %d' % (
        R['fallan_n'], R['fallan'][0]['caso'] if R['fallan'] else '-', 'bien' if R['ok_diccionario'] else 'MAL: ' + json.dumps(R['diccionario_malo'], ensure_ascii=False),
        'bien' if R['ok_sw'] else 'MAL', 'bien' if R['ok_controles'] else 'MAL', 'bien' if R['ok_permitido_v7114'] else 'MAL', len(ERRS))


if __name__ == '__main__':
    asyncio.run(main())
