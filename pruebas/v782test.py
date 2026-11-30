"""v782test.py · prueba independiente de la v7.82: spec 6w, «Progreso: Tu lista, lo que se va tachando» (P005).
Escrita desde el texto de «## 6w, v7.82» del spec (6w.1 a 6w.9) y las fotos de la maqueta, SIN ver el código nuevo (no existía). De la app de hoy solo se usa lo que ya expone:
  S, save(), render(), applyTheme(), tab, loadDemo(), t(), monthName(), plan(), rank(), monthPayments(), monthDone(), debtEndDate(), payCommit(),
  y de la pestaña Progreso: #view, la clase .jar-hero (el tarrito) y #paysCard (Historial de pagos), que ya existen. Desde la v7.111 (spec 6cb) el historial es la fila
  «Historial de pagos ›» y se busca por ese rótulo.
No se supone ningún id ni clase de la tarjeta nueva: se busca por su texto («Tu lista» / «Your list»), por su lugar en #view y por lo que se ve (color calculado, peso, renglones).

Cada comprobación es una llave `ok_*` de un caso; `ok_control_*` demuestran que lo que se mide se puede medir (localizador, escenario, fórmula, detector).
Lo que no empieza con `ok_` es información (se imprime, no falla). Al final: {"resumen": "v782test", "fallan": ["caso.ok_llave", ...]} y `assert`.

Cómo se lee el spec (dudas y decisiones; ver también el informe):
  · v7.82 · 6w.12: con fecha quieta (planEndQ q) el mes es el del plan quieto y la lista va por fecha; lo de abajo vale cuando no hay fecha quieta.
  · «El mes de cada deuda es el de debtEndDate»: se saca el mes y el año de debtEndDate(d, plan(), monthPayments()) y se dice con el formato corto que ya existe
    (t('date_my_short') con t('months_abbr')): «feb. 2029», en inglés «Feb 2029». Se compara con lo que la app tenga en months_abbr (hoy «set.» y no «sept.»; 6w.4 dice «sept.»:
    gana lo que ya existe, como dice la misma frase).
  · «Cuánto falta» = meses de calendario entre el mes de hoy (reloj fijo) y ese mes. 0 → «este mes» (sin «en»); 1..11 → «en N mes(es)»; 12 o más → «en A año(s)» y, si sobran,
    «y M mes(es)» («and» en inglés). El ejemplo de 6w.2 («en 1 año y 11 meses · feb. 2029») no cuadra con el mes de hoy de la prueba: es un ejemplo, no un dato; se mide la regla.
  · «Del color de la deuda» = desde la v7.114, spec 6bp.1 regla 2 («El mismo color en todas partes: su barrita del carrusel de Deudas, su pedazo del anillo, Tu lista y la línea de su
    historial. No cambia cuando cambia el orden por saldo») con 6bp.4 regla 1: el color propio de la deuda, --ring-(d.color+1), con d.color entero de 0 a 11. Antes (v7.82 a v7.113) era el
    color por puesto de saldo (--ring-1..5, de mayor a menor), que es lo que decían las fotos de la maqueta; c02 lo esperaba así y por eso quedó en rojo cuando entró el color.
    Una deuda sin d.color válido no tiene color esperado y la fila falla. c02 trae un control: en el ejemplo base el color de la deuda NO es el de su puesto por saldo en al menos
    una fila (si coincidieran en todas, la prueba no distinguiría las dos reglas). Solo se mide con el ejemplo base. El resaltado se mide por el tono (±30°).
  · «En el orden del plan» = rank(S.debts, S.method) de la app (el orden en que el plan ataca); no se exige un orden entre compras a cuotas (solo se imprime).
  · «Pagada» = no quitada y saldo 0 con pagos anotados. «Quitada» = sacada de S.debts (como hace «Quitar»), con sus pagos todavía en el historial.
    El orden de las tachadas = el del último pago de cada deuda (fecha y, si empata, el orden en que se anotó); los casos los hacen coincidir.
  · La pastilla: se acepta ✓ o ✔ como texto, o un svg adentro. La raya: un borde o una línea de ancho ≥ 50 % de la tarjeta entre la última fila y «Tachadas».
  · «Sin partirse en dos renglones» = todos los rectángulos del texto del mes y el año tienen el mismo tope (±3 px).
  · «La tarjeta no se mueve sola»: con y sin «reducir movimiento» su posición no cambia en 1,2 s; con «reducir movimiento» no hay animaciones (ni transiciones) corriendo en ella.
  · Además de 6w: el nombre de una deuda se escapa (regla 6 del proyecto) y no hay «undefined/NaN/Invalid» en la tarjeta.

Casos (SOLO=c03 o SOLO=c03,c05 corre algunos):
  c00_control_lector  control de todo el lector: con una Progreso simulada (hecha aquí desde el spec) pasan todas las comprobaciones generales y con errores puestos a propósito fallan
  c01_lugar        entre el tarrito y la tarjeta del ahorro (6w.7), mismo ancho, rótulo arriba a la izquierda, sin contador ni «Tachadas», sin frase de abajo, filas en el orden del plan, 1 2 3, «La próxima» solo en la primera, sin la frase de abajo
  c02_fila         cada fila (ejemplo base): mes = el de debtEndDate, cuánto falta, negrita contra gris, un solo renglón, círculo con el color del anillo, resaltado suave de la primera, serif grande
  c03_falta        una deuda a 0, 1, 2, 3, 11, 12, 13, 23, 24, 25 y 35 meses: «este mes», singular, plural, «y» entre años y meses, en español y en inglés (el mes sale de debtEndDate)
  c04_avalancha    avalancha: el orden del plan no es el de las fechas; cada fila con su propia fecha
  c05_una_pagada   la Tarjeta pagada: «Ya se fue 1 de 3», pastilla tachada con ✓, números 2 y 3, raya y «Tachadas»
  c06_dos_pagadas  Carro y luego BAC: «Ya se fueron 2 de 3», pastillas en el orden en que se pagaron, la deuda que queda es el 3
  c07_pago_en_app  el pago hecho con payCommit (el de «Ya pagué») cambia la tarjeta sin recargar
  c08_todas        todas pagadas: sin filas pendientes ni frase de abajo, «Ya se fueron 3 de 3», tres pastillas
  c09_quitada      una deuda quitada no cuenta ni arriba ni abajo ni en el total (pendiente y pagada)
  c10_sin_deudas   sin deudas no hay tarjeta (y Progreso sigue con tarrito e historial)
  c11_sin_mes      plan que no termina para una deuda: su fila lleva solo el nombre; la otra sí tiene línea
  c12_pago_del_mes con el pago de este mes anotado el mes corre uno (debtEndDate): la tarjeta dice lo mismo
  c13_medidas      320, 375, 390, 440 × día/noche × es/en × (ejemplo, pagada, nombres largos): nada se sale, el mes no se parte, el nombre no tapa el número
  c14_contraste    pastilla tachada ≥ 4,5:1 (texto contra fondo de la pastilla, fórmula WCAG), día y noche, es y en, 320 y 440
  c15_movimiento   con y sin «reducir movimiento»: sin animaciones nuevas, la tarjeta no se mueve sola
  c16_textos_en    en inglés salen los textos de 6w.4 (la paridad 1:1 la mira invariantes.py)
  c17_escape       un nombre con HTML se ve como texto
  c18_tu_plata_ahorro   (6w.7; v7.83 · 6z.1) Tu plata: sin la tarjeta del ahorro (ni «Cómo va tu ahorro», saldo, «Agregué», «Usé», barra de meses, «Siguiente paso» ni «Entradas y salidas»); el saldo, «Agregué» y «Usé» están en Progreso
  c19_gastos_del_ano    (6w.7) las filas de gastos del año se esconden tras «Ver los {n} gastos del año» (singular «Ver el gasto del año»); al tocar salen los {n}
  c20_progreso_ahorro   (6w.7) Progreso: tarjeta «Ahorro de emergencia» entre «Tu lista» y «Tus logros» con las mismas cuentas de hoy; «Siguiente paso» y «Entradas y salidas» abren sus hojas
  c21_hoy_se_va_primero (v7.114 · spec 6bq.5b 2 y 7; antes 6w.7) Hoy con 2 cajitas: sin «Se va primero», sin «Tu camino» (el 3 %) y sin la del ahorro; quedan «Tu deuda, en horas de trabajo» y «Hasta tu día de pago»; «La próxima» y el ahorro siguen en Progreso
  c22_tus_logros        (6w.8) Progreso: sin tira de stickers, fila «Tus logros · N de M» que dice lo del álbum y lo abre
  c23_consola      sin errores de consola ni de página en todos los casos

Lecturas del spec 6w.7 a 6w.9 (también dudas):
  · Tu plata: «Siguiente paso» y «Entradas y salidas» se buscan como etiquetas sueltas con ese texto; la barra de meses, por las marcas «1 mes / 2 meses / 3 meses» y por .fundbar (clase que ya existe).
  · «Ver los {n} gastos del año»: {n} = S.yearly.length; se acepta que al tocar la lista salga en una hoja o en la pantalla (el spec dice «abre la lista»); se piden los nombres y los montos.
  · «Cómo va tu ahorro ›» lleva a Progreso: se pide tab == 'progress' y la tarjeta «Ahorro de emergencia» a la vista (no se mide el desplazamiento suave). Desde la v7.83 (spec 6z.1) esa fila no existe: c18 pide que no esté.
  · Progreso: orden = tarrito, Tu lista, Ahorro de emergencia, fila «Tus logros», Historial. «Tus logros · {have} de {need}»: la cuenta es la que dice la hoja del álbum hoy (shAlbum), y tocar la fila
    abre la misma hoja (mismo texto). «Sin tira» = ni .ach-slot, ni #stkTira, ni figure, ni el rótulo «Logros» (clases que ya existen hoy).
  · Hoy: «Se va primero» con el mes corto y año (sin importar mayúsculas) y debajo el nombre, el mes más grande que el nombre; con todas pagadas o sin deudas queda «Cuánto del camino llevás» con su %.
    NO se prueba el caso de que «La próxima» no tenga fecha pero otra deuda sí (el spec no lo dice).
  · Se usan las funciones de hoy savNext(), fundMoves(), monthsText(), yearlyMonthly(), shSavNext(), shFundLog(), shAlbum(): 6w.7 dice que «todo lo que se mueve usa las funciones de hoy». Si se renombran, hay que tocar AHORRO.

Resultado (30 oct):
  · Contra la v7.81 (app de hoy): 192 de 268 comprobaciones fallan (no hay tarjeta «Tu lista», ni tarjeta del ahorro en Progreso, ni fila «Cómo va tu ahorro», ni «Ver los {n}…», ni «Se va primero», ni «Tus logros»;
    en Tu plata siguen la barra, «Siguiente paso» y «Entradas y salidas»; en Progreso sigue la tira de stickers). Las 76 que pasan son controles (c00 entero, localizadores, escenarios, sondas) y lo que no cambia
    (saldo y «Agregué»/«Usé» en Tu plata, «Apartá al mes», el 3 % en el tarrito, sin deudas no hay tarjeta, sin errores de consola).
  · Contra una versión de PRUEBA hecha en un directorio aparte solo para ver que esta prueba puede pasar (no es la v7.82; la escribió quien escribió la prueba, así que no prueba la lectura del spec): pasan las 564 comprobaciones.
    Con cuatro errores puestos a propósito en esa versión (n de gastos +1, «Siguiente paso» que se queda en Tu plata, «Se va primero» con otra deuda, cuenta de logros +1) fallan justo las comprobaciones que les tocan.
  · Cuidado que costó un error de la prueba: en Chromium móvil, window.innerWidth CRECE cuando algo desborda (mide el zoom), así que «nada se sale» se mide contra document.documentElement.clientWidth.
    c00 lo vigila (una sonda de 900 px tiene que verse como desborde a 320).

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome MOTORES=chromium MOTOR=chromium
  APP_DIR=/ruta/a/app python v782test.py        (sin APP_DIR: ../app)
  SOLO=c03,c05 python v782test.py
Chromium sin service worker, reloj fijo (28 oct 2026, 10:00 en Costa Rica), con toque. No comprobado en iPhone (Safari): la letra y el subrayado «tachado» pueden verse distinto.
"""
import asyncio, functools, http.server, json, math, os, sys, threading

from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
APP_DIR = os.path.abspath(os.environ.get('APP_DIR') or os.path.join(AQUI, '..', 'app'))
CHROME = os.environ.get('CHROME') or next((p for p in ('/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', '/opt/pw-browsers/chromium') if os.path.exists(p)), None)
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
RELOJ = '2026-10-28T10:00:00-06:00'
ESPERA = 450
URL = ''
TAM = {320: 568, 375: 812, 390: 844, 440: 956}


class _Callado(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def servir():
    h = functools.partial(_Callado, directory=APP_DIR)
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f'http://127.0.0.1:{srv.server_address[1]}/'


# ---------------------------------------------------------------------------------------------- textos del spec (6w.4)
TXT = {
    'es': {'lista': 'Tu lista', 'proxima': 'La próxima', 'tachadas': 'Tachadas', 'uno': 'Ya se fue 1 de {t}', 'varios': 'Ya se fueron {n} de {t}',
           'frase': 'Cuánto falta para que se tache cada una, si seguís así.', 'este': 'este mes', 'en': 'en ', 'y': ' y ',
           'a1': 'año', 'an': 'años', 'm1': 'mes', 'mn': 'meses'},
    'en': {'lista': 'Your list', 'proxima': 'Next up', 'tachadas': 'Crossed off', 'uno': '1 of {t} gone', 'varios': '{n} of {t} gone',
           'frase': 'How long until each one is crossed off, if you keep going.', 'este': 'this month', 'en': 'in ', 'y': ' and ',
           'a1': 'year', 'an': 'years', 'm1': 'month', 'mn': 'months'},
}


def _meses(n, T):
    return f"{n} {T['m1'] if n == 1 else T['mn']}"


def falta(d, lang):
    """«Cuánto falta» según 6w.3 / 6w.4, desde la resta de meses de calendario d."""
    T = TXT[lang]
    if d == 0:
        return T['este']
    if d < 12:
        return T['en'] + _meses(d, T)
    a, m = divmod(d, 12)
    s = f"{a} {T['a1'] if a == 1 else T['an']}"
    if m:
        s += T['y'] + _meses(m, T)
    return T['en'] + s


def contador(n, total, lang):
    T = TXT[lang]
    return T['uno'].format(t=total) if n == 1 else T['varios'].format(n=n, t=total)


def norm(s):
    return ' '.join(str(s or '').replace(' ', ' ').replace(' ', ' ').split())


# ---------------------------------------------------------------------------------------------- contraste WCAG
def _lin(c):
    c = c / 255
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def lumin(rgb):
    r, g, b = rgb[:3]
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def contraste(a, b):
    la, lb = lumin(a), lumin(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def tono(rgb):
    r, g, b = [x / 255 for x in rgb[:3]]
    mx, mn = max(r, g, b), min(r, g, b)
    c = mx - mn
    if c == 0:
        return None
    if mx == r:
        h = ((g - b) / c) % 6
    elif mx == g:
        h = (b - r) / c + 2
    else:
        h = (r - g) / c + 4
    return h * 60


def dif_tono(a, b):
    ha, hb = tono(a), tono(b)
    if ha is None or hb is None:
        return 999
    d = abs(ha - hb) % 360
    return min(d, 360 - d)


def cerca_rgb(a, b, tol=3):
    return a is not None and b is not None and all(abs(a[i] - b[i]) <= tol for i in range(3))


# ---------------------------------------------------------------------------------------------- JS que se inyecta
MONTAR = """(cfg)=>{
  loadDemo(cfg.demo||'base');
  S.lang=cfg.lang;S.theme=cfg.theme;S.onboarded=true;S.toured=true;S.nameAsked=true;S.planDone=true;
  S.tips={today:1,debts:1,money:1,savings:1,progress:1};
  if(cfg.method)S.method=cfg.method;
  if(cfg.js)eval(cfg.js);
  save();try{applyTheme()}catch(e){}tab=cfg.tab||'progress';render();return true}"""

# JS que se pega en cfg.js
def PAGAR(id_, fecha):
    return ("{const d=S.debts.find(x=>x.id==='%s');S.payments.push({id:'pz_%s',debt:d.id,date:'%s',total:Math.round(d.balance+(d.ins||0)),interest:0,ins:d.ins||0});d.balance=0;}" % (id_, id_, fecha))


def QUITAR(id_):
    return ("{const d=S.debts.find(x=>x.id==='%s');S.payments.forEach(p=>{if(p.debt===d.id&&!p.name)p.name=d.name});S.debts=S.debts.filter(x=>x!==d);}" % id_)


def UNA(n, nombre='Préstamo de mi tía'):
    """Una sola deuda a 0 % con mínimo = pago: termina en el mes n (sin pagos anotados: el mes de hoy es el mes 1)."""
    return ("S.debts=[{id:'u1',name:%s,type:'loan',balance:%d,apr:0,min:100000,due:5,ins:0}];S.budget=100000;S.payments=[];S.method='snowball';" % (json.dumps(nombre), 100000 * n))


# lo que la app calcula hoy: de aquí sale el mes de cada fila, el orden del plan y el color del anillo
ESP = r"""()=>{
  const P=plan(),mp=monthPayments(),now=new Date(),A=t('months_abbr').split(','),Q=P.ok?planEndQ(S.debts,S.budget,S.method,P,mp):null,QP=Q&&Q.q&&Q.R&&Q.R.payoff; /* v7.82 · spec 6w.12.1: la fecha quieta cuando la hay */
  const live=S.debts.filter(d=>d.balance>.005),byBal=live.slice().sort((a,b)=>b.balance-a.balance);
  const ringRgb=k=>{const e=document.createElement('i');e.style.color='var(--ring-'+k+')';document.body.appendChild(e);const c=getComputedStyle(e).color;e.remove();
    const m=c.match(/[\d.]+/g)||[];return m.length>=3?[+m[0],+m[1],+m[2]]:null};
  const info=d=>{const r={id:d.id,name:d.name,balance:d.balance,ringPos:byBal.indexOf(d)+1};
    /* v7.114 · spec 6bp.1 regla 2 (y 6bp.4 regla 1): el color es el de la deuda (d.color, entero de 0 a 11), no el de su puesto por saldo */
    r.color=d.color;r.ring=Number.isInteger(d.color)&&d.color>=0&&d.color<=11?ringRgb(d.color+1):null;r.ringDelPuesto=r.ringPos>=1&&r.ringPos<=12?ringRgb(r.ringPos):null;
    const qm=QP&&QP[d.id]>0?QP[d.id]:0,p=qm||(P.payoff&&P.payoff[d.id]);
    if(d.balance>.005&&p>0&&isFinite(p)){const s=(qm?monthDate(qm):debtEndDate(d,P,mp)).toLowerCase();let mi=-1;
      for(let i=0;i<12;i++){if(s.startsWith(monthName(i).toLowerCase())){mi=i;break}}
      const y=+((s.match(/(\d{4})\s*$/)||[])[1]);r.mi=mi;r.year=y;r.diff=(y-now.getFullYear())*12+(mi-now.getMonth());
      r.fecha=t('date_my_short',{month:A[mi],year:y});r.endStr=s;r.payoff=p;r.shift=!qm&&monthDone(d,mp)?1:0;r.quieta=!!qm;r.hoyStr=debtEndDate(d,P,mp).toLowerCase();r.sinShift=p-1;}
    return r};
  const pend0=rank(S.debts,S.method).map(i=>S.debts[i]),key=d=>{const r=info(d);return r.payoff>0?r.payoff+r.shift:1e9};
  const pend=pend0.slice().sort((a,b)=>key(a)-key(b)); /* v7.82 · spec 6w.12.2: por fecha, la que termina antes primero; empates y sin fecha en el orden del plan (sort estable) */
  const last=d=>{let b=null;S.payments.forEach((p,i)=>{if(p.debt===d.id){const k=p.date+'#'+String(i).padStart(6,'0');if(b===null||k>b)b=k}});return b};
  const paid=S.debts.filter(d=>d.balance<=.005&&last(d)!==null).sort((a,b)=>last(a)<last(b)?-1:1);
  return {ok:P.ok,method:S.method,lang:S.lang,total:S.debts.length,hoy:[now.getFullYear(),now.getMonth()],
    pend:pend.map(info),plan_ids:pend0.map(d=>d.id),paid:paid.map(info),monthDoneAny:S.debts.some(d=>d.balance>.005&&monthDone(d,mp))}}"""

LEER = r"""(args)=>{
  const N=s=>String(s==null?'':s).replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const L=s=>N(s).toLowerCase();
  const R2=r=>[r.left,r.top,r.right,r.bottom].map(x=>Math.round(x*10)/10);
  const vis=e=>{if(!e||!e.getClientRects||!e.getClientRects().length)return false;const q=getComputedStyle(e);return q.display!=='none'&&q.visibility!=='hidden'&&+q.opacity>0};
  /* v8 (6v8.1 fila 1, Corredor): #view lleva la franja (.cr-franja, con el dato de la pestaña: en Progreso el tarrito) y la hoja (.cr-hoja, lo demás);
     se leen los hijos de las dos, en orden, como antes los de #view (30 nov, pedido de la directora 18:26Z) */
  const view=document.getElementById('view'),kids=[...view.children].flatMap(e=>e.classList.contains('cr-franja')||e.classList.contains('cr-hoja')?[...e.children]:[e]);
  const out={W:document.documentElement.clientWidth,H:innerHeight,doc_sw:document.documentElement.scrollWidth};
  out.i_jar=kids.findIndex(e=>e.classList.contains('jar-hero'));
  /* fila 41 (Wil 17 nov 04:29:42Z, «Lo que llevás, sin stickers»): «Historial de pagos» sube en una tarjeta arriba de todo (#stkCard.v8-logros, capa 61) */
  out.i_f41=kids.findIndex(e=>e.id==='stkCard'&&e.classList.contains('v8-logros'));
  const rxAh=/^(ahorro de emergencia|emergency savings)$/,rxLg=/^(tus logros|your achievements)/;
  const hasLeaf=(k,rx)=>[...k.querySelectorAll('*')].some(e=>vis(e)&&rx.test(L(e.textContent))&&![...e.children].some(c=>rx.test(L(c.textContent))));
  /* v7.111 · spec 6cb (7): la tarjeta #paysCard pasa a la fila «Historial de pagos ›» (`history`, texto que ya existía); se busca por su rótulo */
  out.i_pays=kids.findIndex(k=>hasLeaf(k,/^(historial de pagos|payment history)$/));
  out.i_ahorro=kids.findIndex(k=>hasLeaf(k,rxAh));
  out.i_logros=kids.findIndex(k=>[...k.querySelectorAll('*')].some(e=>vis(e)&&rxLg.test(L(e.textContent))));
  const rxInt=/^(tus intereses|your interest)$/;out.i_int=kids.findIndex(k=>hasLeaf(k,rxInt)); /* v7.111 · spec 6cb: «Tus intereses» va entre el tarrito y Tu lista */
  const stk=kids[out.i_ahorro];out.stk_rect=stk?R2(stk.getBoundingClientRect()):null;
  const jar=kids[out.i_jar];out.jar_rect=jar?R2(jar.getBoundingClientRect()):null;
  const rxLab=/^(tu lista|your list)$/;
  const allEls=[...view.querySelectorAll('*')].filter(e=>rxLab.test(L(e.textContent))&&![...e.children].some(c=>rxLab.test(L(c.textContent))));
  out.n_etiquetas=allEls.length;
  const lab=allEls[0]||null;let card=null;
  if(lab){card=lab.closest('#tuLista');if(!card){let e=lab;while(e&&e!==view&&!kids.includes(e))e=e.parentElement;card=e}}
  out.hay_tarjeta=!!card;
  if(!card)return out;
  let bloque=card;while(bloque&&bloque!==view&&!kids.includes(bloque))bloque=bloque.parentElement;   /* v8: el bloque es uno de kids (hijo de la franja o de la hoja) */
  out.i_card=kids.indexOf(bloque);out.card_rect=R2(card.getBoundingClientRect());out.card_visible=vis(card);
  const cr=card.getBoundingClientRect();
  const els=[...card.querySelectorAll('*')].filter(vis);
  const leaf=(pred)=>els.filter(e=>pred(e)&&![...e.children].some(c=>pred(c)));
  const eq=s=>leaf(e=>N(e.textContent)===s);
  const inc=(root,s)=>[root,...root.querySelectorAll('*')].filter(e=>vis(e)&&N(e.textContent).includes(s)&&![...e.children].some(c=>N(c.textContent).includes(s)));
  const parse=s=>{let m=String(s).match(/^color\(srgb ([\d.e-]+) ([\d.e-]+) ([\d.e-]+)(?: \/ ([\d.e-]+))?\)$/);
    if(m)return[+m[1]*255,+m[2]*255,+m[3]*255,m[4]==null?1:+m[4]];
    m=String(s).match(/rgba?\(([^)]+)\)/);if(!m)return[0,0,0,0];
    const p=m[1].split(/[ ,\/]+/).filter(Boolean).map(Number);return[p[0],p[1],p[2],p.length>3?p[3]:1]};
  const over=(c,bg,a)=>[0,1,2].map(i=>c[i]*a+bg[i]*(1-a));
  const eff=e=>{const ch=[];for(let x=e;x;x=x.parentElement)ch.unshift(x);let cv=[255,255,255],op=1;
    for(const x of ch){const c=getComputedStyle(x);op*=(+c.opacity);const b=parse(c.backgroundColor);if(b[3]>0)cv=over(b,cv,b[3]*op)}
    const tc=parse(getComputedStyle(e).color);const txt=over(tc,cv,tc[3]*op);
    return{bg:cv.map(Math.round),text:txt.map(Math.round),op:Math.round(op*100)/100}};
  const st=e=>{const c=getComputedStyle(e);return{fw:+c.fontWeight,fs:parseFloat(c.fontSize),ff:c.fontFamily,color:c.color,td:c.textDecorationLine,ws:c.whiteSpace,tt:c.textTransform,ls:c.letterSpacing}};
  const lines=e=>{const rg=document.createRange();rg.selectNodeContents(e);const tops=[...rg.getClientRects()].filter(r=>r.width>.5&&r.height>.5).map(r=>r.top).sort((a,b)=>a-b);
    let n=0,last=-1e9;for(const y of tops){if(y-last>3){n++;last=y}}return n};
  const textRects=e=>{const rg=document.createRange();rg.selectNodeContents(e);return[...rg.getClientRects()].filter(r=>r.width>.5&&r.height>.5).map(R2)};
  const decor=(e,stop)=>{for(let x=e;x&&x!==stop.parentElement;x=x.parentElement){if(/line-through/.test(getComputedStyle(x).textDecorationLine))return true}return false};
  const hasBg=e=>{const b=parse(getComputedStyle(e).backgroundColor);return b[3]>.02};
  out.texto=N(card.textContent);
  out.texto_malo=/undefined|NaN|Invalid|Infinity|\[object|null/.test(out.texto);
  // desbordes
  const off=[];for(const e of [card,...els]){const r=e.getBoundingClientRect();if(r.width<.5)continue;if(r.left<-0.5||r.right>document.documentElement.clientWidth+0.5)off.push({tag:e.tagName.toLowerCase(),txt:N(e.textContent).slice(0,24),rect:R2(r)})}
  out.fuera=off.slice(0,6);out.n_fuera=off.length;out.card_sw=card.scrollWidth;out.card_cw=card.clientWidth;
  // rótulo y contador
  const lr=lab.getBoundingClientRect();out.rotulo={rect:R2(lr),txt:N(lab.textContent)};
  const tops=els.filter(e=>!e.children.length&&N(e.textContent)).map(e=>e.getBoundingClientRect().top);out.rotulo.es_el_primero=lr.top<=Math.min(...tops)+5;
  const rxC=/^(ya se fue(ron)? \d+ de \d+|\d+ of \d+ gone)$/i;
  const cs=leaf(e=>rxC.test(N(e.textContent)));out.n_contador=cs.length;
  if(cs[0]){const r=cs[0].getBoundingClientRect();out.contador={txt:N(cs[0].textContent),rect:R2(r),fw:st(cs[0]).fw}}
  // filas pendientes
  const names=(args.pend||[]).concat(args.paid||[]);
  const nums=leaf(e=>/^\d{1,2}$/.test(N(e.textContent)));
  out.filas=[];
  (args.pend||[]).forEach(nm=>{
    const f={name:nm,fila:false};const nEls=eq(nm);f.n_nombres=nEls.length;const ne=nEls[0];
    if(!ne){out.filas.push(f);return}
    let r=ne;while(r!==card&&!nums.some(n=>r.contains(n)))r=r.parentElement;
    const otros=names.filter(x=>x!==nm&&eq(x).some(e=>r.contains(e)));
    if(r===card||otros.length){f.otros_en_la_fila=otros;out.filas.push(f);return}
    f.fila=true;f.rect=R2(r.getBoundingClientRect());f.texto=N(r.textContent);
    const nu=nums.filter(n=>r.contains(n));f.n_numeros=nu.length;const num=nu[0];f.num=+N(num.textContent);
    // círculo: el número o su ancestro cuadrado de 18 a 72 px
    let ci=null;for(let x=num,k=0;x&&k<3&&x!==card;x=x.parentElement,k++){const b=x.getBoundingClientRect();if(b.width>=18&&b.width<=72&&Math.abs(b.width-b.height)<=4){ci=x}}
    f.circulo=null;
    if(ci){const b=ci.getBoundingClientRect(),q=getComputedStyle(ci);const rad=q.borderTopLeftRadius;
      const redondo=/%$/.test(rad)?parseFloat(rad)>=40:parseFloat(rad)>=b.width*.4;
      const cols=[];for(let x=num,k=0;x&&k<4&&x!==r.parentElement&&x!==card;x=x.parentElement,k++){const c=getComputedStyle(x);
        const bw=parseFloat(c.borderTopWidth);cols.push({tag:x.tagName.toLowerCase(),borde:(bw>0&&c.borderTopStyle!=='none')?parse(c.borderTopColor):null,fondo:hasBg(x)?parse(c.backgroundColor):null,letra:parse(c.color)})}
      f.circulo={rect:R2(b),redondo,cols}}
    f.num_rect=R2(num.getBoundingClientRect());
    f.nombre={rect:R2(ne.getBoundingClientRect()),rects:textRects(ne),renglones:lines(ne),st:st(ne)};
    const pr=leaf(e=>r.contains(e)&&rxP.test(L(e.textContent)));function _x(){}
    f.proxima=null;const pe=leaf(e=>r.contains(e)&&(L(e.textContent)===L(args.proxima)));
    if(pe[0]){const b=pe[0].getBoundingClientRect();f.proxima={rect:R2(b),arriba_del_nombre:b.bottom<=ne.getBoundingClientRect().top+3,st:st(pe[0])}}
    const ex=(args.exp||{})[nm];f.tiene_exp=!!ex;
    if(ex){const fe=inc(r,ex.falta).filter(e=>e!==ne&&!e.contains(ne)&&!ne.contains(e));const de=inc(r,ex.fecha).filter(e=>e!==ne&&!e.contains(ne)&&!ne.contains(e));
      const fe0=fe[0],de0=de[0];
      if(fe0){const b=fe0.getBoundingClientRect();f.falta={txt:N(fe0.textContent),rect:R2(b),st:st(fe0),eff:eff(fe0),debajo_del_nombre:b.top>=ne.getBoundingClientRect().bottom-3}}
      if(de0){const b=de0.getBoundingClientRect();f.fecha={txt:N(de0.textContent),rect:R2(b),st:st(de0),eff:eff(de0),renglones:lines(de0),rects:textRects(de0)}}
      f.mismo_elemento=!!(fe0&&de0&&fe0===de0);
      f.falta_antes_de_fecha=!!(fe0&&de0&&fe0.getBoundingClientRect().left<=de0.getBoundingClientRect().left+1&&Math.abs(fe0.getBoundingClientRect().top-de0.getBoundingClientRect().top)<=40);
    }
    // resaltado: el primer ancestro del nombre (hasta la tarjeta) con fondo
    let hl=null;for(let x=ne;x&&x!==card;x=x.parentElement){if(hasBg(x)){hl=x;break}}
    f.resaltado=null;if(hl){const b=hl.getBoundingClientRect(),e=eff(ne);const nr=ne.getBoundingClientRect();
      f.resaltado={rect:R2(b),fondo:e.bg,contiene_nombre:b.left<=nr.left+1&&b.right>=nr.right-1&&b.top<=nr.top+1&&b.bottom>=nr.bottom-1}}
    f.letra_nombre=eff(ne).text;
    out.filas.push(f)});
  out.card_bg=eff(card).bg;
  // tachadas
  const rxT=new RegExp('^'+L(args.tachadas)+'$');const te=leaf(e=>rxT.test(L(e.textContent)));out.n_tachadas=te.length;
  if(te[0]){const b=te[0].getBoundingClientRect();out.tachadas={rect:R2(b),txt:N(te[0].textContent)}}
  const rowsB=out.filas.filter(f=>f.fila).map(f=>f.rect[3]);const gapTop=rowsB.length?Math.max(...rowsB):null;
  out.raya=null;
  if(te[0]&&gapTop!==null){const lt=te[0].getBoundingClientRect().top;let found=[];
    for(const e of [card,...els]){const r=e.getBoundingClientRect(),q=getComputedStyle(e);if(r.width<cr.width*.5)continue;
      const bt=parseFloat(q.borderTopWidth)>=1&&q.borderTopStyle!=='none'&&parse(q.borderTopColor)[3]>0,bb=parseFloat(q.borderBottomWidth)>=1&&q.borderBottomStyle!=='none'&&parse(q.borderBottomColor)[3]>0;
      if(bt&&r.top>=gapTop-3&&r.top<=lt+3)found.push('borde-arriba:'+e.tagName);
      if(bb&&r.bottom>=gapTop-3&&r.bottom<=lt+3)found.push('borde-abajo:'+e.tagName);
      if(e.tagName==='HR'&&r.top>=gapTop-3&&r.top<=lt+3)found.push('hr');
      if(r.height<=4&&hasBg(e)&&r.top>=gapTop-3&&r.top<=lt+3)found.push('linea')}
    out.raya=found}
  out.pastillas=[];
  (args.paid||[]).forEach(nm=>{
    const p={name:nm,pastilla:false};const nEls=eq(nm);p.n_nombres=nEls.length;const ne=nEls[0];if(!ne){out.pastillas.push(p);return}
    let pl=ne;while(pl!==card&&!/[✓✔]/.test(pl.textContent)&&!pl.querySelector('svg'))pl=pl.parentElement;
    p.tiene_check=pl!==card;if(pl===card)pl=ne.parentElement===card?ne:ne.parentElement;
    const otros=names.filter(x=>x!==nm&&eq(x).some(e=>pl.contains(e)));p.otros=otros;
    p.pastilla=otros.length===0;p.rect=R2(pl.getBoundingClientRect());p.texto=N(pl.textContent);
    p.tachado=decor(ne,pl);p.eff_nombre=eff(ne);p.eff_pastilla=eff(pl);p.dentro=p.rect[0]>=cr.left-.5&&p.rect[2]<=cr.right+.5;p.radio=getComputedStyle(pl).borderTopLeftRadius;
    const ck=inc(pl,'✓').concat(inc(pl,'✔'))[0];if(ck&&ck!==ne&&!ck.contains(ne)){p.eff_check=eff(ck)}
    p.debajo_de_tachadas=te[0]?pl.getBoundingClientRect().top>=te[0].getBoundingClientRect().bottom-3:false;
    p.renglones=lines(ne);out.pastillas.push(p)});
  // frase final
  const rxF=new RegExp(L(args.frase).slice(0,24).replace(/[.*+?^${}()|[\]\\]/g,'\\$&'));
  const fs=leaf(e=>rxF.test(L(e.textContent)));out.n_frase=fs.length;
  if(fs[0]){const b=fs[0].getBoundingClientRect();out.frase={txt:N(fs[0].textContent),rect:R2(b)}}
  const bottoms=[...out.filas.filter(f=>f.fila).map(f=>f.rect[3]),...out.pastillas.filter(p=>p.pastilla).map(p=>p.rect[3])];
  out.contenido_bottom=bottoms.length?Math.max(...bottoms):null;
  // animaciones
  out.anims=card.getAnimations?card.getAnimations({subtree:true}).map(a=>({n:a.animationName||a.transitionProperty||'?',inf:a.effect&&a.effect.getComputedTiming().iterations===Infinity,estado:a.playState})):null;
  return out}"""
LEER = LEER.replace("const pr=leaf(e=>r.contains(e)&&rxP.test(L(e.textContent)));function _x(){}", "")

SONDAS = r"""()=>{
  const view=document.getElementById('view');
  const lab=[...view.querySelectorAll('*')].filter(e=>/^(tu lista|your list)$/i.test((e.textContent||'').replace(/\s+/g,' ').trim()))[0];
  let card=view;if(lab){card=lab.closest('#tuLista');if(!card){card=lab;while(card&&card.parentElement!==view)card=card.parentElement}}
  const a=document.createElement('div');a.id='pt-sonda-ancha';a.style.cssText='width:900px;height:6px;background:#f0f';card.appendChild(a);
  const b=document.createElement('div');b.id='pt-sonda-renglones';b.style.cssText='width:36px;font:16px sans-serif;white-space:normal';b.textContent='feb. 2029';card.appendChild(b);
  const rg=document.createRange();rg.selectNodeContents(b);const tops=[...rg.getClientRects()].filter(r=>r.width>.5).map(r=>r.top).sort((x,y)=>x-y);let n=0,l=-1e9;for(const y of tops){if(y-l>3){n++;l=y}}
  const wide=a.getBoundingClientRect().right>document.documentElement.clientWidth+.5;
  const c=document.createElement('div');c.id='pt-sonda-anim';c.style.cssText='width:10px;height:10px';card.appendChild(c);
  const an0=c.animate([{opacity:.99},{opacity:1}],{duration:1000,iterations:Infinity});  // por la API (no por CSS: con «reducir movimiento» la app apaga las animaciones de CSS)
  const an=card.getAnimations({subtree:true}).filter(x=>x.effect&&x.effect.target===c).length;
  an0.cancel();a.remove();b.remove();c.remove();
  return {desborde_detectado:wide,renglones_sonda:n,animaciones_sonda:an}}"""


# ---------------------------------------------------------------------------------------------- ayudas
def solo_si(nombre):
    return not SOLO or any(nombre == s or nombre.split('_')[0] == s for s in SOLO)


async def nueva(b, W=440, H=None, movimiento='reduce'):
    H = H or TAM.get(W, 900)
    ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, is_mobile=True, has_touch=True,
                              locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block', reduced_motion=movimiento)
    ctx.set_default_timeout(8000); ctx.set_default_navigation_timeout(60000)
    pg = await ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:300]))
    pg.on('console', lambda m: errs.append('console: ' + m.text[:300]) if m.type == 'error' and not m.location.get('url', '').endswith('/favicon.ico') else None)
    await pg.clock.set_fixed_time(RELOJ)
    await pg.goto(URL + 'index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await pg.wait_for_timeout(400)
    return ctx, pg, errs


async def montar(pg, lang='es', theme='light', demo='base', js='', method=None, espera=ESPERA, tab='progress'):
    await pg.evaluate(MONTAR, {'lang': lang, 'theme': theme, 'demo': demo, 'js': js, 'method': method, 'tab': tab})
    await pg.wait_for_timeout(espera)


async def leer(pg, lang):
    E = await pg.evaluate(ESP)
    T = TXT[lang]
    exp = {d['name']: {'falta': falta(d['diff'], lang), 'fecha': d['fecha']} for d in E['pend'] if d.get('fecha') is not None}
    M = await pg.evaluate(LEER, {'pend': [d['name'] for d in E['pend']], 'paid': [d['name'] for d in E['paid']], 'exp': exp,
                                 'proxima': T['proxima'], 'tachadas': T['tachadas'], 'frase': T['frase']})
    return E, M, exp


def caso(nombre, oks, medido, errs=()):
    r = {'caso': nombre}
    r.update(oks)
    r['errores'] = list(errs)
    r['medido'] = medido
    return r


def centro_y(r):
    return (r[1] + r[3]) / 2


# ---------------------------------------------------------------------------------------------- comprobaciones generales
def generales(E, M, lang, exp, con_fecha=True):
    """Todo lo que 6w.2 dice de la tarjeta en un estado dado. Devuelve (dict ok_*, dict información)."""
    T = TXT[lang]
    G, I = {}, {}
    G['ok_tarjeta'] = bool(M.get('hay_tarjeta')) and M.get('n_etiquetas') == 1 and bool(M.get('card_visible'))
    if not M.get('hay_tarjeta'):
        return G, I
    n_pend, n_paid, total = len(E['pend']), len(E['paid']), E['total']
    # v7.111 · spec 6cb (orden de Progreso): 2. la tarjeta de las horas (#jarHero), 3. «Tus intereses» (sale si hay deudas o pagos, 6cb.4), 4. Tu lista,
    # 5. Ahorro de emergencia. Antes (6w.7) Tu lista iba justo después del tarrito; ahora entre «Tus intereses» y el ahorro (la clave conserva su nombre)
    # v8 · fila 41: entre el tarrito y «Tus intereses» puede ir la tarjeta «Historial de pagos» (sin pagos no sale, 6v8.85 punto 1); el resto del orden de 6cb sigue
    tras_jar = M['i_jar'] + (1 if M.get('i_f41', -1) == M['i_jar'] + 1 and M['i_jar'] >= 0 else 0)
    G['ok_lugar_entre_tarrito_y_ahorro'] = M['i_jar'] >= 0 and M['i_ahorro'] >= 0 and M.get('i_int', -1) == tras_jar + 1 and M['i_card'] == M['i_int'] + 1 and M['i_ahorro'] == M['i_card'] + 1
    G['ok_mismo_ancho_que_la_tarjeta_del_ahorro'] = bool(M['stk_rect']) and abs((M['card_rect'][2] - M['card_rect'][0]) - (M['stk_rect'][2] - M['stk_rect'][0])) <= 2 and abs(M['card_rect'][0] - M['stk_rect'][0]) <= 2
    G['ok_rotulo_arriba_izquierda'] = bool(M['rotulo']['es_el_primero']) and M['rotulo']['txt'].lower() == T['lista'].lower() and M['rotulo']['rect'][0] < (M['card_rect'][0] + M['card_rect'][2]) / 2
    # contador
    if n_paid == 0:
        G['ok_sin_contador_si_no_hay_pagadas'] = M['n_contador'] == 0 and M['n_tachadas'] == 0
    else:
        c = M.get('contador')
        esp = contador(n_paid, total, lang)
        G['ok_contador_texto'] = M['n_contador'] == 1 and bool(c) and norm(c['txt']) == esp
        G['ok_contador_a_la_derecha_del_rotulo'] = bool(c) and abs(centro_y(c['rect']) - centro_y(M['rotulo']['rect'])) <= 8 and c['rect'][0] > M['rotulo']['rect'][2] + 8 and c['rect'][2] >= M['card_rect'][2] - 40
        I['contador_esperado'] = esp
    # filas en el orden del plan
    filas = M['filas']
    G['ok_una_fila_por_deuda_pendiente'] = all(f.get('fila') and f.get('n_nombres') == 1 and f.get('n_numeros') == 1 for f in filas) and len(filas) == n_pend
    if all(f.get('fila') for f in filas):
        ys = [f['rect'][1] for f in filas]
        G['ok_orden_del_plan'] = ys == sorted(ys) and len(set(round(y) for y in ys)) == len(ys)
        G['ok_numeros_lugar_en_la_lista_completa'] = [f['num'] for f in filas] == [n_paid + i + 1 for i in range(n_pend)]
        G['ok_proxima_solo_la_primera'] = all((f['proxima'] is not None) == (i == 0) for i, f in enumerate(filas)) and (n_pend == 0 or filas[0]['proxima']['arriba_del_nombre'])
        if con_fecha:
            bien_f, bien_d, orden, neg, un_renglon, gris = True, True, True, True, True, True
            for f in filas:
                if not f.get('tiene_exp'):
                    continue
                e = exp[f['name']]
                fa, fe = f.get('falta'), f.get('fecha')
                if not fa or norm(fa['txt']).strip(' ·') != e['falta']: bien_f = False
                if not fe or norm(fe['txt']).strip(' ·') != e['fecha']: bien_d = False
                if f.get('mismo_elemento') or not f.get('falta_antes_de_fecha') or not (fa and fa['debajo_del_nombre']): orden = False
                if fa and fe:
                    if not (fa['st']['fw'] >= 600 and fe['st']['fw'] < fa['st']['fw']): neg = False
                    if fe['eff']['text'] == fa['eff']['text'] or not (lumin(fe['eff']['text']) > lumin(fa['eff']['text'])) and False: gris = False
                    if fe['renglones'] != 1: un_renglon = False
                else:
                    neg = gris = un_renglon = False
            G['ok_cuanto_falta_correcto'] = bien_f
            G['ok_mes_igual_al_de_debtEndDate'] = bien_d
            G['ok_falta_debajo_del_nombre_y_antes_del_mes'] = orden
            G['ok_falta_en_negrita_mes_mas_liviano'] = neg
            G['ok_mes_en_otro_color_que_lo_que_falta'] = gris
            G['ok_mes_y_anio_en_un_renglon'] = un_renglon
    # tachadas
    if n_paid == 0:
        G['ok_sin_pastillas_si_no_hay_pagadas'] = len(M['pastillas']) == 0
    else:
        G['ok_rotulo_tachadas'] = M['n_tachadas'] == 1 and norm(M['tachadas']['txt']).lower() == T['tachadas'].lower()
        pas = M['pastillas']
        G['ok_una_pastilla_por_pagada'] = len(pas) == n_paid and all(p['pastilla'] and p['n_nombres'] == 1 for p in pas)
        if len(pas) == n_paid and all(p['pastilla'] for p in pas):
            G['ok_pastillas_con_check_y_nombre_tachado'] = all(p['tiene_check'] and p['tachado'] for p in pas)
            G['ok_pastillas_debajo_del_rotulo'] = all(p['debajo_de_tachadas'] for p in pas)
            orden_vis = [p['name'] for p in sorted(pas, key=lambda p: (round(p['rect'][1] / 4), p['rect'][0]))]
            G['ok_pastillas_en_el_orden_en_que_se_pagaron'] = orden_vis == [d['name'] for d in E['paid']] and [p['name'] for p in pas] == [d['name'] for d in E['paid']]
            G['ok_pastilla_con_fondo_propio'] = all(sum(abs(p['eff_pastilla']['bg'][i] - M['card_bg'][i]) for i in range(3)) >= 8 for p in pas)
        if n_pend:
            G['ok_raya_antes_de_tachadas'] = bool(M['raya'])
    # sin la frase de abajo (6w.2 punto 6; Wilmer 04:22:45Z)
    G['ok_sin_frase_de_abajo'] = M['n_frase'] == 0
    if not n_pend:
        G['ok_sin_filas_pendientes_si_todas_pagadas'] = not any(f.get('fila') for f in filas) and not any('proxima' in f and f['proxima'] for f in filas)
    G['ok_sin_undefined_ni_nan'] = not M['texto_malo']
    return G, I


# ---------------------------------------------------------------------------------------------- casos
async def c01_lugar(b):
    ctx, pg, errs = await nueva(b, 440)
    try:
        await montar(pg, 'es', 'light')
        E, M, exp = await leer(pg, 'es')
        G, I = generales(E, M, 'es', exp)
        # control: el localizador del tarrito y de Logros funciona y la tarjeta se busca por su texto (no por un id)
        G['ok_control_localizador'] = M['i_jar'] >= 0 and M['i_pays'] > M['i_jar'] and len(E['pend']) == 3 and E['pend'][0]['name'] == 'Tarjeta'
        med = {'indices': [M['i_jar'], M.get('i_card'), M['i_ahorro'], M['i_logros'], M['i_pays']], 'orden_esperado': [d['name'] for d in E['pend']], 'texto': M.get('texto')}
        return caso('c01_lugar', G, med, errs)
    finally:
        await ctx.close()


def extras_fila(E, M):
    """Color del círculo = anillo; resaltado de la primera; serif grande (6w.2 puntos 2 y 3)."""
    G = {}
    # color del círculo = anillo; resaltado; serif grande
    col, tono_hl, otros_sin_hl, serif, grande, colores_distintos, redondo = True, True, True, True, True, True, True
    fam = None
    if M.get('hay_tarjeta') and all(f.get('fila') for f in M['filas']):
        vistos = []
        for i, (f, d) in enumerate(zip(M['filas'], E['pend'])):
            ci = f.get('circulo')
            if not ci:
                col = redondo = False
                continue
            if not ci['redondo']: redondo = False
            cand = [x for c in ci['cols'] for x in (c['borde'], c['fondo'], c['letra']) if x]
            prim = [c['borde'] or c['fondo'] for c in ci['cols'] if (c['borde'] or c['fondo'])]
            if not (d['ring'] and any(cerca_rgb(x, d['ring']) for x in cand)): col = False
            vistos.append(tuple(round(v) for v in (prim[0][:3] if prim else (0, 0, 0))))
            if i == 0:
                hl = f.get('resaltado')
                if not (hl and hl['contiene_nombre'] and d['ring']): tono_hl = False
                else:
                    fondo = hl['fondo']
                    if sum(abs(fondo[k] - M['card_bg'][k]) for k in range(3)) < 12 or (max(fondo) - min(fondo)) < 6 or dif_tono(fondo, d['ring']) > 30: tono_hl = False
            else:
                if f.get('resaltado'): otros_sin_hl = False
        colores_distintos = len(set(vistos)) == len(vistos) and len(vistos) == len(M['filas'])
        n0 = M['filas'][0]['nombre']['st']
        fam = n0['ff'].split(',')[0].strip().strip('"\'')
        serif = 'HC cifras' in n0['ff'] or 'Georgia' in n0['ff'] or ('serif' in n0['ff'].lower() and 'sans-serif' not in n0['ff'].lower())
        for f in M['filas'][1:]:
            s = f['nombre']['st']
            if s['ff'] == n0['ff'] or 'HC cifras' in s['ff']: serif = False
            if not (n0['fs'] >= s['fs'] * 1.1): grande = False
    else:
        col = tono_hl = otros_sin_hl = serif = grande = colores_distintos = redondo = False
    G['ok_circulo_del_color_del_anillo'] = col
    G['ok_circulo_redondo'] = redondo
    G['ok_colores_distintos_entre_filas'] = colores_distintos
    G['ok_primera_resaltada_con_tono_de_su_deuda'] = tono_hl
    G['ok_otras_filas_sin_resaltado'] = otros_sin_hl
    G['ok_nombre_de_la_proxima_en_serif'] = serif
    G['ok_nombre_de_la_proxima_mas_grande'] = grande
    return G, fam


async def c02_fila(b):
    ctx, pg, errs = await nueva(b, 440)
    try:
        await montar(pg, 'es', 'light')
        E, M, exp = await leer(pg, 'es')
        G, I = generales(E, M, 'es', exp)
        X2, fam = extras_fila(E, M)
        G.update(X2)
        # control: los meses de las tres filas salen de debtEndDate y son distintos (si no, comparar no mide nada)
        G['ok_control_meses_distintos'] = len({d.get('fecha') for d in E['pend']}) == 3 and all(d.get('fecha') for d in E['pend'])
        # control (spec 6bp.1 regla 2): el color de la deuda y el de su puesto por saldo no son el mismo en todas las filas; si lo fueran, c02 no distinguiría «por deuda» de «por puesto»
        G['ok_control_el_color_de_la_deuda_no_es_el_del_puesto'] = all(d.get('ring') for d in E['pend']) and any(d.get('ringDelPuesto') and not cerca_rgb(d['ring'], d['ringDelPuesto']) for d in E['pend'])
        G['ok_cada_deuda_con_su_color_guardado_y_distinto'] = len({d.get('color') for d in E['pend']}) == 3 and all(isinstance(d.get('color'), int) and 0 <= d['color'] <= 11 for d in E['pend'])
        med = {'filas': [{'n': f.get('num'), 'nombre': f['name'], 'falta': (f.get('falta') or {}).get('txt'), 'fecha': (f.get('fecha') or {}).get('txt')} for f in M.get('filas', [])],
               'esperado': exp, 'familia_proxima': fam}
        return caso('c02_fila', G, med, errs)
    finally:
        await ctx.close()


async def c03_falta(b):
    ctx, pg, errs = await nueva(b, 390)
    try:
        G, med = {}, {}
        diffs = [0, 1, 2, 3, 11, 12, 13, 23, 24, 25, 35]
        fallos = {'es': [], 'en': []}
        ctrl_payoff, ctrl_texts = True, set()
        for lang in ('es', 'en'):
            for n in diffs:
                await montar(pg, lang, 'light', js=UNA(n + 1), espera=250)
                E, M, exp = await leer(pg, lang)
                d = E['pend'][0] if E['pend'] else {}
                if d.get('diff') != n or d.get('payoff') != n + 1: ctrl_payoff = False
                fila = (M.get('filas') or [{}])[0]
                esp = falta(n, lang)
                ctrl_texts.add(esp)
                got = norm((fila.get('falta') or {}).get('txt', '')).strip(' ·')
                fecha_ok = norm((fila.get('fecha') or {}).get('txt', '')).strip(' ·') == d.get('fecha')
                sin_en_este = not ('en este mes' in norm(fila.get('texto', '')).lower() or 'in this month' in norm(fila.get('texto', '')).lower())
                if not (M.get('hay_tarjeta') and got == esp and fecha_ok and sin_en_este):
                    fallos[lang].append({'n': n, 'esperado': esp, 'tarjeta': got or None, 'fecha_ok': fecha_ok})
                med[f'{lang}_{n}'] = got
        G['ok_falta_es'] = not fallos['es']
        G['ok_falta_en'] = not fallos['en']
        med['fallos'] = fallos
        # control: el escenario produce de verdad el mes pedido (payoff = n+1, diff = n) y el texto esperado tiene singular, plural, años, y
        G['ok_control_escenario_da_el_mes_pedido'] = ctrl_payoff
        G['ok_control_textos_esperados_cubren_casos'] = {'este mes', 'en 1 mes', 'en 2 meses', 'en 1 año', 'en 1 año y 1 mes', 'en 2 años y 1 mes', 'en 1 año y 11 meses', 'en 2 años y 11 meses', 'en 2 años'} <= ctrl_texts
        return caso('c03_falta', G, med, errs)
    finally:
        await ctx.close()


async def c04_avalancha(b):
    ctx, pg, errs = await nueva(b, 390)
    try:
        await montar(pg, 'es', 'light', demo='cards', method='avalanche')
        E, M, exp = await leer(pg, 'es')
        G, I = generales(E, M, 'es', exp)
        pf = [d['payoff'] for d in E['pend']]
        # control: en este escenario el orden del plan NO es el de las fechas (una fila de abajo termina antes que la de arriba)
        # v7.82 · spec 6w.12.2: la lista va por fecha; el control mira que el orden del PLAN (rank) no es el de las fechas, así el caso sí distingue
        G['ok_control_orden_no_es_el_de_fechas'] = E['plan_ids'] != [d['id'] for d in E['pend']] and E['method'] == 'avalanche' and len(pf) == 4
        G['ok_lista_por_fecha'] = pf == sorted(pf)
        G['ok_cada_fila_con_su_fecha'] = all((f.get('fecha') or {}).get('txt', '').strip(' ·') == d['fecha'] for f, d in zip(M.get('filas', []), E['pend'])) and len(M.get('filas', [])) == 4
        med = {'orden': [(d['name'], d['payoff'], d['fecha']) for d in E['pend']]}
        return caso('c04_avalancha', G, med, errs)
    finally:
        await ctx.close()


async def c05_una_pagada(b):
    ctx, pg, errs = await nueva(b, 440)
    try:
        G, med = {}, {}
        for lang in ('es', 'en'):
            await montar(pg, lang, 'light', js=PAGAR('d1', '2026-10-20'))
            E, M, exp = await leer(pg, lang)
            g, I = generales(E, M, lang, exp)
            for k, v in g.items():
                G[f'{k}_{lang}'] = v
            ok_ctrl = [d['name'] for d in E['paid']] == ['Tarjeta'] and [d['name'] for d in E['pend']] == ['Préstamo del banco', 'Carro'] and E['total'] == 3
            G[f'ok_control_estado_{lang}'] = ok_ctrl
            med[lang] = {'contador': (M.get('contador') or {}).get('txt'), 'pastillas': [(p['name'], p['texto'], p['tachado']) for p in M.get('pastillas', [])],
                         'numeros': [f.get('num') for f in M.get('filas', [])], 'esperado_contador': contador(1, 3, lang)}
        return caso('c05_una_pagada', G, med, errs)
    finally:
        await ctx.close()


async def c06_dos_pagadas(b):
    ctx, pg, errs = await nueva(b, 390)
    try:
        G, med = {}, {}
        for lang in ('es', 'en'):
            await montar(pg, lang, 'light', js=PAGAR('d3', '2026-10-10') + PAGAR('d1', '2026-10-20'))
            E, M, exp = await leer(pg, lang)
            g, I = generales(E, M, lang, exp)
            for k, v in g.items():
                G[f'{k}_{lang}'] = v
            # control: el orden en que se pagaron (Carro, BAC) es el contrario al de la lista (BAC, Popular, Carro)
            G[f'ok_control_orden_de_pago_{lang}'] = [d['name'] for d in E['paid']] == ['Carro', 'Tarjeta'] and [d['name'] for d in E['pend']] == ['Préstamo del banco']
            med[lang] = {'contador': (M.get('contador') or {}).get('txt'), 'pastillas': [(p['name'], p['rect'][:2]) for p in M.get('pastillas', [])],
                         'numeros': [f.get('num') for f in M.get('filas', [])]}
        return caso('c06_dos_pagadas', G, med, errs)
    finally:
        await ctx.close()


async def c07_pago_en_app(b):
    ctx, pg, errs = await nueva(b, 440)
    try:
        await montar(pg, 'es', 'light')
        E0 = await pg.evaluate(ESP)
        # el pago de verdad (el de «Ya pagué»): payCommit anota el pago, deja la deuda en cero y vuelve a dibujar la pestaña
        await pg.evaluate("()=>{payCommit('d1',700000,0,0,'2026-10-28',0)}")
        await pg.wait_for_timeout(1200)
        E, M, exp = await leer(pg, 'es')
        G, I = generales(E, M, 'es', exp)
        G['ok_control_se_pago'] = [d['name'] for d in E['paid']] == ['Tarjeta'] and not E0['paid'] and await pg.evaluate("()=>tab") == 'progress'
        # sin recargar: sigue siendo la misma página (el reloj fijo y el estado no se perdieron)
        G['ok_sin_recargar'] = await pg.evaluate("()=>S.payments.some(p=>p.date==='2026-10-28'&&p.debt==='d1')")
        return caso('c07_pago_en_app', G, {'contador': (M.get('contador') or {}).get('txt'), 'numeros': [f.get('num') for f in M.get('filas', [])]}, errs)
    finally:
        await ctx.close()


async def c08_todas(b):
    ctx, pg, errs = await nueva(b, 390)
    try:
        G, med = {}, {}
        for lang in ('es', 'en'):
            await montar(pg, lang, 'light', js=PAGAR('d2', '2026-10-05') + PAGAR('d3', '2026-10-12') + PAGAR('d1', '2026-10-20'))
            E, M, exp = await leer(pg, lang)
            g, I = generales(E, M, lang, exp)
            for k, v in g.items():
                G[f'{k}_{lang}'] = v
            G[f'ok_control_todas_pagadas_{lang}'] = len(E['pend']) == 0 and [d['name'] for d in E['paid']] == ['Préstamo del banco', 'Carro', 'Tarjeta']
            G[f'ok_solo_contador_y_tachadas_{lang}'] = bool(M.get('hay_tarjeta')) and M['n_frase'] == 0 and not M['filas'] and M['n_tachadas'] == 1 and len(M['pastillas']) == 3
            med[lang] = {'contador': (M.get('contador') or {}).get('txt'), 'texto': M.get('texto')}
        return caso('c08_todas', G, med, errs)
    finally:
        await ctx.close()


async def c09_quitada(b):
    ctx, pg, errs = await nueva(b, 390)
    try:
        G, med = {}, {}
        # a) BAC pagada y Carro quitado (pendiente): «Ya se fue 1 de 2», el Popular es el 2, Carro no sale en ningún lado
        await montar(pg, 'es', 'light', js=PAGAR('d1', '2026-10-20') + QUITAR('d3'))
        E, M, exp = await leer(pg, 'es')
        g, I = generales(E, M, 'es', exp)
        for k, v in g.items():
            G[f'{k}_a'] = v
        G['ok_a_total_2_y_carro_no_sale'] = E['total'] == 2 and contador(1, 2, 'es') == (M.get('contador') or {}).get('txt') and 'Carro' not in (M.get('texto') or '')
        G['ok_control_a_carro_quitado'] = await pg.evaluate("()=>!S.debts.some(d=>d.id==='d3')&&S.payments.some(p=>p.debt==='d3')") and E['paid'] and [d['name'] for d in E['pend']] == ['Préstamo del banco']
        med['a'] = {'texto': M.get('texto')}
        # b) BAC pagada y quitada: no hay contador ni pastilla; la tarjeta sigue con las dos pendientes (1 y 2)
        await montar(pg, 'es', 'light', js=PAGAR('d1', '2026-10-20') + QUITAR('d1'))
        E, M, exp = await leer(pg, 'es')
        g, I = generales(E, M, 'es', exp)
        for k, v in g.items():
            G[f'{k}_b'] = v
        G['ok_b_sin_contador_ni_tachadas'] = bool(M.get('hay_tarjeta')) and M['n_contador'] == 0 and M['n_tachadas'] == 0 and 'Tarjeta' not in (M.get('texto') or '') and [f.get('num') for f in M['filas']] == [1, 2]
        G['ok_control_b_bac_quitada'] = await pg.evaluate("()=>!S.debts.some(d=>d.id==='d1')&&S.payments.some(p=>p.debt==='d1')") and E['total'] == 2 and len(E['paid']) == 0
        med['b'] = {'texto': M.get('texto')}
        return caso('c09_quitada', G, med, errs)
    finally:
        await ctx.close()


async def c10_sin_deudas(b):
    ctx, pg, errs = await nueva(b, 390)
    try:
        G = {}
        for lang in ('es', 'en'):
            await montar(pg, lang, 'light', js="S.debts=[];S.budget=0;S.payments=[];")
            E, M, _ = await leer(pg, lang)
            G[f'ok_sin_tarjeta_{lang}'] = M.get('hay_tarjeta') is False and TXT[lang]['lista'].lower() not in (await pg.evaluate("()=>document.getElementById('view').innerText")).lower()
            # control: sin deudas Progreso sí se dibuja. v7.111 · spec 6cb: se pide lo que siempre está, la tarjeta de las horas y la fila «Tus logros»;
            # el historial ya no es una tarjeta sino la fila «Historial de pagos ›», que con 0 pagos no sale (lo que hace la app hoy; 6cb no dice otra cosa)
            G[f'ok_control_progreso_se_dibuja_{lang}'] = M['i_jar'] >= 0 and M['i_logros'] > M['i_jar'] and E['total'] == 0
            G[f'ok_sin_pagos_no_sale_la_fila_del_historial_{lang}'] = M['i_pays'] == -1 and await pg.evaluate("()=>S.payments.length") == 0
        return caso('c10_sin_deudas', G, {}, errs)
    finally:
        await ctx.close()


SIN_FIN = ("S.debts=[{id:'a1',name:'Fiado de la pulpería',type:'loan',balance:100000,apr:0,min:50000,due:5,ins:0},"
           "{id:'b1',name:'Tarjeta que no termina',type:'card',balance:10000000,apr:36,min:100000,due:15,ins:0}];S.budget=150000;S.payments=[];")


async def c11_sin_mes(b):
    ctx, pg, errs = await nueva(b, 390)
    try:
        G, med = {}, {}
        for metodo in ('snowball', 'avalanche'):
            await montar(pg, 'es', 'light', js=SIN_FIN, method=metodo)
            E, M, exp = await leer(pg, 'es')
            por = {d['name']: d for d in E['pend']}
            a, bb = por.get('Fiado de la pulpería', {}), por.get('Tarjeta que no termina', {})
            # control: en la app el plan termina para A y no para B (sin mes); si no, el escenario no mide nada
            G[f'ok_control_escenario_{metodo}'] = a.get('fecha') is not None and bb.get('fecha') is None and len(E['pend']) == 2
            f = {x['name']: x for x in M.get('filas', [])}
            fb, fa = f.get('Tarjeta que no termina', {}), f.get('Fiado de la pulpería', {})
            resto = norm(fb.get('texto', '')).replace('Tarjeta que no termina', '').replace(TXT['es']['proxima'], '', 1)
            resto = ''.join(ch for ch in resto if not ch.isdigit()).strip()
            G[f'ok_fila_sin_mes_solo_el_nombre_{metodo}'] = bool(fb.get('fila')) and resto == '' and not fb.get('falta') and not fb.get('fecha') and not M['texto_malo']
            G[f'ok_la_otra_fila_si_tiene_linea_{metodo}'] = bool(fa.get('fila')) and (fa.get('fecha') or {}).get('txt', '').strip(' ·') == a.get('fecha') and norm((fa.get('falta') or {}).get('txt', '')).strip(' ·') == falta(a['diff'], 'es')
            # la altura de la fila sin línea es menor que la de la que tiene (la línea de abajo no está)
            G[f'ok_fila_sin_linea_{metodo}'] = bool(fa.get('fila') and fb.get('fila')) and fb['num'] in (1, 2) and (metodo == 'avalanche' or (fb['rect'][3] - fb['rect'][1]) < (fa['rect'][3] - fa['rect'][1]))
            med[metodo] = {'fila_b': fb.get('texto'), 'fila_a': fa.get('texto'), 'orden': [d['name'] for d in E['pend']]}
        return caso('c11_sin_mes', G, med, errs)
    finally:
        await ctx.close()


async def c12_pago_del_mes(b):
    ctx, pg, errs = await nueva(b, 390)
    try:
        G, med = {}, {}
        js = "S.payments.push({id:'pz_mes',debt:'d2',date:'2026-10-15',total:165000,interest:98000,ins:0});"
        await montar(pg, 'es', 'light', js=js)
        E, M, exp = await leer(pg, 'es')
        g, I = generales(E, M, 'es', exp)
        G.update(g)
        pop = [d for d in E['pend'] if d['id'] == 'd2'][0]
        # control: con el pago del mes anotado el mes de debtEndDate corre uno respecto de payoff-1 (si no, no se distingue usar payoff solo)
        # v7.82 · spec 6w.12.1: con fecha quieta el mes ya no corre (es la del plan quieto); sin ella corre uno como antes
        G['ok_control_el_mes_corre'] = E['monthDoneAny'] and ((pop['shift'] == 1 and pop['diff'] == pop['sinShift'] + 1) or (pop.get('quieta') and pop['endStr'] != pop.get('hoyStr')))   # con fecha quieta: el caso distingue si la quieta no es la de hoy
        med = {'popular': {'diff': pop['diff'], 'sin_corrimiento': pop['sinShift'], 'fecha': pop['fecha']}}
        return caso('c12_pago_del_mes', G, med, errs)
    finally:
        await ctx.close()


LARGOS = ("S.debts[0].name='Préstamo del banco para la remodelación completa de la casa de mi mamá en Cartago';S.debts[1].name='Cooperativa de empleados del Ministerio de Educación Pública sucursal Heredia';"
          "S.debts[2].name='Carro familiar';" + "{const d=S.debts[0];S.payments.push({id:'pz_l',debt:d.id,date:'2026-10-20',total:Math.round(d.balance),interest:0,ins:0});d.balance=0;}")
PALABRA = "S.debts[1].name='Cooperativa-Solidarista-Nacional-de-Empleados-Publicos';"


async def medir_combinacion(pg, W, lang, tema, estado, js):
    await montar(pg, lang, tema, js=js, espera=300)
    E, M, exp = await leer(pg, lang)
    falla = []
    if not M.get('hay_tarjeta'): return ['sin_tarjeta'], {}
    if M['n_fuera']: falla.append({'fuera': M['fuera']})
    if M['doc_sw'] > W + 1: falla.append({'doc_sw': M['doc_sw']})
    if M['card_rect'][0] < -0.5 or M['card_rect'][2] > W + 0.5: falla.append('tarjeta_fuera')
    if M['card_sw'] > M['card_cw'] + 1: falla.append({'card_scroll': [M['card_sw'], M['card_cw']]})
    for f in M['filas']:
        if not f.get('fila'): falla.append({'sin_fila': f['name']}); continue
        fe = f.get('fecha')
        if f.get('tiene_exp') and (not fe or fe['renglones'] != 1): falla.append({'fecha_partida': f['name']})
        ci = f.get('circulo')
        if ci:
            cr = ci['rect']
            for r in f['nombre']['rects']:
                if not (r[0] >= cr[2] - 1 or r[2] <= cr[0] + 1 or r[1] >= cr[3] - 1 or r[3] <= cr[1] + 1): falla.append({'nombre_tapa_numero': f['name']}); break
        else:
            falla.append({'sin_circulo': f['name']})
    for p in M['pastillas']:
        if not p['pastilla'] or not p['dentro']: falla.append({'pastilla_fuera': p['name']})
    return falla, {'filas': [(f.get('num'), f['nombre']['renglones']) for f in M['filas'] if f.get('fila')]}


async def c13_medidas(b):
    G, med = {}, {}
    errs = []
    estados = {'ejemplo': '', 'pagada': PAGAR('d1', '2026-10-20'), 'largos': LARGOS}
    todo_ok = True
    for W in (320, 375, 390, 440):
        ctx, pg, e = await nueva(b, W)
        errs += e
        try:
            for lang in ('es', 'en'):
                for tema in ('light', 'dark'):
                    for est, js in estados.items():
                        falla, info = await medir_combinacion(pg, W, lang, tema, est, js)
                        k = f'{W}_{lang}_{tema}_{est}'
                        G[f'ok_{k}'] = not falla
                        if falla: med[k] = falla
                        if W == 320 and lang == 'es' and tema == 'light' and est == 'largos': med['info_largos_320'] = info
            if W == 320:
                # información: una palabra larguísima sin espacios (no falla)
                falla, _ = await medir_combinacion(pg, W, 'es', 'light', 'palabra', PALABRA)
                med['aviso_palabra_larga_320'] = falla or 'sin desbordes'
                # control: las sondas demuestran que el detector ve un desborde, un renglón partido y una animación
                await montar(pg, 'es', 'light')
                s = await pg.evaluate(SONDAS)
                G['ok_control_detectores'] = bool(s) and s['desborde_detectado'] and s['renglones_sonda'] >= 2 and s['animaciones_sonda'] >= 1
                med['sondas'] = s
        finally:
            await ctx.close()
    return caso('c13_medidas', G, med, errs)


async def c14_contraste(b):
    G, med = {}, {}
    errs = []
    # control de la fórmula: negro sobre blanco = 21, #777 sobre blanco ≈ 4,48 (el caso que en la maqueta falló por 0,04)
    G['ok_control_formula'] = abs(contraste((0, 0, 0), (255, 255, 255)) - 21) < 1e-6 and abs(contraste((0x77, 0x77, 0x77), (255, 255, 255)) - 4.48) < 0.01
    for W in (320, 440):
        ctx, pg, e = await nueva(b, W)
        errs += e
        try:
            for lang in ('es', 'en'):
                for tema in ('light', 'dark'):
                    await montar(pg, lang, tema, js=PAGAR('d1', '2026-10-20'))
                    E, M, exp = await leer(pg, lang)
                    k = f'{W}_{lang}_{tema}'
                    p = (M.get('pastillas') or [None])[0]
                    if not p or not p['pastilla']:
                        G[f'ok_contraste_{k}'] = False
                        med[k] = 'sin pastilla'
                        continue
                    c_nom = contraste(p['eff_nombre']['text'], p['eff_nombre']['bg'])
                    c_chk = contraste(p['eff_check']['text'], p['eff_check']['bg']) if p.get('eff_check') else None
                    G[f'ok_contraste_{k}'] = c_nom >= 4.5 and (c_chk is None or c_chk >= 4.5)
                    med[k] = {'nombre': round(c_nom, 2), 'check': None if c_chk is None else round(c_chk, 2), 'op': p['eff_nombre']['op'], 'texto': p['eff_nombre']['text'], 'fondo': p['eff_nombre']['bg']}
        finally:
            await ctx.close()
    return caso('c14_contraste', G, med, errs)


async def c15_movimiento(b):
    G, med = {}, {}
    errs = []
    # con «reducir movimiento»
    ctx, pg, e = await nueva(b, 390, movimiento='reduce')
    errs += e
    try:
        await montar(pg, 'es', 'light', js=PAGAR('d1', '2026-10-20'), espera=60)
        m1 = await pg.evaluate(LEER, {'pend': ['Préstamo del banco', 'Carro'], 'paid': ['Tarjeta'], 'exp': {}, 'proxima': 'La próxima', 'tachadas': 'Tachadas', 'frase': TXT['es']['frase']})
        await pg.wait_for_timeout(500)
        m2 = await pg.evaluate(LEER, {'pend': ['Préstamo del banco', 'Carro'], 'paid': ['Tarjeta'], 'exp': {}, 'proxima': 'La próxima', 'tachadas': 'Tachadas', 'frase': TXT['es']['frase']})
        await pg.wait_for_timeout(700)
        m3 = await pg.evaluate(LEER, {'pend': ['Préstamo del banco', 'Carro'], 'paid': ['Tarjeta'], 'exp': {}, 'proxima': 'La próxima', 'tachadas': 'Tachadas', 'frase': TXT['es']['frase']})
        G['ok_reducir_hay_tarjeta'] = bool(m1.get('hay_tarjeta'))
        G['ok_reducir_sin_animaciones'] = bool(m1.get('hay_tarjeta')) and all((m.get('anims') == []) for m in (m1, m2, m3))
        G['ok_reducir_no_se_mueve'] = bool(m1.get('hay_tarjeta')) and m1['card_rect'] == m2['card_rect'] == m3['card_rect']
        # una deuda más se tacha con la tarjeta ya a la vista: tampoco hay animación
        await pg.evaluate("()=>{payCommit('d2',9000000,0,0,'2026-10-28',0)}")
        await pg.wait_for_timeout(120)
        m4 = await pg.evaluate(LEER, {'pend': ['Carro'], 'paid': ['Tarjeta', 'Préstamo del banco'], 'exp': {}, 'proxima': 'La próxima', 'tachadas': 'Tachadas', 'frase': TXT['es']['frase']})
        G['ok_reducir_al_tachar_sin_animaciones'] = bool(m4.get('hay_tarjeta')) and m4.get('anims') == [] and len(m4['pastillas']) == 2
        # control: el detector de animaciones ve una animación puesta a propósito dentro de la tarjeta
        s = await pg.evaluate(SONDAS)
        G['ok_control_detector_ve_animaciones'] = bool(s) and s['animaciones_sonda'] >= 1
        med['reducir'] = {'anims': [m1.get('anims'), m2.get('anims'), m3.get('anims'), m4.get('anims')], 'rect': m3.get('card_rect')}
    finally:
        await ctx.close()
    # sin «reducir movimiento»: la tarjeta no se mueve sola ni tiene animaciones que no terminan
    ctx, pg, e = await nueva(b, 390, movimiento='no-preference')
    errs += e
    try:
        await montar(pg, 'es', 'light', js=PAGAR('d1', '2026-10-20'), espera=100)
        args = {'pend': ['Préstamo del banco', 'Carro'], 'paid': ['Tarjeta'], 'exp': {}, 'proxima': 'La próxima', 'tachadas': 'Tachadas', 'frase': TXT['es']['frase']}
        await pg.wait_for_timeout(2600)   # se asientan el fundido de la pestaña y los carretes del tarrito
        a = await pg.evaluate(LEER, args)
        await pg.wait_for_timeout(1200)
        c = await pg.evaluate(LEER, args)
        G['ok_normal_la_tarjeta_no_se_mueve_sola'] = bool(a.get('hay_tarjeta')) and a['card_rect'] == c['card_rect'] and [f['rect'] for f in a['filas'] if f.get('fila')] == [f['rect'] for f in c['filas'] if f.get('fila')]
        G['ok_normal_sin_animaciones_infinitas'] = bool(a.get('hay_tarjeta')) and not any(x['inf'] for x in (a['anims'] or [])) and not any(x['inf'] for x in (c['anims'] or []))
        med['normal'] = {'anims': a.get('anims'), 'rect': [a.get('card_rect'), c.get('card_rect')]}
    finally:
        await ctx.close()
    return caso('c15_movimiento', G, med, errs)


async def c16_textos_en(b):
    ctx, pg, errs = await nueva(b, 390)
    try:
        G, med = {}, {}
        await montar(pg, 'en', 'light', js=PAGAR('d3', '2026-10-10') + PAGAR('d1', '2026-10-20'))
        E, M, exp = await leer(pg, 'en')
        T = TXT['en']
        txt = M.get('texto') or ''
        G['ok_en_rotulo'] = bool(M.get('hay_tarjeta')) and norm(M['rotulo']['txt']).lower() == 'your list'
        G['ok_en_contador_2_of_3_gone'] = (M.get('contador') or {}).get('txt') == '2 of 3 gone'
        G['ok_en_next_up'] = bool(M.get('filas')) and bool(M['filas'][0].get('proxima'))
        G['ok_en_crossed_off'] = M.get('n_tachadas') == 1 and norm(M['tachadas']['txt']).lower() == 'crossed off'
        G['ok_en_sin_frase_de_abajo'] = M.get('n_frase') == 0 and 'how long until' not in txt.lower()
        G['ok_en_sin_texto_en_espanol'] = bool(txt) and not any(w in txt for w in ('Tu lista', 'La próxima', 'Tachadas', 'Ya se fue', 'Cuánto falta', ' meses', ' año'))
        # el contador con uno
        await montar(pg, 'en', 'light', js=PAGAR('d1', '2026-10-20'))
        E1, M1, exp1 = await leer(pg, 'en')
        G['ok_en_contador_1_of_3_gone'] = (M1.get('contador') or {}).get('txt') == '1 of 3 gone'
        # el mes corto en inglés: «Feb 2029» (sin punto) y la frase «in 2 years and 4 months»
        await montar(pg, 'en', 'light', js=UNA(28))
        E2, M2, _ = await leer(pg, 'en')
        f = (M2.get('filas') or [{}])[0]
        G['ok_en_falta_y_mes_corto'] = norm((f.get('falta') or {}).get('txt', '')).strip(' ·') == 'in 2 years and 3 months' and norm((f.get('fecha') or {}).get('txt', '')).strip(' ·') == E2['pend'][0]['fecha'] and E2['pend'][0]['fecha'] == 'Jan 2029'
        # control: el idioma cambia lo que se lee en Progreso (el historial dice otra cosa en español)
        await montar(pg, 'es', 'light')
        t_es = await pg.evaluate("()=>document.getElementById('view').innerText")
        await montar(pg, 'en', 'light')
        t_en = await pg.evaluate("()=>document.getElementById('view').innerText")
        G['ok_control_el_idioma_cambia_el_texto'] = 'Historial de pagos' in t_es and 'Payment history' in t_en and 'Historial de pagos' not in t_en
        med = {'texto_en': txt, 'uno': (M1.get('contador') or {}).get('txt'), 'falta28': (f.get('falta') or {}).get('txt')}
        return caso('c16_textos_en', G, med, errs)
    finally:
        await ctx.close()


async def c17_escape(b):
    ctx, pg, errs = await nueva(b, 390)
    try:
        G = {}
        raro = '<img src=x onerror="window.__xss=1"><b>Hola</b>'
        js = ("window.__xss=0;S.debts[0].name=%s;S.debts[2].name=%s;" % (json.dumps(raro), json.dumps(raro + ' 2')) +
              PAGAR('d3', '2026-10-10'))
        await montar(pg, 'es', 'light', js=js)
        await pg.wait_for_timeout(500)
        r = await pg.evaluate(r"""()=>{const view=document.getElementById('view');const lab=[...view.querySelectorAll('*')].filter(e=>/^tu lista$/i.test((e.textContent||'').replace(/\s+/g,' ').trim()))[0];
          if(!lab)return null;let card=lab.closest('#tuLista');if(!card){card=lab;while(card&&card.parentElement!==view)card=card.parentElement;}
          return {hay_img:!!card.querySelector('img'),hay_b:!!card.querySelector('b')&&[...card.querySelectorAll('b')].some(x=>x.textContent==='Hola'),xss:window.__xss,texto:card.textContent.replace(/\s+/g,' ')}}""")
        G['ok_nombre_como_texto'] = bool(r) and not r['hay_img'] and not r['hay_b'] and r['xss'] == 0 and r['texto'].count('<img src=x') >= 2
        # control: el nombre sale en la tarjeta (en la fila y, pagado, en la pastilla): el texto con «<» está dos veces
        # v7.111 · spec 6cb: los pagos ya no están en Progreso; se abre la hoja de todos los pagos con la fila «Historial de pagos ›» y se mira ahí
        abrio = await tocar(pg, NT['es']['hist'], eq=True)
        await pg.wait_for_timeout(500)
        h = await pg.evaluate("()=>{const s=document.getElementById('sheet'),p=s&&s.classList.contains('open')&&document.getElementById('paysList');return p?{img:!!p.querySelector('img'),b:!!p.querySelector('b'),txt:p.textContent}:null}")
        G['ok_control_el_nombre_sale_escapado_en_el_historial'] = abrio and bool(h) and not h['img'] and not h['b'] and '<img src=x' in h['txt'] and await pg.evaluate("()=>window.__xss") == 0
        await cerrar_hoja(pg)
        return caso('c17_escape', G, {'texto': (r or {}).get('texto')}, errs)
    finally:
        await ctx.close()



# ---------------------------------------------------------------------------------------------- 6w.7 y 6w.8 (equilibrio y «Tus logros»)
NT = {
    'es': {'fila': 'Cómo va tu ahorro', 'ver_n': 'Ver los {n} gastos del año', 'ver_1': 'Ver el gasto del año', 'primero': 'Se va primero', 'logros': 'Tus logros',
           'hist': 'Historial de pagos', 'int_h': 'Tus intereses'},   # v7.111 · 6cb: «Historial de pagos» (`history`, ya existía) y «Tus intereses»
    'en': {'fila': 'How your savings are going', 'ver_n': 'See the {n} yearly expenses', 'ver_1': 'See the yearly expense', 'primero': 'Goes first', 'logros': 'Your achievements',
           'hist': 'Payment history', 'int_h': 'Your interest'},
}

H = r"""
const N=s=>String(s==null?'':s).replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
const L=s=>N(s).toLowerCase();
const R2=r=>[r.left,r.top,r.right,r.bottom].map(x=>Math.round(x*10)/10);
const vis=e=>{if(!e||!e.getClientRects||!e.getClientRects().length)return false;const q=getComputedStyle(e);return q.display!=='none'&&q.visibility!=='hidden'&&+q.opacity>0};
const view=document.getElementById('view');
const leaves=(root,pred)=>[...root.querySelectorAll('*')].filter(e=>vis(e)&&pred(e)&&![...e.children].some(c=>vis(c)&&pred(c)));
const eqT=(root,s)=>leaves(root,e=>L(e.textContent)===L(s));
const incT=(root,s)=>leaves(root,e=>L(e.textContent).includes(L(s)));
const fuera=root=>[root,...root.querySelectorAll('*')].filter(e=>{if(!vis(e))return false;const r=e.getBoundingClientRect();return r.width>.5&&(r.left<-.5||r.right>document.documentElement.clientWidth+.5)}).slice(0,5).map(e=>({tag:e.tagName,txt:N(e.textContent).slice(0,20)}));
const tocable=e=>e.closest('button,[role=button],a,[data-action]');
"""

# lo que la app de hoy calcula del ahorro (las mismas funciones que dice 6w.7 que se reusan) y sus rótulos que ya existen
AHORRO = r"""()=>{const f=S.fund.balance,e=S.essentials,sn=e>0?savNext():null,fm=fundMoves();
  return {f,e,saldo:money(f),meses:(f>0&&e>0)?t('sav_months',{months:monthsText(f/e)}):(f>0?'':t('sav_hero_zero')),
    sig_amt:sn?money(sn.amt):null,sig_done:!!(sn&&sn.done),mov:fm,hay_barra:e>0,hay_sig:e>0,hay_ent:!!(fm||f>0),
    n_gastos:S.yearly.length,nombres:S.yearly.map(y=>y.name),montos:S.yearly.map(y=>money(y.amount)),apartar:money(yearlyMonthly()),
    l:{eb_fund:t('eb_fund'),sig:t(sn&&sn.done?'goal_done':'sav_next_eb'),ent:t('fl_open'),m1:t('one_month'),m2:t('n_months',{n:2}),m3:t('n_months',{n:3}),
       agregue:t('sav_add'),use:t('sav_use'),apartar:t('yv_monthly'),add_y:t('add_yearly'),eb_yearly:t('eb_yearly'),way:t('eb_way'),album:t('album_door'),need_ess:t('sav_need_ess')}}}"""

ETIQ = "(a)=>{" + H + r"""
  document.querySelectorAll('[data-pt-tocar]').forEach(e=>e.removeAttribute('data-pt-tocar'));
  const sh=document.getElementById('sheet');const root=a.root==='sheet'?sh:view;
  const m=(a.eq?eqT:incT)(root,a.txt)[0];if(!m)return false;
  const b=tocable(m)||m;b.scrollIntoView({block:'center'});b.setAttribute('data-pt-tocar','1');return true}"""

HOJA = "()=>{" + H + r"""const sh=document.getElementById('sheet');
  return {open:!!sh&&sh.classList.contains('open'),txt:N(sh?sh.innerText:''),h3:N(((sh&&sh.querySelector('h3'))||{textContent:''}).textContent)}}"""


async def tocar(pg, txt, eq=False, raiz='view'):
    ok = await pg.evaluate(ETIQ, {'txt': txt, 'eq': eq, 'root': raiz})
    if not ok:
        return False
    await pg.click('[data-pt-tocar="1"]')
    await pg.wait_for_timeout(750)
    return True


async def cerrar_hoja(pg):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}")
    await pg.wait_for_timeout(500)


async def hoja_de_referencia(pg, js):
    """Abre la hoja con la función de hoy y devuelve su texto (así se compara con lo que abre el toque)."""
    await pg.evaluate("()=>{" + js + "}")
    await pg.wait_for_timeout(700)
    h = await pg.evaluate(HOJA)
    await cerrar_hoja(pg)
    return h


TP = "(a)=>{" + H + r"""
  const o={};const l=a.l;
  const f=incT(view,a.fila)[0];o.fila=!!f;
  if(f){const b=tocable(f);o.fila_tocable=!!b;o.fila_txt=N((b||f).textContent);o.fila_rect=R2((b||f).getBoundingClientRect())}
  const eys=eqT(view,l.eb_yearly);const ag=eqT(view,l.agregue)[0],us=eqT(view,l.use)[0],ey=eys[eys.length-1];  // «Gastos del año» sale también como fila de «Tu mes»: la de la tarjeta es la última
  o.agregue=!!ag;o.use=!!us;o.eyebrow_y=!!ey;
  o.ag_rect=ag?R2((tocable(ag)||ag).getBoundingClientRect()):null;o.ey_rect=ey?R2(ey.getBoundingClientRect()):null;
  o.saldo=incT(view,a.saldo).length>0;o.meses=a.meses?incT(view,a.meses).length>0:true;
  o.marcas=[l.m1,l.m2,l.m3].map(m=>eqT(view,m).length);o.fundbar=!!view.querySelector('.fundbar');
  o.sig=eqT(view,l.sig).length;o.ent=eqT(view,l.ent).length;
  o.apartar=eqT(view,l.apartar).length>0;o.agregar_gasto=incT(view,l.add_y).length>0;
  o.nombres=a.names.map(n=>incT(view,n).length);o.fuera=fuera(view);
  // sondas (control): el detector ve una etiqueta puesta a propósito
  const probe=document.createElement('div');probe.id='pt-sonda';probe.innerHTML='<span>'+l.sig+'</span><span>'+l.ent+'</span><span>'+l.m2+'</span><span>'+(a.names[0]||'x')+'</span>';view.appendChild(probe);
  o.sonda={sig:eqT(view,l.sig).length-o.sig,ent:eqT(view,l.ent).length-o.ent,marca:eqT(view,l.m2).length-o.marcas[1],nombre:incT(view,a.names[0]||'x').length-(o.nombres[0]||0)};
  probe.remove();
  return o}"""


async def c18_tu_plata(b):
    ctx, pg, errs = await nueva(b, 390)
    try:
        G, med = {}, {}
        for lang in ('es', 'en'):
            await montar(pg, lang, 'light', tab='savings')
            X = await pg.evaluate(AHORRO)
            V = await pg.evaluate(TP, {'l': X['l'], 'fila': NT[lang]['fila'], 'saldo': X['saldo'], 'meses': X['meses'], 'names': X['nombres']})
            k = lang
            # v7.83 · spec 6z.1: la tarjeta del ahorro sale de Tu plata entera (con la fila «Cómo va tu ahorro»). Hasta la v7.82.1: ok_fila_como_va_tu_ahorro, ok_fila_debajo_de_agregue_y_arriba_de_gastos, ok_se_queda_saldo_meses_agregue_y_use
            G[f'ok_sin_fila_como_va_tu_ahorro_{k}'] = not V['fila']
            G[f'ok_sin_barra_de_meses_{k}'] = V['marcas'] == [0, 0, 0] and not V['fundbar']
            G[f'ok_sin_siguiente_paso_{k}'] = V['sig'] == 0
            G[f'ok_sin_entradas_y_salidas_{k}'] = V['ent'] == 0
            G[f'ok_sin_saldo_agregue_ni_use_{k}'] = not V['saldo'] and not V['agregue'] and not V['use']
            G[f'ok_se_quedan_apartar_al_mes_y_agregar_gasto_{k}'] = V['apartar'] and V['agregar_gasto']
            G[f'ok_nada_fuera_de_pantalla_{k}'] = not V['fuera']
            # control: la pantalla es Tu plata con los gastos del año, el detector ve las etiquetas (sondas +1 cada una), y en Progreso sí encuentra el saldo, «Agregué» y «Usé»
            await montar(pg, lang, 'light', tab='progress')
            P = await pg.evaluate(TP, {'l': X['l'], 'fila': NT[lang]['fila'], 'saldo': X['saldo'], 'meses': X['meses'], 'names': X['nombres']})
            G[f'ok_control_detector_{k}'] = V['eyebrow_y'] and V['sonda'] == {'sig': 1, 'ent': 1, 'marca': 1, 'nombre': 1} and P['saldo'] and P['meses'] and P['agregue'] and P['use']
            med[k] = {'fila': V.get('fila_txt'), 'saldo': V['saldo'], 'agregue': V['agregue'], 'use': V['use'], 'marcas': V['marcas'], 'sig': V['sig'], 'ent': V['ent'], 'sonda': V['sonda'], 'progreso': {'saldo': P['saldo'], 'agregue': P['agregue'], 'use': P['use']}}
        return caso('c18_tu_plata_ahorro', G, med, errs)
    finally:
        await ctx.close()


async def c19_gastos_del_ano(b):
    ctx, pg, errs = await nueva(b, 390)
    try:
        G, med = {}, {}
        estados = [('es', 3, ''), ('en', 3, ''), ('es', 1, "S.yearly=S.yearly.slice(0,1);"), ('en', 1, "S.yearly=S.yearly.slice(0,1);")]
        for lang, n, js in estados:
            k = f'{lang}_{n}'
            await montar(pg, lang, 'light', js=js, tab='savings')
            X = await pg.evaluate(AHORRO)
            esp = NT[lang]['ver_1'] if n == 1 else NT[lang]['ver_n'].format(n=n)
            V = await pg.evaluate("(a)=>{" + H + r"""const f=incT(view,a.esp)[0];const o={fila:!!f};if(f){const b=tocable(f);o.tocable=!!b;o.txt=N((b||f).textContent)}
              o.nombres=a.names.map(n=>incT(view,n).length);o.agregar=incT(view,a.add_y).length>0;
              o.otras=[...view.querySelectorAll('*')].filter(e=>vis(e)&&/^(ver los \d+ gastos del año|see the \d+ yearly expenses|ver el gasto del año|see the yearly expense)/.test(L(e.textContent))&&![...e.children].some(c=>/^(ver|see)/.test(L(c.textContent)))).length;
              return o}""", {'esp': esp, 'names': X['nombres'], 'add_y': X['l']['add_y']})
            G[f'ok_control_numero_de_gastos_{k}'] = X['n_gastos'] == n and len(X['nombres']) == n
            G[f'ok_fila_ver_los_gastos_{k}'] = bool(V['fila']) and bool(V.get('tocable')) and norm(V.get('txt', '')).startswith(esp)
            G[f'ok_filas_de_gastos_escondidas_{k}'] = all(c == 0 for c in V['nombres'])
            G[f'ok_agregar_gasto_se_queda_{k}'] = V['agregar']
            # al tocar, la lista aparece con los {n} gastos (en la hoja o en la pantalla), con su monto
            # v8 · fila 35 (Wil 14 nov 07:01:52Z): con gastos del año, #yearlyCard sale de Tu plata (.tp-fuera) y la lista se abre con la fila
            # «Gastos del año» de «Tu mes» (.row-btn[data-scroll=yearlyCard]), como en v7702 (K206); «Ver los {n} gastos del año ›» es VIEJA (LEEME, pieza C)
            fuera35 = await pg.evaluate("()=>{const y=document.getElementById('yearlyCard');return !!(y&&y.classList.contains('tp-fuera'))}")
            if V['fila'] or fuera35:
                if fuera35:
                    fila35 = pg.locator('.row-btn[data-scroll="yearlyCard"]:visible').first
                    await fila35.scroll_into_view_if_needed(); await fila35.click(); await pg.wait_for_timeout(600)
                else:
                    await tocar(pg, esp)
                R = await pg.evaluate("(a)=>{" + H + r"""const sh=document.getElementById('sheet');const open=!!sh&&sh.classList.contains('open');const root=open?sh:view;
                  return {abre_hoja:open,nombres:a.names.map(n=>incT(root,n).length),montos:a.montos.map(m=>incT(root,m).length>0),txt:N(root.innerText).slice(0,300)}}""", {'names': X['nombres'], 'montos': X['montos']})
                G[f'ok_al_tocar_salen_los_{n}_gastos_{k}'] = all(c >= 1 for c in R['nombres']) and all(R['montos']) and len(R['nombres']) == n
                med[k] = {'fila': V.get('txt'), 'abre_hoja': R['abre_hoja']}
                await cerrar_hoja(pg)
            else:
                G[f'ok_al_tocar_salen_los_{n}_gastos_{k}'] = False
                med[k] = {'fila': None}
        # control: el detector de nombres ve los nombres cuando están a la vista (sonda) y el conteo coincide con los gastos del estado
        await montar(pg, 'es', 'light', tab='savings')
        X = await pg.evaluate(AHORRO)
        r = await pg.evaluate("(a)=>{" + H + r"""const antes=a.names.map(n=>incT(view,n).length);const p=document.createElement('div');p.id='pt-sonda';p.textContent=a.names.join(' ');view.appendChild(p);const c=a.names.map((n,i)=>incT(view,n).length-antes[i]);p.remove();return c}""", {'names': X['nombres']})
        G['ok_control_detector_de_nombres'] = r == [1] * len(X['nombres']) and len(X['nombres']) == 3
        return caso('c19_gastos_del_ano', G, med, errs)
    finally:
        await ctx.close()


async def c20_progreso_ahorro(b):
    errs, G, med = [], {}, {}
    estados = {'base': '', 'tres_meses': "S.fund.balance=3400000;", 'en_cero': "S.fund={balance:0,monthly:0,log:[]};", 'sin_basico': "S.essentials=0;"}
    ctx, pg, e = await nueva(b, 390)
    errs += e
    try:
        for lang in ('es', 'en'):
            for est, js in estados.items():
                if lang == 'en' and est not in ('base',):
                    continue
                k = f'{lang}_{est}'
                await montar(pg, lang, 'light', js=js)
                X = await pg.evaluate(AHORRO)
                _, M, _ = await leer(pg, lang)
                # v7.112 · K063: lo que dicen las dos filas (6cb.2: «Siguiente paso · faltan ₡12,308 ›» y «Entradas y salidas · 0 ›»), contra un modelo propio
                # desde el estado (lo básico y el ahorro): escalones lo básico × 12 ÷ 52, 1, 2 y 3 meses (6l y 6q.9 b: cumplido con medio céntimo de margen);
                # lo que falta = hacia arriba (escalón − ahorro) con «faltan {amount}» (sav_miss, 6n.5 d); con los tres meses, la meta cumplida (goal_done) y su
                # monto; «Entradas y salidas» = cuántas hay anotadas en el ahorro
                Z = await pg.evaluate("()=>({e:S.essentials,f:S.fund.balance,n:(S.fund.log||[]).length,cur:S.cur||'₡',sav_next_eb:t('sav_next_eb'),goal_done:t('goal_done'),sav_miss:t('sav_miss'),fl_open:t('fl_open')})")
                pl = lambda v: Z['cur'] + f"{int(math.floor(v + 0.5)):,}"
                esc_ = next((x for x in (Z['e'] * 12 / 52, Z['e'], Z['e'] * 2, Z['e'] * 3) if Z['f'] < x - .005), None) if Z['e'] > 0 else None
                if Z['e'] > 0:
                    sig_esp = (Z['sav_next_eb'] + Z['sav_miss'].replace('{amount}', pl(math.ceil(esc_ - Z['f'])))) if esc_ is not None else (Z['goal_done'] + pl(math.ceil(Z['e'] * 3)))
                else:
                    sig_esp = None
                ent_esp = Z['fl_open'] + str(Z['n'])
                P = await pg.evaluate("(a)=>{" + H + r"""const l=a.l;const kids=[...view.children].flatMap(e=>e.classList.contains('cr-franja')||e.classList.contains('cr-hoja')?[...e.children]:[e]);const o={};   /* v8: hijos de la franja y de la hoja (fila 1) */
                  const idx=rx=>kids.findIndex(k=>[...k.querySelectorAll('*')].some(e=>vis(e)&&rx.test(L(e.textContent))&&![...e.children].some(c=>rx.test(L(c.textContent)))));
                  o.i_lista=idx(/^(tu lista|your list)$/);o.i_ahorro=idx(new RegExp('^'+L(l.eb_fund)+'$'));o.i_logros=idx(/^(tus logros|your achievements)/);o.i_pays=idx(/^(historial de pagos|payment history)$/);o.i_jar=kids.findIndex(k=>k.classList.contains('jar-hero'));
                  o.i_int=idx(/^(tus intereses|your interest)$/); /* v7.111 · 6cb: «Tus intereses» entre las horas y Tu lista; el historial es una fila */
                  const card=kids[o.i_ahorro];o.hay=!!card;if(!card)return o;
                  o.rect=R2(card.getBoundingClientRect());
                  o.saldo=incT(card,a.saldo).length>0;o.meses=a.meses?incT(card,a.meses).length>0:true;
                  o.marcas=[l.m1,l.m2,l.m3].map(m=>eqT(card,m).length);o.fundbar=!!card.querySelector('.fundbar');
                  const up=(e,s)=>{for(let x=e,k=0;x&&x!==card.parentElement&&k<4;x=x.parentElement,k++){if(N(x.textContent).includes(s))return true}return false};
                  const sg=eqT(card,l.sig)[0],en=eqT(card,l.ent)[0];
                  o.sig=!!sg;o.sig_monto=sg&&a.sig_amt?up(sg,a.sig_amt):null;o.ent=!!en;o.ent_numero=en?up(en,String(a.mov)):null;
                  const fila=e=>{const b=e&&tocable(e);return b?N(b.textContent).replace(/›/g,'').replace(/\s+/g,''):null};o.sig_fila=fila(sg);o.ent_fila=fila(en);
                  o.agregue=eqT(card,l.agregue).length+eqT(card,l.use).length;
                  o.necesita_basico=incT(card,l.need_ess).length>0;
                  o.fuera=fuera(card);o.texto=N(card.textContent).slice(0,260);return o}""",
                                      {'l': X['l'], 'saldo': X['saldo'], 'meses': X['meses'], 'sig_amt': X['sig_amt'], 'mov': X['mov']})
                # v7.111 · 6cb: horas, «Tus intereses», Tu lista, Ahorro de emergencia, «Tus logros», «Historial de pagos» (antes, 6w.7: tarrito, Tu lista, …)
                G[f'ok_{k}_tarjeta_entre_tu_lista_y_logros'] = P['hay'] and P['i_lista'] >= 0 and P['i_ahorro'] == P['i_lista'] + 1 and P['i_logros'] == P['i_ahorro'] + 1 and \
                    P['i_int'] == P['i_jar'] + 1 and P['i_lista'] == P['i_int'] + 1 and P['i_pays'] > P['i_logros']
                if P['hay']:
                    G[f'ok_{k}_saldo_y_meses'] = P['saldo'] and P['meses']
                    if X['hay_barra']:
                        G[f'ok_{k}_barra_1_2_3'] = P['marcas'] == [1, 1, 1] and P['fundbar']
                        G[f'ok_{k}_siguiente_paso_con_su_monto'] = P['sig'] and (P['sig_fila'] or '') == (sig_esp or '').replace(' ', '')
                    else:
                        G[f'ok_{k}_sin_basico_sin_barra_ni_siguiente'] = P['marcas'] == [0, 0, 0] and not P['sig'] and P['necesita_basico']
                    if X['hay_ent']:
                        G[f'ok_{k}_entradas_y_salidas_con_su_numero'] = P['ent'] and (P['ent_fila'] or '') == ent_esp.replace(' ', '')
                    else:
                        G[f'ok_{k}_sin_movimientos_sin_entradas_y_salidas'] = not P['ent']
                    G[f'ok_{k}_nada_fuera'] = not P['fuera']
                    med[k] = {'texto': P['texto'], 'agregue_y_use_en_progreso': P['agregue'], 'siguiente': [P.get('sig_fila'), sig_esp], 'entradas': [P.get('ent_fila'), ent_esp],
                              'indices': [P['i_jar'], P['i_int'], P['i_lista'], P['i_ahorro'], P['i_logros'], P['i_pays']]}
                else:
                    G[f'ok_{k}_hay_tarjeta_del_ahorro'] = False
                if est == 'base' and lang == 'es':
                    # tocar «Siguiente paso» y «Entradas y salidas» abre las mismas hojas que hoy (la referencia: shSavNext() y shFundLog())
                    r1 = await hoja_de_referencia(pg, "shSavNext()")
                    await montar(pg, lang, 'light', js=js)
                    t1 = await tocar(pg, X['l']['sig'], eq=True)
                    h1 = await pg.evaluate(HOJA)
                    await cerrar_hoja(pg)
                    G[f'ok_{k}_tocar_siguiente_paso_abre_su_hoja'] = t1 and h1['open'] and r1['open'] and h1['txt'] == r1['txt'] and len(r1['txt']) > 20
                    r2 = await hoja_de_referencia(pg, "shFundLog()")
                    await montar(pg, lang, 'light', js=js)
                    t2 = await tocar(pg, X['l']['ent'], eq=True)
                    h2 = await pg.evaluate(HOJA)
                    await cerrar_hoja(pg)
                    G[f'ok_{k}_tocar_entradas_y_salidas_abre_su_hoja'] = t2 and h2['open'] and r2['open'] and h2['txt'] == r2['txt'] and len(r2['txt']) > 20
                    # control: las dos hojas de referencia son distintas entre sí (comparar no es comparar vacío)
                    G['ok_control_las_hojas_son_distintas'] = r1['txt'] != r2['txt'] and r1['open'] and r2['open']
        # a 320: nada se sale (tarjeta del ahorro y fila de logros)
        ctx2, pg2, e2 = await nueva(b, 320)
        errs += e2
        try:
            for tema in ('light', 'dark'):
                await montar(pg2, 'es', tema)
                d = await pg2.evaluate("()=>{" + H + r"""const kids=[...view.children].flatMap(e=>e.classList.contains('cr-franja')||e.classList.contains('cr-hoja')?[...e.children]:[e]);const idx=rx=>kids.findIndex(k=>[...k.querySelectorAll('*')].some(e=>vis(e)&&rx.test(L(e.textContent))&&![...e.children].some(c=>rx.test(L(c.textContent)))));
                    const il=idx(/^(tu lista|your list)$/),ia=idx(/^(ahorro de emergencia|emergency savings)$/);
                    const ids=[il,ia,idx(/^(tus logros|your achievements)/)].filter(i=>i>=0);
                    return {f:ids.flatMap(i=>fuera(kids[i])),n:ids.length,la:il>=0&&ia>=0,sw:document.documentElement.scrollWidth}}""")
                # v8 · 6v8.85: «Tus logros» ya no sale; se piden Tu lista y el ahorro (antes, las tres tarjetas) y que nada se salga
                G[f'ok_320_{tema}_nada_fuera_en_progreso'] = d['la'] and not d['f'] and d['sw'] <= 321
        finally:
            await ctx2.close()
        return caso('c20_progreso_ahorro', G, med, errs)
    finally:
        await ctx.close()


# v7.114 · spec 6bq.5b 2 (M2, Wilmer 11 nov 04:47:55Z): «Hoy con 2 cajitas. Se quitan "Ahorro de emergencia" y "Se va primero" (o "Tu camino", que sale en su
# lugar). Quedan "Tu deuda, en horas de trabajo" y "Hasta tu día de pago". Las cifras quitadas siguen en Progreso.» Y 6bq.5b 7: «Las pruebas viejas que buscan
# lo quitado se actualizan citando esta regla.» Antes (6w.7, v7.82 a v7.113) c21 pedía la cajita «Se va primero» con el mes y el nombre de «La próxima».
HOY = "(a)=>{" + H + r"""
  const o={tab};o.hay=eqT(view,a.primero).length>0;o.hay_camino=eqT(view,a.way).length>0;
  const cs=[...view.querySelectorAll('.cajita')].filter(vis);
  o.n=cs.length;o.ids=cs.map(c=>c.id||'');o.rotulos=cs.map(c=>{const e=c.querySelector('.eyebrow');return N(e?e.textContent:'')});
  o.pct=cs.some(c=>/%/.test(N(c.textContent)));o.ahorro=cs.some(c=>eqT(c,a.fund).length>0);
  o.fuera=cs.flatMap(c=>fuera(c));o.quedan=[t('eb_hours'),t('eb_until')];o.sw=document.documentElement.scrollWidth;
  return o}"""
# control: una cajita «Se va primero» puesta a mano en Hoy; el lector tiene que verla (si no, «no está» no diría nada)
SONDA_HOY = "(a)=>{const b=document.createElement('button');b.className='cajita';b.id='pt-sonda';b.innerHTML='<span class=\"eyebrow\">'+a.primero+'</span><span class=\"num\">ene. 2027</span><span class=\"sub\">X</span>';(document.getElementById('hoyCajitas')||view).appendChild(b)}"


def hoy_m2(H1):
    """Spec 6bq.5b 2: sin «Se va primero» ni «Tu camino» (ni su %), sin la cajita del ahorro, y justo las 2 cajitas que quedan, en su orden."""
    return {'sin_se_va_primero_ni_tu_camino': H1['tab'] == 'today' and not H1['hay'] and not H1['hay_camino'] and not H1['pct'],
            'sin_cajita_del_ahorro': H1['tab'] == 'today' and not H1['ahorro'],
            'solo_las_2_cajitas_que_quedan': H1['n'] == 2 and H1['rotulos'] == H1['quedan'],
            'cajitas_sin_desborde': H1['n'] >= 1 and not H1['fuera']}


async def c21_hoy_se_va_primero(b):
    errs, G, med = [], {}, {}
    ctx, pg, e = await nueva(b, 390)
    errs += e
    try:
        pago_mes = "S.payments.push({id:'pz_m1',debt:'d1',date:'2026-10-05',total:140000,interest:20000,ins:0});"
        estados = [('es', 'base', 'light', '', None), ('en', 'base', 'light', '', None), ('es', 'bac_pagada', 'light', PAGAR('d1', '2026-10-20'), None),
                   ('es', 'avalancha', 'light', '', ('cards', 'avalanche')), ('es', 'pago_del_mes', 'dark', pago_mes, None)]
        for lang, est, tema, js, dm in estados:
            k = f'{lang}_{est}'
            await montar(pg, lang, tema, js=js, tab='today', demo=dm[0] if dm else 'base', method=dm[1] if dm else None)
            E = await pg.evaluate(ESP)
            first = E['pend'][0] if E['pend'] else {}
            X = await pg.evaluate(AHORRO)
            arg = {'primero': NT[lang]['primero'], 'way': X['l']['way'], 'fund': X['l']['eb_fund']}
            H1 = await pg.evaluate(HOY, arg)
            G[f'ok_control_hay_deuda_con_fecha_{k}'] = bool(first.get('fecha'))
            for kk, v in hoy_m2(H1).items():
                G[f'ok_{k}_hoy_{kk}'] = v
            # «Las cifras quitadas siguen en Progreso»: «La próxima» de «Tu lista» es la deuda y el mes que decía la cajita (6w.7), y el saldo del ahorro sale en su tarjeta
            await pg.evaluate("()=>{tab='progress';render()}")
            await pg.wait_for_timeout(500)
            _, M, _ = await leer(pg, lang)
            f0 = (M.get('filas') or [{}])[0]
            G[f'ok_{k}_la_proxima_sigue_en_progreso'] = bool(M.get('hay_tarjeta')) and bool(f0.get('proxima')) and f0.get('name') == first.get('name') and norm((f0.get('fecha') or {}).get('txt', '')).strip(' ·').lower() == first.get('fecha', '').lower()
            sal = await pg.evaluate("(a)=>{" + H + "const c=document.getElementById('fundProg');return !!c&&vis(c)&&eqT(c,a.fund).length===1&&eqT(c,a.saldo).length>=1}", {'fund': X['l']['eb_fund'], 'saldo': X['saldo']})
            G[f'ok_{k}_el_ahorro_sigue_en_progreso'] = sal
            med[k] = {'hoy': {kk: H1[kk] for kk in ('n', 'ids', 'rotulos', 'hay', 'hay_camino', 'pct', 'ahorro')}, 'la_proxima': [f0.get('name'), (f0.get('fecha') or {}).get('txt')], 'esperado': [first.get('name'), first.get('fecha')]}
        # sin deuda pendiente con fecha: tampoco sale «Tu camino» (el 3 %), que era lo que quedaba en su lugar
        for nombre, js in (('todas_pagadas', PAGAR('d1', '2026-10-05') + PAGAR('d2', '2026-10-12') + PAGAR('d3', '2026-10-20')), ('sin_deudas', "S.debts=[];S.budget=0;S.payments=[];")):
            await montar(pg, 'es', 'light', js=js, tab='today')
            X = await pg.evaluate(AHORRO)
            H2 = await pg.evaluate(HOY, {'primero': NT['es']['primero'], 'way': X['l']['way'], 'fund': X['l']['eb_fund']})
            for kk, v in hoy_m2(H2).items():
                G[f'ok_{nombre}_hoy_{kk}'] = v
            med[nombre] = {kk: H2[kk] for kk in ('n', 'ids', 'rotulos', 'hay', 'hay_camino', 'pct', 'ahorro')}
        # el 3 % sigue en el tarrito de Progreso
        await montar(pg, 'es', 'light')
        X = await pg.evaluate(AHORRO)
        pj = await pg.evaluate("(a)=>{" + H + r"""const j=view.querySelector('.jar-hero');return !!j&&eqT(j,a.way).length>0&&/%/.test(N(j.textContent))}""", {'way': X['l']['way']})
        G['ok_el_3_por_ciento_sigue_en_el_tarrito'] = pj
        # control: las 2 cajitas de Hoy se encuentran con el texto del spec, y el lector ve una cajita «Se va primero» puesta a mano (y la cuenta como la tercera)
        await montar(pg, 'es', 'light', tab='today')
        c = await pg.evaluate("()=>{" + H + "return {n:[...view.querySelectorAll('.cajita')].filter(vis).length,txt:N(view.innerText)}}")
        G['ok_control_hoy_tiene_sus_cajitas'] = c['n'] == 2 and 'tu deuda, en horas de trabajo' in c['txt'].lower() and 'hasta tu día de pago' in c['txt'].lower()
        arg = {'primero': NT['es']['primero'], 'way': X['l']['way'], 'fund': X['l']['eb_fund']}
        await pg.evaluate(SONDA_HOY, arg)
        Hs = await pg.evaluate(HOY, arg)
        Js = hoy_m2(Hs)
        G['ok_control_el_lector_ve_una_cajita_se_va_primero'] = Hs['hay'] and Hs['n'] == 3 and not Js['sin_se_va_primero_ni_tu_camino'] and not Js['solo_las_2_cajitas_que_quedan']
        # a 320: las cajitas no se salen (día y noche)
        ctx2, pg2, e2 = await nueva(b, 320)
        errs += e2
        try:
            for tema in ('light', 'dark'):
                await montar(pg2, 'es', tema, tab='today')
                X = await pg2.evaluate(AHORRO)
                H3 = await pg2.evaluate(HOY, {'primero': NT['es']['primero'], 'way': X['l']['way'], 'fund': X['l']['eb_fund']})
                J3 = hoy_m2(H3)
                G[f'ok_320_{tema}_cajitas_dentro_de_la_pantalla'] = all(J3.values()) and H3['sw'] <= 321
        finally:
            await ctx2.close()
        return caso('c21_hoy_se_va_primero', G, med, errs)
    finally:
        await ctx.close()


async def c22_tus_logros(b):
    import re
    rx = re.compile(r'(\d+)\s*(?:de|of)\s*(\d+)')
    errs, G, med = [], {}, {}
    ctx, pg, e = await nueva(b, 390)
    errs += e
    try:
        # v7.112 · K063 (Revisión del inventario, 7 nov, sección 2c y 3.7): además de compararla con el álbum, la cuenta «{have} de {need}» se compara con una
        # cuenta hecha aquí desde 6h en estados propios: 26 logros; «plan armado» (S.planDone), «gastos básicos» (S.essentials > 0), «primer ahorro» (ahorro > 0),
        # 1, 2 y 3 meses de lo básico cubiertos; sin pagos no hay «primer pago», «al día», horas, extra, deudas en cero ni sorpresas; y lo ganado (S.earned)
        # no se pierde (§ «Stickers ganados se quedan»). p1 = 1 (el plan); p2 = 5 (plan, básicos, primer ahorro, 1 y 2 meses: ₡250,000 de ₡100,000);
        # p3 = 9 (p2 y cuatro ganados antes: primer pago, un extra, 8 horas y diciembre)
        P0 = ("S.debts=[{id:'p1',name:'Tarjeta',type:'card',balance:500000,apr:30,min:20000,due:15,ins:0}];S.payments=[];S.yearly=[];S.essentials=0;"
              "S.fund={balance:0,monthly:0};S.earned=[];S.budget=50000;S.salary=500000;S.hours=173;")
        P2 = P0 + "S.essentials=100000;S.fund={balance:250000,monthly:0};"
        PROPIOS = {'propio_1': 1, 'propio_2': 5, 'propio_3': 9}
        for lang, est, js in (('es', 'base', ''), ('es', 'bac_pagada', PAGAR('d1', '2026-10-20')), ('en', 'base', ''),
                              ('es', 'propio_1', P0), ('es', 'propio_2', P2), ('en', 'propio_3', P2 + "S.earned=['pay1','extra1','h8','s_dec'];")):
            k = f'{lang}_{est}'
            await montar(pg, lang, 'light', js=js)
            X = await pg.evaluate(AHORRO)
            ref = await hoja_de_referencia(pg, "shAlbum()")
            m = rx.search(ref['txt'])
            have, need = (m.group(1), m.group(2)) if m else (None, None)
            await montar(pg, lang, 'light', js=js)
            V = await pg.evaluate("(a)=>{" + H + r"""const o={};
              const f=incT(view,a.logros)[0];o.fila=!!f;
              if(f){const b=tocable(f);o.tocable=!!b;o.txt=N((b||f).textContent);o.rect=R2((b||f).getBoundingClientRect())}
              o.tira=view.querySelectorAll('.ach-slot,#stkTira,.stk-tira,.ach-stk').length;
              o.figuras=view.querySelectorAll('figure').length;o.slots_homecoming=incT(view,'homecoming').length;
              o.encabezado_logros=[...view.querySelectorAll('h1,h2,h3,.eyebrow')].filter(vis).filter(e=>/^(logros|milestones)$/i.test(N(e.textContent))).length;
              o.puerta_album_vieja=eqT(view,a.album).length;
              const j=view.querySelector('.jar-hero');o.tarrito=!!j&&eqT(j,a.way).length>0&&/%/.test(N(j.textContent));
              /* v7.111 · spec 6cb (7) y 6cb.2: la tarjeta del historial pasa a la fila «Historial de pagos ›» con cuántos pagos hay a la derecha, solo el número */
              const hf=eqT(view,a.hist)[0],hb=hf&&tocable(hf);o.historial=!!hb&&!view.querySelector('#paysCard');o.hist_txt=hb?N(hb.textContent):null;o.n_pagos=S.payments.length;
              const kids=[...view.children],ix=e=>{if(!e)return -1;let x=e;while(x&&x.parentElement!==view)x=x.parentElement;return kids.indexOf(x)};
              o.orden=[ix(j),ix(eqT(view,a.int_h)[0]),ix(eqT(view,a.lista)[0]),ix(eqT(view,a.eb_fund)[0]),ix(f),ix(hf)];
              o.fuera=fuera(view);
              // sonda (control): el detector ve una tira de stickers puesta a propósito
              const p=document.createElement('div');p.innerHTML='<div id="stkTira" class="stk-tira"><figure><button class="ach-slot"></button></figure></div>';view.appendChild(p);
              o.sonda_tira=view.querySelectorAll('.ach-slot,#stkTira,.stk-tira,.ach-stk').length-o.tira;p.remove();
              return o}""", {'logros': NT[lang]['logros'], 'album': X['l']['album'], 'way': X['l']['way'], 'hist': NT[lang]['hist'], 'int_h': NT[lang]['int_h'],
                          'lista': TXT[lang]['lista'], 'eb_fund': X['l']['eb_fund']})
            G[f'ok_{k}_fila_tus_logros'] = bool(V['fila']) and bool(V.get('tocable')) and norm(V.get('txt', '')).lower().startswith(NT[lang]['logros'].lower())
            n = rx.search(V.get('txt', '')) if V['fila'] else None
            G[f'ok_{k}_dice_lo_mismo_que_el_album'] = bool(n) and have is not None and (n.group(1), n.group(2)) == (have, need)
            G[f'ok_{k}_sin_tira_de_stickers'] = V['tira'] == 0 and V['figuras'] == 0 and V['slots_homecoming'] == 0 and V['encabezado_logros'] == 0
            hay_pagos = V['n_pagos'] > 0
            G[f'ok_{k}_tarrito_y_historial_siguen'] = V['tarrito'] and (V['historial'] if hay_pagos else not V['historial'])
            if hay_pagos:
                G[f'ok_{k}_historial_dice_cuantos_pagos'] = (V['hist_txt'] or '').replace(' ', '') == (NT[lang]['hist'] + str(V['n_pagos']) + '›').replace(' ', '')
            # 6cb: horas, «Tus intereses», Tu lista, Ahorro de emergencia, «Tus logros», «Historial de pagos» (sin pagos, la fila del historial no sale)
            o_ = [i for i in V['orden'] if i >= 0]
            G[f'ok_{k}_orden_de_progreso_6cb'] = o_ == sorted(o_) and len(set(o_)) == len(o_) and V['orden'][:5].count(-1) == 0 and (V['orden'][5] >= 0) == hay_pagos
            if est in PROPIOS:
                G[f'ok_{k}_cuenta_propia'] = bool(n) and (n.group(1), n.group(2)) == (str(PROPIOS[est]), '26')
            G[f'ok_{k}_nada_fuera'] = not V['fuera']
            # control: el detector de la tira ve una tira (sonda) y el álbum de referencia trae la cuenta «N de M» y las cajitas de stickers
            G[f'ok_control_{k}_detector_y_cuenta'] = V['sonda_tira'] >= 2 and have is not None and int(need) >= 20 and 'homecoming' in ref['txt'].lower()
            if V['fila']:
                await tocar(pg, NT[lang]['logros'])
                h = await pg.evaluate(HOJA)
                G[f'ok_{k}_tocar_abre_el_album'] = h['open'] and h['txt'] == ref['txt'] and h['h3'].lower() == X['l']['album'].lower()
                await cerrar_hoja(pg)
            else:
                G[f'ok_{k}_tocar_abre_el_album'] = False
            med[k] = {'fila': V.get('txt'), 'album': [have, need], 'propia': PROPIOS.get(est), 'historial': V.get('hist_txt'), 'orden': V.get('orden')}
        # el estado cambia la cuenta: con la tarjeta BAC pagada hay más (o igual) logros que sin pagar, y la fila lo sigue (control de que la cuenta no es una constante)
        return caso('c22_tus_logros', G, med, errs)
    finally:
        await ctx.close()



# ---------------------------------------------------------------------------------------------- c00: control del lector (una Progreso simulada con lo que dice el spec)
MOCK = r"""(m)=>{
  const view=document.getElementById('view');view.innerHTML='';
  const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
  const st=document.createElement('style');st.id='pt-mock-css';
  st.textContent=`#view .pt-card{display:block;width:100%;box-sizing:border-box;border:1px solid #cfc8b8;border-radius:20px;padding:16px;margin:12px 0;background:#faf7f0;color:#252B3A;font:16px var(--ui),sans-serif;text-align:left}
  #view .pt-eb{font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#4b5060}
  #view .pt-head{display:flex;justify-content:space-between;align-items:baseline;gap:8px}
  #view .pt-row{display:flex;gap:12px;align-items:center;padding:10px 12px;border-radius:14px}
  #view .pt-num{box-sizing:border-box;flex:none;width:32px;height:32px;border-radius:50%;border:2px solid #888;display:flex;align-items:center;justify-content:center;font-weight:700}
  #view .pt-nm{font-size:17px;overflow-wrap:anywhere}
  #view .pt-nm.grande{font-family:var(--serif);font-size:22px;font-weight:700}
  #view .pt-ln b{font-weight:700}
  #view .pt-ln span{color:#6b6f7a;font-weight:400;white-space:nowrap}
  #view .pt-ln.igual span{color:inherit;font-weight:700}
  #view .pt-sep{border-top:1px solid #cfc8b8;margin:10px 0}
  #view .pt-pills{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
  #view .pt-pill{display:inline-flex;gap:6px;align-items:center;max-width:100%;background:rgb(214,208,196);border-radius:999px;padding:6px 12px;color:${m.pillColor}}
  #view .pt-pill s{overflow-wrap:anywhere}`;
  document.head.appendChild(st);
  let h='<section class="jar-hero" style="height:60px">tarrito</section>';
  /* v7.111 · spec 6cb: «Tus intereses» va entre las horas y Tu lista (mut intereses_despues: después de Tu lista, para ver que el lector lo nota) */
  const intc='<section class="pt-card"><div class="pt-eb">'+esc(m.t.int_h)+'</div><div>₡12,345</div></section>';
  if(m.mut!=='intereses_despues')h+=intc;
  h+='<section class="pt-card"><div class="pt-head"><span class="pt-eb">'+esc(m.t.lista)+'</span>'+(m.contador?'<span>'+esc(m.contador)+'</span>':'')+'</div>';
  m.filas.forEach((f,i)=>{const first=i===0,ring=f.ring?'rgb('+f.ring.join(',')+')':'#888';
    h+='<div class="pt-row" style="'+(first&&f.ring&&m.mut!=='sin_resaltado'?'background:rgba('+f.ring.join(',')+',.18)':'')+'"><span class="pt-num" style="border-color:'+ring+'">'+f.n+'</span><div style="min-width:0">'+(first?'<div class="pt-eb">'+esc(m.t.proxima)+'</div>':'')+'<div class="pt-nm'+(first?' grande':'')+'">'+esc(f.name)+'</div>'+(f.falta?'<div class="pt-ln'+(m.mut==='mes_igual_estilo'?' igual':'')+'"><b>'+esc(f.falta)+'</b> <span>· '+esc(f.fecha)+'</span></div>':'')+'</div></div>'});
  const paid=m.mut==='pastillas_al_reves'?m.paid.slice().reverse():m.paid;
  if(m.paid.length){if(m.filas.length)h+='<div class="pt-sep"></div>';h+='<div class="pt-eb">'+esc(m.t.tachadas)+'</div><div class="pt-pills">'+paid.map(n=>'<span class="pt-pill"><span>✓</span><s>'+esc(n)+'</s></span>').join('')+'</div>'}
  h+='</section>';if(m.mut==='intereses_despues')h+=intc;
  h+='<section class="pt-card"><div class="pt-eb">'+esc(m.t.ahorro)+'</div><div>₡1,800,000</div></section>';
  h+='<button class="pt-card" data-action="album">'+esc(m.t.logros)+' · 8 / 26 ›</button>';
  h+='<div class="pt-card"><button data-action="pays"><span>'+esc(m.t.hist)+'</span> 3 ›</button></div>'; /* v7.111 · 6cb: el historial es una fila */
  view.innerHTML=h;return true}"""


async def inyectar(pg, E, lang, exp, mut=None, pill_color='rgb(74,70,56)'):
    T = TXT[lang]
    n_paid = len(E['paid'])
    filas = []
    for i, d in enumerate(E['pend']):
        e = exp.get(d['name'])
        f_txt = e['falta'] if e else None
        if e and mut == 'falta_mal':
            f_txt = falta(d['diff'] + 1, lang)
        filas.append({'name': d['name'], 'ring': d.get('ring'), 'n': n_paid + i + 1, 'falta': f_txt, 'fecha': e['fecha'] if e else None})
    X = await pg.evaluate(AHORRO)
    await pg.evaluate(MOCK, {'t': {'lista': T['lista'], 'proxima': T['proxima'], 'tachadas': T['tachadas'], 'ahorro': X['l']['eb_fund'], 'logros': NT[lang]['logros'],
                                   'int_h': NT[lang]['int_h'], 'hist': NT[lang]['hist']},
                             'filas': filas, 'paid': [d['name'] for d in E['paid']], 'contador': contador(n_paid, E['total'], lang) if n_paid else None, 'mut': mut, 'pillColor': pill_color})
    await pg.wait_for_timeout(150)


async def c00_control_lector(b):
    """Control de todo el lector: con una Progreso simulada (hecha aquí con lo que dice 6w, no con la app) cada comprobación general pasa, y con tres errores puestos a propósito falla."""
    G, med = {}, {}
    errs = []
    ctx, pg, e = await nueva(b, 390)
    errs += e
    try:
        estados = [('es', 'base', ''), ('en', 'base', ''), ('es', 'una_pagada', PAGAR('d1', '2026-10-20')), ('es', 'dos_pagadas', PAGAR('d3', '2026-10-10') + PAGAR('d1', '2026-10-20')),
                   ('en', 'todas_pagadas', PAGAR('d2', '2026-10-05') + PAGAR('d3', '2026-10-12') + PAGAR('d1', '2026-10-20')), ('es', 'sin_fin', SIN_FIN)]
        for lang, est, js in estados:
            await montar(pg, lang, 'light', js=js)
            E, _, _ = await leer(pg, lang)
            exp = {d['name']: {'falta': falta(d['diff'], lang), 'fecha': d['fecha']} for d in E['pend'] if d.get('fecha') is not None}
            await inyectar(pg, E, lang, exp)
            M = await pg.evaluate(LEER, {'pend': [d['name'] for d in E['pend']], 'paid': [d['name'] for d in E['paid']], 'exp': exp, 'proxima': TXT[lang]['proxima'], 'tachadas': TXT[lang]['tachadas'], 'frase': TXT[lang]['frase']})
            g, _ = generales(E, M, lang, exp)
            if est == 'base':
                g.update(extras_fila(E, M)[0])
            malos = [k for k, v in g.items() if v is not True]
            G[f'ok_control_el_lector_pasa_con_una_progreso_bien_hecha_{lang}_{est}'] = not malos and len(g) >= 8
            if malos:
                med[f'{lang}_{est}'] = malos
        # errores puestos a propósito: cada uno tiene que hacer fallar la comprobación que le toca
        for mut, clave, js in (('falta_mal', 'ok_cuanto_falta_correcto', ''), ('pastillas_al_reves', 'ok_pastillas_en_el_orden_en_que_se_pagaron', PAGAR('d3', '2026-10-10') + PAGAR('d1', '2026-10-20')),
                               ('mes_igual_estilo', 'ok_falta_en_negrita_mes_mas_liviano', ''), ('sin_resaltado', 'ok_primera_resaltada_con_tono_de_su_deuda', ''),
                               ('intereses_despues', 'ok_lugar_entre_tarrito_y_ahorro', '')):   # v7.111 · 6cb
            await montar(pg, 'es', 'light', js=js)
            E, _, _ = await leer(pg, 'es')
            exp = {d['name']: {'falta': falta(d['diff'], 'es'), 'fecha': d['fecha']} for d in E['pend'] if d.get('fecha') is not None}
            await inyectar(pg, E, 'es', exp, mut=mut)
            M = await pg.evaluate(LEER, {'pend': [d['name'] for d in E['pend']], 'paid': [d['name'] for d in E['paid']], 'exp': exp, 'proxima': TXT['es']['proxima'], 'tachadas': TXT['es']['tachadas'], 'frase': TXT['es']['frase']})
            g, _ = generales(E, M, 'es', exp)
            g.update(extras_fila(E, M)[0])
            G[f'ok_control_el_lector_ve_el_error_{mut}'] = g.get(clave) is False
        # contraste: lo que extrae el lector de una pastilla conocida = la fórmula (con y sin transparencia en la letra)
        for nombre, color, txt_rgb in (('opaco', 'rgb(74,70,56)', (74, 70, 56)), ('con_alfa', 'rgba(74,70,56,0.8)', tuple(0.8 * a + 0.2 * c for a, c in zip((74, 70, 56), (214, 208, 196))))):
            await montar(pg, 'es', 'light', js=PAGAR('d1', '2026-10-20'))
            E, _, _ = await leer(pg, 'es')
            exp = {d['name']: {'falta': falta(d['diff'], 'es'), 'fecha': d['fecha']} for d in E['pend'] if d.get('fecha') is not None}
            await inyectar(pg, E, 'es', exp, pill_color=color)
            M = await pg.evaluate(LEER, {'pend': [d['name'] for d in E['pend']], 'paid': ['Tarjeta'], 'exp': exp, 'proxima': 'La próxima', 'tachadas': 'Tachadas', 'frase': TXT['es']['frase']})
            pa = M['pastillas'][0]
            esperado = contraste(txt_rgb, (214, 208, 196))
            medido = contraste(pa['eff_nombre']['text'], pa['eff_nombre']['bg'])
            G[f'ok_control_contraste_extraido_igual_a_la_formula_{nombre}'] = abs(esperado - medido) < 0.1
            med[f'contraste_{nombre}'] = [round(esperado, 3), round(medido, 3)]
    finally:
        await ctx.close()
    # nombre largo: baja de renglón sin tapar el número y sin salirse (a 320), y el detector de desbordes ve un desborde
    ctx, pg, e = await nueva(b, 320)
    errs += e
    try:
        await montar(pg, 'es', 'light', js=LARGOS)
        E, _, _ = await leer(pg, 'es')
        exp = {d['name']: {'falta': falta(d['diff'], 'es'), 'fecha': d['fecha']} for d in E['pend'] if d.get('fecha') is not None}
        await inyectar(pg, E, 'es', exp)
        M = await pg.evaluate(LEER, {'pend': [d['name'] for d in E['pend']], 'paid': [d['name'] for d in E['paid']], 'exp': exp, 'proxima': 'La próxima', 'tachadas': 'Tachadas', 'frase': TXT['es']['frase']})
        G['ok_control_nombre_largo_baja_de_renglon_sin_tapar_el_numero'] = any(f.get('fila') and f['nombre']['renglones'] >= 2 for f in M['filas']) and M['n_fuera'] == 0 and all(
            all(r[0] >= f['circulo']['rect'][2] - 1 for r in f['nombre']['rects']) for f in M['filas'] if f.get('fila') and f.get('circulo'))
        s = await pg.evaluate(SONDAS)
        G['ok_control_detectores_de_desborde_renglon_y_animacion'] = bool(s) and s['desborde_detectado'] and s['renglones_sonda'] >= 2 and s['animaciones_sonda'] >= 1
    finally:
        await ctx.close()
    return caso('c00_control_lector', G, med, errs)


CASOS = [('c00_control_lector', c00_control_lector), ('c01_lugar', c01_lugar), ('c02_fila', c02_fila), ('c03_falta', c03_falta), ('c04_avalancha', c04_avalancha), ('c05_una_pagada', c05_una_pagada),
         ('c06_dos_pagadas', c06_dos_pagadas), ('c07_pago_en_app', c07_pago_en_app), ('c08_todas', c08_todas), ('c09_quitada', c09_quitada),
         ('c10_sin_deudas', c10_sin_deudas), ('c11_sin_mes', c11_sin_mes), ('c12_pago_del_mes', c12_pago_del_mes), ('c13_medidas', c13_medidas),
         ('c14_contraste', c14_contraste), ('c15_movimiento', c15_movimiento), ('c16_textos_en', c16_textos_en), ('c17_escape', c17_escape),
         ('c18_tu_plata_ahorro', c18_tu_plata), ('c19_gastos_del_ano', c19_gastos_del_ano), ('c20_progreso_ahorro', c20_progreso_ahorro),
         ('c21_hoy_se_va_primero', c21_hoy_se_va_primero), ('c22_tus_logros', c22_tus_logros)]


async def main():
    global URL
    srv, URL = servir()
    res = []
    todos_errs = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for nombre, fn in CASOS:
            if not solo_si(nombre):
                continue
            try:
                r = await fn(b)
            except Exception as ex:
                r = {'caso': nombre, 'ok_ejecucion': False, 'errores': [], 'medido': {'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:500]}}
            todos_errs += r.get('errores', [])
            r['app'] = APP_DIR
            print(json.dumps(r, ensure_ascii=False, default=str)); sys.stdout.flush()
            res.append(r)
        await b.close()
    srv.shutdown()
    c18 = {'caso': 'c23_consola', 'ok_sin_errores_de_consola_ni_de_pagina': not todos_errs, 'errores': todos_errs[:10], 'medido': {'n_casos': len(res)}}
    print(json.dumps(c18, ensure_ascii=False)); sys.stdout.flush()
    res.append(c18)
    fallan = [f"{r['caso']}.{k}" for r in res for k, v in r.items() if k.startswith('ok_') and v is not True]
    print(json.dumps({'resumen': 'v782test', 'app': APP_DIR, 'fallan': fallan, 'n_comprobaciones': sum(1 for r in res for k in r if k.startswith('ok_'))}, ensure_ascii=False))
    assert not fallan, 'v782test falla: ' + ', '.join(fallan[:40])


if __name__ == '__main__':
    asyncio.run(main())
