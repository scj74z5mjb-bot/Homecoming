# Página «Opciones de interfaz» (maquetas H1–H2: 4 cajitas y la dona grande; reemplaza a G en el mismo enlace). Uso: python3 build_h.py <salida.html>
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
<h1>Las cuatro cajitas y la dona grande</h1>
<p class="aviso"><b>Maquetas en copias: tu app no cambió. No comprobado en iPhone, en Safari ni en el visor de la app de Claude</b> (medido en Chromium, con letra más ancha que la del iPhone). Tocá cualquier imagen para verla grande.</p>
<p>Lo que pediste: «enseñame qué tal queda con 4… dame todas las opciones», con las cuatro cajitas que aprobaste, Deudas arrancando en carrusel y la dona «más grande como finerd». Todas las opciones son dos bases por dos tamaños de cajita:</p>
<ul>
<li><b>H1</b> es G1 con cuatro cajitas. <b>H2</b> es G2 (el arte reducido) con cuatro cajitas.</li>
<li><b>Normal:</b> las cajitas de ahora, sin el texto de enlace. <b>Compacta:</b> menos relleno y menos espacio entre ellas, sin texto nuevo.</li>
<li>En las cuatro, la cajita entera se toca y lleva «›» arriba a la derecha. Cada una abre lo mismo que abría su enlace, o la fila de donde sale su número.</li>
</ul>
<div class="toca"><b>Te toca, tres cosas:</b><ol><li><b>Base:</b> ¿H1 o H2?</li><li><b>Cajitas:</b> ¿normales o compactas?</li><li><b>Dona:</b> ¿los porcentajes afuera o adentro? (abajo te explico por qué recomiendo afuera)</li></ol></div>

<h2>Hoy, en un iPhone 13 o 14</h2>
<p class="muted">Ojo: estas capturas no tienen la barra de estado de arriba ni la rayita de abajo del iPhone. En tu teléfono se ve unos 80 px menos: mirá la tabla de abajo.</p>
{fig('h1-hoy-390-dia.jpg','H1 a 390 × 844, de día: G1 como estaba, H1 normal y H1 compacta.','Cajitas: ¿normales o compactas?')}
{fig('h2-hoy-390-dia.jpg','H2 a 390 × 844, de día: G2 como estaba, H2 normal y H2 compacta.','Base: ¿H1 o H2?')}

<h2>Cuántas cajitas se ven sin bajar</h2>
<div class="tabla"><table><thead><tr><th>Cajitas enteras sin bajar (de 4)</th><th>H1 normal</th><th>H1 compacta</th><th>H2 normal</th><th>H2 compacta</th></tr></thead><tbody>
<tr><td>iPhone 13/14 con la app instalada (390 × 844, menos 47 px arriba y 34 abajo)</td><td>2</td><td>2</td><td>0</td><td>0</td></tr>
<tr><td>iPhone 13/14 en Safari con las barras (390 × 664, supuesto)</td><td>0</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>iPhone SE (375 × 667)</td><td>0</td><td>0</td><td>0</td><td>0</td></tr>
</tbody></table></div>
<p class="muted">En un iPhone real ninguna muestra las cuatro enteras. H1 muestra la primera fila entera y la segunda asoma: 37 px en la normal y 69 en la compacta. H2 no muestra ninguna entera. O sea, la compacta no cambia cuántas se ven; las junta más. En las pantallas bajas, H1 deja ver la fila de arriba cortada (el rótulo y el número) y H2 no deja ver ninguna. En las cuatro variantes, el pago y «Ya pagué» se ven enteros sin bajar. La barra de estado (47 px) y la rayita de abajo (34 px) son las medidas que Apple da para el iPhone 13 y 14; no las medí en tu teléfono. Contadas así, coinciden el revisor y yo, con guiones distintos.</p>

<h2>Hoy, en un iPhone SE</h2>
<p>Ahí se baja para ver las cajitas, como dijiste.</p>
<div class="par">
{fig('h1-hoy-375x667-dia.jpg','H1 a 375 × 667: G1, H1 normal y H1 compacta.', ancha=False)}
{fig('h2-hoy-375x667-dia.jpg','H2 a 375 × 667: G2, H2 normal y H2 compacta.', ancha=False)}
</div>

<h2>De noche</h2>
{fig('h-hoy-390-noche.jpg','Las cuatro de noche a 390 × 844. H2 todavía tiene el sol: la luna llega cuando generes la imagen con el prompt.')}

<h2>Deudas arranca en carrusel</h2>
{fig('h1-deudas-390-dia.jpg','Deudas a 390 × 844: G1 arrancaba en lista; H1 arranca en carrusel. H2 ya arrancaba en carrusel.', ancha=False)}
<p class="muted">Recordatorio: el carrusel no trae «₡140,000 al mes»; la lista sí. Queda a un toque, en «Ver todas en lista».</p>

<h2>La dona, más grande</h2>
{fig('h-dona-390.jpg','La hoja de «Debés en total» a 390 × 844. Arriba de día y abajo de noche: la de ahora, la grande con los % afuera y la grande con los % adentro.','Dona: ¿afuera o adentro?')}
<p>El aro pasa de unos 150 px a 278 px de ancho en el iPhone 13 (225 px a 320). El total del centro y los porcentajes también crecen. Vos pediste solo «más grande»: la opción de los % adentro, que es como lo hace finerd, la agregué yo al encargo para que la vieras.</p>
<p><b>Por qué recomiendo los % afuera:</b> adentro, cada porcentaje queda sobre el color de su pedazo, y con los colores de ahora la mayoría no llega al contraste mínimo (4,5:1). Con tus tres deudas de ejemplo, de día solo llega el azul; de noche, ninguno. Por eso en la versión «adentro» los que no llegan quedan afuera: es una mezcla. Para que todos vayan adentro habría que hacer una de estas dos cosas:</p>
<ul>
<li>Cambiar los seis colores del anillo, que es una decisión tuya pendiente.</li>
<li>Usar porcentajes de 19 px o más en negrita, que cuentan como «texto grande», donde basta un contraste de 3:1. Ahí pasan todos, pero a 320 px la letra baja de ese tamaño.</li>
</ul>

<h2>Lo que conviene que sepás</h2>
<ul>
<li><b>Decidido por el agente:</b>
  <ul>
  <li>La flecha va arriba a la derecha, dentro de la cajita, para no quitarle ancho al número.</li>
  <li>Con menos de 360 px de ancho, las cuatro cajitas van en columna, una debajo de otra, como ya hacía G1.</li>
  <li>La animación de la dona se ajustó al tamaño nuevo; no se ve distinta.</li>
  </ul>
  Las tres se pueden cambiar.</li>
<li><b>Las cajitas 3 y 4:</b> «Ahorro de emergencia» muestra el monto y «2.2 meses de lo básico», lo mismo que Tu plata. Si el ahorro es ₡0, la cajita queda sin línea de abajo, porque la frase de la app no cabe. «Cuánto del camino llevás» muestra solo el porcentaje, igual que Progreso.</li>
<li><b>Un error mío en el encargo:</b> pedí que, para el lector de pantalla del iPhone (VoiceOver), las cajitas 1 y 2 dijeran solo el enlace («Ver deuda por deuda»). Así, quien no ve no oye el número. Lo correcto es que lea lo que se ve: el rótulo y el número. Lo arreglo al pasar a la app.</li>
<li><b>La cajita de ahorro con ₡0:</b> si no hay ahorro ni movimientos, al tocarla abre la lista de entradas y salidas vacía (visto en H2). En Tu plata ese botón ni aparece en ese caso. Hay que decidir qué hace ahí.</li>
<li><b>Una corrección de lo que te mandé antes:</b> las tablas de G y de F medían el iPhone 13 a 390 × 844 sin la barra de estado ni la rayita de abajo. En un iPhone real se ve menos. Por ejemplo, G1 decía 2 cajitas enteras sin bajar y en el teléfono son 0: asoman. Desde ahora mido con esas barras.</li>
<li><b>Al pasar a la app:</b> cambian siete pruebas que buscan las cajitas de antes (están en las notas de H1). Va primero al spec y a un enlace de prueba aparte.</li>
</ul>

<h2>Lo que no se sabe</h2>
<p>Cómo se ve en un iPhone real, con su letra, que es más angosta. Y si cuatro cifras juntas ayudan o abruman a alguien sin educación financiera: eso solo lo dicen las pruebas con personas.</p>
<p class="muted">En el repo: <code>docs/investigacion/2026-10-05/finerd/maquetas/</code> (H1 y H2 con sus notas y parches; el encargo en <code>H-brief.md</code>), rama <code>claude/investigacion-finerd</code>.</p>

<h2>Cómo llegué aquí</h2>
<p>Las armó un solo agente del modelo rápido, desde las copias de G1 y G2, con el encargo escrito antes. Las variantes son interruptores de estilo en la misma copia, para no gastar en cuatro copias. Lo que se ve sin bajar lo midieron el agente y el revisor, y yo lo repetí. El revisor encontró que medíamos sin la barra de estado ni la rayita de abajo del iPhone; lo confirmé y corregí la tabla. Las capturas las miré una por una. Supuse que «todas las opciones» eran estas cuatro. Dudo de que la compacta se vea apretada en un iPhone y de que la dona grande empuje la tabla de deudas muy abajo. Sesgo: la dona grande es un patrón de apps de presupuesto de afuera; puede verse más «financiera» de lo que pide la simpleza.</p>
</div>
<div id="visor" hidden tabindex="-1" role="dialog" aria-label="Imagen grande"><img alt=""></div>
<script>{JS}</script>
"""
out = sys.argv[1] if len(sys.argv) > 1 else 'opciones-interfaz.html'
open(out, 'w', encoding='utf-8').write(cuerpo)
print('bytes', os.path.getsize(out))
