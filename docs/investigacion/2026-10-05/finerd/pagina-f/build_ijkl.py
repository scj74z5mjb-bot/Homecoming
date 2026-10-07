# Página «Opciones de interfaz»: rondas I, J, K y L (el lenguaje nuevo, pantalla por pantalla, sobre v7.57; reemplaza a H en el mismo enlace). Uso: python3 build_ijkl.py <salida.html>
import base64, os, sys, html
AQUI = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(AQUI, '..', 'imagenes')
def uri(n):
    with open(os.path.join(IMG, n), 'rb') as f:
        return 'data:image/jpeg;base64,' + base64.b64encode(f.read()).decode()
def fig(n, cap, q=None, ancha=True):
    qh = f'<p class="q"><b>Pregunta:</b> {q}</p>' if q else ''
    return (f'<figure class="{"ancha" if ancha else "suelta"}"><button class="zoom" type="button" aria-label="Ver grande">'
            f'<img src="{uri(n)}" alt="{html.escape(cap)}" loading="lazy"></button><figcaption>{cap}{qh}</figcaption></figure>')

CSS = """
:root{--bg:#F6F1E7;--card:#FFFDF8;--fg:#252B3A;--muted:#5A6072;--line:#E3DACB;--accent:#304DB5;--soft:#DBE5F1;--warm:#F8DCC8;
--scrim:rgba(18,22,33,.9);--serif:"Fraunces",Georgia,serif;--sans:"Figtree",system-ui,-apple-system,sans-serif}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#1B2030;--card:#232A3D;--fg:#ECE7DC;--muted:#B4B9C6;--line:#333B52;--accent:#8FA3E6;--soft:#2A3450;--warm:#4A3A33;--scrim:rgba(8,10,16,.92);color-scheme:dark}}
:root[data-theme="dark"]{--bg:#1B2030;--card:#232A3D;--fg:#ECE7DC;--muted:#B4B9C6;--line:#333B52;--accent:#8FA3E6;--soft:#2A3450;--warm:#4A3A33;--scrim:rgba(8,10,16,.92);color-scheme:dark}
body{background:var(--bg);color:var(--fg);font:16px/1.55 var(--sans)}
.wrap{max-width:860px;margin:0 auto;padding-inline:16px;padding-block:24px 64px}
h1{font:600 2rem/1.15 var(--serif);margin:0 0 .3rem;text-wrap:balance}
h2{font:600 1.4rem/1.2 var(--serif);margin:2.2rem 0 .6rem;text-wrap:balance}
p,li{max-width:65ch}.muted{color:var(--muted)}
.aviso{background:var(--warm);border-radius:14px;padding:12px 16px;margin:14px 0}
.toca{background:var(--soft);border-radius:14px;padding:12px 16px;margin:14px 0}
figure{margin:18px 0}figure.suelta{max-width:420px}
.zoom{all:unset;cursor:zoom-in;display:block;border-radius:12px;overflow:hidden;border:1px solid var(--line);background:var(--card)}
.zoom:focus-visible{outline:3px solid var(--accent);outline-offset:3px}
img{display:block;width:100%;height:auto;max-width:100%}
figcaption{font-size:.95rem;color:var(--muted);margin-top:8px}.q{color:var(--fg);margin:.35rem 0 0}
.par{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}.par figure{margin:0}
.tabla{overflow-x:auto;margin:12px 0}
table{border-collapse:collapse;font-size:.92rem;font-variant-numeric:tabular-nums;width:100%}
th,td{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left}th{color:var(--muted);font-weight:600}
#visor[hidden]{display:none}
#visor{position:fixed;inset:0;background:var(--scrim);display:flex;padding:12px;overflow:auto;z-index:9}
#visor img{margin:auto;max-width:none;width:min(200vw,1600px);height:auto}
@media (prefers-reduced-motion:no-preference){.zoom img{transition:transform .2s}.zoom:hover img{transform:scale(1.01)}}
"""
JS = """
const v=document.getElementById('visor'),vi=v.querySelector('img');
document.querySelectorAll('.zoom').forEach(b=>b.addEventListener('click',()=>{const i=b.querySelector('img');vi.src=i.src;vi.alt=i.alt;v.hidden=false;v.focus();}));
v.addEventListener('click',()=>{v.hidden=true;});document.addEventListener('keydown',e=>{if(e.key==='Escape')v.hidden=true;});
"""
cuerpo = f"""
<title>Opciones de interfaz</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Figtree:wght@400;600&display=swap">
<style>{CSS}</style>
<div class="wrap">
<p class="muted">Homecoming · 7 oct 2026</p>
<h1>El lenguaje nuevo, pantalla por pantalla</h1>
<p class="aviso"><b>Maquetas en copias de la v7.57: tu app no cambió. No comprobado en iPhone, en Safari de iOS ni en el visor de la app de Claude</b> (medido en Chromium; una parte también en el WebKit del contenedor). Tocá cualquier imagen para verla grande.</p>
<p>Todo con las reglas que fuiste decidiendo (cajitas, flechitas alineadas, «Ya pagué» albaricoque solo en Hoy, ícono solo en «¿Cómo funciona…?»), más tus cinco respuestas del inventario: cajitas en las hojas, opciones del arte, barras más gruesas, «Ya pagué» y «‹ Atrás». Y tu punto 6: menos texto en todas, con tres posibilidades de bienvenida.</p>
<div class="toca"><b>Te toca:</b><ol>
<li><b>Bienvenida:</b> ¿opción 1, 2 o 3?</li>
<li><b>Arte en las hojas:</b> ¿chico (como hoy) o en franja? Recomiendo chico: la franja corta algunos dibujos (el sobre, la billetera) y empuja los campos.</li>
<li><b>Menos texto:</b> ¿va? Abajo, lo que se pierde en cada parte.</li>
<li><b>Lo chico:</b> «Ya pagué» albaricoque en «Pagos de este mes», «‹ Atrás» arriba en el respaldo y barras de 14 px. ¿Sí a las tres?</li>
</ol></div>

<h2>1 · Las cuatro pestañas</h2>
<p>Hoy es H2 pasada a la v7.57. «Hasta que te paguen» lleva a «Cuando te pagan, en este orden», como en la v7.57. Tu plata lleva el arte en franja. Progreso queda igual, con el tarrito entero. En las cuatro, «¿Cómo funciona…?» va al final, con su «?».</p>
{fig('i-hoy-390-dia.jpg','Hoy: la v7.57 como está y con el lenguaje nuevo.')}
<div class="par">
{fig('i-deudas-390-dia.jpg','Deudas arranca en carrusel; la hoja de la dona, grande y sin el rótulo de arriba.', ancha=False)}
{fig('i-progreso-390-dia.jpg','Progreso: lo mismo, con «¿Cómo funciona…?» al final.', ancha=False)}
</div>
{fig('i-plata-390-dia.jpg','Tu plata: la tarjeta «Lo que te queda» con el arte en franja. El resto de la pantalla no cambia.')}
{fig('i-noche-390.jpg','Las cuatro de noche.')}
<p class="muted">La revisión encontró que el rótulo «LO QUE TE QUEDA» quedaba sobre la mesa con un contraste de 4,23:1. Le puse el velo lleno de Hoy y ahora da 5,78:1. Las flechitas terminan todas en la misma línea, salvo las tres de «Cuánto va a cada deuda», que están dentro de una caja con borde propio (pregunta en las notas). En el iPhone grande, la píldora «Más abajo» ya no sale: busca un hueco libre y las cajitas lo llenan. La fila cortada ya avisa que hay más. ¿La querés igual, encima de las cajitas?</p>

<h2>2 · Hojas de deudas y pagos</h2>
{fig('j-historial-390-dia.jpg','Historial de una deuda: los totales pasan a cajitas 2 × 2. «Sus datos», que se edita, sigue como lista.','¿Así? Ojo: estas cajitas salieron celestes y más apretadas que las de Hoy, que son blancas. ¿Las dejamos iguales a Hoy?')}
{fig('j-pagos-mes-variantes-390.jpg','«Pagos de este mes»: la flechita va a la derecha, en dos líneas. Con «Ya pagué» albaricoque y sin él.','¿«Ya pagué» albaricoque también acá?')}
<div class="par">
{fig('j-franja-390-dia.jpg','El arte en franja en las tres hojas que ya tienen dibujo. El sobre queda cortado.', ancha=False)}
{fig('j-ya-pague-390-dia.jpg','«Ya pagué» con menos texto: casi no ahorra, porque son campos.', ancha=False)}
</div>
<p class="muted">Menos texto: de 185 a 133 palabras. Lo que más cambia es la tasa supuesta, que queda «Supuse 36 % al año», sin «de interés». Antes de pasar a la app, «Pagos de este mes» necesita un respaldo para Safari viejo.</p>

<h2>3 · Hojas de plata, avance y ajustes</h2>
<div class="par">
{fig('k-cajitas-camino.jpg','«Cuánto del camino llevás» con cajitas.', ancha=False)}
{fig('k-cajitas-entradas.jpg','Entradas y salidas del ahorro con cajitas.', ancha=False)}
</div>
{fig('k-barras.jpg','Barras más gruesas: el camino y el ahorro de 8 a 14 px, el álbum de 6 a 12.','¿14 px está bien?')}
<div class="par">
{fig('k-franja-chica.jpg','El arte chico, como hoy.', ancha=False)}
{fig('k-franja.jpg','El mismo dibujo en franja.', ancha=False)}
</div>
{fig('k-menos-mas-respaldo.jpg','«Más» y el respaldo con menos texto, y el respaldo con «‹ Atrás» arriba.','¿«‹ Atrás» arriba? Sin el botón grande, «Apagar en este teléfono» queda donde estaba «Atrás». Las dos acciones piden confirmación.')}
{fig('k-menos-pago-basico.jpg','«Cuánto pago al mes» y lo básico con menos texto.')}
<p class="muted">Menos texto: de 463 a 305 palabras, un 34 % menos. Se pierden:</p>
<ul class="muted">
<li>los ejemplos de lo básico (súper, pulpería, luz, celular);</li>
<li>«No es un retroceso», al usar el ahorro;</li>
<li>dos explicaciones de los datos de ejemplo.</li>
</ul>
<p class="muted">Todo está en la tabla de las notas de K.</p>

<h2>4 · La primera vez: bienvenida, preguntas y Armá tu plan</h2>
<p>Tres bienvenidas, cada una con menos texto que la de hoy, que tiene 47 palabras. Las tres conservan «Empezar» y «Ver con datos de ejemplo». Un límite honesto: en la investigación no vimos la bienvenida de ninguna app. Lo que la respalda es la dirección, no la pantalla.</p>
<ul>
<li><b>1 · La casa sola (18 palabras):</b> la casa de borde a borde, el lema y los dos botones. Se apoya en que la primera pantalla tenía 3 a 4 veces más palabras que la de finerd, y en que una bienvenida clara y paciente aparece en los premios de Apple.</li>
<li><b>2 · Cuatro cajitas (23 palabras):</b> «3 preguntas», «2 minutos», «Cuenta: no hace falta», «Tus datos: en tu teléfono». Se apoya en decir el tiempo que pide la app y en que los datos quedan en el teléfono. «2 minutos» es una estimación, sin medir con personas.</li>
<li><b>3 · La pregunta (25 palabras):</b> «¿Cuántas horas de tu vida debés?» arriba y la casa abajo. Se apoya en que las horas son lo que casi ninguna otra app hace: de las que vimos, solo una las usa. Ojo: vos rechazaste las horas como cifra gigante en Hoy. Acá es una pregunta, no una cifra, pero puede chocar con eso.</li>
</ul>
{fig('l-bienvenida-1.jpg','Bienvenida: como está, opción 1 y opción 2.','¿Cuál?')}
{fig('l-bienvenida-2.jpg','Opción 3 y la opción 2 de noche.')}
<p class="muted">Las tres quitan «Un plan puede cambiar. Tu valor no.» y «Sin juicios». La idea de «tu valor no» vuelve después, en la pantalla de las horas. ¿Alcanza, o la querés en la primera pantalla?</p>
<div class="par">
{fig('l-primeras-1.jpg','Las primeras preguntas con menos texto.', ancha=False)}
{fig('l-plan-1.jpg','Armá tu plan con menos texto y cajitas.', ancha=False)}
</div>
{fig('l-conviene-ysi-1.jpg','«¿Cuál me conviene?» y «¿Y si…?» con menos texto.')}
<p class="muted">La tasa supuesta y las advertencias de cuando no alcanza no se tocaron. Esta parte no pasó por el revisor: el workflow se paró en 1,4 millones de tokens, como acordamos, mientras la revisaban. La miré yo, sin medirla con un guion propio.</p>

<h2>Cómo llegué aquí</h2>
<p>Un agente del modelo rápido armó las pestañas. Después corrió un workflow con tres agentes, uno por grupo, cada uno con un revisor. Lo paré en 1,4 millones de tokens, el límite que pusiste, y se cortó solo el revisor de L. Las revisiones de I, J y K no encontraron nada que bloquee después de los arreglos; el contraste de Tu plata sí bloqueaba y ya está arreglado. Todo está en <code>docs/investigacion/2026-10-05/finerd/maquetas/</code> (I, J, K y L, cada una con sus notas, la tabla de textos y su parche) y en <code>LENGUAJE.md</code>.</p>
<p>Dudo sobre todo de la franja en las hojas, porque recorta dibujos que no se hicieron para eso, y de que «menos texto» quite algo que una persona sin educación financiera necesitaba. Por eso cada cambio de texto está en una tabla, para que lo leás. Sesgo: a un modelo le pedís «menos texto» y tiende a quitar de más, porque lo corto le parece mejor.</p>
</div>
<div id="visor" hidden tabindex="-1" role="dialog" aria-label="Imagen grande"><img alt=""></div>
<script>{JS}</script>
"""
out = sys.argv[1] if len(sys.argv) > 1 else 'opciones-interfaz.html'
open(out, 'w', encoding='utf-8').write(cuerpo)
print('bytes', os.path.getsize(out))
