import os as _os
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))   # APP=file:///ruta/index.html: para correrla contra una copia (mutantes); sin la variable, la app del repo como siempre
CHROME=_os.environ.get('CHROME') or None
# spec 6l G · el recorrido no se mueve ni se rompe al bajar la pantalla (grabaciones de Wilmer en su iPhone, 2026-10-01).
# Cuadro por cuadro (requestAnimationFrame) mide dónde están lo iluminado, el marco y la tarjeta del recorrido mientras un dedo
# arrastra la pantalla y la suelta con inercia, en todos los pasos de Hoy y todos los consejos de Deudas, Tu plata y Progreso,
# a 320, 390 y 430 de ancho, de día y de noche. Usa assert y reloj fijo en hora de Costa Rica.
#   pegado: el marco nunca se separa más de 1 px de lo iluminado (con el dedo, y también si la página se mueve sola sin avisar,
#           como cuando el iPhone atrasa el aviso de desplazamiento), y la tarjeta nunca se monta sobre lo iluminado
#   quieto: con un paso abierto un dedo no baja la página; dos dedos sí (zoom); al cerrar el recorrido se vuelve a poder bajar
#   sigue:  lo de antes no se rompe (la pestaña no iluminada no lo cierra, «Saltar» y «Siguiente» a la vista, foco en «Siguiente»);
#           y un consejo no se abre mientras la página todavía se mueve (espera a que quede quieta)
#   animacion: al pasar de paso cada pieza del marco se anima solo con transform, 250–350 ms y curva suave; el marco va de la caja vieja
#           a la nueva sin saltos (ningún cuadro se come casi todo el camino) y termina pegado; la tarjeta vieja se desvanece y la nueva aparece.
#           Con SW_VIAJE (spec 6l T5, Wilmer 6 oct): las piezas se apagan solo con opacidad (100–150 ms) y la tarjeta queda invisible; el marco
#           nunca se ve encendido fuera de su lugar (cada cuadro con el marco encendido después de apagarse, pegado a lo iluminado); se mueve hasta
#           el final del viaje (≤ 900 ms) y termina pegado. Sin SW_VIAJE, lo de antes
#   reducir: con «reducir movimiento» nada se anima: el marco, la tarjeta y la página quedan en su lugar de una vez
#   tuplan: el consejo «Tu plan» de Deudas ilumina la tarjeta entera (dentro del marco), la tarjeta del recorrido va fija abajo y no tapa
#           el monto ni la cuenta de arriba; «Lo que te queda» (Tu plata) también entera
#   formas: v7.61 (W23, spec «Para la v7.61», 14): el monto de «Tu plan» lleva siempre la forma D, con el valor que sea en localStorage 'homecoming.proto.resalte' (sin valor, A, B, C, D, E u otra letra:
#           ya no se lee; A, B, C y E dejaron de esperarse): se ve, va dentro
#           del marco y no tapa nada, sin raya, fondo, crecimiento ni carretes; D con su texto de dos líneas en español y en inglés, a la derecha del número (375 px o más) o abajo en lugar de «al mes» (320) (spec 6l J); con «reducir movimiento», quieta. SHOTS=carpeta guarda capturas
#   chica:  a 320 × 568 y acostado (932 × 430), cada paso y consejo: la tarjeta no tapa lo iluminado salvo que sea muy alto de verdad (no caben
#           juntos ni con la tarjeta compacta); a 320 el paso 3 de Hoy deja la cajita «Hasta tu día de pago» entera a la vista (ronda 1 del adversario; v7.64: «Ver de dónde sale» se fue, 6m.1 g)
#   tarrito: Progreso desde el fondo de la página: el tarrito llega con jarPop mientras se coloca el marco; pegado en cada cuadro, 9 px en reposo,
#           la página no vuelve para atrás (ronda 1 del adversario). v7.100 (spec 6az.3): el marco va alrededor de #jarHero entero; si no cabe con la
#           tarjeta, cortado y la tarjeta 10 px debajo del corte
#   aparece: la tarjeta del recorrido (con más de 5 % de opacidad) nunca pasa por encima del marco, tampoco al abrir ni al pasar de paso (ronda 3);
#           la copia de la que se va (140 ms desvaneciéndose) se cuenta aparte
#   girar: girar el teléfono con un paso abierto: el marco va de una vez a su lugar, pegado en cada cuadro como se pinta (ronda 3).
#           v7.70: los cuadros de un tamaño nuevo que se pintan ANTES del primer aviso del ResizeObserver de la prueba (la app todavía no pudo enterarse
#           del giro) son dudosos: se cuentan aparte y no fallan. Desde el cuadro que trae el aviso, todos cuentan con el mismo límite de 1 px.
#           Si un tamaño nuevo nunca trae el aviso, falla (sin_aviso)
#   final (Hoy): v7.70: el salto por cuadro se mide por tiempo. Si entre dos cuadros pasó más de 1,5 veces el intervalo normal (la mediana de esa
#           misma grabación), el navegador se saltó cuadros: el salto de ese par se compara con el límite (1/3 del camino) por intervalo / normal.
#           En un cuadro normal el límite sigue igual. Los 8 cuadros con movimiento como mínimo también se cuentan por tiempo (cuánto duró, en
#           cuadros normales). Solo se excusa el hueco del navegador: si durante el deslizado hubo una tarea larga de la página (> 50 ms, 'longtask'),
#           el salto se compara crudo y los cuadros se cuentan uno por uno (revisión del 27 oct: una espera de 70 ms de la app pasaba). Límite: un atasco
#           de la página de 25–50 ms queda bajo el umbral de 'longtask' y sigue excusado. El JSON trae intervalo normal, peor intervalo, salto crudo,
#           salto normalizado, cuadros por tiempo, tareas largas y si se excusaron los huecos
#           Verificado el 27 oct (con lo de las tareas largas): 4 de 4 corridas completas (antes, sin esa regla, 12 de 12). Sonda de huecos (320 claro,
#           40 repeticiones): sin huecos 40/40; con el proceso de la página detenido 35–100 ms por el sistema (SIGSTOP), 38/40: las 2 que fallan son las
#           que el sistema detuvo en medio de una tarea y la tarea quedó de más de 50 ms (cuenta como de la página). Con una espera de la página inyectada
#           (setTimeout), 28/40: con 70 y 100 ms es tarea larga y falla (4 pasan porque el atasco llegó tarde y el salto crudo no pasó de 1/3). Una espera
#           desde DevTools (Runtime.evaluate) no sale como tarea larga y se excusa (40/40). Fallan como deben: «Listo» que salta 400 px en un cuadro, el
#           deslizado en 120 ms, el deslizado de 100 ms parejo (solo por los 8 cuadros: 7 por tiempo), la app que se traba 70 ms tras el toque, el marco
#           2 px corrido, la tarjeta de 20 s y el marco colocado 150 ms después del aviso del giro. Límite medido: el salto de 400 px que cae justo en un
#           cuadro que el sistema alargó se excusa (1 de 40 con SIGSTOP: 497 px en 51 ms)
#   baja: pantalla muy baja (acostado ~300 px): al menos 120 px de marco o ninguno, y la tarjeta entera en la pantalla sin tapar el marco (ronda 3)
#   carretes: el borde de abajo del marco no se mueve en ningún cuadro (ronda 3 del adversario); desde la v7.61 con D y con una E guardada (que ya no rueda: W23)
# v8 · spec 6v8.29 (fila 39, votos a y b de Wil, 16 nov 23:06–23:08Z), al día el 17 nov tras la Revisión (revision/2026-11-17-v8-filas-39-40.md § 2):
#   Hoy tiene 5 pasos («Anotar» es el 4.º) y Tu plata 3. El marco ya no va a 9 px de lo iluminado: sigue las 8 reglas de la capa 59 (a 8 px o más de los
#   bordes de la pantalla; una fila pegada al borde de su tarjeta abraza la tarjeta; la franja de borde a borde, por su tinta; la tarjeta a 12 px del marco).
#   Por eso el desfase se mide contra el MARCO EN REPOSO de ese paso (cuánto se aparta cada raya de lo iluminado cuando el paso está quieto), no contra
#   «lo iluminado + 9 px»: en pegado y chica, el reposo del mismo paso; en animación, doble y reducir, el reposo del paso abierto aparte con startTour
#   (llegar por «Siguiente» tiene que dejar el marco donde lo deja abrirlo directo); en girar, el reposo de cada tamaño al final de ese tamaño. Que el reposo
#   cumpla las reglas lo mide v8/rec39/auditar.cjs; aquí se mide que el marco no se despegue de ese reposo. «tapa» mira la tarjeta contra el marco de verdad
#   (regla 2: la tarjeta va aparte del marco). El globo «Esto pagás / al mes» salió (voto b): formas y Tu plan piden que NO salga.
#   SAB=despega|llega|globo|borde|giro|golpe: sabotajes que tienen que hacer fallar su parte (pegado, animacion/reducir, formas/tuplan, tarrito, girar, final)
# SOLO=pegado|quieto|sigue|animacion|reducir|tuplan|formas|chica|tarrito|final|carretes|aparece|girar|baja corre una parte. Sale con error si algo falla; imprime JSON con el detalle.
# Sobre el gesto: en este Chromium sin pantalla Input.synthesizeScrollGesture con gestureSourceType 'touch' no mueve la página
# (la prueba lo mide al empezar y lo dice en el JSON); si algún día la mueve, se usa ese; si no, Input.dispatchTouchEvent
# (toques reales: inicio, 24 movimientos cada 16 ms y fin, que Chromium sigue con inercia).
import asyncio,json
from playwright.async_api import async_playwright

HOY='2026-10-01T13:53:00-06:00'
SOLO=_os.environ.get('SOLO')
TAMANOS=((320,568),(390,664),(430,751))   # 390×664 y 430×751: la app dentro del visor de artefactos de Claude (lo que grabó Wilmer)
TEMAS=('light','dark')
PASOS=(('today',5),('debts',3),('savings',3),('progress',2))   # v8 · 6v8.29 (fila 39): «Anotar» es el 4.º paso de Hoy y el 3.º de Tu plata
B=8   # v8 · 6v8.29 regla 1: el marco queda a 8 px o más de los bordes de la pantalla
SAB=_os.environ.get('SAB') or ''   # v7.70.1 (spec 6s.7): Deudas tiene un paso más al final, el atajo de «Ya pagué» (con el ejemplo base: 3 deudas con pago pendiente y lo de más)
P=9   # de lo iluminado a la raya de afuera del marco (antes: caja a 6 px + sombra de 3 px; ahora: caja a 9 px con la raya por dentro)
MIN=50   # spec 6bq.5d (K070): el marco nunca mide menos de 50 px de alto ni de ancho (las dos esquinas de 21 px más 8: 2*TR+8 en tourLay)

# graba cada cuadro: lo iluminado, el marco (la raya de afuera), la tarjeta, la página
REC="""(()=>{window.__rec=[];window.__on=true;const box=e=>{const q=e.getBoundingClientRect();return [q.left,q.top,q.right,q.bottom];};
 (function loop(){if(!window.__on)return;try{const el=tourEl();if(el&&tourI>=0){const c=document.getElementById('tour'),L=document.getElementById('tourLayer'),h=document.getElementById('tourHole');let m=null;
   if(L){if(!L.hidden){const a=document.querySelector('.tour-c0').getBoundingClientRect(),b=document.querySelector('.tour-c3').getBoundingClientRect();m=[a.left,a.top,b.right,b.bottom];}}
   else if(!h.hidden){const q=h.getBoundingClientRect();m=[q.left-3,q.top-3,q.right+3,q.bottom+3];}
   const big=(el.id==='planCard'||el.id==='planHead')?el.querySelector('.big'):null,tb=document.querySelector('.tabs').getBoundingClientRect();
   const E=[...document.querySelectorAll('#tourLayer .tour-e')],op=E.length?Math.max(...E.map(e=>+getComputedStyle(e).opacity)):1;
   __rec.push({t:performance.now(),sy:scrollY,op,r:box(el),m,c:c.hidden?null:box(c),side:c.dataset.side||'',big:big?box(big):null,vh:innerHeight,vw:document.documentElement.clientWidth,tabs:tb.top,
     sk:box(document.getElementById('tourSkip')),nx:box(document.getElementById('tourNext'))});}}catch(e){__rec.push({err:String(e)});}requestAnimationFrame(loop);})();})()"""

def lados(f):
  # v8 (17 nov): el marco en reposo de un paso, como cuánto se aparta cada raya de lo iluminado [izquierda, arriba, derecha, abajo] (con signo)
  if not f or f.get('m') is None: return None
  return {'d':[f['m'][i]-f['r'][i] for i in range(4)],'m':list(f['m']),'side':f.get('side','')}

def desfase(f,ref=None):
  # v8 (17 nov): con ref (lados() del marco en reposo), qué tan lejos está cada raya de donde la pone el reposo, con lo iluminado de este cuadro.
  # Arriba vale también la raya a 8 px del borde (regla 1) si el reposo la pondría más arriba. Lo muy alto: abajo, solo que no pase de lo iluminado + 9.
  # Solo los bordes que caen dentro de la pantalla, como antes. Sin ref, la cuenta de antes de la v8 (lo iluminado + 9 px)
  if ref is not None:
    r,m,vh,vw=f['r'],f['m'],f['vh'],f['vw']
    if m is None: return 999.0
    e=[r[i]+ref['d'][i] for i in range(4)]
    d=max(abs(m[0]-e[0]),abs(m[2]-e[2]))
    # si la tarjeta quedó del otro lado que en el reposo, la raya que da a la tarjeta (en uno u otro) la acomoda la regla de la franja limpia
    # (capa 59, «asoma»: el marco se acerca hasta 4 px a la tinta del lado de la tarjeta); esa raya no se compara. Medido el 17 nov: Hoy, paso 3,
    # abierto directo queda con la tarjeta arriba y el borde de arriba 4 px más adentro que llegando con «Siguiente» dos veces (tarjeta abajo)
    lado=lambda sd:{'above':1,'tab':1,'below':3,'tall':3}.get(sd)
    salta={lado(ref.get('side')),lado(f['side'])} if ref.get('side')!=f['side'] else set()
    if 0<=e[1]<=vh and 1 not in salta: d=max(d,min(abs(m[1]-e[1]),abs(m[1]-max(B,e[1]))))
    if 3 in salta: return round(d,2)
    if f['side']=='tall':
      if f['c'] is not None: d=max(d,max(0,m[3]-(r[3]+P)))
    elif 0<=e[3]<=vh: d=max(d,abs(m[3]-e[3]))
    return round(d,2)
  # qué tan lejos está la raya del marco de donde debe estar (lo iluminado + 9 px); solo los bordes que caen dentro de la pantalla
  # spec 6bq.5d (K070): si lo iluminado más 2 × 9 px es más bajo (o más angosto) que 50 px, el marco mide 50 y queda centrado: crece lo mismo
  # para cada lado (acostado, 932 × 430, el paso 2 de Deudas cabe en un renglón de 26 px: 3 px arriba y 3 abajo). Si no, a 9 px como antes.
  # Un marco sin el mínimo, o con el mínimo corrido para un solo lado, da unos 3 px o más y falla (±1 px como el resto)
  r,m,vh,vw=f['r'],f['m'],f['vh'],f['vw']
  if m is None: return 999.0
  e=[r[0]-P,r[1]-P,r[2]+P,r[3]+P]
  for i in (0,1):
    falta=MIN-(e[i+2]-e[i])
    if falta>0: e[i]-=falta/2; e[i+2]+=falta/2
  e[0]=max(0,e[0]); e[2]=min(vw,e[2])   # la app también recorta a la pantalla después de crecer
  d=max(abs(m[0]-e[0]),abs(m[2]-e[2]))
  if 0<=e[1]<=vh: d=max(d,abs(m[1]-e[1]))
  if f['side']=='tall':
    # ronda 2 del adversario: lo muy alto no tiene el borde de abajo donde termina lo iluminado; el marco cierra antes, entre dos filas y encima de la tarjeta
    # (eso lo miden tapa() y la parte «tuplan»). Aquí, que el borde de abajo no pase de lo iluminado
    if f['c'] is not None: d=max(d,max(0,m[3]-e[3]))
  elif 0<=e[3]<=vh: d=max(d,abs(m[3]-e[3]))
  return round(d,2)

def muy_alto(f):
  # lo iluminado con su marco, el espacio y la tarjeta (la compacta, si es la que está) no caben entre el tope (8 px) y 10 px sobre las pestañas
  c,r=f['c'],f['r']
  return (r[3]-r[1])+2*P+10+(c[3]-c[1]) > (f['tabs']-10)-8+0.5

def tapa(f):
  # la tarjeta encima de lo iluminado (su caja: lo iluminado + 9 px). Si lo iluminado es muy alto (la tarjeta va fija abajo, spec 6l G), el marco
  # cierra justo encima de la tarjeta (ronda 2 del adversario: antes seguía por debajo y la tarjeta tapaba el resto): la tarjeta no puede tocar el marco,
  # el monto tiene que quedar dentro y se tienen que ver al menos 120 px de marco
  c,r,m=f['c'],f['r'],f['m']
  if c is None: return True
  if f['side']=='tall':
    big=f['big']
    # ronda 1 del adversario: «muy alto» tiene que ser de verdad (lo iluminado y la tarjeta no caben juntos entre el tope y las pestañas),
    # v7.87 · spec 6ad.3 (v7.95: la tarjeta compacta de Tu plata mide 247 px por el texto de pp_ct_mn1_b; el spec, líneas 350 y 825, no pone un alto máximo a la tarjeta):
    # se quitó el tope de 230 px. Lo que pide el spec sigue midiéndose abajo: la tarjeta no toca el marco, el monto queda dentro y se ven 120 px de marco
    if not muy_alto(f) or m is None: return True
    return r[1]<-1 or m[3]>c[1]+0.5 or m[3]-max(m[1],0)<120 or (big is not None and big[3]>m[3]-3)
  # v8 · 6v8.29 regla 2: la tarjeta va aparte del marco de verdad (antes: de lo iluminado + 9 px, que con la regla 3 ya no es el marco)
  k=m if m is not None else [r[0]-P,r[1]-P,r[2]+P,r[3]+P]
  oy=min(c[3],k[3])-max(c[1],k[1]); ox=min(c[2],k[2])-max(c[0],k[0])
  return oy>0.5 and ox>0.5

def a_la_vista(f):
  # «Saltar» y «Siguiente» enteros dentro de la pantalla y sobre las pestañas
  return all(b[1]>=0 and b[3]<=f['tabs']+1 and b[0]>=0 and b[2]<=f['vw'] for b in (f['sk'],f['nx']))

# v7.70 · «quieto»: el paso abierto terminó de llegar. Antes «girar» y «final» empezaban a medir a una hora fija (900 y 700 ms) y el paso
# todavía se estaba moviendo: abrir un paso lejos es un viaje de 650 ms más 200 ms de encendido (el de Deudas a 440 × 720 terminaba a los
# 903–924 ms, y a 1,057 con la CPU 4 veces más lenta), y «Siguiente» en Tu plata es 120 + 550 ms de viaje que terminaban a los 691–710 ms,
# con la grabación empezando a los 711–714. Con la máquina cargada, «girar» contaba el encendido del paso como animación del giro (el cuadro 0,
# antes de girar) y «final» contaba lo que le faltaba al viaje al paso 2 como si «Listo» moviera la página (21 px en una corrida; con la CPU
# 4 veces más lenta, 3 px y 60 px, y al empezar a grabar la página iba en 539 de 542 y en 248 de 480). Quieto: ninguna animación
# que termina corriendo en la página (la manito «tocá aquí», que se repite sin fin, es parte del paso quieto), sin viaje ni desplazamiento del
# recorrido, la tarjeta sin transform y con opacidad 1, y la página, el marco y la tarjeta iguales 3 cuadros seguidos. Si no queda quieto en
# 3 s, falla (termina: false). Mismas medidas y mismos umbrales que antes: lo que se mide después no cambió.
# v7.70.1 (spec 6s.7) · en el paso del atajo de «Ya pagué» la demo mueve una fila de la lista (Web Animations en la fila, su «Ya pagué» y el círculo): no cuenta
# como algo que corre si es finita y termina a los 3,7 s o antes (delay + duración, getComputedTiming().endTime). La tarjeta sí tiene que estar quieta (sin
# animación, sin transform, opacidad 1, misma caja 3 cuadros): una tarjeta que se mueve, o una demo más larga, falla
QUIETO="""(()=>{const c=document.getElementById('tour');if(tourI<0||!c||c.hidden)return false;
  const demo=a=>{const e=a.effect,g=e&&e.target,tm=e&&e.getComputedTiming();return !!(g&&g.closest&&g.closest('#view #dList .sw-row')&&tm&&tm.iterations!==Infinity&&tm.endTime<=3700);}, /* v7.70.1 (spec 6s.7): la demo del atajo, finita y de 3,7 s como mucho, en una fila de la lista */
    corre=document.getAnimations().filter(a=>(a.playState==='running'||a.pending)&&!(a.effect&&a.effect.getComputedTiming().iterations===Infinity)&&!demo(a)).length,cs=getComputedStyle(c),
    L=document.getElementById('tourLayer'),a=document.querySelector('.tour-c0'),z=document.querySelector('.tour-c3'),cr=c.getBoundingClientRect(),
    mq=L&&!L.hidden&&a&&z?(p=>{const q=z.getBoundingClientRect();return [p.left,p.top,q.right,q.bottom];})(a.getBoundingClientRect()):[],
    key=[tourI,tourTab,typeof pgY==='function'?pgY():scrollY,innerWidth,innerHeight,...mq,cr.left,cr.top,cr.right,cr.bottom].join(',');
  if(corre||tourScB||tourVjOn||cs.transform!=='none'||cs.opacity!=='1'){window.__quieto=null;return false;}
  if(!window.__quieto||window.__quieto.key!==key){window.__quieto={key,n:1};return false;}
  return ++window.__quieto.n>=3;})()"""
# v7.70 · «final» de Hoy: cada cuadro con su hora [hora del cuadro, dónde está la página, reloj al anotar]. El primero se toma al llamar (antes de tocar
# «Listo»); los demás, lo que queda en la página DESPUÉS de todos los requestAnimationFrame de ese cuadro (lo que se pinta), con la hora que recibe el cuadro
# (la misma con que la app calcula dónde va). Para eso la prueba envuelve requestAnimationFrame mientras graba: cada llamado (de la app o de la prueba)
# anota al terminar, y de cada cuadro queda la última anotación (como «el último del cuadro» de «girar»). Medido con huecos inyectados: leyendo solo en el
# requestAnimationFrame de la prueba, unas veces la app corría antes y otras después y el salto caía en el par equivocado (el cuadro que llegaba tarde,
# 42 ms después, leía 600 y el siguiente, 6 ms después, 350). Leer al final del cuadro con un ResizeObserver tampoco sirvió: forzarlo en cada cuadro hacía
# que el navegador perdiera 3 cuadros cada 400 ms (20 de 20 repeticiones con huecos de 48 ms; leyendo en requestAnimationFrame, 1 de 20)
CUADROS_HOY="""(()=>{const Y=()=>(typeof pgY==='function'?pgY():scrollY),R=window.__rafR||(window.__rafR=window.requestAnimationFrame.bind(window));
  window.__s=[];window.__sOn=true;{const t0=performance.now();__s.push([t0,Y(),t0]);}
  const anota=ts=>{if(!window.__sOn)return;const u=__s[__s.length-1];if(__s.length>1&&u[0]===ts){u[1]=Y();u[2]=performance.now();}else __s.push([ts,Y(),performance.now()]);};
  window.requestAnimationFrame=cb=>R(ts=>{try{cb(ts);}finally{anota(ts);}});
  (function l(ts){if(ts!==undefined)anota(ts);if(__s.length<70)R(l);else{window.__sOn=false;window.requestAnimationFrame=R;}})();})()"""
# cuánto tarda el toque de «Listo» en la página (del inicio del clic hasta la tarea siguiente; solo para leer) y las tareas largas de la página
# (> 50 ms, PerformanceObserver 'longtask') desde antes del toque: [inicio, duración]. Estas sí deciden (salto_hoy): si hay una durante el deslizado,
# el hueco lo puso la página y no se excusa
MANEJADOR="""(()=>{window.__mj=null;window.__lt=[];try{new PerformanceObserver(l=>l.getEntries().forEach(e=>__lt.push([e.startTime,e.duration]))).observe({type:'longtask'});}catch(e){}
  addEventListener('click',()=>{const a=performance.now(),m=new MessageChannel();m.port1.onmessage=()=>{window.__mj=Math.round(performance.now()-a);};m.port2.postMessage(0);},{capture:true,once:true});})()"""
def salto_hoy(s,antes,lt=()):
  # el salto por cuadro medido por tiempo (decisión de la directora del hilo, 26 oct). Intervalo normal: la mediana de los intervalos entre cuadros de
  # esta misma grabación (sin el primero, que no es de un cuadro). Si un par de cuadros está separado por más de 1,5 × el normal, el navegador se saltó
  # cuadros (con la máquina cargada pasa 1 de cada 40 veces, sin tareas largas de la página): el salto de ese par se divide por intervalo / normal antes
  # de compararlo con el límite. En un par normal se compara tal cual: un salto de la app en un cuadro normal falla igual que antes
  # «Cuadros con movimiento» también por tiempo: cuánto duró el movimiento, en cuadros normales (antes se contaban los cuadros: un hueco de 196 ms
  # con la máquina muy cargada dejaba 7 en vez de 18 y el deslizado de 300 ms parecía de golpe)
  # Dos cuadros a menos de medio intervalo normal (Chromium a veces corre dos seguidos, a 1 ms, y la app mueve la página en el segundo) se pintan como
  # uno: se juntan en el último (medido: tras un hueco de 120 ms el cuadro de las 82,680 leía 600 y el de las 82,681 ya 98; sin juntarlos, 502 px «en 1 ms»).
  # Cada lectura lleva dos horas, la del cuadro y la del reloj al anotar: el intervalo de un par es el mayor de los dos (un cuadro que empieza tarde trae
  # la hora de cuando debía empezar).
  # v7.70 (revisión, 27 oct): solo se excusa el hueco del navegador. Si durante el deslizado (desde la primera lectura hasta la última con movimiento)
  # hubo una tarea larga de la página (lt: [inicio, duración] de 'longtask'), no se normaliza nada: el salto se compara crudo y los cuadros con movimiento
  # se cuentan uno por uno, como antes. Con una espera de 70 ms de la app 25 ms después del toque, la página saltaba 335–420 px en un cuadro pintado y
  # la regla por tiempo lo excusaba. Límite que queda: un atasco de la página de menos de 50 ms (bajo el umbral de 'longtask') sigue excusado
  t=[x[0] for x in s]
  iv=sorted(b-a for a,b in zip(t[1:],t[2:]))
  normal=iv[len(iv)//2] if iv else 1000/60
  j=[list(s[0])]
  for x in s[1:]:
    if len(j)>1 and x[0]-j[-1][0]<normal/2: j[-1]=list(x)
    else: j.append(list(x))
  t=[x[0] for x in j]; y=[x[1] for x in j]; r=[x[2] if len(x)>2 else x[0] for x in j]; s=j
  pares=[(y[i+1]-y[i],max(t[i+1]-t[i],r[i+1]-r[i])) for i in range(len(s)-1) if abs(y[i+1]-y[i])>=0.5]
  fin=max([t[i+1] for i in range(len(s)-1) if abs(y[i+1]-y[i])>=0.5] or [t[-1]])
  largas=[round(d) for a,d in lt if a<fin and a+d>t[0]]
  excusa=not largas
  norm=[abs(dy)*normal/dt if excusa and dt>1.5*normal else abs(dy) for dy,dt in pares]
  return {'mv':[dy for dy,_ in pares],'intervalo_normal_ms':round(normal,1),'peor_intervalo_ms':round(max([dt for _,dt in pares] or [0]),1),
          'salto_crudo_px':round(max([abs(dy) for dy,_ in pares] or [0]),1),'salto_normalizado_px':round(max(norm or [0]),1),
          'cuadros_alargados':sum(1 for _,dt in pares if dt>1.5*normal),
          'cuadros_por_tiempo':round(sum(max(dt,normal) for _,dt in pares)/normal,1) if excusa else len(pares),
          'tareas_largas_en_deslizado_ms':largas,'se_excusan_huecos':excusa}

async def foto(pg):
  # un cuadro del paso quieto (el mismo grabador REC)
  await pg.evaluate(REC); await pg.wait_for_timeout(80)
  rec=[f for f in await pg.evaluate("(window.__on=false,__rec)") if 'err' not in f]
  return rec[-1] if rec else None

async def reposo(pg,tb,k):
  # v8 (17 nov): el marco en reposo del paso k de tb, abierto directo con startTour; después se cierra
  await pg.evaluate(f"startTour('{tb}',{k})"); await pg.wait_for_timeout(900); await quieto(pg)
  f=await foto(pg); await pg.evaluate("if(tourI>=0)endTour(true)"); await pg.wait_for_timeout(200)
  return lados(f)

async def reposo_aqui(pg,tb,k,f):
  # v8 (17 nov): el reposo del paso abierto directo desde donde quedó la página (f, el cuadro que llegó). Si la tarjeta queda del mismo lado que en f
  # se usa este; si no, None (y queda el reposo de reposo()). Medido: desde arriba de la página, Hoy paso 3 abre con la tarjeta arriba y llegando
  # con «Siguiente» dos veces queda abajo; la regla de la franja limpia acomoda distinto la raya que da a la tarjeta
  if not f: return None
  y=await pg.evaluate("typeof pgY==='function'?pgY():scrollY")
  await pg.evaluate("if(tourI>=0)endTour(true)"); await pg.wait_for_timeout(200)
  await pg.evaluate("y=>(typeof pgTo==='function'?pgTo:(z=>scrollTo(0,z)))(y)",y); await pg.wait_for_timeout(150)
  await pg.evaluate(f"startTour('{tb}',{k})"); await pg.wait_for_timeout(900); await quieto(pg)
  g=await foto(pg); await pg.evaluate("if(tourI>=0)endTour(true)"); await pg.wait_for_timeout(200)
  return lados(g) if g and g.get('side')==f.get('side') else None

async def quieto(pg):
  try: await pg.wait_for_function(QUIETO,polling='raf',timeout=3000); fin=True
  except Exception: fin=False
  await pg.evaluate("window.__quieto=null")
  return fin

# sabotajes (17 nov): cada uno tiene que hacer fallar su parte
SABOTAJES={
  # pegado: 500 ms después de abrir un paso el marco se corre 3 px hacia abajo (sin moverse lo iluminado)
  # pegado: mientras un dedo arrastra, el marco se corre 3 px hacia abajo (lo iluminado no se mueve); vuelve a su lugar al abrir otro paso
  'despega':"(()=>{const L=()=>document.getElementById('tourLayer');addEventListener('touchmove',()=>{if(L())L().style.translate='0 3px';},{capture:true,passive:true});addEventListener('scroll',()=>{if(L())L().style.translate='0 3px';},{capture:true,passive:true});document.addEventListener('DOMContentLoaded',()=>{const f=startTour;startTour=function(){if(L())L().style.translate='';return f.apply(this,arguments);};});})()",
  # animación y reducir: al llegar por «Siguiente» las piezas del marco quedan 3 px corridas (abierto directo con startTour, en su lugar).
  # Va en las piezas y no en #tourLayer: la capa 59 mide la capa y la compensa
  'llega':"(()=>{let on=false;const P=v=>document.querySelectorAll('#tourLayer>*').forEach(e=>{e.style.translate=v;});addEventListener('click',e=>{if(e.target.closest&&e.target.closest('#tourNext'))on=true;},true);(function l(){try{if(typeof tourI==='number'&&tourI<0){if(on)P('');on=false;}else if(on)P('0 3px');}catch(e){}requestAnimationFrame(l);})();})()",
  # formas y Tu plan: el globo vuelve (la capa 58 no lo quita)
  'globo':"document.addEventListener('DOMContentLoaded',()=>document.documentElement.dataset.rec39off='globo')",
  # tarrito: la regla 1 (8 px de los bordes) apagada
  'borde':"document.addEventListener('DOMContentLoaded',()=>document.documentElement.dataset.rec39off='borde')",
  # girar: el marco llega atrasado (las esquinas con transición de 0,25 s)
  'giro':"document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='#tourLayer>*{transition:transform .25s linear!important}';document.head.appendChild(s);})",
  # final de Hoy: «Listo» sube la página de golpe
  'golpe':"addEventListener('click',e=>{if(e.target.closest&&e.target.closest('#tourNext')&&typeof tourTab!=='undefined'&&tourTab==='today'&&typeof tourL!=='undefined'&&tourI===tourL.length-1){setTimeout(()=>{if(typeof pgTo==='function')pgTo(0);else scrollTo(0,0);},0);}},true)",
}

async def main():
  R={}; malos=[]
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W,H,tema,mov='no-preference'):
      ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,is_mobile=True,has_touch=True,locale='es-CR',timezone_id='America/Costa_Rica',color_scheme=tema,reduced_motion=mov)
      pg=await ctx.new_page(); errs=[]
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      if SAB: await ctx.add_init_script(SABOTAJES[SAB])
      await pg.clock.set_fixed_time(HOY); await pg.goto(APP); await pg.wait_for_timeout(400)
      await pg.evaluate("loadDemo('base');S.onboarded=true;S.toured=true;S.tips={};S.earned=achievements().filter(a=>a.ok).map(a=>a.id);save();tab='today';render()"); await pg.wait_for_timeout(400)
      cdp=await ctx.new_cdp_session(pg)
      return ctx,pg,errs,cdp
    async def dedo(cdp,pg,x,y,dist,n=24):
      await cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
      for i in range(1,n+1):
        await cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x,'y':y+dist*i/n}]}); await pg.wait_for_timeout(16)
      await cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
    async def gesto(cdp,pg,x,y,dist):
      if R.get('gesto')=='synthesizeScrollGesture':
        await cdp.send('Input.synthesizeScrollGesture',{'x':x,'y':y,'yDistance':dist,'gestureSourceType':'touch','speed':1400})
      else: await dedo(cdp,pg,x,y,dist)

    # ¿mueve la página el gesto táctil sintetizado? (sin recorrido abierto)
    ctx,pg,errs,cdp=await nueva(390,664,'dark')
    await cdp.send('Input.synthesizeScrollGesture',{'x':195,'y':420,'yDistance':-300,'gestureSourceType':'touch','speed':1400}); await pg.wait_for_timeout(600)
    s1=await pg.evaluate("scrollY")
    await pg.evaluate("scrollTo(0,0)"); await pg.wait_for_timeout(200); await dedo(cdp,pg,195,420,-300); await pg.wait_for_timeout(900)
    s2=await pg.evaluate("scrollY")
    R['gesto']='synthesizeScrollGesture' if s1>100 else 'dispatchTouchEvent'
    R['gesto_mide']={'synthesizeScrollGesture_touch_px':s1,'dispatchTouchEvent_px':s2}
    assert s2>100 or s1>100,('ningún gesto táctil mueve la página: la prueba no serviría',R['gesto_mide'])
    await ctx.close()

    # 1) pegado: dedo que arrastra y suelta, en cada paso; y la página que se mueve sola sin avisar (el aviso de desplazamiento suprimido)
    if not SOLO or SOLO=='pegado':
      res={}
      for W,H in TAMANOS:
        for tema in TEMAS:
          ctx,pg,errs,cdp=await nueva(W,H,tema)
          for tb,n in PASOS:
            for k in range(n):
              await pg.evaluate(f"startTour('{tb}',{k})"); await pg.wait_for_timeout(900); tq=await quieto(pg)   # v7.70: el paso terminó de abrir antes del dedo
              ok=await pg.evaluate("tourI")==k
              ref=lados(await foto(pg))   # v8 (17 nov): el marco en reposo de este paso
              await pg.evaluate(REC)
              # con el dedo: sobre lo oscuro (al medio), hacia abajo y hacia arriba, con inercia
              await gesto(cdp,pg,W/2,H*0.45,-300); await pg.wait_for_timeout(900)
              await gesto(cdp,pg,W/2,H*0.25,320); await pg.wait_for_timeout(900)
              dedo_rec=await pg.evaluate("(window.__on=false,__rec)")
              # sola: 24 cuadros bajando 12 px cada uno y 24 subiendo, sin aviso de desplazamiento (el iPhone lo atrasa; aquí no llega nunca)
              await pg.evaluate("window.__mute=e=>e.stopImmediatePropagation();addEventListener('scroll',__mute,true)")
              await pg.evaluate(REC)
              await pg.evaluate("""new Promise(res=>{let i=0;const f=()=>{scrollBy({top:i<24?12:-12,behavior:'instant'});i++;if(i<48)requestAnimationFrame(f);else res();};requestAnimationFrame(f);})""")
              await pg.wait_for_timeout(200)
              sola_rec=await pg.evaluate("(window.__on=false,removeEventListener('scroll',__mute,true),__rec)")
              clave=f'{W}_{tema}_{tb}{k}'
              def resumen(rec,carta=True):
                rec=[f for f in rec if 'err' not in f]
                ds=[desfase(f,ref) for f in rec]; tp=[i for i,f in enumerate(rec) if carta and tapa(f)]
                return {'cuadros':len(rec),'peor_desfase_px':max(ds) if ds else None,'cuadros_corridos':sum(1 for d in ds if d>1),'cuadros_tapa':len(tp),
                        'pagina_px':round(max(f['sy'] for f in rec)-min(f['sy'] for f in rec),1) if rec else None,'botones_fuera':sum(1 for f in rec if carta and not a_la_vista(f)),
                        'lado':rec[0]['side'] if rec else None}
              d1=resumen(dedo_rec)
              fija=bool(sola_rec) and sola_rec[0]['side'] in ('tall','tab')
              d2=resumen(sola_rec,carta=not fija)   # con la tarjeta fija (muy alto, pestaña) la página que se mueve sola sí la cambia de lugar respecto a lo iluminado: ahí solo se mide el marco
              res[clave]={'dedo':d1,'sola':d2,'termina':tq}
              bien=ok and tq and d1['cuadros']>20 and d1['peor_desfase_px']<=1 and d1['cuadros_tapa']==0 and d1['botones_fuera']==0 and d2['cuadros']>20 and d2['peor_desfase_px']<=1 and d2['cuadros_tapa']==0
              if not bien: malos.append(('pegado',clave,res[clave]))
              await pg.evaluate("endTour(true)"); await pg.wait_for_timeout(200)
          res[f'{W}_{tema}_errores']=errs
          if errs: malos.append(('pegado_errores',W,tema,errs))
          await ctx.close()
      R['pegado']=res

    # 2) quieto: con un paso abierto un dedo no baja la página (sobre lo oscuro, sobre la tarjeta, sobre lo iluminado); dos dedos sí (zoom); al cerrar se suelta
    if not SOLO or SOLO=='quieto':
      res={}
      for W,H in ((320,568),(430,751)):
        ctx,pg,errs,cdp=await nueva(W,H,'dark')
        for tb,k in (('today',0),('today',1),('debts',0),('progress',0)):
          await pg.evaluate(f"startTour('{tb}',{k})"); await pg.wait_for_timeout(900)
          sitios=await pg.evaluate("""(()=>{const c=document.getElementById('tour').getBoundingClientRect(),r=tourEl().getBoundingClientRect(),tb=document.querySelector('.tabs').getBoundingClientRect().top,
              fuera=y=>(y<c.top-4||y>c.bottom+4)&&(y<r.top-14||y>r.bottom+14),ys=[24,innerHeight*.3,innerHeight*.5,innerHeight*.7,tb-30].filter(fuera);
            return {oscuro:[innerWidth/2,ys.length?ys[0]:tb-12],tarjeta:[c.left+30,c.top+50],iluminado:[r.left+12,Math.max(r.top,0)+8]}})()""")
          antes=await pg.evaluate("scrollY"); movio={}
          for nom,(x,y) in sitios.items():
            await dedo(cdp,pg,x,y,-260); await pg.wait_for_timeout(500)
            movio[nom]=round(await pg.evaluate("scrollY")-antes,1)
          sacude=await pg.evaluate("document.getElementById('tour').classList.contains('nudge')")
          res[f'{W}_{tb}{k}']={'movio':movio,'sacude':sacude,'abierto':await pg.evaluate("tourI>=0")}
          if any(abs(v)>0.5 for v in movio.values()) or not sacude or not res[f'{W}_{tb}{k}']['abierto']: malos.append(('quieto',W,tb,k,res[f'{W}_{tb}{k}']))
          await pg.evaluate("endTour(true)"); await pg.wait_for_timeout(200)
        # al cerrar con «Saltar» la página vuelve a bajar con el dedo
        await pg.evaluate("startTour('today',1)"); await pg.wait_for_timeout(900)
        await pg.click('#tourSkip'); await pg.wait_for_timeout(400)
        a=await pg.evaluate("scrollY"); await dedo(cdp,pg,W/2,H*0.5,-260); await pg.wait_for_timeout(700)
        res[f'{W}_suelta_al_saltar']=round(await pg.evaluate("scrollY")-a,1)
        if res[f'{W}_suelta_al_saltar']<100: malos.append(('quieto_suelta',W,res[f'{W}_suelta_al_saltar']))
        # dos dedos: el movimiento no se cancela (zoom libre)
        await pg.evaluate("startTour('today',0)"); await pg.wait_for_timeout(900)
        await pg.evaluate("window.__dp=[];addEventListener('touchmove',e=>__dp.push([e.touches.length,e.defaultPrevented]),{passive:true})")
        await cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':W/2-40,'y':H*0.5,'id':1},{'x':W/2+40,'y':H*0.5,'id':2}]})
        for i in range(1,6):
          await cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':W/2-40-6*i,'y':H*0.5,'id':1},{'x':W/2+40+6*i,'y':H*0.5,'id':2}]}); await pg.wait_for_timeout(16)
        await cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
        dp=await pg.evaluate("__dp")
        res[f'{W}_dos_dedos']=dp
        if not dp or any(x[1] for x in dp if x[0]>1): malos.append(('quieto_dos_dedos',W,dp))
        res[f'{W}_errores']=errs
        if errs: malos.append(('quieto_errores',W,errs))
        await ctx.close()
      R['quieto']=res

    # 3) lo de antes no se rompe: tocar una pestaña no iluminada no lo cierra (la tarjeta se sacude), foco en «Siguiente», «Saltar» y «Siguiente» lado a lado y a la vista
    if not SOLO or SOLO=='sigue':
      res={}
      for W,H in TAMANOS:
        ctx,pg,errs,cdp=await nueva(W,H,'light')
        await pg.evaluate("S.toured=false;save();startTour('today',0)"); await pg.wait_for_timeout(900)
        res[f'{W}_foco']=await pg.evaluate("document.activeElement&&document.activeElement.id")
        await pg.click('#tourNext'); await pg.wait_for_timeout(900)
        await pg.mouse.click(W*0.62,H-28); await pg.wait_for_timeout(400)
        res[f'{W}_pestana']=await pg.evaluate("[tab,tourI,document.getElementById('tour').hidden,document.getElementById('tour').classList.contains('nudge')]")
        res[f'{W}_botones']=await pg.evaluate("""(()=>{const s=document.getElementById('tourSkip').getBoundingClientRect(),n=document.getElementById('tourNext').getBoundingClientRect(),tb=document.querySelector('.tabs').getBoundingClientRect();
          return {lado_a_lado:Math.abs(s.top-n.top)<2,a_la_vista:s.top>=0&&n.bottom<=tb.top+1&&s.left>=0&&n.right<=innerWidth}})()""")
        res[f'{W}_errores']=errs
        if res[f'{W}_foco']!='tourNext' or res[f'{W}_pestana']!=['today',1,False,True] or not all(res[f'{W}_botones'].values()) or errs: malos.append(('sigue',W,{k:v for k,v in res.items() if k.startswith(str(W))}))
        await ctx.close()
      # los consejos de Deudas esperan a que la página deje de moverse (aquí se mueve sola 1,3 s, como la inercia de un dedo)
      ctx,pg,errs,cdp=await nueva(390,664,'dark')
      await pg.evaluate("endTour(true);S.tips={};save();tab='today';render()"); await pg.wait_for_timeout(300)
      await pg.click('.tabs [data-tab=debts]'); await pg.wait_for_timeout(250)
      await pg.evaluate("(()=>{let i=0;const f=()=>{scrollBy({top:i<40?6:-6,behavior:'instant'});if(++i<80)requestAnimationFrame(f);};requestAnimationFrame(f);})()")
      await pg.wait_for_timeout(750); mientras=await pg.evaluate("tourI")
      await pg.wait_for_timeout(1900); despues=await pg.evaluate("[tourI,tourTab]")
      res['consejo_espera_quieta']={'mientras':mientras,'despues':despues}
      if mientras!=-1 or despues!=[0,'debts'] or errs: malos.append(('sigue_quieta',res['consejo_espera_quieta'],errs))
      await ctx.close()
      R['sigue']=res

    # 4) animación entre pasos
    ANIMS="""(()=>{const props=a=>[...new Set(a.effect.getKeyframes().flatMap(k=>Object.keys(k)))].filter(p=>!['offset','easing','composite','computedOffset'].includes(p)),
      info=a=>({d:a.effect.getTiming().duration,ez:a.effect.getTiming().easing,props:props(a)}),L=document.getElementById('tourLayer'),g=document.querySelector('.tour.ghost');
      return {piezas:L?[...L.children].flatMap(e=>e.getAnimations().map(info)):[],tarjeta:document.getElementById('tour').getAnimations().map(info),
        fantasma:g?g.getAnimations().map(info):null,fantasma_lee:g?[g.getAttribute('aria-hidden'),g.inert,!!g.querySelector('[id]')]:null}})()"""
    def bordes(rec,t0):
      return [f for f in rec if 'err' not in f and f['t']>t0 and f['m'] is not None]   # v7.57: «>» y no «>=»: performance.now() viene redondeado (100 µs) y un cuadro tomado justo ANTES del toque podía traer la misma hora que t0 y contarse como del paso nuevo («encendido fuera de lugar» a los 0–16 ms, 3 de cada 8 corridas)
    if not SOLO or SOLO=='animacion':
      res={}
      for W,H,tema in ((390,664,'dark'),(320,568,'light')):
        ctx,pg,errs,cdp=await nueva(W,H,tema)
        for tb,k in (('today',0),('today',1),('today',2),('today',3),('debts',0),('savings',0),('savings',1),('progress',0)):   # v8: Hoy 5 pasos, Tu plata 3
          ref=await reposo(pg,tb,k+1)   # v8 (17 nov): dónde queda el marco del paso nuevo abierto directo
          await pg.evaluate(f"startTour('{tb}',{k})"); await pg.wait_for_timeout(1000); tq=await quieto(pg)   # v7.70: se pasa de paso desde un paso quieto (con la máquina cargada, a los 1000 ms el paso todavía se encendía: las piezas medían 200 ms de encendido y no 120 de apagado)
          await pg.evaluate(REC)
          antes=(await pg.evaluate("__rec.length?__rec[__rec.length-1]:null")) or {}
          t0=await pg.evaluate("(()=>{const t=performance.now();document.getElementById('tourNext').click();return t})()")
          an=await pg.evaluate(ANIMS)
          viaje=await pg.evaluate("typeof SW_VIAJE!=='undefined'&&SW_VIAJE===true")   # spec 6l T5
          tarjeta_apagada=await pg.evaluate("+getComputedStyle(document.getElementById('tour')).opacity<=0.05")
          await pg.wait_for_timeout(1300 if viaje else 900)
          rec=await pg.evaluate("(window.__on=false,__rec)")
          fs=bordes(rec,t0); clave=f'{W}_{tb}{k}_a_{k+1}'
          m0=antes.get('m'); m1=fs[-1]['m'] if fs else None
          saltos=[];mueve_hasta=0
          if m0 and m1:
            for j in range(4):
              tot=abs(m1[j]-m0[j]); seq=[m0[j]]+[f['m'][j] for f in fs]
              paso=max([abs(seq[i+1]-seq[i]) for i in range(len(seq)-1)] or [0])
              atras=0
              for i in range(len(seq)-1):
                if (m1[j]-m0[j])*(seq[i+1]-seq[i])<0: atras=max(atras,abs(seq[i+1]-seq[i]))
              if tot>8 and (paso>0.5*tot+4 or atras>3): saltos.append({'borde':j,'total':round(tot,1),'paso_max':round(paso,1),'atras':round(atras,1)})
            for i in range(1,len(fs)):
              if any(abs(fs[i]['m'][j]-fs[i-1]['m'][j])>2 for j in range(4)): mueve_hasta=fs[i]['t']-t0   # 1–2 px después es lo de adentro que cambió (un número que termina de rodar): se vuelve a pegar
          piezas=an['piezas']
          if viaje:
            # spec 6l T5: se apagan (opacidad), viajan apagadas y se encienden pegadas; el marco encendido nunca anda fuera de su lugar
            ok_piezas=len(piezas)>=8 and all(100<=x['d']<=150 and x['props']==['opacity'] for x in piezas)
            ok_tarjeta=tarjeta_apagada and an['fantasma'] and all(x['props']==['opacity'] for x in an['fantasma']) and an['fantasma_lee']==['true',True,False]
            i0=next((i for i,f in enumerate(fs) if f['op']<=0.05),None)
            # el marco encendido no se mueve: ni con la página (lo iluminado cambia de lugar entre dos cuadros) ni de un salto a la caja nueva
            encendido_fuera=[round(f['t']-t0) for a,f in zip(fs,fs[1:]) if f['t']-t0<=750 and f['op']>0.05 and a['op']>0.05 and (   # hasta que termina el viaje (120 + 550 ms y un margen); después, lo de adentro que cambia de tamaño se vuelve a pegar como antes
abs(f['r'][1]-a['r'][1])>=0.5 or (f['m'] and a['m'] and max(abs(f['m'][j]-a['m'][j]) for j in range(4))>2))]
            if i0 is None or encendido_fuera: saltos=[{'apagado':i0 is not None,'encendido_fuera_de_lugar':encendido_fuera[:6]}]
            else: saltos=[]
          else:
            ok_piezas=len(piezas)>=8 and all(250<=x['d']<=350 and x['ez'] not in ('linear',) and x['props']==['transform'] for x in piezas)
            ok_tarjeta=any(set(x['props'])<= {'opacity','transform'} and 'opacity' in x['props'] for x in an['tarjeta']) and an['fantasma'] and all(x['props']==['opacity'] for x in an['fantasma']) and an['fantasma_lee']==['true',True,False]
          fz=await foto(pg) if await quieto(pg) else None   # v8 (17 nov): el paso nuevo ya quieto (la capa 59 lo asienta al llegar)
          ref=await reposo_aqui(pg,tb,k+1,fz) or ref   # el reposo abierto directo desde la misma página (si la tarjeta queda del mismo lado); si no, el de reposo()
          final=desfase(fz,ref) if fz and ref else 999
          res[clave]={'piezas':len(piezas),'duraciones':sorted(set(x['d'] for x in piezas)),'curvas':sorted(set(x['ez'] for x in piezas)),'propiedades':sorted(set(p for x in piezas for p in x['props'])),
                      'tarjeta':an['tarjeta'],'fantasma':an['fantasma'],'saltos':saltos,'se_mueve_hasta_ms':round(mueve_hasta),'desfase_final':final,'cuadros':len(fs),'termina':tq}
          if not tq or not ok_piezas or not ok_tarjeta or saltos or final>1 or mueve_hasta>(900 if viaje else 520) or len(fs)<10: malos.append(('animacion',clave,res[clave]))
          await pg.evaluate("if(tourI>=0)endTour(true)"); await pg.wait_for_timeout(200)
        # «Siguiente» dos veces seguidas (la página todavía va al paso de antes): al final todo pegado, lo iluminado a la vista y la tarjeta sin taparlo
        for tb,k in (('today',0),('today',1),('today',2)):   # Hoy tiene 5 pasos (v8, 6v8.29; en las otras pestañas el segundo toque puede ser «Listo»)
          ref=await reposo(pg,tb,k+2)
          await pg.evaluate(f"startTour('{tb}',{k})"); await pg.wait_for_timeout(1000); tq=await quieto(pg)   # v7.70: los dos toques salen de un paso quieto
          await pg.evaluate("document.getElementById('tourNext').click()"); await pg.wait_for_timeout(90)
          await pg.evaluate("document.getElementById('tourNext').click()"); await pg.wait_for_timeout(1100)
          await pg.evaluate(REC); await pg.wait_for_timeout(150)
          f=await pg.evaluate("(window.__on=false,__rec[__rec.length-1])")
          if f and ref:
            r0={'tapa':tapa(f),'a_la_vista':f['r'][1]>=-1 and (f['r'][3]<=f['vh']+1 or f['side']=='tall'),'paso':await pg.evaluate("tourI")}
            ref=await reposo_aqui(pg,tb,k+2,f) or ref   # el reposo abierto directo desde la misma página
          else: r0=None
          r=f and {'desfase':desfase(f,ref) if ref else 999,'tapa':tapa(f),'a_la_vista':f['r'][1]>=-1 and (f['r'][3]<=f['vh']+1 or f['side']=='tall'),'paso':await pg.evaluate("tourI"),'termina':tq}
          if r and r0: r['paso']=r0['paso']
          res[f'{W}_{tb}{k}_doble']=r
          if not r or not tq or r['desfase']>1 or r['tapa'] or not r['a_la_vista']: malos.append(('animacion_doble',W,tb,k,r))
          await pg.evaluate("if(tourI>=0)endTour(true)"); await pg.wait_for_timeout(200)
        res[f'{W}_errores']=errs
        if errs: malos.append(('animacion_errores',W,errs))
        await ctx.close()
      R['animacion']=res

    # 5) reducir movimiento: nada se anima; todo queda de una vez
    if not SOLO or SOLO=='reducir':
      res={}
      for W,H in ((320,568),(430,751)):
        ctx,pg,errs,cdp=await nueva(W,H,'dark','reduce')
        CORRE="[...document.getAnimations()].filter(a=>a.playState==='running'&&a.effect&&a.effect.target&&a.effect.target.closest&&a.effect.target.closest('#tourLayer,.tour,#tourB4')).length"
        await pg.evaluate("startTour('today',0)")
        al_abrir=await pg.evaluate(CORRE)
        await pg.wait_for_timeout(600)
        for tb,k in (('today',0),('today',1),('today',2),('today',3),('debts',0),('progress',0)):
          ref=await reposo(pg,tb,k+1)   # v8 (17 nov)
          await pg.evaluate(f"startTour('{tb}',{k})"); await pg.wait_for_timeout(700)
          r=await pg.evaluate("(()=>{document.getElementById('tourNext').click();return {sy:scrollY,fantasma:!!document.querySelector('.tour.ghost')}})()")
          r['corren']=await pg.evaluate(CORRE)
          await pg.evaluate(REC); await pg.wait_for_timeout(120)
          f=await pg.evaluate("(window.__on=false,__rec[0])")
          r['desfase_ya']=desfase(f,ref) if f and ref else 999
          await pg.wait_for_timeout(500)
          r['sy_despues']=await pg.evaluate("scrollY")
          res[f'{W}_{tb}{k}']=r
          if r['corren'] or r['fantasma'] or r['desfase_ya']>1 or abs(r['sy_despues']-r['sy'])>0.5: malos.append(('reducir',W,tb,k,r))
          await pg.evaluate("endTour(true)"); await pg.wait_for_timeout(200)
        res[f'{W}_al_abrir_corren']=al_abrir
        if al_abrir: malos.append(('reducir_al_abrir',W,al_abrir))
        res[f'{W}_errores']=errs
        if errs: malos.append(('reducir_errores',W,errs))
        await ctx.close()
      R['reducir']=res

    # 6) «Tu plan»: la cajita (de «TU PLAN» a «Pagás…», ronda 2 del adversario) y «Lo que te queda» entera.
    #    Donde caben (390 × 664, 430 × 751, 440 × 720: el visor de Claude en el 17 Pro Max), enteras dentro del marco, el marco cerrado y la tarjeta sin tocarlo.
    #    Donde no (320 × 568), lo muy alto: el marco cierra encima de la tarjeta, entre dos filas (ninguna línea cortada por la raya de abajo), y ninguna raya baja
    #    sobre las pestañas. Las filas las mide la prueba por su cuenta (cada línea de texto), no la app
    TARJ="""(()=>{const box=e=>{if(!e)return null;const q=e.getBoundingClientRect();return [q.left,q.top,q.right,q.bottom];},marco=(()=>{const a=document.querySelector('.tour-c0'),z=document.querySelector('.tour-c3');if(a&&z){const p=a.getBoundingClientRect(),q=z.getBoundingClientRect();return [p.left,p.top,q.right,q.bottom];}const h=document.getElementById('tourHole').getBoundingClientRect();return [h.left-3,h.top-3,h.right+3,h.bottom+3];})(),
      c=document.getElementById('tour'),el=tourEl(),tb=document.querySelector('.tabs').getBoundingClientRect(),filas=[],w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);
      for(let n=w.nextNode();n;n=w.nextNode()){if(!n.nodeValue.trim())continue;const g=document.createRange();g.selectNodeContents(n);[...g.getClientRects()].forEach(q=>{if(q.height>0)filas.push([q.top,q.bottom,n.nodeValue.trim().slice(0,24)]);});}
      const pc=document.getElementById('planCard'),pg=pc?[...pc.querySelectorAll('p.body')].find(p=>p.id!=='planOrder'):null;
      return {sel:tourL[tourI].sel,marco,lo:box(el),tarjeta:box(c),fija:c.classList.contains('fx'),lado:c.dataset.side,tabs:tb.top,vh:innerHeight,filas,
        rayas:[...document.querySelectorAll('.tour-e')].filter(x=>!x.hidden).map(box),
        big:box(el.querySelector('.big')),alMes:box(el.querySelector('.big~p.money')),alMesOculto:(()=>{const e=el.querySelector('.big~p.money');return !!e&&getComputedStyle(e).display==='none';})(),etiqueta:box(document.querySelector('.tour-tag')),cuenta:box(el.querySelector('#planSum')),pagas:box(pg&&el.contains(pg)?pg:null),pagasFuera:!!pg&&el.contains(pg)&&pg.classList.contains('rc-fuera')&&getComputedStyle(pg).display==='none',semana:box(el.querySelector('#mnWeek')),
        tapaTabs:(()=>{const e=document.elementFromPoint(innerWidth*.62,innerHeight-20);return e?e.id:''})()}})()"""
    def tinta_dentro(q,m,W):
      # v8 · 6v8.29 regla 3: lo que va de borde a borde (la franja) se enmarca por lo que tiene adentro: cada renglón y el monto dentro del marco
      lo=q['lo']
      return lo is not None and lo[0]<=B and lo[2]>=W-B and q['filas'] and all(f[0]>=m[1]-0.5 and f[1]<=m[3]+0.5 for f in q['filas']) and (q['big'] is None or dentro(q['big'],m))
    def dentro(a,b,t=0.5): return a and b and a[0]>=b[0]-t and a[1]>=b[1]-t and a[2]<=b[2]+t and a[3]<=b[3]+t
    def aparte(c,m): return c[1]>=m[3]-0.5 or c[3]<=m[1]+0.5   # la tarjeta no toca el marco
    def cortadas(q): return [f for f in q['filas'] if f[0]<q['marco'][3]-0.5 and f[1]>q['marco'][3]-3+0.5]   # una línea con la raya de abajo encima
    def rayas_abajo(q): return [r for r in q['rayas'] if r[3]>q['tabs']+0.5 and r[1]<q['vh']]
    def cierra_alto(q):
      c,m=q['tarjeta'],q['marco']
      return (q['lado']=='tall' and q['fija'] and m[1]>=0 and m[3]<=c[1]-2 and m[3]-m[1]>=120 and c[3]<=q['tabs']+1
              and q['big'] is not None and dentro(q['big'],m) and not cortadas(q) and not rayas_abajo(q) and q['tapaTabs'].startswith('tourB'))
    if not SOLO or SOLO=='tuplan':
      res={}
      for W,H in TAMANOS+((440,720),):
        for tema in TEMAS:
          for lang,forma in (('es','D'),('en','D')):   # v7.61 (W23): la forma A ya no sale; la de «Lo que te queda» cuelga ahora de la D en español
            ctx,pg,errs,cdp=await nueva(W,H,tema)
            await pg.evaluate(f"localStorage.setItem('homecoming.proto.resalte','{forma}');S.lang='{lang}';save();render()"); await pg.wait_for_timeout(200)
            await pg.evaluate("startTour('debts',0)"); await pg.wait_for_timeout(1400); tq=await quieto(pg)   # v7.70: se mide el paso quieto
            q=await pg.evaluate(TARJ); c,m=q['tarjeta'],q['marco']
            entera=q['sel']=='#planHead' and dentro(q['lo'],m) and q['cuenta'] is not None and dentro(q['cuenta'],m) and (q['pagasFuera'] or (q['pagas'] is not None and dentro(q['pagas'],m)))   # spec 6v8.1 fila 31: el párrafo «Pagás…» sale (.rc-fuera); si está, entero dentro del marco
            # v8 · 6v8.29 (b): sin el globo; «al mes, a tus deudas» a la vista debajo del monto. Vale lo de 390 (entera, tarjeta aparte) o el marco alto
            sin_globo=q['etiqueta'] is None and not q['alMesOculto'] and q['alMes'] is not None and dentro(q['alMes'],m)
            ok=q['sel']=='#planHead' and sin_globo and ((entera and q['lado'] in ('below','above') and aparte(c,m) and m[1]>=0 and m[3]<=q['tabs'] and not cortadas(q) and not rayas_abajo(q)) or cierra_alto(q))
            ok=ok and tq
            clave=f'{W}x{H}_{tema}_{lang}_{forma}_tu_plan'
            res[clave]={'ok':ok,'lado':q['lado'],'entera':entera,'marco_y':[round(m[1]),round(m[3])],'tarjeta_y':[round(c[1]),round(c[3])],'cortadas':cortadas(q),'rayas_sobre_pestanas':len(rayas_abajo(q)),'termina':tq}
            if not ok: malos.append(('tuplan',clave,q))
            if _os.environ.get('SHOTS'): await pg.screenshot(path=_os.path.join(_os.environ['SHOTS'],f'tuplan-{W}-{tema}-{lang}-{forma}.png'))
            if lang=='es' and forma=='D':
              await pg.evaluate("endTour(true)"); await pg.wait_for_timeout(200)
              await pg.evaluate("startTour('savings',0)"); await pg.wait_for_timeout(1200); tq=await quieto(pg)
              q=await pg.evaluate(TARJ); c,lo,m=q['tarjeta'],q['lo'],q['marco']
              # v7.64 · P21 (L32 1b-a; Q19): el paso ilumina #mnTop (la billetera y la cajita de los días). Más alto que antes, a 390 × 664 la tarjeta del recorrido queda fija abajo ('tall')
              #   en vez de 'below'. Lo que importa no es el nombre del lado sino esto: lo iluminado entero dentro del marco (o, a menos de 390 de ancho y muy alto, el marco cerrado encima de la tarjeta),
              #   la tarjeta sin tocar el marco (no tapa lo iluminado), sin pasar de las pestañas (no las tapa), ninguna raya sobre ellas y ninguna línea cortada por la raya de abajo
              # v8 (diseño, 13 nov 00:30Z, opción a; spec 6v8.8): el monto pasó a la franja y el paso ilumina la franja
              ok=(q['sel'] in ('#mnTop','#view .cr-franja') and aparte(c,m) and c[3]<=q['tabs']+1 and not rayas_abajo(q) and not cortadas(q)
                  and (dentro(lo,m) or tinta_dentro(q,m,W) or (W<390 and cierra_alto(q) and (q['semana'] is None or dentro(q['semana'],m))))) and tq
              res[f'{W}x{H}_{tema}_lo_que_te_queda']={'ok':ok,'lado':q['lado'],'sel':q['sel'],'marco_y':[round(m[1]),round(m[3])],'tarjeta_y':[round(c[1]),round(c[3])],'tabs':round(q['tabs']),'cortadas':cortadas(q),'termina':tq}
              if not ok: malos.append(('lo_que_te_queda',W,tema,q))
              if _os.environ.get('SHOTS'): await pg.screenshot(path=_os.path.join(_os.environ['SHOTS'],f'loquetequeda-{W}-{tema}.png'))
            res[f'{W}x{H}_{tema}_{lang}_{forma}_errores']=errs
            if errs: malos.append(('tuplan_errores',W,tema,lang,forma,errs))
            await ctx.close()
      R['tuplan']=res

    # 7) las formas de destacar el monto
    FORMA="""(()=>{const el=tourEl(),m=el.querySelector('.big')||el,g=document.querySelector('.tour-tag'),c=document.getElementById('tour').getBoundingClientRect(),marco=(()=>{const a=document.querySelector('.tour-c0'),z=document.querySelector('.tour-c3');if(a&&z){const p=a.getBoundingClientRect(),q=z.getBoundingClientRect();return [p.left,p.top,q.right,q.bottom];}const h=document.getElementById('tourHole').getBoundingClientRect();return [h.left-3,h.top-3,h.right+3,h.bottom+3];})(),
      box=e=>{if(!e)return null;const q=e.getBoundingClientRect();return [q.left,q.top,q.right,q.bottom];},ps=(e,p)=>{const s=getComputedStyle(e,p);return {content:s.content,bg:s.backgroundColor,op:s.opacity,tr:s.transform,anim:s.animationName,w:parseFloat(s.width),h:parseFloat(s.height)};},
      mo=el.querySelector('.big~p.money');
      return {cls:[...m.classList].filter(x=>x!=='big'),big:box(m),texto:m.textContent,reel:!!m.querySelector('.reel'),after:ps(m,'::after'),before:ps(m,'::before'),anim:getComputedStyle(m).animationName,
        tag:g?{box:box(g),texto:g.textContent,bg:getComputedStyle(g).backgroundColor,tras:g.previousElementSibling===m,abajo:g.classList.contains('tag-below')}:null,alMes:box(mo),alMesOculto:!!mo&&getComputedStyle(mo).display==='none',tarjeta:box(document.getElementById('tour')),marco,
        esperado:money(S.budget),cta:getComputedStyle(document.documentElement).getPropertyValue('--cta').trim(),corren:m.getAnimations({subtree:true}).filter(x=>x.playState==='running').length}})()"""
    def sin_globo(q):   # v8 · 6v8.29 (b), Wil 16 nov 23:07:26Z: el globo «Esto pagás / al mes» no sale; «al mes» queda a la vista (a la derecha del monto o debajo) dentro del marco
      return q['tag'] is None and not q['alMesOculto'] and q['alMes'] is not None and dentro(q['alMes'],q['marco'],1)
    if not SOLO or SOLO=='formas':
      res={}
      sh=_os.environ.get('SHOTS')
      for W,H in ((430,751),(320,568)):
        for tema in TEMAS:
          ctx,pg,errs,cdp=await nueva(W,H,tema)
          for f in ('','Z','A','B','C','D','E'):   # v7.61 (W23): todos estos valores guardados dan la misma forma, D
            await pg.evaluate("v=>{try{if(v)localStorage.setItem('homecoming.proto.resalte',v);else localStorage.removeItem('homecoming.proto.resalte');}catch(e){}}",f)
            await pg.evaluate("startTour('debts',0)")
            await pg.wait_for_timeout(1400); tq=await quieto(pg)   # v7.70: se mide el paso quieto
            q=await pg.evaluate(FORMA); letra='D'  # spec 6l J y W23: siempre D
            # spec 6v8.1 fila 31: con el camino, #planHead es más bajo y a 390 o más la tarjeta del recorrido va arriba (lado 'above', que «Tu plan» ya acepta);
            # «tapa» es que se crucen (con 2 px de aire), sea la tarjeta arriba o abajo del monto y la etiqueta
            cruza_t=lambda a,t:a is not None and a[0]<t[2] and a[2]>t[0] and a[1]<t[3]+2 and a[3]>t[1]-2
            tapa_tarjeta=cruza_t(q['big'],q['tarjeta']) or bool(q['tag'] and cruza_t(q['tag']['box'],q['tarjeta']))
            fuera=not dentro(q['big'],q['marco'],1) or (q['tag'] and not dentro(q['tag']['box'],q['marco'],1))
            ok=('rs-'+letra) in q['cls'] and 'tour-mark' in q['cls'] and not tapa_tarjeta and not fuera and q['corren']==0 and q['texto']==q['esperado']
            ok=ok and sin_globo(q) and q['after']['content'] in ('none','normal') and q['before']['content'] in ('none','normal') and q['anim']=='none' and not q['reel']   # sin raya, fondo, crecimiento ni carretes
            ok=ok and tq
            res[f'{W}_{tema}_{f or "sin_valor"}']={'ok':ok,'clases':q['cls'],'tag':q['tag'] and q['tag']['texto'],'termina':tq}
            if not ok: malos.append(('formas',W,tema,f,q))
            if sh and f: await pg.screenshot(path=_os.path.join(sh,f'forma-{f}-{W}-{tema}.png'))
            # el segundo consejo de Deudas ya no lleva marca ni etiqueta
            await pg.click('#tourNext'); await pg.wait_for_timeout(700)
            limpio=await pg.evaluate("!document.querySelector('.tour-mark,.tour-tag')")
            if not limpio: malos.append(('formas_quedo_marca',W,tema,f))
            await pg.evaluate("endTour(true)"); await pg.wait_for_timeout(200)
          res[f'{W}_{tema}_errores']=errs
          if errs: malos.append(('formas_errores',W,tema,errs))
          await ctx.close()
      # D en inglés; C y E con «reducir movimiento» quedan con la raya quieta; nada corre
      ctx,pg,errs,cdp=await nueva(390,664,'dark')
      await pg.evaluate("localStorage.setItem('homecoming.proto.resalte','D');S.lang='en';save();render();startTour('debts',0)"); await pg.wait_for_timeout(1400); tq=await quieto(pg)
      q=await pg.evaluate(FORMA); res['en_D']=q['tag'] and q['tag']['texto']; res['en_D_termina']=tq
      if not tq or not sin_globo(q): malos.append(('formas_en',q))
      if sh: await pg.screenshot(path=_os.path.join(sh,'forma-D-390-dark-en.png'))
      await ctx.close()
      for f in ('A','C','E','D'):   # v7.61 (W23): con «reducir movimiento» tampoco hay raya quieta; sale la etiqueta D
        ctx,pg,errs,cdp=await nueva(390,664,'light','reduce')
        await pg.evaluate("v=>{localStorage.setItem('homecoming.proto.resalte',v);startTour('debts',0)}",f); await pg.wait_for_timeout(100)
        q=await pg.evaluate(FORMA)
        ok=q['corren']==0 and not q['reel'] and q['tag'] is None and q['after']['content'] in ('none','normal') and q['before']['content'] in ('none','normal')
        res[f'reducir_{f}']={'ok':ok,'clases':q['cls']}
        if not ok or errs: malos.append(('formas_reducir',f,q,errs))
        await ctx.close()
      R['formas']=res

    # 8) acostado (932 × 430) y 320 × 568: cada paso y consejo, quieto; la tarjeta no tapa lo iluminado salvo que sea muy alto de verdad
    #    (ronda 1 del adversario: a 320 × 568 tapaba las horas, «Hasta que te paguen» con su «Ver de dónde sale» (hoy la cajita «Hasta tu día de pago») y «Lo que te queda»; acostado, las horas)
    if not SOLO or SOLO=='chica':
      res={}
      for W,H in ((320,568),(932,430)):
        for tema in TEMAS:
          ctx,pg,errs,cdp=await nueva(W,H,tema)
          for tb,n in PASOS:
            for k in range(n):
              await pg.evaluate(f"startTour('{tb}',{k})"); await pg.wait_for_timeout(900); tq=await quieto(pg)   # v7.70: se mide el paso quieto
              await pg.evaluate(REC); await pg.wait_for_timeout(250)
              rec=[f for f in await pg.evaluate("(window.__on=false,__rec)") if 'err' not in f]
              f=rec[-1]; clave=f'{W}x{H}_{tema}_{tb}{k}'; ref=lados(rec[0])   # v8 (17 nov): el primer cuadro quieto es el reposo; los demás no se apartan
              cmp=await pg.evaluate("document.getElementById('tour').classList.contains('cmp')")
              en_pantalla=all(b[1]>=0 and b[3]<=f['vh'] and b[0]>=0 and b[2]<=f['vw'] for b in (f['sk'],f['nx']))
              res[clave]={'lado':f['side'],'compacta':cmp,'tapa':tapa(f),'muy_alto':muy_alto(f),'desfase':max(desfase(x,ref) for x in rec),'botones':en_pantalla,'termina':tq}
              if not tq or tapa(f) or max(desfase(x,ref) for x in rec)>1 or not en_pantalla: malos.append(('chica',clave,res[clave]))
              if _os.environ.get('SHOTS'): await pg.screenshot(path=_os.path.join(_os.environ['SHOTS'],f'chica-{clave}.png'))
              await pg.evaluate("endTour(true)"); await pg.wait_for_timeout(200)
          if errs: malos.append(('chica_errores',W,tema,errs))
          await ctx.close()
      # el paso 3 de Hoy a 320 × 568: v7.64 (6m.1 g, k): «Ver de dónde sale» se fue y el texto del paso (ct_today3_b) ya no lo nombra. Lo que el paso ilumina ahora es la cajita
      # «Hasta tu día de pago» (#untilCard, que ella misma es el botón): entera a la vista, con la tarjeta del recorrido debajo sin taparla, y tocable (lo que se ve en su centro es ella)
      ctx,pg,errs,cdp=await nueva(320,568,'dark')
      await pg.evaluate("startTour('today',2)"); await pg.wait_for_timeout(900); tq=await quieto(pg)
      q=await pg.evaluate("(()=>{const el=tourEl(),r=el.getBoundingClientRect(),c=document.getElementById('tour').getBoundingClientRect(),h=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);return {id:el.id,boton:el.tagName==='BUTTON'&&el.dataset.action==='until',lo:[r.top,r.bottom,r.left,r.right],ancho:innerWidth,tarjeta:[c.top,c.bottom],arriba:!!h&&(h===el||el.contains(h)),texto:document.getElementById('tourB').textContent,rotulo:el.textContent}})()")
      q['termina']=tq; res['cajita_hasta_tu_dia_320']=q
      if not (tq and q['id']=='untilCard' and q['boton'] and q['lo'][0]>=0 and q['lo'][1]<=q['tarjeta'][0] and q['lo'][2]>=0 and q['lo'][3]<=q['ancho'] and q['arriba'] and 'Hasta tu día de pago' in q['rotulo'] and 'Ver de dónde sale' not in q['texto']): malos.append(('cajita_hasta_tu_dia',q))
      await ctx.close()
      R['chica']=res

    # 9) el tarrito (ronda 1 del adversario): Progreso, al fondo de la página, «¿Cómo funciona esta pantalla?». El tarrito llega con jarPop (lo agranda 3 %)
    #    mientras el marco se coloca: en cada cuadro el marco a ≤ 1 px, al final a 9 px por cada lado, y la página nunca vuelve para atrás (antes: 3–7 px corrido y un salto de 7–8 px)
    #    v7.100 · spec 6az.3: el paso 1 ilumina la tarjeta entera (#jarHero: dibujo, horas, «Faltan…» y la barra), no solo el dibujo. Se mide contra #jarHero
    #    (no contra lo que la app dice que ilumina): a 9 px a la izquierda, arriba y a la derecha en cada cuadro; abajo, a 9 px si #jarHero, su marco, los 10 px
    #    y la tarjeta caben entre el tope y las pestañas, y si no (nota «Más alto que la pantalla»), cortado antes del final de #jarHero, con al menos 120 px de
    #    marco a la vista y la tarjeta 10 px (±1) debajo del corte; el borde de abajo no se mueve respecto de #jarHero (≤ 1 px) entre cuadros, y la tarjeta
    #    nunca se monta sobre el marco. Con la v7.99 falla (el marco iba alrededor del dibujo)
    if not SOLO or SOLO=='tarrito':
      res={}
      RECJ=REC.replace("r:box(el),","r:box(el),j:(q=>q?box(q):null)(document.getElementById('jarHero')),co:c.hidden?0:+getComputedStyle(c).opacity,",1)   # el mismo grabador, con la caja de #jarHero y la opacidad de la tarjeta
      assert RECJ!=REC
      def cabe_j(f):
        # nota de 6az.3 «Más alto que la pantalla»: #jarHero con su marco (9 px arriba y abajo), los 10 px y la tarjeta caben entre el tope (8 px) y 10 px sobre las pestañas
        c,j=f['c'],f['j']
        return c is not None and (j[3]-j[1])+2*P+12+(c[3]-c[1]) <= (f['tabs']-10)-8+0.5   # v8 · 6v8.29 regla 2: la tarjeta a 12 px del marco
      def lados_j(f):
        # la raya a 9 px de #jarHero a la izquierda, a la derecha y arriba (si cae en la pantalla)
        j,m,vh,vw=f['j'],f['m'],f['vh'],f['vw']
        # v8 (17 nov): contra el marco en reposo (fin), con #jarHero en vez de lo iluminado: con la regla 3 de 6v8.29 el marco abraza la tarjeta
        # de #jarHero (5 px debajo y 7 arriba) y no va a 9 px; arriba vale también la raya a 8 px del borde (regla 1)
        z=REPOSO_J.get('l')
        if z is None: return 999.0
        e=[j[0]-z[0],j[1]-z[1],j[2]+z[2]]
        d=max(abs(m[0]-e[0]),abs(m[2]-e[2]))
        if 0<=e[1]<=vh: d=max(d,min(abs(m[1]-e[1]),abs(m[1]-max(B,e[1]))))
        return round(d,2)
      REPOSO_J={}
      def tapa_j(f):
        # la tarjeta encima del marco, con los dos a la vista (más de 5 % de opacidad, como «aparece»: con SW_VIAJE la tarjeta viaja apagada)
        c,m=f['c'],f['m']
        return c is not None and f.get('co',1)>0.05 and f.get('op',1)>0.05 and min(c[3],m[3])-max(c[1],m[1])>0.5 and min(c[2],m[2])-max(c[0],m[0])>0.5
      for W,H in TAMANOS:
        for tema in TEMAS:
          ctx,pg,errs,cdp=await nueva(W,H,tema)
          # sin los logros ya ganados (como quien llega con el tarrito recién lleno): así el tarrito entra con jarPop mientras se abre el paso
          await pg.evaluate("loadDemo('base');S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,money:1,savings:1,progress:1};save();tab='today';render()"); await pg.wait_for_timeout(300)
          # v7.70 · el recorrido se abre en el momento en que el tarrito llega a lleno (jar-pop), no a hora fija. El tarrito se llena con una cadena de
          # setTimeout (600 + 3 × 420 + 380 ms ≈ 1,9 s desde Progreso) y rebosa (.full, jarBurst) 430 ms después; abrir el recorrido redibuja la pantalla
          # (startTour → render). Antes se tocaba «¿Cómo funciona esta pantalla?» a los ~2,2 s: con la máquina cargada el rebose caía entre el toque y el
          # redibujo (sonda: toque 2,350, rebose 2,391, redibujo 2,445 ms) y quedaba en el tarrito viejo: tarrito_lleno false, sin nada corrido (2 de 3 corridas
          # de la serie, a 430). Ahora, en la misma tarea en que llega jar-pop, la página baja al fondo y se toca «¿Cómo funciona esta pantalla?»: el redibujo va
          # antes y el rebose cae 430 ms después, con el marco colocándose, que es lo que esta parte quiere ver. Quien mira jar-pop se pone antes de tocar
          # Progreso (si se pone después, con la máquina cargada jar-pop puede haber llegado ya). Si jar-pop no llega en 6 s, falla (al_llenarse: false). Mismas medidas
          await pg.evaluate(RECJ)
          await pg.evaluate("""(()=>{window.__pop=null;const v=document.getElementById('view');
            const mo=new MutationObserver(()=>{if(window.__pop||tab!=='progress'||!document.querySelector('#jarHero .jar-pop'))return;mo.disconnect();window.__pop=performance.now();
              scrollTo(0,document.documentElement.scrollHeight);document.querySelector('[data-tt=progress]').click();});
            mo.observe(v,{attributes:true,attributeFilter:['class'],subtree:true});})()""")
          await pg.click('.tabs [data-tab=progress]'); await pg.wait_for_timeout(1500)
          await pg.evaluate("if(tourI<0&&window.__pop===null)window.scrollTo(0,document.documentElement.scrollHeight)")   # como antes: la página espera al fondo
          # v7.111 · spec 6cb («#jarHero sin el dibujo del tarrito»; «La animación del tarrito que se llena por niveles ya no se ve en Progreso»): sin tarrito no
          # hay jar-pop que esperar; se toca «¿Cómo funciona esta pantalla?» desde el fondo, igual que antes, y se mide lo mismo (marco pegado a #jarHero
          # mientras se abre el paso, en reposo, sin tapar, sin vaivén). «tarrito_lleno» ya no aplica (queda None)
          sin_tarrito=await pg.evaluate("!document.querySelector('#jarHero .jar-r,#jarHero svg')")
          if sin_tarrito: await pg.evaluate("if(window.__pop===null){window.__pop=performance.now();document.querySelector('[data-tt=progress]').click()}")
          try: await pg.wait_for_function("window.__pop!==null",timeout=6000); al_llenarse=await pg.evaluate("typeof window.__pop==='number'&&tourI>=0")
          except Exception: al_llenarse=False
          await pg.wait_for_timeout(2500)
          rec=[f for f in await pg.evaluate("(window.__on=false,__rec)") if 'err' not in f and f.get('j') and f.get('m')]
          # al final: de #jarHero a la raya de afuera, [izquierda, arriba, derecha, abajo], y de la raya de abajo a la tarjeta
          fin=await pg.evaluate("(()=>{const j=document.getElementById('jarHero');if(tourI<0||!j)return null;const r=j.getBoundingClientRect(),a=document.querySelector('.tour-c0').getBoundingClientRect(),b=document.querySelector('.tour-c3').getBoundingClientRect(),c=document.getElementById('tour').getBoundingClientRect();return {j:[r.left,r.top,r.right,r.bottom],vw:document.documentElement.clientWidth,lados:[r.left-a.left,r.top-a.top,b.right-r.right,b.bottom-r.bottom].map(x=>Math.round(x*10)/10),a_la_tarjeta:Math.round((c.top-b.bottom)*10)/10,marco_visible:Math.round((b.bottom-Math.max(a.top,0))*10)/10,alto:Math.round(r.height)}})()")
          u=rec[-1] if rec else None
          cabe=bool(u) and cabe_j(u)
          # v8 · 6v8.29: el reposo con las reglas que se pueden medir sin copiar la capa 59: #jarHero entero dentro del marco (cada lado ≥ 0) o
          # cortado (abajo < 0), el marco a 8 px o más de los bordes (regla 1), la tarjeta a 12 px del marco (regla 2); el resto, rec39/auditar
          REPOSO_J['l']=fin['lados'] if fin else None
          if fin is None: reposo_bien=False
          else:
            orilla=fin['j'][0]-fin['lados'][0]>=B-0.5 and fin['j'][2]+fin['lados'][2]<=fin['vw']-B+0.5 and fin['j'][1]-fin['lados'][1]>=B-0.5
            if cabe: reposo_bien=orilla and all(x>=-0.5 for x in fin['lados']) and abs(fin['a_la_tarjeta']-12)<=1
            else: reposo_bien=(orilla and all(x>=-0.5 for x in fin['lados'][:3]) and fin['lados'][3]<0 and abs(fin['a_la_tarjeta']-12)<=1
                             and fin['marco_visible']>=min(120,fin['alto']+2*P)-1)
          abajo=[round(f['m'][3]-f['j'][1],1) for f in rec]   # la raya de abajo medida desde el tope de #jarHero: quieta entre cuadros
          if cabe: abajo_mal=max(abs(f['m'][3]-(f['j'][3]+fin['lados'][3])) for f in rec) if rec and fin else 999   # v8: contra el reposo
          else: abajo_mal=(max(abajo)-min(abajo)) if abajo else 999
          popo=None if sin_tarrito else await pg.evaluate("!!document.querySelector('#jarHero.full')")
          ys=[f['sy'] for f in rec]; dirs=[b-a for a,b in zip(ys,ys[1:]) if abs(b-a)>=1]
          vuelve=any((x>0)!=(dirs[0]>0) for x in dirs) if dirs else False
          ds=[lados_j(f) for f in rec] or [999]   # sin cuadros (el recorrido no se abrió): falla, no se cae
          R.setdefault('tarrito_tapa_cuadros',{})[f'{W}_{tema}']=[{'t':round(f['t']-rec[0]['t']),'m':[round(x) for x in f['m']],'c':[round(x) for x in f['c']],'co':f.get('co'),'op':f.get('op')} for f in rec if tapa_j(f)][:4]
          res[f'{W}_{tema}']={'cuadros':len(rec),'peor_desfase_px':max(ds) if ds else None,'abajo':'entero' if cabe else 'cortado (no cabe)','peor_abajo_px':round(abajo_mal,2),
                              'reposo':fin,'reposo_bien':reposo_bien,'pagina_vuelve':vuelve,'tarrito_lleno':popo,'tapa':sum(1 for f in rec if tapa_j(f)),'al_llenarse':al_llenarse}
          if (popo is False) or not al_llenarse or not rec or max(ds)>1 or abajo_mal>1 or not reposo_bien or vuelve or res[f'{W}_{tema}']['tapa'] or errs: malos.append(('tarrito',W,tema,res[f'{W}_{tema}'],errs))
          await ctx.close()
      R['tarrito']=res

    # 10) el final (ronda 2 del adversario): al tocar «Listo» o «Saltar» en un consejo de Deudas, Tu plata o Progreso la página no se mueve
    #     (antes iba arriba en un solo cuadro: 444, 244 y 1,087 px). Menos de 2 px por cuadro y menos de 2 px en total. Al terminar el de Hoy vuelve arriba
    #     deslizándose (300 ms: muchos cuadros, ninguno de más de un tercio del camino, siempre hacia arriba); con «reducir movimiento», de una vez.
    #     Y el espacio de abajo que agregó el recorrido se va al subir sin mover la página de más (cada cuadro sube lo que sube el dedo)
    if not SOLO or SOLO=='final':
      res={}
      # spec 6l T5 (SW_QUIETA): con un paso abierto la página queda fija con el candado de T4c (body fijo, scrollY 0): dónde está la página se lee con pgY()
      PY="(typeof pgY==='function'?pgY():scrollY)"
      CUADROS="window.__s=[];(function l(){__s.push(%s);if(__s.length<70)requestAnimationFrame(l)})()"%PY
      for W,H in TAMANOS:
        for tema,mov in (('dark','no-preference'),('light','no-preference'),('dark','reduce')):
          if mov=='reduce' and W!=390: continue
          ctx,pg,errs,cdp=await nueva(W,H,tema,mov)
          await pg.evaluate("S.tips={today:1};save()")
          for tb,como in (('debts','listo'),('savings','listo'),('progress','listo'),('progress','saltar')):
            if como=='saltar': await pg.evaluate("delete S.tips.progress;save();tab='today';render();scrollTo(0,0)"); await pg.wait_for_timeout(300)
            await pg.click(f'.tabs [data-tab={tb}]'); await pg.wait_for_timeout(2200)
            n=await pg.evaluate("tourL.length"); abierto=await pg.evaluate("tourI")==0
            termina=[await quieto(pg)]
            if como=='listo':
              for k in range(n-1): await pg.click('#tourNext'); await pg.wait_for_timeout(700); termina.append(await quieto(pg))   # v7.70: el viaje al paso siguiente terminó antes de grabar
            else:
              # v7.111 · spec 6cb: #jarHero sin el tarrito es bajo, y a 430 × 751 el paso 1 de Progreso cabe sin bajar la página (antes=0: no hay qué medir).
              # «Saltar» se toca en el primer paso que dejó la página bajada (con «Siguiente», sin llegar al último); si ninguno, falla como antes (antes>0)
              k=0
              while await pg.evaluate(PY)<=0 and k<n-2: await pg.click('#tourNext'); await pg.wait_for_timeout(700); termina.append(await quieto(pg)); k+=1
            paso=await pg.evaluate("tourI")
            await pg.evaluate(CUADROS); antes=await pg.evaluate(PY)
            await pg.click('#tourNext' if como=='listo' else '#tourSkip'); await pg.wait_for_timeout(1300)
            s_=await pg.evaluate("__s"); d=[abs(y-x) for x,y in zip(s_,s_[1:])]
            cerrado=await pg.evaluate("tourI<0&&document.getElementById('tour').hidden")
            # subir con la página hasta arriba, 20 px por cuadro: ningún cuadro sube de más (el relleno se quita sin recortar la página)
            await pg.evaluate("window.__t=[];(function l(){__t.push(scrollY);if(__t.length<200)requestAnimationFrame(l)})()")
            await pg.evaluate("new Promise(r=>{const f=()=>{if(scrollY<=0)return r();scrollBy(0,-20);requestAnimationFrame(f);};requestAnimationFrame(f)})"); await pg.wait_for_timeout(200)
            t_=await pg.evaluate("__t"); sube=max([x-y for x,y in zip(t_,t_[1:])] or [0]); pad=await pg.evaluate("document.getElementById('view').style.paddingBottom")
            clave=f'{W}_{tema}_{mov}_{tb}_{como}'
            res[clave]={'antes':antes,'paso':paso,'abierto':abierto,'max_por_cuadro':max(d),'total':round(abs(s_[-1]-s_[0]),1),'cerrado':cerrado,'subir_max_por_cuadro':sube,'relleno_al_final':pad,'termina':termina}
            if not (abierto and cerrado and antes>0 and max(d)<2 and abs(s_[-1]-s_[0])<2 and sube<=20.5 and pad=='' and all(termina)): malos.append(('final',clave,res[clave]))
          # Hoy: desde el paso 4 («Anotar», v8 6v8.29), «Siguiente» al 5 (la pestaña) y «Listo»
          # v7.70 · abierto, sin arreglar (de la app, no de la prueba; el límite no se toca): «Listo» sube 600 px en 300 ms con la curva (.25,.8,.25,1), que arranca
          # a 3,2 veces la velocidad promedio. Con cuadros de 16,7 ms el peor cuadro es 104–117 px (24 corridas del 26 oct); un solo cuadro perdido al arrancar
          # (un hueco de 31 ms o más) ya pasa de 1/3 = 200 px (33 ms → 215 px por cálculo). Pasó en 2 de 24 corridas, las dos a 320: 206 px (12 cuadros con
          # movimiento en vez de 18) y 245 px; en una sonda aparte, 226 px tras un hueco de 53 ms. En 80 repeticiones de la sonda no hubo ninguna tarea larga
          # (> 50 ms) de la página: el hueco lo pone el navegador al repartir la CPU, no el código del toque.
          # v7.70 (decisión de la directora del hilo, 26 oct): el salto se mide por tiempo (salto_hoy). Cada cuadro trae la hora del cuadro (la de
          # requestAnimationFrame, la misma con que la app calcula dónde va la página); el límite de 1/3 por cuadro normal no cambia
          await pg.evaluate("tab='today';render();scrollTo(0,0);startTour('today',3)"); await pg.wait_for_timeout(900); termina=[await quieto(pg)]
          await pg.click('#tourNext'); await pg.wait_for_timeout(700); termina.append(await quieto(pg))
          await pg.evaluate("(typeof pgTo==='function'?pgTo:(y=>scrollTo(0,y)))(Math.min(600,(typeof pgH==='function'?pgH():document.documentElement.scrollHeight)-innerHeight))"); await pg.wait_for_timeout(150)
          await pg.evaluate(CUADROS_HOY); await pg.wait_for_function("__s.length>=3",polling='raf'); antes=await pg.evaluate(PY)
          await pg.evaluate(MANEJADOR)
          await pg.click('#tourNext'); await pg.wait_for_timeout(1300)
          s_=await pg.evaluate("__s"); mj=await pg.evaluate("[window.__mj,window.__lt]"); sh=salto_hoy(s_,antes,mj[1]); mv=sh['mv']
          if mov=='reduce': ok=s_[-1][1]==0 and len(mv)<=1
          else: ok=s_[-1][1]==0 and sh['cuadros_por_tiempo']>=8 and all(x<0 for x in mv) and sh['salto_normalizado_px']<=antes/3
          res[f'{W}_{tema}_{mov}_today']={'antes':antes,'cuadros_con_movimiento':len(mv),'max_por_cuadro':sh['salto_crudo_px'],'final':s_[-1][1],'termina':termina,
            'intervalo_normal_ms':sh['intervalo_normal_ms'],'peor_intervalo_ms':sh['peor_intervalo_ms'],'salto_crudo_px':sh['salto_crudo_px'],'salto_normalizado_px':sh['salto_normalizado_px'],
            'cuadros_alargados':sh['cuadros_alargados'],'cuadros_por_tiempo':sh['cuadros_por_tiempo'],'limite_px':round(antes/3,1),'manejador_ms':mj[0],'tareas_largas_ms':[round(d) for _,d in mj[1]],
            'tareas_largas_en_deslizado_ms':sh['tareas_largas_en_deslizado_ms'],'se_excusan_huecos':sh['se_excusan_huecos']}
          if not (antes>100 and ok and all(termina)): malos.append(('final_hoy',W,tema,mov,res[f'{W}_{tema}_{mov}_today']))
          res[f'{W}_{tema}_{mov}_errores']=errs
          if errs: malos.append(('final_errores',W,tema,mov,errs))
          await ctx.close()
      R['final']=res

    # carretes (ronda 3 del adversario): con la forma E el monto rodaba en carretes dentro de «Tu plan» (desde la v7.61 ya no: W23); a 320 el marco cierra entre dos filas encima de la tarjeta.
    # Desde que la página llega, el borde de abajo del marco no se mueve ni medio píxel en ningún cuadro (antes subía 28 px a los 4,7 s y volvía a los 6,6 s:
    # los números escondidos de los carretes contaban como filas). También con A, que no rueda
    if not SOLO or SOLO=='carretes':
      res={}
      BORDE="""(()=>{window.__b=[];window.__on=true;(function l(){if(!__on)return;const c=document.querySelector('.tour-c3');if(c&&tourI>=0){const q=c.getBoundingClientRect();__b.push([performance.now(),q.bottom,c.getAnimations().length,scrollY]);}requestAnimationFrame(l);})();})()"""
      for W,H in ((320,568),(390,664)):
        for tema in TEMAS:
          for f in ('D','E'):   # v7.61 (W23): D, y una E guardada que ya no rueda
            ctx,pg,errs,cdp=await nueva(W,H,tema)
            await pg.evaluate("v=>{localStorage.setItem('homecoming.proto.resalte',v);S.tips={today:true,money:true,progress:true};save()}",f)
            await pg.evaluate(BORDE); await pg.click('.tabs [data-tab=debts]'); await pg.wait_for_timeout(5200)
            rec=await pg.evaluate("(__on=false,__b)")
            # desde que terminó de abrir: 500 ms después del primer cuadro (la página sube 300 ms), sin animación en la esquina
            i0=next((i for i in range(1,len(rec)) if rec[i][0]-rec[0][0]>=500 and rec[i][2]==0),None)
            sal=[(round(rec[i][0]-rec[0][0]),round(rec[i-1][1],1),round(rec[i][1],1)) for i in range((i0 or len(rec))+1,len(rec)) if abs(rec[i][1]-rec[i-1][1])>0.5]
            clave=f'{W}_{tema}_{f}'
            res[clave]={'cuadros':len(rec),'quieto_desde_ms':round(rec[i0][0]-rec[0][0]) if i0 else None,'saltos':sal[:6],'lado':await pg.evaluate("document.getElementById('tour').dataset.side")}
            if i0 is None or sal or len(rec)-i0<120: malos.append(('carretes',clave,res[clave]))
            if errs: malos.append(('carretes_errores',clave,errs))
            await ctx.close()
      R['carretes']=res

    # aparece (ronda 3 del adversario): en ningún cuadro la tarjeta del recorrido (ni la que se va desvaneciendo) pasa por encima del marco con más de 5 % de opacidad:
    # al abrir cada consejo tocando la pestaña (la página sube hasta lo iluminado) y al pasar de paso. Antes, a 320, la tarjeta fija abajo aparecía a los 40 ms
    # y el marco subía a través de ella hasta 152 px durante 10 cuadros
    if not SOLO or SOLO=='aparece':
      res={}
      CRUCE="""(()=>{window.__x=[];window.__on=true;(function l(){if(!__on)return;try{if(tourI>=0){const L=document.getElementById('tourLayer'),a=document.querySelector('.tour-c0').getBoundingClientRect(),z=document.querySelector('.tour-c3').getBoundingClientRect();
        if(!L.hidden&&a.width>0){const op=e=>{let o=1;for(let x=e;x&&x.nodeType===1;x=x.parentElement)o*=+getComputedStyle(x).opacity;return o;};
          document.querySelectorAll('.tour').forEach(c=>{if(c.hidden)return;const q=c.getBoundingClientRect(),o=op(c);const oy=Math.min(q.bottom,z.bottom)-Math.max(q.top,a.top),ox=Math.min(q.right,z.right)-Math.max(q.left,a.left);
            if(o>.05&&oy>.5&&ox>.5)__x.push([Math.round(performance.now()),c.id||'ghost',Math.round(oy),Math.round(o*100)/100,tourI]);});}}}catch(e){__x.push(['err',String(e)]);}requestAnimationFrame(l);})();})()"""
      for W,H in ((320,568),(390,664)):
        for tema in TEMAS:
          ctx,pg,errs,cdp=await nueva(W,H,tema)
          # Hoy, paso por paso con «Siguiente»
          await pg.evaluate(CRUCE); await pg.evaluate("startTour('today',0)"); await pg.wait_for_timeout(900)
          for k in range(4): await pg.click('#tourNext'); await pg.wait_for_timeout(800)   # v8: Hoy tiene 5 pasos
          x=await pg.evaluate("(__on=false,__x)"); res[f'{W}_{tema}_today']=[q for q in x if q[1]=='tour'][:5]
          # la copia de la tarjeta que se va (140 ms desvaneciéndose donde estaba) sí cruza el marco que se desliza: se anota aparte y no cuenta
          res[f'{W}_{tema}_today_la_que_se_va']=len([q for q in x if q[1]=='ghost'])
          if res[f'{W}_{tema}_today']: malos.append(('aparece',W,tema,'today',res[f'{W}_{tema}_today']))
          await pg.evaluate("endTour(true);S.tips={};save();tab='today';render();scrollTo(0,0)"); await pg.wait_for_timeout(300)
          for tb in ('debts','savings','progress'):
            await pg.evaluate(CRUCE); await pg.click(f'.tabs [data-tab={tb}]'); await pg.wait_for_timeout(1900)
            await pg.click('#tourNext'); await pg.wait_for_timeout(900)
            x=await pg.evaluate("(__on=false,__x)"); res[f'{W}_{tema}_{tb}']=[q for q in x if q[1]=='tour'][:5]; res[f'{W}_{tema}_{tb}_la_que_se_va']=len([q for q in x if q[1]=='ghost'])
            if res[f'{W}_{tema}_{tb}']: malos.append(('aparece',W,tema,tb,res[f'{W}_{tema}_{tb}']))
            await pg.evaluate("if(tourI>=0)endTour(true)"); await pg.wait_for_timeout(200)
          if errs: malos.append(('aparece_errores',W,tema,errs))
          await ctx.close()
      R['aparece']=res

    # girar (ronda 3 del adversario): con un paso abierto se gira el teléfono 440×720 → 932×430 → 440×720 → 932×300 → 440×720.
    # En cada cuadro, tal como se pinta (se mide también al final del cuadro, con un ResizeObserver creado después del de la app), el marco pegado a lo
    # iluminado (≤ 1 px), sin animación (girar ya es un salto: el marco va de una vez) y la tarjeta sin montarse sobre el marco; o, si la pantalla no da, sin marco
    # y con la tarjeta entera en la pantalla. Antes el marco quedaba 306 px corrido unos 250 ms y llegaba deslizándose.
    # v7.70: el ResizeObserver de la prueba se desconecta al empezar la grabación siguiente y no anota con la grabación apagada. Antes los de los pasos
    # anteriores seguían vivos y escribían en la grabación nueva con su propio número de cuadro (179, 180…): «el último del cuadro» mezclaba cuadros de
    # grabaciones distintas y el orden de los tamaños quedaba revuelto (se vio al contar los cuadros sin aviso: tamaños con 43 cuadros «sin aviso» que no existían)
    # baja: acostado con la altura real del visor (932×330, 844×300, 667×280) y 320×300: cada paso con al menos 120 px de marco a la vista (o lo iluminado
    # entero si es más bajo) o sin marco; la tarjeta entera en la pantalla y sin tapar el marco; «Saltar» y «Siguiente» a la vista. Antes: marcos de 15 px, de −5 px,
    # y la tarjeta de la pestaña salida por arriba
    GIRO="""(()=>{window.__g=[];window.__on=true;let fid=0;const box=e=>{const q=e.getBoundingClientRect();return [q.left,q.top,q.right,q.bottom];};
     const snap=ro=>{try{if(tourI<0)return;const el=tourEl();if(!el)return;const c=document.getElementById('tour'),L=document.getElementById('tourLayer'),c0=document.querySelector('.tour-c0'),c3=document.querySelector('.tour-c3');let m=null;
       if(!L.hidden&&getComputedStyle(c0).display!=='none'){const a=c0.getBoundingClientRect(),b=c3.getBoundingClientRect();m=[a.left,a.top,b.right,b.bottom];}
       let anim=false;document.querySelectorAll('.tour-layer>*').forEach(x=>{if(x.getAnimations&&x.getAnimations().length)anim=true;});
       __g.push({fid,ro,t:performance.now(),sy:scrollY,r:box(el),m,c:c.hidden?null:box(c),side:c.dataset.side||'',vh:innerHeight,vw:document.documentElement.clientWidth,anim,nf:L.classList.contains('nf'),
         tabs:document.querySelector('.tabs').getBoundingClientRect().top,big:null,sk:box(document.getElementById('tourSkip')),nx:box(document.getElementById('tourNext'))});}catch(e){__g.push({err:String(e)});}};
     if(window.__gro)window.__gro.disconnect();window.__gro=new ResizeObserver(()=>{if(window.__on)snap(true);});window.__gro.observe(document.documentElement);(function l(){if(!__on)return;fid++;snap(false);requestAnimationFrame(l);})();})()"""
    def cruza(f):
      c,m=f['c'],f['m']
      if c is None or m is None: return False
      return min(c[3],m[3])-max(c[1],m[1])>0.5 and min(c[2],m[2])-max(c[0],m[0])>0.5
    def entera(f):
      c=f['c']; return c is not None and c[1]>=-0.5 and c[3]<=f['vh']+0.5 and all(b[1]>=-0.5 and b[3]<=f['vh']+0.5 for b in (f['sk'],f['nx']))
    def bien_baja(f):
      if f['side']=='none': return f['m'] is None and f['nf'] and entera(f)
      m,r=f['m'],f['r']
      if m is None: return False
      vis=min(m[3],f['vh'])-max(m[1],0); need=min(120,min(r[3]+P,f['vh'])-max(r[1]-P,0))   # lo iluminado entero si es más bajo (la pestaña llega al borde de abajo)
      # v8 (17 nov): con la regla 3 de 6v8.29 el marco va por la tinta y no por la caja de lo iluminado: vale también un marco entero en la
      # pantalla (sin cortar arriba ni abajo) de 50 px o más (MIN, K070). Un marco de 15 px, o cortado por el borde, sigue fallando
      enteroM=m[1]>=-0.5 and m[3]<=f['vh']+0.5 and m[3]-m[1]>=MIN-0.5
      return (vis>=need-1 or enteroM) and entera(f) and not cruza(f)
    if not SOLO or SOLO=='girar':
      res={}
      for tema in TEMAS:
        ctx,pg,errs,cdp=await nueva(440,720,tema)
        for tb,n in PASOS:
          for k in range(n):
            await pg.evaluate(f"startTour('{tb}',{k})"); await pg.wait_for_timeout(900)
            termina=await quieto(pg)   # v7.70: el paso terminó de abrir (viaje y encendido) antes de girar; si no, su encendido contaba como animación del giro
            await pg.evaluate(GIRO)
            for w,h in ((932,430),(440,720),(932,300),(440,720)):
              await pg.set_viewport_size({'width':w,'height':h}); await pg.wait_for_timeout(700)
            rec=await pg.evaluate("(__on=false,__g)")
            ult={}
            for f in rec:
              if 'err' in f: ult[('err',len(ult))]=f
              else: ult[f['fid']]=f   # el último del cuadro: lo que se pinta
            fs=[f for f in ult.values() if 'err' not in f]; er=[f['err'] for f in ult.values() if 'err' in f]
            mal=[];prev=None;salto=0;espera=False;esperan=[]
            # v8 (17 nov): el reposo de cada tamaño es su último cuadro (700 ms después del giro); cada cuadro de ese tamaño, desde el aviso, tiene que estar ahí
            seg=[];refs=[]
            for f in fs:
              if not seg or (seg[-1][0]['vw'],seg[-1][0]['vh'])!=(f['vw'],f['vh']): seg.append([f])
              else: seg[-1].append(f)
            for s_ in seg: refs.extend([lados(s_[-1])]*len(s_))
            for f,ref in zip(fs,refs):
              # los cuadros con el tamaño nuevo medidos solo en requestAnimationFrame, antes del primero que trae el aviso del ResizeObserver de la prueba
              # (creado después del de la app, al final del cuadro), se miden antes de que la app pueda enterarse del giro: con Chromium cargado esos cuadros
              # no llegan a la etapa de los ResizeObserver y no se sabe cómo se pintan. v7.70: antes solo el primero era dudoso; en 1 de 24 corridas
              # (932×430, Hoy 1) el marco quedó 248 px corrido en el 1.º y el 2.º cuadro sin aviso y el 3.º ya llegó pegado. Ahora todos los cuadros sin
              # aviso del tamaño nuevo son dudosos: si ahí el marco está corrido se cuentan aparte (cuadros_dudosos) y no como malos. Desde el cuadro
              # que trae el aviso, cuentan todos con el mismo límite de 1 px. Un tamaño nuevo que nunca trae el aviso falla (sin_aviso)
              nuevo=prev is not None and (prev['vw'],prev['vh'])!=(f['vw'],f['vh']); prev=f
              if nuevo:
                if espera: mal.append(('sin_aviso',f['vw'],f['vh']))
                espera=True; esperan.append(0)
              if espera and f['ro']: espera=False
              if espera:
                esperan[-1]+=1
                if f['side']!='none' and desfase(f,ref)>1: salto+=1
                continue
              if f['side']=='none':
                if not bien_baja(f): mal.append(('sin_marco',f['vw'],f['vh'],f['c']))
              else:
                d=desfase(f,ref) if ref else 999
                if d>1 or f['anim'] or cruza(f) or not entera(f): mal.append((round(f['t']-fs[0]['t']),f['vw'],f['vh'],f['side'],d,f['anim'],cruza(f),entera(f),'ro' if f['ro'] else 'raf',f['fid']))
            if espera: mal.append(('sin_aviso',prev['vw'],prev['vh']))
            clave=f'{tema}_{tb}{k}'
            res[clave]={'cuadros':len(fs),'malos':len(mal),'ej':mal[:4],'cuadros_dudosos':salto,'cuadros_sin_aviso_por_giro':esperan,'lados':sorted({f'{f["vw"]}x{f["vh"]}:{f["side"]}' for f in fs}),'errores':er,'termina':termina}
            if mal or er or len(fs)<100 or not termina: malos.append(('girar',clave,res[clave]))
            await pg.evaluate("endTour(true)"); await pg.set_viewport_size({'width':440,'height':720}); await pg.wait_for_timeout(300)
        if errs: malos.append(('girar_errores',tema,errs))
        await ctx.close()
      R['girar']=res
    if not SOLO or SOLO=='baja':
      res={}
      for W,H in ((932,330),(844,300),(667,280),(320,300)):
        for tema in TEMAS:
          ctx,pg,errs,cdp=await nueva(W,H,tema)
          for tb,n in PASOS:
            for k in range(n):
              await pg.evaluate(f"startTour('{tb}',{k})"); await pg.wait_for_timeout(900); tq=await quieto(pg)   # v7.70: se mide el paso quieto
              await pg.evaluate(GIRO); await pg.wait_for_timeout(120)
              f=[x for x in await pg.evaluate("(__on=false,__g)") if 'err' not in x][-1]
              clave=f'{W}x{H}_{tema}_{tb}{k}'
              vis=None if f['m'] is None else round(min(f['m'][3],f['vh'])-max(f['m'][1],0))
              res[clave]={'lado':f['side'],'marco_a_la_vista':vis,'tarjeta':[round(x) for x in f['c']] if f['c'] else None,'bien':bien_baja(f),'termina':tq}
              if not tq or not bien_baja(f): malos.append(('baja',clave,res[clave]))
              if _os.environ.get('SHOTS'): await pg.screenshot(path=_os.path.join(_os.environ['SHOTS'],f'baja-{clave}.png'))
              await pg.evaluate("endTour(true)"); await pg.wait_for_timeout(200)
          if errs: malos.append(('baja_errores',W,H,tema,errs))
          await ctx.close()
      R['baja']=res

    await b.close()
  R['malos']=malos
  print(json.dumps(R,ensure_ascii=False,indent=1))
  assert not malos,json.dumps(malos,ensure_ascii=False)[:4000]

if __name__=='__main__': asyncio.run(main())   # v7.70: la sonda de huecos importa salto_hoy de aquí (el mismo criterio)
