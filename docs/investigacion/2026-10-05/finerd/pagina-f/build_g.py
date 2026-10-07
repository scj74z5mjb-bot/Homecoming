# Página «Opciones de interfaz» (maquetas G1–G3; reemplaza a F). Uso: python3 build_g.py <salida.html>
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
<h1>Lo que escogiste, armado</h1>
<p class="aviso"><b>Maquetas en copias: tu app no cambió. No comprobado en iPhone, en Safari ni en el visor de la app de Claude</b> (medido en Chromium, con letra más ancha que la del iPhone). Tocá cualquier imagen para verla grande.</p>
<p>Con lo que escogiste, tal como lo viste; lo que tuve que decidir yo para que cupiera o se leyera va abajo, en «Lo que conviene que sepás». Del primer borrador: la simplicidad de E2, las cajitas de E1, el arte de E3 y el carrusel de deudas. De la ronda F: el cambio entre lista y carrusel y la mezcla que pediste para G3 («un f2 híbrido con el arte del f3 es algo que podemos también darle al cliente… digo, agente»). Sin las horas en grande: meterlas fue un error mío en la ronda anterior.</p>
<ul>
<li><b>G1 · E2 con las cajitas de E1.</b> Hoy como E2; las dos filas de horas y «Hasta que te paguen» pasan a ser las dos cajitas de E1.</li>
<li><b>G2 · E3 con el arte más bajo.</b> Como E3, con «¿Cómo funciona esta pantalla?» al final y «¿Te cayó plata extra?» como fila (lo aprobaste hoy). Las tarjetas de abajo pasan a ser las cajitas de E1.</li>
<li><b>G3 · F2 con el arte de F3.</b> La banda de la ventana arriba, que se encoge al bajar, con el próximo pago encima; «Ya pagué», las cajitas de E1 y los sobres de F2 con su dibujito.</li>
</ul>
<p>En las tres, Deudas cambia entre lista y carrusel con un toque.</p>
<div class="toca"><b>Te toca, tres cosas:</b><ol><li><b>Rumbo:</b> ¿G1, G2 o G3?</li><li><b>Deudas:</b> ¿arranca en lista o en carrusel?</li><li><b>Solo si te gusta G3:</b> en un iPhone SE no se ven las cajitas (les faltan 40 px) ni «¿Te cayó plata extra?». Si quitamos «Ver los 3 pagos del mes» de debajo de «Ya pagué», las cajitas entran, pero justo (sobran 6 px, medido en Chromium). La lista de pagos del mes se seguiría abriendo desde «Tus pagos de este mes», en Tu plata. ¿La quitamos de Hoy?</li></ol></div>

<h2>Hoy, en un iPhone 13 o 14</h2>
{fig('g-hoy-390-dia.jpg','Hoy a 390 × 844, de día: E2 y G1, E3 y G2, cada G junto a la E de donde sale.','Rumbo: ¿cuál abrirías todos los días?')}
<div class="par">
{fig('g3-hoy-390-dia.jpg','G3 a 390 × 844: el pago sobre la ventana, «Ya pagué» y las cajitas de E1.', ancha=False)}
{fig('g3-hoy-375x667-dia.jpg','G3 en un iPhone SE (375 × 667): para que el monto se lea, el arte queda más tenue.', ancha=False)}
</div>

<h2>Hoy, en un iPhone SE</h2>
{fig('g-hoy-375x667-dia.jpg','Hoy a 375 × 667: E2 y G1, E3 y G2.')}
<h2>Lo que se ve sin bajar</h2>
<div class="tabla"><table><thead><tr><th>Cosas de Hoy enteras sin bajar (de 6)</th><th>G1</th><th>G2</th><th>G3</th></tr></thead><tbody>
<tr><td>iPhone 13/14, pantalla completa (390 × 844)</td><td>6</td><td>4</td><td>5</td></tr>
<tr><td>iPhone 13/14 en Safari con las barras (390 × 664, supuesto)</td><td>4</td><td>3</td><td>3</td></tr>
<tr><td>iPhone SE, pantalla completa (375 × 667)</td><td>4</td><td>3</td><td>3</td></tr>
</tbody></table></div>
<p class="muted">Las 6 cosas: el pago, «Ya pagué», «Ver los 3 pagos del mes», «¿Te cayó plata extra?» y las dos cajitas. En G2 las cajitas asoman a medias en el iPhone grande (se ven 134 de 233 px) y en el SE no se ven. En G3 falta «¿Te cayó plata extra?» en el grande; en el SE faltan esa fila y las cajitas. A 390 × 664 ninguna de las tres muestra las cajitas enteras. Cuánto mide la pantalla con las barras de Safari es un supuesto: no lo medí en tu iPhone. Detalle en las notas de cada maqueta.</p>

<h2>Deudas</h2>
{fig('g-deudas-390-dia.jpg','Deudas a 390 × 844: G1 arranca en la lista de E2 y G2 en el carrusel de E3.','¿Arranca en lista o en carrusel?')}
<div class="par">
{fig('g-deudas-modos-390-dia.jpg','El otro modo: G1 en carrusel («Ver de a una») y G2 en lista («Ver todas en lista»).', ancha=False)}
{fig('f3-deudas-390-dia.jpg','G3: los sobres de F2 con el dibujito de cada tipo, y su cambio a lista.', ancha=False)}
</div>

<h2>De noche</h2>
{fig('g-hoy-390-noche.jpg','Hoy a 390 × 844, de noche: G1 y G2.')}
{fig('g3-hoy-390-noche.jpg','G3 a 390 × 844, de noche.', ancha=False)}

<h2>Lo que conviene que sepás</h2>
<ul>
<li><b>Lo que Hoy deja de mostrar:</b> en las tres, el aviso de tasa supuesta que la app muestra hoy («Supuse un … % de interés al año»); queda solo en la hoja de cada deuda, y es información honesta que hoy se ve sin tocar nada. En las tres, también el total en colones (₡16,220,000), que sigue en Deudas. Y en las tres, el aviso de compras a cuotas («Más ₡… en compras a cuotas, sin intereses: no entran en estas horas») y lo que vale tu hora («a ₡… la hora de trabajo»). El de cuotas no aparece en ninguna otra parte de las maquetas, y lo que vale tu hora solo una vez, en la bienvenida. Sin el de cuotas, las horas de la cajita parecen de toda la deuda. Dónde va todo eso lo vemos en el diseño a fondo.</li>
<li><b>G3 esconde la fecha</b> («Hoy es lunes 5 de octubre») cuando la pantalla mide menos de 700 px de alto, como el SE, y achica el título y el espacio de arriba (también en Deudas y Tu plata), para que quepa lo demás. G1 y G2 no la esconden.</li>
<li><b>G3, la banda:</b> el velo es más oscuro que en F3 porque con el de F3 el rótulo daba un contraste de 2,1:1 de noche y 3,0:1 de día, y hace falta 4,5:1 (calculado, no medido en pantalla); por eso el arte se ve tenue en el SE. La banda ya no es botón (la puerta a «deuda por deuda» está en la cajita de horas), y la línea «Tarjeta BAC · Toca pagar el 5.» se recoge cuando la banda se encoge al bajar.</li>
<li><b>El carrusel de Deudas</b> de G1 y G2 (el de E3) no trae «₡140,000 al mes» ni el grupo de cuotas con su total; la lista sí. Ya pasaba en E3.</li>
<li><b>G2, dos detalles:</b> el velo del arte llega lleno abajo (en E3 llegaba al 85 %) para que la taza no quede como fantasma detrás del monto; es cuestión de gusto, y volver al 85 % es cambiar un número. Y las cajitas llevan el rótulo en minúscula, como en E1, mientras las demás tarjetas de E3 van en mayúscula: se ven dos estilos en la misma pantalla.</li>
<li><b>«Ya pagué»:</b> en G2 queda albaricoque, como en E3; en G1 y G3, azul.</li>
<li><b>Una corrección:</b> te dije que con el ajuste de G2 las cajitas se verían en el iPhone grande. Medido, asoman a medias; no se ven enteras.</li>
</ul>

<h2>Lo que no se sabe</h2>
<p>Cómo se siente en un iPhone real: la banda de G3 depende de cómo avisa Safari el desplazamiento, el carrusel con el dedo y la letra del iPhone, que es más angosta que la de estas capturas, así que en el teléfono cabe algo más. La banda solo se puede juzgar con el dedo, en un iPhone.</p>
<p class="muted">En el repo: <code>docs/investigacion/2026-10-05/finerd/maquetas/</code> (G1, G2 y G3 con sus notas y parches), rama <code>claude/investigacion-finerd</code>.</p>

<h2>Cómo llegué aquí</h2>
<p>Esta vez armé con lo que escogiste y con lo que aprobaste en el camino; lo que no estaba (como mover cosas en G2) te lo pregunté antes. Algunas cosas sí las decidí yo sin preguntarte, para que todo cupiera o se leyera: el velo lleno de G2; en G3, el velo más oscuro de la banda, que la banda ya no sea botón, que la línea de la tarjeta se recoja al bajar, y esconder la fecha y achicar el título cuando la pantalla mide menos de 700 px. Están arriba, en «Lo que conviene que sepás», y se pueden deshacer. Las armaron agentes del modelo rápido. G1 y G2 salen de las copias originales de E2 y E3, que seguían intactas. G3 sale de F3 ya igualada, porque pediste F2 con el arte de F3. Las medidas de G1 y G2 salen de un guion y las de G3 de otro, con el mismo criterio: algo cuenta solo si se ve entero arriba de la barra de pestañas. El revisor de entregas midió las tres con su propio guion y le dieron los mismos números; la fila de 390 × 664 la midió él y yo la repetí. Dudo sobre todo de la banda de G3 en un iPhone y de cuánto se nota el arte tenue en el SE. Sesgo: después del error de la ronda F, me fui al otro extremo de no tocar nada, y por eso G2 todavía no muestra las cajitas sin bajar.</p>
</div>
<div id="visor" hidden tabindex="-1" role="dialog" aria-label="Imagen grande"><img alt=""></div>
<script>{JS}</script>
"""
out = sys.argv[1] if len(sys.argv) > 1 else 'opciones-interfaz.html'
open(out, 'w', encoding='utf-8').write(cuerpo)
print('bytes', os.path.getsize(out))
